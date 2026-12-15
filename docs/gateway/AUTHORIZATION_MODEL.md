# Agent Gateway 授权模型（AUTHORIZATION_MODEL.md）

## 1. 运行模式（三档，默认最严可用档）

| 模式 | 对端限制 | 认证 | 适用 |
|---|---|---|---|
| `LOCAL` | 仅私网/回环 | 免 token（进程级信任） | 开发、与 Workbench 对齐的本地体验 |
| `PRIVATE_NETWORK` | 仅 RFC1918/回环 | bearer token 必须 | 家庭服务器、Tailscale/私有网 |
| `REMOTE_AUTHENTICATED` | 任意（TLS 由反向代理终结） | bearer token 必须 | 公网受保护部署 |

模式在 `create_gateway_app()` 即校验（fail-fast）：非 LOCAL 模式无 token 配置直接拒绝启动。

## 2. v1 认证：operator 签发的 bearer token

- 配置：`USKILL_GATEWAY_TOKENS`，两种形态——
  - JSON 映射 `{"<token>":"<principal_id>"}`（推荐，principal 可审计）；
  - 逗号分隔列表（自动编号 principal）。
- 令牌是**不透明随机串**（建议 `secrets.token_urlsafe(32)` 量级），只经环境变量/受控文件进入进程，**绝不入库、绝不进前端产物**。
- 每请求：常量时间无关的 dict 查找（v1 简化；v1.1 换 HMAC 比较）→ `request.state.principal`。

### v1 的已知限制（诚实声明）

- 无令牌过期/撤销机制 → 仅适合私网/低频个人使用；公网部署前必须落 v1.2。
- 单 token 单 principal，无 scope 细分（所有 principal 默认 `read`）。
- 无登录流程——令牌由 operator 线下分发。

## 3. v1.2 目标：OAuth/OIDC 或短期令牌

- 授权码 + PKCE 对接现有身份源（如 GitHub OAuth Device Flow，个人生态最小可行）。
- 短期访问令牌（≤1h）+ 刷新；撤销端点；principal 即身份源用户。
- 在真实接入前，本文件不得被引用为「已实现 OAuth」。

## 4. 授权层次（executor 上线时的强制顺序）

1. **principal 认证**（本节）→
2. **端点授权**：read scope 覆盖 v1 全部端点；write（执行/审批）需要 `execute`/`approve` scope →
3. **逐 Tool 授权**：MCP 工具经 `MCPClient(authorized_tools=…)` 白名单 + ToolRegistry 权限检查（AGENTS.md 规则 4：无显式注册不得执行技能脚本）→
4. ** Governance**：AccessTier/PermissionPolicy（core 现有）决定是否需要人工审批门；
5. **审计**：所有授权决定写 AuditLogger（谁、何时、对什么资源、结果）。

## 5. 数据边界（红线）

- Gateway 进程不持有 Provider API Key（MockProvider 默认；真实 Key 只在 executor 里程碑按 Skill 粒度注入）。
- 私人数据源（Vault/健康原始数据）不经 Gateway 暴露；v1 只回读 uSkill 自身 run/task 记录。
- 多用户隔离：v1 单 operator；TaskRecord.principal_id 已就位，多用户资源过滤在 v1.2 强制执行（跨用户读取默认拒绝）。
