---
name: uskill-agent-681408
description: "让每日领域共生循环系统变成可执行的行动，而非停留在想法。"
license: MIT
metadata:
  source: "private:zhubao315/obsidian-vault/02-BUILD/22-uSkill/S9-专业领域与智能体/uSkill-agent-每日领域共生循环系统.md"
  original_id: "SKL-7213"
  version: "3.0.0"
  trust: untrusted
---

# uSkill-每日领域共生循环系统

# uSkill-每日领域共生循环系统（SKL-7213 · v3.0.0）

> 定位：uLife OS 第 0 循环的**日/周/月三级节奏**与日间落地视窗；把 02:00 冷审计指标转成高杠杆动作。
> 调度归 [[uSkill-agent-循环工程统一调度入口]]；分层归 [[uSkill-agent-全局审计专项循环]]；单条断言降权归 [[uSkill-agent-元认知防火墙]]。
> ⚠️ 2026-10-15 起晨间计划 / 每日灵感 / 午间资讯三条自动管线永久退役，现为晨/午/晚三时段 Operator 手动触发；本文描述的是手动模式下的 contracts。

## §1 触发条件（日 4 段 + 周/月 2 段）
1. 日 08:00：触发词 `执行晨间计划`，生成 5 个任务建议，覆盖 ≥ 3 个身份维度。
2. 日 09:00：触发词 `执行每日灵感`，L1 骨架由 `daily_inspiration_generator.py` 产出，L2 补语义。
3. 日 12:00：触发词 `执行午间资讯`，3 维度 × 2 条，主源超时切分布式四源。
4. 日 20:00：触发词 `开始晚间复盘`，双链织入 + Twin 蒸馏（[[uSkill-agent-twin-mcp-输入契约]] 日频 P0）。
5. 周：周一 uSkill 变更扫描（周频 2–5 条蒸馏）；周日 02:00 L2 内容质量审计（窗口 30min）。
6. 月：每月 1 日 02:00 L3 体系审计（窗口 60min）+ 转录本高频修正挖矿。

## §2 输入契约（文件 / 字段）
- 四维身份：`Architect_Areas` / `Investor_Areas` / `Scholar_Areas` / `Artist_Areas`。
- 审计快照：`System_Health` / `Broken_Link_Rate` / `Orphan_Rate` / `Dominant_Domain_Pct`（源自 `00-META/trend.json`）。
- 生理算力：`current_biometrics_HRV`（3 天均值，Coros Pace 4）。
- 历史上下文：`Yesterday_Pending` / `Recent_Progress` / `Today_Schedule`。
- Twin 注入：`.runtime-context/twin-injection-YYYYMMDD.md`（S1 桥接）。
- Treasury 注入：`.runtime-context/treasury-injection-YYYYMMDD.md` 与 `.runtime-context/treasury-p0-queue.json`（S2 桥接，非空即升 P0）。
- Bio-Loop 注入：`.runtime-context/bioloop-injection-YYYYMMDD.md`（S7 桥接）。
- 落盘位置：`08-CALENDAR/81-Daily-Notes/2026/YYYY-MM-DD.md`；灵感模板 `提示词-创作-每日灵感`。

## §3 输出契约（4 类）
- 晨间：5 个任务，每个含 3–5 步实施方案 + 闭环物理成果物，拒绝模糊动词。
- 午间：AI 架构 / 投资风向 / 生活美学 各 2 条，每维含 1 条最新或北京本地硬核活动。
- 晚间：领域共生日志 + 双链织入报告，新建笔记织入 2–3 篇语义相关，断链率死锁 < 5%（实测 1.6%）。
- 多维回流看板：含阻尼状态标识；Twin 每日 ≥ 1 条经验，每周 ≥ 15 条结构化蒸馏。

