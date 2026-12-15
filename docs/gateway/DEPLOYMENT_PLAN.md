# Agent Gateway 部署计划（DEPLOYMENT_PLAN.md）

状态：**已部署（2026-12-15，服务器 rofine-gpu-02）· Smoke Test 6/6 通过**（见文末部署记录）。静态 GitHub Pages 永远不承载密钥（任务书红线）。

## 1. 目标形态（按优先级）

### 方案 A（推荐起点）：家庭服务器 / 私网
- 进程：`uvicorn gateway.app:app --host 127.0.0.1 --port 8931`（仅回环监听）
- 前置反代：Caddy/nginx 终结 TLS，`USKILL_GATEWAY_MODE=PRIVATE_NETWORK`
- 对端限制：私网段（Tailscale/WireGuard 亦可）
- token：`USKILL_GATEWAY_TOKENS='{"<32B random>":"zhubao"}'` 经 systemd EnvironmentFile 注入（权限 600）

### 方案 B：现有私有网络设施 + 反向代理
- 同 A 的认证与模式；网络位置按现有设施调整。
- 不对公网暴露 /v1/*；主站前端只探测 /healthz（可公开）。

### 方案 C（暂缓）：公网 REMOTE_AUTHENTICATED
- 前置：AUTHORIZATION_MODEL v1.2（OAuth/短期令牌）落地 + THREAT_MODEL 残余风险 1/3 收敛。
- 未完成前**拒绝**此档部署——这是刻意设卡的诚实门禁。

## 2. systemd 单元（方案 A 样例）

```ini
[Unit]
Description=ZHUBAO Agent Gateway (uSkill, read-only v1)
After=network.target

[Service]
User=uskill
EnvironmentFile=/etc/uskill/gateway.env   # USKILL_GATEWAY_MODE / TOKENS / STATE
WorkingDirectory=/opt/uskills
ExecStart=/opt/uskills/.venv/bin/uvicorn gateway.app:app --host 127.0.0.1 --port 8931
Restart=on-failure
NoNewPrivileges=true
ProtectSystem=strict
ReadWritePaths=/opt/uskills/.uskills

[Install]
WantedBy=multi-user.target
```

## 3. 部署步骤（批准环境后执行）

1. `git pull` + `pip install -e ".[dev]"` + `pytest`（全绿才继续）。
2. 生成 token（`secrets.token_urlsafe(32)`），写 EnvironmentFile（600）。
3. `USKILL_GATEWAY_MODE=PRIVATE_NETWORK systemctl startuskill-gateway`。
4. 反代配置 TLS + 路径白名单（/healthz 可公开；/v1/* 仅私网）。
5. **Smoke Test**（部署后必做，结果写回本报告）：
   - `curl -k https://<gw>/healthz` → 200 且 `execution: read-only`
   - 无 token `curl /v1/skills` → 401 `unauthorized`
   - 带 token → 200；连续 121 次 → 429
   - `POST /v1/tasks` → 201 且 `execution: NOT_STARTED`
   - `/v1/events` 能读回上述动作
6. 主站 `/agents/` 前端填入 Gateway 地址（仅 URL，无密钥），线上读回连接状态。

## 4. 回滚

- 停 systemd 单元 + 反代摘除路由（<1 分钟）；Gateway 无外部写入，无数据迁移，回滚零残留。

## 5. 监控与运营（部署后）

- 日志：uvicorn access log + AuditLogger（.uskills/gateway/audit.jsonl）。
- 巡检：周巡检脚本加 `/healthz` 探测（version 与 uSkill Release 对账）。
- 升级：跟 uSkill Release 走；契约字段只增不减（API_CONTRACT 兼容性承诺）。

---

## 6. 部署记录（2026-12-15，用户批准：「先跑在这台服务器上」）

- **主机**：rofine-gpu-02（Ubuntu 26.04.1，内网 192.168.1.8/23，公网 219.142.87.234）
- **监听**：`127.0.0.1:8931`（仅回环——公网不可直达，需反代/Tailscale 才对外，当前未开）
- **模式**：`PRIVATE_NETWORK` + operator bearer token（`/etc/uskill/gateway.env`，600 权限；副本在 root 家目录供运维）
- **服务**：systemd `uskills-gateway`（enable 开机自启，Restart=on-failure）
- **venv**：`/oc/repos/uSkill/.venv-gateway`，`pip install -e ".[gateway,llm,dev]"`
- **已知简化（诚实记录）**：单元以 root 运行（当前服务器为个人独占环境）；硬化路径 = 专用低权用户 + ProtectSystem=strict，随 v1.1 一起做。TLS/反代未配置（回环绑定下暂无暴露面）。

### Smoke Test 结果（全部实测，非模拟）

| # | 检查 | 结果 |
|---|---|---|
| 1 | `GET /healthz`（无 token） | ✅ 200 `{"status":"ok","version":"2.2.0","mode":"PRIVATE_NETWORK","execution":"read-only","skills_indexed":9,"agents_loaded":false}` |
| 2 | `GET /v1/skills`（无 token） | ✅ 401 `unauthorized`（带 request_id） |
| 3 | `GET /v1/skills`（带 token） | ✅ 200，返回真实技能资产 |
| 4 | `POST /v1/tasks`「校验一批技能的结构与契约」 | ✅ 201 `ROUTED`，命中 `uskill-governance-execution-guard`（score 2.0 + 依据），**`execution: NOT_STARTED`** 诚实字段在 |
| 5 | `GET /v1/events` 读回第 4 步动作 | ✅ `gateway.task_routed` 已入审计 |
| 6 | 限流 121 连发 | ✅ 窗口内 200，超额 429（含 Retry-After） |

**Smoke 期间修出一个真 bug**：bearer 中间件把设计为公开的 `/healthz` 也拦了——修复（PUBLIC_PATHS 豁免）+ 契约测试后复跑通过（uSkill `7b61fdb`）。

**主站前端状态**：`GATEWAY_URL` 保持为空（诚实的「未配置」态）——Gateway 现仅回环可达，公网访问者探测任何地址都只会得到假阴性；待反代/Tailscale 暴露公开 healthz 基址后再启用探测。
