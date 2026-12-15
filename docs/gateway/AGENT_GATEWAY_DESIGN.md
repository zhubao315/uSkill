# ZHUBAO Agent Gateway — 架构设计（AGENT_GATEWAY_DESIGN.md）

版本：v1（Round 2 PROMPT 02）· 日期：2026-12-15 · 状态：**代码已实现并通过 15 项测试；部署 PENDING**（见 DEPLOYMENT_PLAN.md）

## 1. 定位与边界

Gateway 是 uSkill Runtime 之上的**受保护远程入口**：认证、路由、任务受理、执行回读、审计。它不是新执行引擎——执行永远发生在 uSkill Runtime（SkillRuntime/WorkflowRunner），Gateway 只做受治理的门面。

```
ZHUBAO Portal (GitHub Pages, 静态)
      │  发现与展示（不持密钥）
      ▼
Agent Gateway (本包, FastAPI)
      │  认证 · 限流 · 任务受理 · 回读 · 审计
      ▼
uSkill Runtime（复用，不重写）
      ├── AgentRegistry / SkillRegistryV3
      ├── TaskRouter（确定性评分路由）
      ├── SkillRuntime / WorkflowRunner（run 证据链）
      ├── Governance（policy/audit/lifecycle）
      └── MCP Client（gateway/mcp_client.py，真实 stdio JSON-RPC 会话）
```

## 2. v1 范围（只读，刻意）

| 能力 | v1 | 说明 |
|---|---|---|
| 能力发现 | ✅ | /v1/agents、/v1/skills（真实注册表数据） |
| 任务路由 | ✅ | POST /v1/tasks → TaskRouter 确定性评分；**不执行** |
| 执行回读 | ✅ | /v1/runs、/v1/approvals（WAITING_APPROVAL 视图） |
| 审计回读 | ✅ | /v1/events（AuditLogger 尾部） |
| 任务执行 | ❌ PENDING | executor 里程碑；需要逐 Tool 授权 + 审批闭环先行 |
| 审批写操作 | ❌ PENDING | v1 审批走本地 CLI；POST /approvals 随 executor 上线 |
| OAuth/OIDC | ❌ PENDING | v1 为 operator 签发的 bearer token（见 AUTHORIZATION_MODEL） |

诚实约束（写进代码注释与响应体）：任务响应携带 `"execution": "NOT_STARTED"`；approvals 响应注明只读原因。绝不展示假运行记录。

## 3. 模块

- `gateway/app.py` — FastAPI 工厂 `create_gateway_app()`；配置即参数（mode/skills_root/state_dir/agents_file/tokens/rate_limit），可测试可嵌入。
- `gateway/auth.py` — 三种运行模式（LOCAL / PRIVATE_NETWORK / REMOTE_AUTHENTICATED）、principal 映射、滑动窗口限流、X-Request-Id。
- `gateway/tasks.py` — TaskRecord/TaskStore（文件系统持久化，一任务一 JSON）。
- `gateway/errors.py` — 统一错误信封 `{error:{code,message,request_id}}`；意外错误收敛为无信息量 500。
- `gateway/mcp_client.py` — 无外部依赖的 stdio JSON-RPC MCP **客户端**：initialize 握手、tools/list、tools/call、resources/read、select() 硬超时、死亡连接显式报错 + 一次自动重连（重新握手并计数）、逐 Tool 授权集合、调用证据（参数只留 SHA-256 摘要）。

## 4. 与现有模块的关系（复用审计结论）

- Workbench（workbench/server）保持本地专用（loopback+pairing token）——Gateway 不替代它，二者共享 core。
- `adapters/mcp_bridge.py` 仍是**工具声明注册层**（dispatch 由调用方提供）；`gateway/mcp_client.py` 是**真实连接层**。两者关系：mcp_client 建立的会话可经 mcp_bridge 注册进 ToolRegistry（executor 里程碑接线）。不冒充远程 MCP Server。
- 版本单源：`core/uskills/_version.py`（AGENTS.md 规则 5）。

## 5. 演进路线（与任务书 N1–N6 对齐）

1. **v1（本包）**：只读 Gateway + MCP 客户端 + 测试。
2. **v1.1 executor**：POST /v1/tasks 触发 SkillRuntime（只读 Skill 白名单先行）；审批 POST；取消/恢复。
3. **v1.2 身份**：OAuth/OIDC 或短期令牌签发服务；逐 principal 资源隔离。
4. **v2**：A2A 委派（任务书明确：不急）。
