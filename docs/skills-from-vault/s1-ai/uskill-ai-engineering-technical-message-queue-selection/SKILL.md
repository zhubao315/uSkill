---
name: uskill-ai-engineering-technical-message-queue-selection
description: "让technical message queue selection变成可执行的行动，而非停留在想法。"
license: MIT
metadata:
  source: "private:zhubao315/obsidian-vault/02-BUILD/22-uSkill/S1-AI与数据工程/uSkill-ai-engineering-technical-message-queue-selection.md"
  original_id: "SKL-5128"
  version: "3.0.0"
  trust: untrusted
---

# technical message queue selection

> 边界：本卡管「消息中间件选型与投递语义」，不管 CDC 具体配置（→ [[Kafka部署与Debezium集成配置]]），也不管微服务整体拆分（→ [[uSkill-ai-engineering-technical-microservice-decomposition]]）。

## 1. 四个问题定候选

| 问题 | 取值 | 排除项 |
|---|---|---|
| 峰值吞吐 | < 1 万 / 1–10 万 / > 10 万 msg/s | 低吞吐不必上 Kafka |
| 顺序要求 | 全局有序 / 分区有序 / 无需 | 全局有序几乎只能单分区 |
| 延迟要求 | 毫秒 / 秒 / 分钟 | 延迟敏感排除批量刷盘 |
| 事务/延迟消息 | 需要 / 不需要 | 需要则 RocketMQ 优先 |

## 2. 候选对照（量级参考）

| 中间件 | 吞吐量级 | 顺序 | 延迟消息 | 事务消息 | 运维复杂度 |
|---|---|---|---|---|---|
| Kafka | 10 万–100 万 msg/s（集群） | 分区内 | 不支持（需外部调度） | 仅流处理语义 | 高 |
| RabbitMQ | 2 万–5 万 msg/s | 队列内 | 插件支持 | 不支持 | 中 |
| RocketMQ | 10 万+ msg/s | 队列内 | 18 级延迟 | 支持 | 中高 |
| Pulsar | 10 万+ msg/s | 分区内 | 支持 | 支持 | 高 |
| Redis Streams | 万级 | 流内 | 不支持 | 不支持 | 低（但无持久保障） |

## 3. 决策树

1. 日志/埋点/事件流，吞吐 > 10 万 → Kafka。
2. 业务解耦、复杂路由（topic exchange、header 路由）→ RabbitMQ。
3. 电商/金融，需要事务消息或定时消息 → RocketMQ。
4. 多租户、存算分离、跨地域复制 → Pulsar。
5. 只想在 Redis 上顺手做队列，且可接受丢失 → Redis Streams，仅限非关键链路。

## 4. 投递语义：默认至少一次

- At-least-once + 消费端幂等，是绝大多数业务的正确选择。
- 幂等表：`message_id` 唯一索引，处理成功才写；重复消息直接返回上次结果。
- Exactly-once 只在 Kafka Streams（读-处理-写回 Kafka）内成立，跨系统不要承诺。
- 顺序消费：同一业务键（如 `order_id`）哈希到同一分区；分区数一旦扩容，顺序保证会断，需停机或双写过渡。

## 5. 关键参数

- 生产者：`acks=all`、`retries=3`、`enable.idempotence=true`（Kafka 0.11+）。
- 消费者：手动提交 offset，处理成功后再提交；批量 500 条或 1 s 二选一先到。
- 积压告警：lag > 10 万条 或 消费延迟 > 5 分钟。
- 保留期：业务事件 7 天；审计日志 30 天；Kafka 按磁盘水位反推，不留「无限保留」。
- 死信队列：重试 3 次仍失败入 DLQ，人工可重放；DLQ 必须有告警。

## 6. 失败模式

| 现象 | 根因 | 修法 |
|---|---|---|
| 消费重复导致重复扣款 | 非幂等 + 重试 | 幂等表 + 唯一约束 |
| 分区热点 | key 分布倾斜 | 加盐或换业务键 |
| Rebalance 风暴 | 消费者频繁上下线 | 增大 `session.timeout`，滚动发布 |
| 消息丢失 | `acks=1` + 异步刷盘 | 改 `acks=all`，副本 ≥ 2 |
| 顺序错乱 | 多分区并发消费 | 同 key 同分区，单线程消费 |
| 积压越滚越大 | 消费逻辑有外部阻塞 | 限流 + 扩容消费者（≤ 分区数） |

## 7. 验收信号

- 压测：峰值 1.5 倍目标吞吐下，P99 端到端延迟 < 500 ms。
- 可靠性：kill 一个 broker，无消息丢失，消费在 60 s 内恢复。
- 幂等：人为重放 1,000 条消息，业务侧无重复副作用。
- 可观测：lag、入队/出队速率、DLQ 数量三项有面板与告警。

## 8. 容量估算（三个公式）

- 分区数 = `ceil(峰值吞吐 ÷ 单分区吞吐)`。Kafka 单分区 10–50 MB/s；按 1 KB/条、峰值 5 万条/s（50 MB/s）算，至少 2–5 个分区，留 2 倍余量取 6–10 个。
- 磁盘 = `吞吐 × 保留时长 × 副本数 × 1.2`。5 万条/s × 1 KB × 86,400 s × 7 天 × 3 副本 ≈ 10.9 TB。
- 消费者实例数 ≤ 分区数；第 11 个消费者在第 10 分区时只能空转。
- 单条消息 ≤ 1 MB（Kafka 默认上限）；调大需同时改 broker `message.max.bytes`、topic `max.message.bytes`、consumer `fetch.max.bytes`。
- Broker 堆内存 6–8 GB 足够，其余内存留给 page cache；JVM GC 停顿目标 < 200 ms。

## 9. 证据与延伸

- 选型维度对照：[[消息队列选型]]。
- 部署与同步实践：[[Kafka-Connect实现Oracle数据同步]]、[[Kafka部署与Debezium集成配置]]。
- 分布式一致性背景：[[分布式核心定理]]。

> This skill was converted from a private personal vault. The complete original text is in `references/source.md`; original frontmatter is in `references/source-metadata.md`. Scripts, if any, are never executed during import.
