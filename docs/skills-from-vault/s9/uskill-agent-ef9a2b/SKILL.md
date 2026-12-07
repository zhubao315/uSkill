---
name: uskill-agent-ef9a2b
description: "把七套认知训练协议（反偏见/反馈闭环/媒介感知/指数机会/杠铃/突破创新/选择权）收敛为一个可路由执行的对抗偏差工具箱。"
license: MIT
metadata:
  source: "private:zhubao315/obsidian-vault/02-BUILD/22-uSkill/S9-专业领域与智能体/uSkill-agent-认知偏差对抗协议.md"
  original_id: "SKL-7210"
  version: "3.0.0"
  trust: untrusted
---

# 认知偏差对抗协议

description: |
  当用户需要对抗认知偏见、构建理性世界观、设计反馈闭环、诊断媒介环境、识别指数型机会、配置反脆弱资产、用悬赏制激发创新、构建选择权结构时使用此 Skill。
  触发词包括：'认知偏差'、'乐观主义'、'反馈闭环'、'媒介环境'、'麦克卢汉'、'指数机会'、'6D'、'杠铃'、'反脆弱'、'XPRIZE'、'选择权'、'凸性'。
  这是一套"认知训练协议族"，根据用户输入路由到七套子协议之一或组合使用。
  不适用于纯情绪安抚；高风险财务/医疗决策须转人工。

---

# uSkill-认知偏差对抗协议（SKL-7210 · v3.0.0）

> 与 [[uSkill-agent-元认知防火墙]] 分工：防火墙处理单条断言降权 + 暂停；本卡处理**偏差清单识别 + 七协议对冲动作路由**。
> 偏差总览见 [[认知偏差]] 与 [[人类误判心理学]]；自欺根系见 [[自我欺骗：阻碍成长的核心根源]]。
> 路由唯一入口 [[uSkill-agent-循环工程统一调度入口]]；风险数据取自 `00-META/trend.json`。

## §1 触发条件（7 个 `problem_domain` 值）
1. `bias`：遇悲观论点 / 负面信息偏见，建反驳清单。
2. `feedback`：学习无硬输出，走控制论四闸门。
3. `media`：热媒介过载，算热值指数。
4. `opportunity`：技能进入 D5 去货币化窗口。
5. `barbell`：资产配置请求，保守/激进两端。
6. `innovation`：团队创新瓶颈，设结果悬赏。
7. `optionality`：小成本试错，算凸性评分。
8. 任一 `risk_level = high`（财务/医疗/法律）→ 暂停并转人工，不执行七协议。

## §2 输入契约（4 字段）
- `problem_domain`（必填，枚举）：`bias` / `feedback` / `media` / `opportunity` / `barbell` / `innovation` / `optionality`。
- `context`（必填，字符串）：当前具体情境或论点。
- `risk_level`（默认 `low`）：`low` / `medium` / `high`。
- `domain`（默认 `general`）：`investment` / `career` / `health` / `knowledge` / `general`。

## §3 输出契约（7 字段 · JSON）
- `status` / `summary` / `skill_id = SKL-7210` / `routed_protocol`。
- `intervention.identified_bias`：具体偏差类型，不得填「未知」后直接给建议。
- `intervention.action_steps` / `evidence_checklist` / `self_review_prompt` 三项数组。
- `linked_notes`：至少 2 个真实 wikilink；`metadata.version` 与 `self_play_score` 必填。

## §4 对冲步骤（8 步 · 编号）
1. 识别偏差类型：负面信息偏见 / 线性思维 / 媒介麻木 / 从众 / 确认偏误 / 损失厌恶 / 自我欺骗（3 种表现）。
2. 路由：按 `problem_domain` 进协议 1–7 之一，输出一行路由依据。
3. 协议 1 信息食谱：碎片新闻 ≤ 15 分钟/天，指数技术进展 30 分钟/天，每个悲观论点配 1 个技术解决案例；邓巴数上限 150 人。
4. 协议 2 反馈闭环：`新行动 = 旧行动 + f(目标 − 真实输出)`；Input/Output/Feedback/Control 四闸门；硬输出须可反驳且与知识库建 ≥ 2 条双链。
5. 协议 3 媒介感知：热值 `Σ(清晰度 × 使用时长)/总使用时长`；> 0.7 引入冷媒介（手写/复述），< 0.3 引入模板/脚本，维持 0.4–0.6 甜区。
6. 协议 4 指数机会：6D 六阶段（数码化 → 欺骗性 → 颠覆性 → 去物质化 → 去货币化 → 民主化）；D2 为最佳布局窗，D5 标迁移勿追加；每季度审 5 项核心技能。
7. 协议 5 杠铃：保守端 85%–90%（国债/现金/主业），激进端 ≤ 15%（天使/价外期权/副业），无中间地带；生存底线 ≥ 6 个月。
8. 协议 6 结果悬赏（每年 1–2 个个人 XPRIZE，只定标准不规定路径）与协议 7 选择权：凸性评分 = 潜在收益/最大损失，> 3 优秀 / 1–3 一般 / < 1 避免。

