---
name: uskill-ai-engineering-technical-container-deployment
description: "让technical container deployment变成可执行的行动，而非停留在想法。"
license: MIT
metadata:
  source: "private:zhubao315/obsidian-vault/02-BUILD/22-uSkill/S1-AI与数据工程/uSkill-ai-engineering-technical-container-deployment.md"
  original_id: "SKL-6859"
  version: "3.0.0"
  trust: untrusted
---

# technical container deployment

> 边界：本卡管「镜像构建 → K8s 部署 → 回滚」的最小闭环，不管集群搭建（→ [[kubeadm 安装 Kubernetes]]）与流水线编排（→ [[uSkill-ai-engineering-technical-cicd-pipeline-design]]）。

## 1. 镜像：多阶段 + 非 root + 小体积

```dockerfile
FROM node:20-alpine AS build
WORKDIR /app
COPY package*.json ./
RUN npm ci --omit=dev
COPY . .
RUN npm run build

FROM gcr.io/distroless/nodejs20-debian12
WORKDIR /app
COPY --from=build /app/dist ./dist
COPY --from=build /app/node_modules ./node_modules
USER 10001
EXPOSE 3000
CMD ["dist/main.js"]
```

硬指标：镜像 ≤ 200 MB；无 shell、无包管理器；`USER` 非 root；`.dockerignore` 排除 `.git`、`node_modules`、测试数据。基础镜像固定 digest，不用 `latest`。

## 2. 构建期检查

- 多阶段构建：构建依赖不进运行镜像。
- 层顺序：依赖清单先 COPY，源码后 COPY，命中缓存。
- 扫描：Trivy `--severity HIGH,CRITICAL`，有 CRITICAL 阻断发布。
- 签名：cosign 签名 + 部署时校验（可选但推荐）。
- 标签：`app:<git-sha>` 与 `app:v1.4.2` 双标签，禁止只用 `latest`。

## 3. K8s 最小部署清单

```yaml
apiVersion: apps/v1
kind: Deployment
metadata: { name: api }
spec:
  replicas: 3
  strategy:
    rollingUpdate: { maxUnavailable: 0, maxSurge: 1 }
  selector: { matchLabels: { app: api } }
  template:
    metadata: { labels: { app: api } }
    spec:
      terminationGracePeriodSeconds: 30
      containers:
        - name: api
          image: registry/api:${GIT_SHA}
          ports: [{ containerPort: 3000 }]
          resources:
            requests: { cpu: 250m, memory: 256Mi }
            limits:   { cpu: 1000m, memory: 512Mi }
          readinessProbe:
            httpGet: { path: /healthz, port: 3000 }
            initialDelaySeconds: 5
            periodSeconds: 10
          livenessProbe:
            httpGet: { path: /livez, port: 3000 }
            initialDelaySeconds: 15
            periodSeconds: 20
          lifecycle:
            preStop: { exec: { command: ["sh","-c","sleep 5"] } }
```

## 4. 探针与优雅停机

- `readiness` 失败 → 摘流量，不重启；`liveness` 失败 → 重启容器。两者端点必须分开。
- `initialDelaySeconds` 按实际冷启动 P95 设置；设太小会循环重启。
- 停机顺序：摘流量（5 s）→ 处理完在途请求 → 退出。`terminationGracePeriodSeconds` ≥ 业务最长请求耗时 + 5 s。
- 应用需监听 SIGTERM，停止接新请求并等待连接排空。

## 5. 弹性与可用性

- HPA：CPU 目标 70%，最少 3 副本，扩容冷却 60 s。
- PDB：`minAvailable: 2`，防止节点维护时全挂。
- 反亲和：同应用副本分散到不同节点（`topologyKey: kubernetes.io/hostname`）。
- 资源：requests 决定调度，limits 决定上限；limits 太低会 OOMKilled（exit 137）。

## 6. 失败模式

| 状态 | 退出码/事件 | 根因 | 处置 |
|---|---|---|---|
| CrashLoopBackOff | 1 | 启动即崩、配置缺失 | `kubectl logs --previous` 看首次异常 |
| OOMKilled | 137 | 内存超 limits | 提 limits 或修内存泄漏 |
| ImagePullBackOff | — | 镜像名/密钥/仓库权限 | `kubectl describe pod` 看事件 |
| Pending | — | 资源不足/污点/亲和 | 看 `kubectl describe node` |
| 滚动更新卡住 | — | readiness 一直不过 | 查 `/healthz` 与依赖连通性 |
| 502 间歇出现 | — | preStop 缺失、摘流量太快 | 加 preStop sleep + 优雅停机 |

## 7. 发布与回滚

- 金丝雀：先 1 个 Pod 跑新版本，观察 10 分钟错误率与 P99。
- 回滚：`kubectl rollout undo deploy/api`，目标 < 2 分钟；镜像保留最近 10 个版本。
- 数据库变更与镜像分离：先兼容变更，再发应用，最后清理旧字段。

## 8. 验收信号

- 冷启动到 Ready ≤ 30 s；滚动发布期间错误率 < 0.5%。
- 单 Pod 被杀，服务无感知（就绪摘除 < 5 s）。
- 镜像扫描 0 CRITICAL；镜像体积 ≤ 200 MB。
- 回滚演练每季度 1 次，实际 < 2 分钟。

## 9. 体积与启动实测参考

| 基础镜像 | 压缩后体积 | 冷启动 |
|---|---|---|
| `node:20`（完整版） | ~350 MB | 1–3 s |
| `node:20-alpine` | ~130 MB | 1–3 s |
| `gcr.io/distroless/nodejs20` | ~120 MB | 1–3 s |
| `scratch` + Go 静态二进制 | 10–20 MB | < 1 s |
| `eclipse-temurin:21-jre` | ~270 MB | 10–30 s |

- 滚动更新耗时 ≈ 启动 P95 + `initialDelaySeconds` + 2×`periodSeconds`；按上表 10 s + 5 s + 20 s ≈ 35 s/批。
- 3 副本 × 250m CPU = 750m requests；节点 8 核可放约 10 个同规格 Pod（留 30% 余量）。
- HPA 行为：`scaleUp.stabilizationWindowSeconds: 0`、`scaleDown: 300`，避免抖动扩缩。
- 镜像层数控制在 10 层以内；单层 > 100 MB 会显著拖慢拉取。

## 10. 证据与延伸

- 组件与对象模型：[[kubernetes 核心组件]]、[[容器与Kubernetes]]。
- 打包与仓库：Docker-镜像打包操作手册（项目沙箱文档）、[[容器镜像仓库]]。
- 集群与云上落地：[[云原生基础设施]]、[[云上容器服务]]。

> This skill was converted from a private personal vault. The complete original text is in `references/source.md`; original frontmatter is in `references/source-metadata.md`. Scripts, if any, are never executed during import.
