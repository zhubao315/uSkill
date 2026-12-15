# Agent Gateway 部署计划（DEPLOYMENT_PLAN.md）

状态：**PENDING**——代码与测试就绪（15/15），但**没有已批准的服务器环境**之前不部署。静态 GitHub Pages 永远不承载密钥（任务书红线）。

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
