# Agent Gateway API 契约（API_CONTRACT.md）

Base URL：部署后由 DEPLOYMENT_PLAN 决定；本地 `http://127.0.0.1:8931`。
认证：除 `/healthz` 外全部需要 `Authorization: Bearer <token>`（LOCAL 模式豁免，见 AUTHORIZATION_MODEL）。
错误信封（所有非 2xx）：`{"error": {"code": "<machine_code>", "message": "<human>", "request_id": "<id>"}}`。
每个响应携带 `X-Request-Id`，与错误信封中的 request_id 一致，用于审计串联。

## 端点

### GET /healthz — 存活探针（无需认证）
```json
{"status":"ok","version":"<uSkill version>","mode":"LOCAL|PRIVATE_NETWORK|REMOTE_AUTHENTICATED",
 "execution":"read-only","skills_indexed":123,"agents_loaded":true}
```

### GET /v1/agents · GET /v1/agents/{agent_id}
AgentRegistry 记录（id/name/description/capabilities/repository/runtime/permissions/
data_sensitivity/maturity_level/verification_status/version/last_verified/status_note）。
未配置注册表文件时返回空列表 + note（不 404，诚实说明）。未知 id → 404 `agent_not_found`。

### GET /v1/skills · GET /v1/skills/{skill_id}
SkillRegistryV3 记录。`skill_id` 规范形如 `agent-skill:code-review`（含格式前缀）；
路径参数同时接受裸名（`code-review`）。未知 → 404 `skill_not_found`。

### POST /v1/tasks — 任务受理（v1 只路由，不执行）
请求：`{"query": "…"(1..2000), "limit": 5(1..20)}` → 201
```json
{"task_id":"task-20261215…-ab12","query":"…","principal_id":"alice","status":"ROUTED",
 "matches":[{"skill_id":"agent-skill:run-report","name":"…","score":0.83,"reasons":["…"]}],
 "created_at":"…","note":"v1 gateway routes only; …","execution":"NOT_STARTED"}
```
无匹配 → 201 且 `matches: []`（路由结果是事实，不是错误）。

### GET /v1/tasks · GET /v1/tasks/{task_id}
列表（默认 50，上限 200，按 id 倒序）与单条回读。未知 → 404 `task_not_found`。

### GET /v1/runs · GET /v1/runs/{run_id}
RunStore 回读：run_ids 列表 / RunRecord 全量（steps/events/usage/result）。
未知 → 404 `run_not_found`。读取行为本身写入审计（gateway.run_read）。

### GET /v1/approvals — 审批队列（只读视图）
```json
{"approvals":[{"run_id":"…","skill_id":"…","started_at":"…"}],
 "note":"v1 is read-only: approve/deny via the local uSkill CLI …"}
```
仅列 `status == WAITING_APPROVAL` 的 run。

### GET /v1/events — 审计尾部
`{"events":[…AuditLogger 记录…],"count":N}`，默认尾部 100，上限 500。

## 错误码表

| code | HTTP | 含义 |
|---|---|---|
| unauthorized | 401 | 缺失/无效 bearer token |
| rate_limited | 429 | 限流（Retry-After: 60） |
| local_mode_only | 403 | LOCAL 模式收到非私网对端 |
| private_network_only | 403 | PRIVATE_NETWORK 模式收到公网对端 |
| agent_not_found / skill_not_found / task_not_found / run_not_found | 404 | 资源不存在 |
| agent_registry_not_configured | 404 | 未配置注册表文件 |
| internal_error | 500 | 意外错误（不泄内部细节） |

## 兼容性承诺

- v1 内字段只增不删不改义；`execution`/`note` 字段是诚实性契约的一部分，移除视为破坏性变更。
- 执行能力（POST /v1/tasks/{id}/run 等）将在 v1.1 以新增端点出现，不复用本契约语义。
