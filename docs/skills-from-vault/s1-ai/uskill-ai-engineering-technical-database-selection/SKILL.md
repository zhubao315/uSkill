---
name: uskill-ai-engineering-technical-database-selection
description: "让technical database selection变成可执行的行动，而非停留在想法。"
license: MIT
metadata:
  source: "private:zhubao315/obsidian-vault/02-BUILD/22-uSkill/S1-AI与数据工程/uSkill-ai-engineering-technical-database-selection.md"
  original_id: "SKL-5126"
  version: "3.0.0"
  trust: untrusted
---

# technical database selection

> 边界：本卡管「主库选型」，不管缓存层（→ [[uSkill-ai-engineering-technical-cache-architecture-design]]）、消息中间件（→ [[uSkill-ai-engineering-technical-message-queue-selection]]）与向量库专项（→ [[向量数据库选型实战]]）。

## 1. 先问四个数，再看候选清单

| 问题 | 分档 | 影响 |
|---|---|---|
| 日增数据量 | < 1 GB / 1–50 GB / > 50 GB | 决定单机还是分布式 |
| 读写比 | 读多写少 / 读写均衡 / 写多 | 决定索引与副本策略 |
| 事务需求 | 强一致 / 最终一致 / 无 | 排除部分 NoSQL |
| 查询形态 | 主键点查 / 多条件组合 / 聚合分析 / 全文 | 决定引擎类型 |

四个数没齐就选型，等于掷骰子。

## 2. 候选对照（量级参考，非 benchmark 承诺）

| 引擎 | 强项 | 单机量级 | 典型不适用 |
|---|---|---|---|
| PostgreSQL | 事务 + JSONB + 扩展（pgvector/PostGIS） | 数千–2 万 TPS 简单写 | 亿级宽表聚合 |
| MySQL | 生态成熟、运维人才多 | 与 PG 同量级 | 复杂分析、JSON 深查询 |
| SQLite | 零运维、单文件 | 读 10 万 QPS 级（同进程） | 多写并发、网络访问 |
| ClickHouse | 列存聚合 | 亿行聚合亚秒级 | 高频点更新、事务 |
| MongoDB | 文档模型、灵活 Schema | 万级 TPS | 跨文档强事务、财务账本 |
| Redis | 内存 KV | 10 万+ ops/s | 作为唯一持久化主库 |

## 3. 决策树（按顺序排除）

1. 需要跨行/跨表强事务（转账、库存扣减、账本）→ PostgreSQL / MySQL，直接排除 MongoDB 与 ClickHouse。
2. 单机数据 < 100 GB 且团队 < 10 人 → PostgreSQL 起步；没有明确理由不要上分布式。
3. 分析型查询占 > 30%，扫描行数 > 1,000 万 → 主库之外加 ClickHouse 只读副本。
4. 文档结构每月变、字段不固定 → MongoDB；但金额、余额仍放关系库。
5. 纯 KV、QPS > 5 万、可容忍丢少量 → Redis + 定期落盘；不可当账本。
6. 向量检索 chunk > 500 万 → 专用向量库；< 500 万优先 pgvector，少一个组件。

## 4. 迁移成本必须计入

- 双写迁移期按 2–4 周估；回滚方案必须在切流前演练一次。
- 数据校验：行数、金额汇总、抽样 1,000 条逐字段比对，三项全过才切。
- 索引重建时间 ≈ 数据量 / 写入吞吐；1 亿行建 B-tree 常以小时计，需在低峰窗口。
- 选型评分表给「运维成本」至少 25% 权重：没人会修的引擎等于负债。

## 5. 常见误判

| 误判 | 后果 | 纠正 |
|---|---|---|
| 用 ES 当主库 | 无事务、写入放大、恢复慢 | ES 只做检索副本 |
| 一开始就分库分表 | 运维复杂度提前爆炸 | 单表 < 2,000 万行先优化索引 |
| MongoDB 存余额 | 跨文档事务弱，对账困难 | 金额入关系库，明细可文档化 |
| 拿 Benchmark 当生产 | 数据集与查询分布不同 | 用自己前 20 条慢查询压测 |
| 忽略连接数 | 应用一扩容就打满 | 连接池上限 = 库上限 / 实例数 |

## 6. 验收清单

- 用生产前 20 条慢查询跑压测，P95 达标（OLTP 常见目标 < 100 ms）。
- 备份恢复演练通过：全量 + binlog 恢复到任意时间点，RPO ≤ 5 分钟。
- 监控覆盖：连接数、慢查询数、复制延迟、磁盘水位；四项都设告警。
- 选型文档写清「为什么不选另外两个」，便于 12 个月后复审。

## 7. 两个必算公式

- 连接池上限（Hikari 官方建议）：`(CPU 核数 × 2) + 磁盘数`。4 核 SSD 机器约 10–12 个连接/实例；50 个实例 × 12 = 600，超过 PostgreSQL 默认 `max_connections=100`，必须上 PgBouncer（transaction 模式）。
- 索引命中判断：过滤后行数 / 总行数 < 5% 时索引通常更快；> 20% 时全表扫描可能更优。用 `EXPLAIN (ANALYZE, BUFFERS)` 看 `rows` 估算与实际偏差，偏差 > 10 倍先 `ANALYZE`。
- 单表行数经验线：OLTP 表 < 2,000 万行；超过先优化索引与归档，再考虑分区；> 5,000 万行按时间分区。
- autovacuum 触发阈值默认 `50 + 0.2 × 行数`；大表要按表调低，否则膨胀拖慢查询。

## 8. 证据与延伸

- 向量场景的实测对比：[[向量数据库选型实战]]。
- 分布式理论与取舍：[[分布式核心定理]]、[[架构风格与模式]]。
- 领域建模对表结构的影响：[[领域驱动设计]]。

> This skill was converted from a private personal vault. The complete original text is in `references/source.md`; original frontmatter is in `references/source-metadata.md`. Scripts, if any, are never executed during import.