## §4 日节奏步骤（4 段 · 编号）
1. 晨间装载：读审计快照 + HRV + 昨日未完成；`Dominant_Domain_Pct ≥ 40%` 或 3 天 HRV < 基线 × 0.90 → 进阻尼态。
2. 晨间生成：从四维 + 隐藏身份（摄影/健身/音乐/葡萄酒/国学）取当日最高杠杆 5 项；阻尼时消减 30% IT 编码，向 Zone 2 恢复流倾斜。
3. 午间检索：锁定 HN Firebase / 机器之心 / 东方财富 / GitHub Trending 四源（实测 36kr 不可用、华尔街见闻受限）；某域无新知则复用昨日并标「延续观察」。
4. 晚间织入：新建/修改笔记强制检索 2–3 篇相关笔记，末尾加 `## 相关` 与 wikilink；未织入 ≥ 2 条则阻断落盘。
5. 晚间蒸馏：日记六区块按 P0–P3 蒸馏（对话流水 / 晚间复盘为 P0，循环状态为 P3），写 Twin 向量库。
6. 收盘：`Event Log` 写 `DayClosed`，投影 ActiveGraph；投研决策同步触发 [[循环工程-财务智能体红队对抗配置]]。

## §5 周/月节奏（差异化层级）
- 周频：投资复盘 1–3 条/周；uSkill 技能卡 2–5 条/周；Daily Notes 5–7 条/周；对话流水 5–10 条/周。
- 周复盘：控制论四闸门，定位最大偏差根因；转录本每周 > 5 次同类修正 → 定位配置缺口，驱动 `CLAUDE.md` 更新。
- 月频：L3 概念覆盖 / 领域平衡 / 知识缺口 / MOC 路由率（覆盖 ≥ 80%）；乐观仪表盘月度回顾。
- 月度退役判据：连续 8 周产出零消费、连续 2 季 OVP 低于目标、触发源永久消失，三条任一即退役。

## §6 完成信号（可验证）
- 晨间 5 任务均有物理成果物且覆盖 ≥ 3 维度；阻尼标识与 `trend.json` 一致。
- 午间每域 ≥ 2 条且含 1 条最新/本地；灵感六模块（原则/灵感/一曲/一书/一推/三问）全覆盖。
- 晚间新建笔记织入 ≥ 2 双链，断链率 < 5%；`twin-injection-YYYYMMDD.md` 非空。
- 当日 `DayClosed` 事件写入 Event Log，`status: COMPLETED`；Treasury P0 队列已消费或签字。

## §7 失败回退（5 类）
- 审计快照缺失：降级为昨日基线驱动，标「低置信」。
- 资讯主源失效：强制切分布式四源降级组合。
- 双链织入失败：阻断落盘，回补链接后再归档。
- HRV 连续 3 天 < 基线 × 0.90：全局阻尼，全部复杂动作降载 30%。
- Prompt 回调超时：重试 1 次，仍失败转人工晨间/晚间；与 [[uSkill-agent-定时自动化可靠性协议]] 一致，`maybe-posted` 时状态文件零改动。

## §8 真实边界（3 条）
- 人工兜底：数据质量不足转人工；法律/财务/医疗领域暂停等待确认。
- USER 域只读（`01-BRAIN` · `03`~`06` · `25-数字人生`），写入需 `ULIFE_GUARD_ACK=1`。
- 不替 [[uSkill-agent-认知偏差对抗协议]] 做七协议路由，也不替 [[uSkill-agent-全局审计专项循环]] 修复结构问题；本卡只编排节奏与落盘。

## 关联
- 调度：[[uSkill-agent-循环工程统一调度入口]] · [[uSkill-agent-全局审计专项循环]]。
- 认知：[[uSkill-agent-元认知防火墙]] · [[uSkill-agent-认知偏差对抗协议]]。
- 契约：[[uSkill-agent-twin-mcp-输入契约]] · [[uSkill-agent-定时自动化可靠性协议]] · [[∑ 运维 Runbook 索引]]。

> This skill was converted from a private personal vault. The complete original text is in `references/source.md`; original frontmatter is in `references/source-metadata.md`. Scripts, if any, are never executed during import.
