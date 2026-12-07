---
name: uskill-agent-b3dc18
description: "让循环调度变成可执行的行动，而非停留在想法。"
license: MIT
metadata:
  source: "private:zhubao315/obsidian-vault/02-BUILD/22-uSkill/S9-专业领域与智能体/uSkill-agent-循环工程统一调度入口.md"
  original_id: "SKL-7202"
  version: "3.3.0"
  trust: untrusted
---

# uSkill-循环工程统一调度入口

> 分层加载（3 层）：身份层 → 任务层（本文件）→ 数据层（首条 user message）。
> 身份层 [[uSkill-agent-循环工程-身份层]]（v3.3.0 静态）· 数据层 `{{ }}` 锚点只放 user message，不进 system prompt。
> 职责边界：只路由与守门，不执行循环逻辑；实时指标唯一真源 `00-META/trend.json`。

# uSkill-循环工程统一调度入口（SKL-7202 · v3.3.0）

## §1 触发条件（4 类入口）
1. cron 计划：当前 0 条在跑，Operator 2026-10-19 全量停用；恢复须过 `python3` 前置检查，见 [[∑ 运维 Runbook 索引]] RB-08。
2. 事件唤醒：MCP 投资信号 / Coros API 的 HRV 数据 / `04-Investor/46-投资记录/` 复盘落盘。
3. 阈值越界：3 条硬线——`dominant_domain_pct ≥ 40%`、3 天 HRV 均值 < 基线 × 0.90、`broken_link_rate > 10%`。
4. 手动触发：Operator 签字手启；与定时共用 `agent_runtime.py` 状态协议，否则手动跑推进书签、下一轮漏报。

## §2 输入契约（字段 / 文件 · 真源 `trend.json` 与 `trend_generator.py`）
- 健康锚点：`health_score` / `health_grade` / `broken_links_total` / `orphan_rate` / `tag_compliance` / `fm_completeness`。
- 冲突锚点：`sync_conflict_md` / `sync_conflict_index` / `short_file_count`；任一 > 0 即 P0。
- 内容锚点：`deep_rate` / `actionable_rate` / `metacognition_rate` / `moc_coverage_avg`。
- 生理锚点：`current_biometrics_HRV`（3 天均值）；失衡锚点 `dominant_domain` / `dominant_domain_pct`。
- 队列锚点：`sign_queue` / `critical_issues` / `comparison_with_prev` / `action_queue_p0`（最多 3 项）。
- 注入文件：`00-META/trend.json`（权威）、`00-META/优化任务清单.md`、`.runtime/agent_workspace/state/bookmarks.json`。

## §3 输出契约（3 类落盘物）
- 调度矩阵报告：`00-META/审计/YYYY-MM-DD-循环调度矩阵.md`，固定 5 块：调度状态 / 健康度看板 / 跨周期趋势 / 行动队列 / 路由风控。
- 原子任务建议：JSON/YAML，字段 `loop_id` / `priority` / `deadline` / `output_artifact`，供下游循环直接读。
- 状态回写：`.runtime/agent_workspace/state/ledger.md` 与 `bookmarks.json`，仅回执 `delivered` 后写。

## §4 路由步骤（6 步 · 只路由不执行）
1. 装载：读 `trend.json` + `preferences.md`；偏好只读 fail-closed，读不到即终止，禁止回退默认值（[[uSkill-agent-定时自动化可靠性协议]] 步骤 1）。
2. 决策门：逐级上探 L0（代码/CLI，0 token）→ L1（脚本/正则，0 token）→ L2（Prompt 模板，低）→ L3（Agent，高）；输出 `Decision Gate: [任务] → L[n] | 理由`。
3. 分级：按 §5 打 P0/P1/P2；命中硬规则即执行，签字类除外。
4. 扇出：每日 → [[uSkill-agent-每日领域共生循环系统]]；周日/月 1 日 → [[uSkill-agent-全局审计专项循环]]；认知断言 → [[uSkill-agent-元认知防火墙]] → [[uSkill-agent-认知偏差对抗协议]]。
5. 自检：G0 格式（规则，零容忍）→ G1 一致（同模型）→ G2 交叉（独立子 Agent，仅关键路径）；G0 不过不落盘。
6. 落状态：仅 `Receipt.ok()` 为真才写 `ledger.md` + `bookmarks.json`；`maybe-posted` 时零改动。

