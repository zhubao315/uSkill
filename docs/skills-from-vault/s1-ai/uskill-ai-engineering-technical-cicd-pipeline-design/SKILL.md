---
name: uskill-ai-engineering-technical-cicd-pipeline-design
description: "让technical cicd pipeline design变成可执行的行动，而非停留在想法。"
license: MIT
metadata:
  source: "private:zhubao315/obsidian-vault/02-BUILD/22-uSkill/S1-AI与数据工程/uSkill-ai-engineering-technical-cicd-pipeline-design.md"
  original_id: "SKL-5129"
  version: "3.0.0"
  trust: untrusted
---

# technical cicd pipeline design

> 边界：本卡管「提交到上线的流水线设计」，不管基础设施即代码（IaC）细节，也不管发布后的业务监控告警配置。

## 1. 流水线时间预算（从 push 到可发布）

| 阶段 | 目标耗时 | 超时即失败 |
|---|---|---|
| Lint + 类型检查 | ≤ 30 s | 2 min |
| 单元测试（分片 4 路） | ≤ 2 min | 5 min |
| 构建镜像（层缓存命中） | ≤ 3 min | 10 min |
| 集成测试（容器化依赖） | ≤ 5 min | 15 min |
| E2E（仅主路径 20 条） | ≤ 10 min | 20 min |
| 部署到 staging | ≤ 3 min | 10 min |

总计目标 < 15 分钟；超过 20 分钟，开发者会绕开流水线。

## 2. 四道门禁（缺一不可）

1. **静态门**：lint + 类型 + 密钥扫描（gitleaks）；有 HIGH 级密钥直接失败。
2. **测试门**：单测覆盖率不低于基线（只许升不许降）；新增代码覆盖率 ≥ 70%。
3. **镜像门**：Trivy 扫描无 CRITICAL；有 HIGH 需登记豁免与到期日。
4. **发布门**：staging 冒烟通过 + 变更审批（生产环境需 1 人 approve）。

## 3. GitHub Actions 骨架（可直接改）

```yaml
name: ci
on: { pull_request: {}, push: { branches: [main] } }
concurrency: { group: ci-${{ github.ref }}, cancel-in-progress: true }
jobs:
  test:
    runs-on: ubuntu-latest
    strategy: { matrix: { shard: [1,2,3,4] } }
    steps:
      - uses: actions/checkout@v4
      - uses: actions/setup-node@v4
        with: { node-version: 20, cache: npm }
      - run: npm ci
      - run: npm test -- --shard=${{ matrix.shard }}/4
  build:
    needs: test
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4
      - uses: docker/build-push-action@v6
        with: { push: true, tags: "app:${{ github.sha }}", cache-from: type=gha, cache-to: type=gha,mode=max }
```

要点：`concurrency` 取消旧跑；测试分片 4 路；镜像用 commit sha 打 tag，禁止 `latest` 上生产。

## 4. 发布策略与回滚

- 金丝雀：5% 流量 10 分钟 → 25% 10 分钟 → 100%；每档看错误率、P99、业务指标。
- 自动回滚条件：5xx > 1%、P99 翻倍、核心转化下降 > 10%，任一触发即回滚。
- 蓝绿：切流前先跑 20 条冒烟；回滚 = 切回旧环境，目标 < 2 分钟。
- 数据库变更与代码分离：先加列（兼容）→ 发布代码 → 再删旧列，禁止同版本破坏性变更。

## 5. DORA 四项与目标

| 指标 | 定义 | 团队目标 |
|---|---|---|
| 部署频率 | 日均生产发布次数 | ≥ 1 次/天 |
| 变更前置时间 | commit 到生产 | < 1 天 |
| 变更失败率 | 导致回滚/热修的比例 | < 15% |
| 恢复时长 MTTR | 故障到恢复 | < 1 小时 |

连续两周不达标，先查测试稳定性与发布审批环节，不要先加人。

## 6. 失败模式

| 现象 | 根因 | 修法 |
|---|---|---|
| 流水线 40 分钟 | E2E 全量跑 | 只跑主路径 20 条，其余夜间跑 |
| 同一测试反复挂 | 时序/共享状态 | 隔离数据 + 重试 1 次 + 隔离区 |
| 回滚后仍报错 | 数据库已做破坏性变更 | 变更与代码解耦，先兼容后删除 |
| 镜像 2 GB | 单阶段构建 + 未清缓存 | 多阶段 + distroless + `.dockerignore` |
| 生产配置漂移 | 手工改环境变量 | 配置即代码，变更走流水线 |

## 7. 验收信号

- 从空仓库到首次部署 ≤ 30 分钟（模板化）。
- 主干始终可发布：main 分支红灯时间占比 < 5%。
- 回滚演练每季度 1 次，实际耗时 < 5 分钟。

## 8. 证据与延伸

- 发布模式对照：[[灰度发布与蓝绿部署]]。
- 平台工程与流水线组织：[[DevOps与平台工程]]。
- 容器构建细节：Docker-镜像打包操作手册（项目沙箱文档）、[[uSkill-ai-engineering-technical-container-deployment]]。

> This skill was converted from a private personal vault. The complete original text is in `references/source.md`; original frontmatter is in `references/source-metadata.md`. Scripts, if any, are never executed during import.
