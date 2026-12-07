---
name: uskill-agent-fef8c6
description: "让uSkill-全局审计专项循环变成可执行的行动，而非停留在想法。"
license: MIT
metadata:
  source: "private:zhubao315/obsidian-vault/02-BUILD/22-uSkill/S9-专业领域与智能体/uSkill-agent-全局审计专项循环.md"
  original_id: "SKL-7204"
  version: "3.0.0"
  trust: untrusted
---

# uSkill-全局审计专项循环

> 定位（SKL-7204 · v3.0.0）：uLife OS 第 7 循环，结构 → 内容 → 体系三层刚性递进；只扫描与分级，修复动作回退到 [[uSkill-agent-循环工程统一调度入口]] P1 队列。
> 阈值均取 `00-META/trend.json` 与 `weekly_vault_audit.py` 实测值；快照并发写入，读数为时点值（±5）。
> 机器强制层：`quality_gate.sh`（8 项串联）与 `trend_generator.py`（产出 `trend.json`）。

# uSkill-全局审计专项循环（扫描与分级）

## §1 触发条件（3 层调度网格）
1. Layer 1 结构审计：每日 02:00，窗口 15min，依赖 `[LOOP-DAILY]`；产出 `00-META/审计/YYYY-MM-DD-深夜审计报告.md`。
2. Layer 2 内容审计：每周日 02:00，窗口 30min，依赖 [[uSkill-agent-技能推理器孤岛审计]]；产出 `YYYY-MM-DD-内容质量周报.md`。
3. Layer 3 体系审计：每月 1 日 02:00，窗口 60min，依赖 [[uSkill-agent-知识孪生体深度蒸馏双链织入]]；产出 `YYYY-MM-DD-知识体系月报.md`。

## §2 输入契约（6 个字段 / 文件）
- `raw_markdown`：全库 Markdown 遍历（2026-11-18 口径 `VAULT` 10,915 篇；断链口径 10,863 篇，差为归档 52 篇）。
- `audit_exceptions.json`：`00-META/审计/` 豁免白名单，4 类：`intentional_stale` / `known_broken_link` / `skeleton_note`（7 天内）/ `template_directive`。
- `concept_list`：核心概念清单；失败则取上月缓存，月报标 `[基于缓存数据]`。
- `dataview_index`：双向链接索引，供 `incoming_links` 判定。
- `updated_days` / `incoming_links`：单篇 frontmatter 元数据；缺失一律判 `FX` / `IX`，不做推测补齐。
- `trend.json`（上期）：`schema_version 1.4` 基线，供 `comparison_with_prev` delta 对比。

## §3 输出契约（3 份报告 + 1 个 JSON）
- 日报：`00-META/审计/YYYY-MM-DD-深夜审计报告.md`；周报：`YYYY-MM-DD-内容质量周报.md`；月报：`YYYY-MM-DD-知识体系月报.md`。
- 增量统一流式写入 `00-META/审计/trend.json`，键分 `layer1` / `layer2` / `layer3` 三段。
- 2026-06-25 真实基线：`total_notes 10158` / `broken_links 161` / `broken_link_rate 1.58` / `orphan_count 1507` / `orphan_rate 14.8`。
- 同批 Layer2：`scanned_notes 4200` / `shallow_rate 5.2` / `deep_rate 50.0` / `actionable_rate 49.8` / `well_connected_rate 91.1`。
- 同批 Layer3：`concept_coverage 100.0` / `dominant_domain 维度/学习 39.4` / `moc_coverage_avg 85.7` / `moc_effective 7`。
- 2026-11-18 复扫（格式门专项）：断链 0 目标 / 0 引用、无 FM 2 篇、非标标签 0 种、坏锚点 0、上下文质量分 6.06/7、G2 占位 213 篇（2.0%）。

