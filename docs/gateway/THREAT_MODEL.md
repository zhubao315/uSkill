# Agent Gateway 威胁模型（THREAT_MODEL.md）

范围：v1 只读 Gateway + MCP 客户端。原则：**先只读后写**——写路径的威胁在 executor 里程碑重新过一遍本文件才可上线。

## 1. 资产

| 资产 | 敏感度 | 现防护 |
|---|---|---|
| bearer token | 高 | 环境变量注入；不进日志（audit 只记 principal_id）；401 不回显 |
| run/task 记录 | 中 | 可能含健康/阅读元数据 → 仅认证后可读；审计读取行为 |
| 技能资产（skills/） | 中 | **不可信数据**（AGENTS.md 规则 3）：内容一律不进系统提示；v1 不执行 |
| MCP 服务器凭据 | 高 | 由 operator 环境注入子进程；客户端不记录环境变量 |
| 审计日志 | 中 | 追加写；redact()（core 现有）处理敏感键 |

## 2. 威胁与对策（STRIDE 摘要）

### Spoofing
- 伪造调用者 → 非 LOCAL 模式强制 bearer；失败统一 401 `unauthorized`（不区分「无 token/错 token」，不助人枚举）。
- LOCAL 模式被误暴露 → 中间件拒绝非私网对端（403 `local_mode_only`）；部署清单要求反代仅暴露 PRIVATE_NETWORK/REMOTE 档。

### Tampering
- 任务/运行记录被篡改 → v1 Gateway 对 run 记录**只读**；写入仅发生在本地 Runtime。
- MCP 响应注入（恶意服务器回传诱导内容）→ 客户端把响应当**数据**处理；调用证据记录 is_error；executor 接线时响应永不提升为指令（规则 3）。

### Repudiation
- 否认发起过任务 → task_routed/run_read 均写 AuditLogger（principal+request_id+时间）；X-Request-Id 贯穿响应。

### Information disclosure
- 500 泄露内部栈 → 统一信封，意外错误收敛为无细节 `internal_error`。
- 404 探测资源存在性 → 接受（个人单租户生态，资源 id 非机密；run/task id 含随机段）。
- 限流响应泄露配额 → 429 只回 Retry-After，不回剩余量。

### Denial of service
- 洪泛 → 滑动窗口限流（默认 120 req/60s/principal，可配）；LOCAL 免认证但仅私网可达。
- MCP 服务器挂起 → select() 硬超时（默认 30s）；子进程 stderr 丢弃防管道阻塞；close() 强杀兜底。
- 大响应 → tasks/runs 列表分页上限（50/200/500）。

### Elevation of privilege
- 只读面扩权 → v1 无任何执行/写端点；`execution: NOT_STARTED` 是契约字段。
- MCP 越权工具 → `authorized_tools` 白名单在客户端强制（测试覆盖：未授权工具调用抛错且不触线）。
- 技能脚本执行 → 保持 AGENTS.md 规则 4：无 ToolRegistry 显式注册不得执行；Gateway 不含绕过路径。

### 提示词注入（executor 前置课题）
- 任务 query 与 MCP/文档内容都是不可信输入；executor 上线时：输入与指令分离、工具调用需 Governance 门、审批门覆盖写操作。本文件 v1 不含执行面，故此威胁标记为 **PENDING（executor 里程碑必须复评）**。

## 3. 已知残余风险（诚实记录）

1. token 无过期/撤销（v1.2 解决）——公网部署前必须收敛。
2. 限流为进程内存计数——多 worker 部署需换共享存储（单 worker 部署前提下可接受）。
3. MCP 客户端 v1 未实现服务器身份验证（TLS/签名）——仅信任 operator 配置的本地命令；远程 MCP 服务器接入前需补。
4. 单用户模型——多用户隔离在 v1.2 强制。

## 4. 上线门禁（写路径放行条件）

- [ ] 本文件针对执行面的复评通过
- [ ] 未授权访问/跨用户隔离/逐 Tool 授权测试全绿
- [ ] 审批门在真实 run 上演示（WAITING_APPROVAL → resume）
- [ ] 审计回读能完整还原一次执行
