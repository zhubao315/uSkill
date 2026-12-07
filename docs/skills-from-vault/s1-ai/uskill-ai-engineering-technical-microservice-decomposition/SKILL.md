---
name: uskill-ai-engineering-technical-microservice-decomposition
description: "让technical microservice decomposition变成可执行的行动，而非停留在想法。"
license: MIT
metadata:
  source: "private:zhubao315/obsidian-vault/02-BUILD/22-uSkill/S1-AI与数据工程/uSkill-ai-engineering-technical-microservice-decomposition.md"
  original_id: "SKL-6858"
  version: "3.0.0"
  trust: untrusted
---

# technical microservice decomposition

> 边界：本卡管「该不该拆、按什么边界拆」，不管服务网格落地（→ [[ServiceMesh与治理]]），也不管容器运行时（→ [[uSkill-ai-engineering-technical-container-deployment]]）。

## 1. 五个拆分信号：满足 3 个再动手

| # | 信号 | 可测判据 |
|---|---|---|
| 1 | 团队规模超限 | 近 3 个月 `git log --format='%ae' \| sort -u \| wc -l` > 8，且发布需 3 人协调 |
| 2 | 独立部署被阻塞 | 近 2 个月出现 ≥ 2 次「等功能一起发」 |
| 3 | 弹性需求差 10 倍 | 某模块 CPU/内存曲线与主系统明显不同步 |
| 4 | 技术栈冲突 | 主栈 Java，推理模块必须 Python/CUDA |
| 5 | 故障放大 | 近 3 个月 ≥ 3 次单模块故障拖垮全局 |

## 2. 三个反信号：命中 1 个就别拆

- 纯 CRUD：业务逻辑 < 5,000 行、无跨表事务、无异步流程。
- 团队 < 10 人且无专职 DevOps：微服务运维成本是单体的 3–5 倍。
- 基础设施为零：还在 SSH 手工部署、无集中日志/追踪 → 先补 CI/CD。

## 3. 拆分四步（事件风暴 → 上下文 → 服务 → 通信）

1. **事件风暴**：6–10 人，橙色贴领域事件（过去时：「订单已创建」），黄色贴命令，蓝色贴聚合，红色贴业务规则。
2. **划限界上下文**：同一词在不同场景含义不同（「商品」在库存是 SKU，在订单是订单项）即为边界；上下文之间事件异步传递。
3. **映射服务**：一个上下文 = 一个服务（初始）。合并条件：共享表 > 50%、同步调用 > 总调用 30%、同一团队维护。再拆条件：单上下文 > 10 万行。
4. **定通信**：同步查询 REST/gRPC；异步事件 Kafka/RabbitMQ；数据同步 CDC（Debezium）；跨服务事务 Saga。

## 4. 服务粒度参考

| 指标 | 健康区间 | 越界信号 |
|---|---|---|
| 单服务代码量 | 5,000–50,000 行 | > 10 万行考虑再拆；< 2,000 行可能是纳米服务 |
| 团队归属 | 1 个 2-pizza 团队（5–8 人） | 一个服务 3 个团队共管 → 边界错了 |
| 同步调用深度 | ≤ 2 跳 | 3 跳以上 P99 不可控 |
| 数据库 | 每服务独享 | 共享库 = 分布式单体 |
| 发布耦合 | 可独立发布 | 每次必须一起发 → 应合并 |

## 5. 一致性：Saga 而非 2PC

```text
1. 订单服务：创建订单（PENDING）
2. 库存服务：扣减库存
   失败 → 订单服务：取消订单
3. 支付服务：扣款
   失败 → 库存服务：回滚库存 → 订单服务：取消订单
4. 订单服务：状态改 CONFIRMED
```

- 每个正向操作必须有补偿操作，补偿需幂等。
- Saga 状态落库（`saga_id`、当前步骤、重试次数），进程重启可续跑。
- 禁止在跨服务链路里用 2PC：协调者故障会让全链路挂起。

## 6. 失败模式

| 现象 | 根因 | 修法 |
|---|---|---|
| 改一个功能要发 5 个服务 | 边界按技术层而非业务切 | 按限界上下文重组 |
| 链路 P99 随跳数线性涨 | 同步调用过深 | 改异步事件 / 聚合读模型 |
| 分布式事务天天对账 | 缺补偿与幂等 | 引入 Saga 状态机 |
| 服务间共享一张表 | 图省事直连他人库 | 改为 API/事件，逐步断直连 |
| 拆分后故障更多 | 无追踪、无熔断 | 先上可观测性与超时/熔断 |

## 7. 迁移路径（Strangler Fig）

1. 在单体旁建新服务，双写或事件同步。
2. 用网关按流量比例切 5% → 25% → 100%，每档观察 ≥ 24 小时。
3. 对比新旧结果（金额、条数、关键字段），差异率 < 0.1% 才进下一档。
4. 旧路径保留 1 个发布周期再删除；删除前确认无调用（网关日志为证）。

## 8. 验收信号

- 服务可独立发布：单服务日均发布 ≥ 1 次，不牵连其他服务。
- 故障隔离：单服务宕机，核心下单链路成功率下降 < 5%。
- 可观测：每个跨服务调用有 trace_id，P99 按服务拆分可见。

## 9. 证据与延伸

- 决策树与事件风暴全文：[[微服务拆分决策树实操手册]]。
- 反方观点（多数团队不该拆）：[[微服务不是银弹：为什么90%的团队不该用微服务]]。
- 治理与通信：[[微服务架构]]、[[ServiceMesh与治理]]、[[领域驱动设计]]。

> This skill was converted from a private personal vault. The complete original text is in `references/source.md`; original frontmatter is in `references/source-metadata.md`. Scripts, if any, are never executed during import.