## §4 扫描步骤（8 步 · 编号执行）
1. 装载：读 `trend.json` 上期值 + `audit_exceptions.json` 白名单；偏好类文件只读 fail-closed。
2. L1 死链过滤：提取物理 wikilink，剔除代码块示例 / 别名重载 / 引用块；历史首次 1,694 条（4.6%），归口 `07-SOURCES` 概念收容仓。
3. L1 孤岛双口径：`islands_no_inlink`（无入链）与 `islands_isolated`（无入链且无出链）同时输出；`02-BUILD/28-创作/书-*/出版*/` 为结构型孤岛，按 `EXPECTED_ISLAND_RE` 剔除。
4. L1 脏标签与 FM：`tag_audit.py` 锁合规率 100%（维度 15 / 类型 11 / 来源 6 / 领域 20 白名单）；`frontmatter_check.py` 查 `title` / `created` / `tags`。
5. L2 靶向扫描：`01-BRAIN/` · `02-BUILD/22-uSkill/` · `02-BUILD/23-uWise/` · `03-Architect/` · `04-Investor/` 五目录。
6. L2 五维分级：深度 D1 < 200 字 / D3 ≥ 500 字；时效 F1 > 180 天 / F2 90–180 天 / F3 < 90 天 / FX 未知；可操作 A1 强落地 / A2 纯理论 / A3 空壳；编码 K1 是什么 / K2 怎么做 / K3 何时用；关联 I1 ≥ 2 入链 / I2 = 1 / I3 = 0 / IX 未知。
7. L3 体系判据：概念无实体 → 骨架预留；单项标签 > 40% → 死锁预警；被引 ≥ 5 次无实体 → 最高优先级 Backlog；核心 MOC 覆盖 ≥ 80%。
8. 落盘与对账：`trend_generator.py` 写 `trend.json`；`index_count_board.py` 同步 `∑` 计数（G5）；`compare_with_prev` 任一 delta > 10% 标趋势异常。

## §5 分级阈值（命中即分级）
- `broken_link_rate ≥ 10%` → 审计熔断，升 P0，立即死链收容。
- `dominant_domain_pct > 40%` → 红色偏科，强制重分类骨架；35%–40% → 橙色，只生成建议不自动执行。
- `incoming_links == 0` → I3 孤立岛，入 `audit_exceptions.json` 之外的 Backlog。
- `updated_days` 缺失 → FX；`incoming_links` 缺失 → IX；不得填估值。
- 单源连续 3 次调用失败 → 升级给人类，附 `state/runs/YYYY-MM-DD.md` 与当前分级快照。

## §6 完成信号（可验证）
- 三层报告均落盘且 `trend.json` 无 `pending` 残留（并发冲突已合并）。
- OVP 四项：`broken_link_rate ≤ 0.02` · `tag_compliance = 100%` · `moc_coverage_avg ≥ 0.85` · `orphan_rate ≤ 0.05`（当前 14.8 待治理，不得标达标）。
- 所有 D1-A3-I3 空壳已聚合或折叠；占位符扫描由 `placeholder_scan.py` 只读复核。
- 双口径孤岛数与 [[诊断分析报告]] 快照一致（时点 ±5 内）。

## §7 失败回退（4 类降级）
- L1 > 15min：隔 5min 重试 1 次；持续超时标 `audit/skip`，跳过当日，不阻塞晨间。
- L2 数据源不可用（Dataview 挂起）：仅输出已扫描部分局部周报，`trend.json` 加临时脏标记。
- L3 概念清单加载失败：取上月缓存，月报显注 `[基于缓存数据]`。
- 写入冲突（文件锁）：隔 1s 重试 3 次，仍失败写 `trend.json.pending`，次日 L1 自动合并。

## §8 真实边界（3 条）
- 自动审计 cron 自 2026-10-12 起由 Operator 手动停用（非故障）；三层均按手动触发跑。
- USER 域（`01-BRAIN` · `03`~`06` · `25-数字人生`）只读；写入需 `ULIFE_GUARD_ACK=1` 经 `domain_guard.py` 授权。
- 审计只产出分级与建议，不替调度执行不可逆修复；高风险修复回退 [[uSkill-agent-循环工程统一调度入口]] 签字块。

## 关联（扫描 → 认知 → 路由）
- 调度：[[uSkill-agent-循环工程统一调度入口]] · [[uSkill-agent-每日领域共生循环系统]]。
- 认知校验：[[uSkill-agent-元认知防火墙]]（G2 独立子 Agent 复核）· [[uSkill-agent-认知偏差对抗协议]]（I3/IX 不推测）。
- 数据契约：[[uSkill-agent-twin-mcp-输

> This skill was converted from a private personal vault. The complete original text is in `references/source.md`; original frontmatter is in `references/source-metadata.md`. Scripts, if any, are never executed during import.