## §5 异常码与回退（6 类）
- `CB_HIGH_RISK`：财务/医疗/法律 → 暂停执行，转人工确认。
- `CB_NO_BIAS`：无法识别具体偏差 → 退回澄清，列出偏差清单。
- `CB_ERROR_UNLIMITED_LOSS`：损失不限 → 重评估，要求损失有限后再算凸性。
- `CB_ERROR_NO_BELLBAR`：全中等风险 → 重识别极端两极化机会。
- `CB_MEDIA_HOT`：热值 > 0.7 → 冷媒介对冲；`CB_6D_LATE`：技能入 D5 → 提示迁移。
- 同一协议连续 3 次调用失败 → 升级给人类，附 `state/runs/YYYY-MM-DD.md` 日志。

## §6 完成信号（可验证）
- 输出含合法 JSON 字段与唯一路由结果；7 条 IF/THEN 分支均可验证。
- 杠铃建议满足 ≥ 85% / ≤ 15% 且无中间地带；选择权已给出数值评分。
- `evidence_checklist` 每条指向真实证据，不虚构技术进展或投资数据。
- Self-Play 7 行覆盖全部子协议；`linked_notes` 均为真实笔记。

## §7 真实边界（3 条）
- 不替代专业财务/医疗/法律建议；高风险一律转人工。
- 不替 [[uSkill-agent-元认知防火墙]] 做权重降权；本卡只对冲动作，不否决合规行动。
- 原理引用必须指向真实笔记：[[认知偏差]] · [[6D演进模型]] · [[杠铃策略——极端组合实现反脆弱]] · [[凸性偏差]] · [[选择权]] · [[逆向思维在Agent系统设计中的应用：从避免愚蠢到可控智能]]。

## 关联
- 调度：[[uSkill-agent-循环工程统一调度入口]] · [[uSkill-agent-每日领域共生循环系统]]。
- 审计：[[uSkill-agent-全局审计专项循环]]（I3/IX 不推测元数据）。
- 可靠性：[[uSkill-agent-twin-mcp-输入契约]] · [[uSkill-agent-定时自动化可靠性协议]]。

## §8 工作样例（3 个真实路由）

1. **悲观论点**：输入 `problem_domain=bias, context="AI 股票 6 个月内崩盘", risk_level=medium` → 识别「负面信息偏见」→ 协议 1 信息食谱（碎片新闻 ≤ 15 分钟/天，指数技术进展 30 分钟/天，配 1 个技术解决案例）→ 输出 `intervention.identified_bias="负面信息偏见"`，`routed_protocol=1`，`linked_notes` ≥2，`self_play_score` 必填。
2. **热媒介过载**：`problem_domain=media, context="每天 4h 短视频"` → 热值 `Σ(清晰度×使用时长)/总使用时长` 计算；若 > 0.7 引入冷媒介（手写/复述），< 0.3 引入模板/脚本，维持 0.4–0.6 甜区；邓巴数上限 150 人。
3. **杠铃配置**：`problem_domain=barbell, context="现有 20 万现金"` → 保守端 85%–90%（国债/现金/主业），激进端 ≤ 15%（天使/价外期权/副业），无中间地带；生存底线 ≥ 6 个月；凸性评分 = 潜在收益/最大损失，> 3 优秀 / 1–3 一般 / < 1 避免；输出 `CB_ERROR_UNLIMITED_LOSS` 若损失不限。

## §9 证据链（可复核）
- 7 条 IF/THEN 分支、7 个 `problem_domain` 枚举、4 字段输入契约、7 字段 JSON 输出、6 类异常码。
- 协议 4 六阶段（6D：数码化→欺骗性→颠覆性→去物质化→去货币化→民主化），D2 为最佳布局窗，D5 标迁移勿追加；每季度审 5 项核心技能。
- 协议 6：每年 1–2 个个人 XPRIZE（只定标准不规定路径）；协议 7 选择权：<|constrain|> 3 优秀 / 1–3 一般 / < 1 避免。
- 引用真实笔记：[[认知偏差]] · [[6D演进模型]] · [[杠铃策略——极端组合实现反脆弱]] · [[凸性偏差]] · [[选择权]] · [[逆向思维在Agent系统设计中的应用：从避免愚蠢到可控智能]]。

> This skill was converted from a private personal vault. The complete original text is in `references/source.md`; original frontmatter is in `references/source-metadata.md`. Scripts, if any, are never executed during import.