## §5 优先级与硬规则（3 档 · 命中即执行）
- P0（<10min）：财务熔断（胜率 < 65% 或单笔 > 5% 总资产）> 身心熔断（HRV < 基线 10%）> 审计熔断（断链/熵 > 10%）> `sync_conflict_md > 0` > `critical_issues`。
- P0 动作：安全爪挂起 + `sign_queue` 签字块；模型路由变更或调仓 > 5% 必须签字，不得商量。
- P1（<1h）：全局审计三层 > 技能孤岛审计 > 知识蒸馏（20:30）。
- P2（<24h）：Daily Loop 四段节奏 > 关系衰减预警 > 各域同步。
- 阻尼：`dominant_domain_pct ≥ 40%` 红熔断强制重分类；35%–40% 黄警仅限制流入；HRV 3 天 < 基线 × 0.90 砍 30% 编码任务。
- 趋势：`comparison_with_prev` 任一 delta > 10% 标 `趋势异常` 并给行动建议。
- 零孤岛：Daily Loop 产出必须原子化；Twin 投资维度注入 `twin_insight_cache.json`，Fidelity < 50% 当日蒸馏 ×2；`freeze=true` 冻结新投资决策。

## §6 完成信号（5 项可验证）
- `Decision Gate` 行已输出，且 7 套循环中本次只注入活跃项（省 token）。
- 报告 5 块齐全，所有 `{{...}}` 已填真实值；缺数据标缺失，不做推测补齐。
- P0 清空时 `sign_queue=0`；升级队列 ≤ 3 项。
- OVP 三项达标：`ovp_completion ≥ 0.80`、`skill_reuse_rate ≥ 0.30`、`human_handoff_rate ≤ 0.20`。
- 跨循环 JSON/YAML 可被直接读取；Twin bridge 文件非空。

## §7 失败回退（与八步协议对齐）
- 单循环 > 15min：隔 5min 重试 1 次，仍失败标 `audit/skip`，不阻塞后续。
- 数据源失败：该源 `bookmarks.json` 不前进 + 简报末尾显式告警 + 写 `state/runs/YYYY-MM-DD.md`。
- 投递 `maybe-posted`：`bookmarks.json` / `ledger.md` 零改动，下一轮重读同区间；投递前查历史标题防重复。
- `trend.json` 写冲突：隔 1s 重试 3 次，仍失败写 `trend.json.pending`。
- 概念清单加载失败：用上月缓存，月报标 `[基于缓存数据]`。

## §8 真实边界（4 条硬边界）
- 当前手动模式：库内存在并发写入，`trend.json` 快照为时点值（±5）；权威 Git 基线在 Linux 副本，本机无 `.git`。
- Loop 1 财务红队为骨架（无 MCP 数据源）；Loop 3/5/6 于 2026-10-19 停用待恢复。
- 同时活跃自动循环 ≤ 7（已满），新增须先退役；已退役 3 条（晨间计划空壳率 62% / 每日灵感 / 午间资讯）。
- 调度不替 Agent 做方向性决策；方向性错误只留给人工，机器强制层是 `agent_runtime.py --selftest` 的 11 组断言。

## 关联（跨 3 层）
- 执行层：[[uSkill-agent-每日领域共生循环系统]] · [[uSkill-agent-全局审计专项循环]] · [[uSkill-agent-定时自动化可靠性协议]]。
- 认知层：[[uSkill-agent-元认知防火墙]] · [[uSkill-agent-认知偏差对抗协议]]。
- 契约层：[[uSkill-agent-twin-mcp-输入契约]] · [[uSkill-agent-循环工程-审计-调度数据契约]] · [[定时自动化Agent可靠性协议]]。

> This skill was converted from a private personal vault. The complete original text is in `references/source.md`; original frontmatter is in `references/source-metadata.md`. Scripts, if any, are never executed during import.
