---
name: uskill-ai-engineering-technical-cache-architecture-design
description: "让technical cache architecture design变成可执行的行动，而非停留在想法。"
license: MIT
metadata:
  source: "private:zhubao315/obsidian-vault/02-BUILD/22-uSkill/S1-AI与数据工程/uSkill-ai-engineering-technical-cache-architecture-design.md"
  original_id: "SKL-5127"
  version: "3.0.0"
  trust: untrusted
---

# technical cache architecture design

> 边界：本卡管「应用层缓存」的读写模式与三大故障，不管 CDN/浏览器缓存配置，也不管数据库自身的 buffer pool 调优。

## 1. 先定模式，再写代码

| 模式 | 读路径 | 写路径 | 适用 | 风险 |
|---|---|---|---|---|
| Cache-Aside | 读缓存→未命中查库回填 | 更新库→删缓存 | 绝大多数业务 | 首次读击穿 |
| Read-Through | 缓存层代查库 | — | 缓存客户端统一封装 | 实现复杂 |
| Write-Through | 读缓存 | 写缓存+写库同事务 | 写少读多、强一致 | 写延迟高 |
| Write-Behind | 读缓存 | 写缓存异步落库 | 计数、埋点 | 宕机丢数据 |

默认选 Cache-Aside；只有「写后立刻读且不能脏」才考虑 Write-Through。

## 2. 参数起点

- TTL：热点数据 5–30 分钟；配置类 1 小时；用户会话 30 分钟；禁止永不过期（除白名单）。
- TTL 加随机抖动 ±10%，防止同一批 key 同时失效。
- 本地 L1（Caffeine）≤ 5 分钟、容量 ≤ 1 万条；Redis L2 作为共享层。
- 单 value ≤ 10 KB；超过拆分为多个 key，避免大 key 阻塞。
- 单实例 Redis 量级 10 万 ops/s；到 8 万就应评估分片。

## 3. 三大故障与处置

### 穿透（查不存在的数据）

```python
if bloom.might_contain(key) is False:
    return None                     # 布隆过滤器直接拦截
val = redis.get(key)
if val is None:
    row = db.query(key)
    redis.set(key, row or "__NULL__", ex=300)   # 空值缓存 5 分钟
```

- 布隆过滤器误判率设 1%，容量按「预计 key 数 × 10 bit」估。
- 空值缓存必须带短 TTL，否则新增数据后仍读不到。

### 击穿（热点 key 过期瞬间）

- 互斥重建：`SET lock:key 1 NX EX 3`，拿不到锁的请求等待 50 ms 后重试读缓存。
- 逻辑过期：value 内带 `expire_at`，过期后异步重建，读方先返回旧值。
- 热点 key 预热：发布前把 Top 100 key 主动写入。

### 雪崩（大量 key 同时失效 / Redis 宕机）

- TTL 抖动 ±10%；分批预热；Redis 主从 + 哨兵，故障切换 < 30 s。
- 降级开关：缓存不可用时限流到 DB 可承受 QPS（按压测值 60% 设）。
- 多级缓存兜底：L1 本地缓存可在 Redis 全挂时顶 5 分钟。

## 4. 一致性：别追求强一致，追求可接受的窗口

- 更新顺序：先更新 DB，再删缓存（不是更新缓存）。
- 延迟双删：删缓存 → 更新 DB → 500 ms 后再次删，覆盖并发读回填。
- 更强方案：订阅 binlog（Canal/Debezium），异步删缓存，窗口通常 < 1 s。
- 接受边界：读写分离 + 主从延迟下，最坏不一致窗口 = 主从延迟 + TTL 余量。

## 5. 容量与淘汰

- 内存水位 > 70% 告警，> 85% 必须扩容或缩短 TTL。
- `allkeys-lru` 适合纯缓存；`volatile-lru` 适合「缓存 + 持久 key 混布」。
- 大 key 扫描：`redis-cli --bigkeys` 每周一次；单 key > 10 KB 列入治理。
- 热 key 探测：采样 1% 请求统计 key 频次，Top 10 做本地缓存。

## 6. 失败模式

| 现象 | 根因 | 修法 |
|---|---|---|
| 更新后读到旧值 | 先删缓存后写库 | 改顺序 + 延迟双删 |
| 整点大量 miss | TTL 无抖动 | 加 ±10% 随机 |
| Redis CPU 飙高 | 大 key / 热 key | 拆分 + 本地缓存 |
| 缓存与库长期不一致 | 无 binlog 补偿 | 加对账任务，每日比对 |
| 内存满后误删持久数据 | 淘汰策略选错 | 分离实例，持久 key 单独部署 |

## 7. 验收信号

- 命中率 ≥ 80%（读多写少业务 ≥ 90%）；低于阈值先查 key 设计。
- 缓存层 P99 ≤ 5 ms；DB 回源 QPS 不超过压测上限的 60%。
- 故障演练：手动下线 Redis，接口错误率 < 1%，恢复后 5 分钟内命中率回到基线。

## 8. 证据与延伸

- 分层与一致性问题清单：[[缓存架构设计]]。
- 微服务下的缓存边界：[[微服务架构]]、[[ServiceMesh与治理]]。
- 可观测性配套：[[可观测性与韧性]]。

> This skill was converted from a private personal vault. The complete original text is in `references/source.md`; original frontmatter is in `references/source-metadata.md`. Scripts, if any, are never executed during import.
