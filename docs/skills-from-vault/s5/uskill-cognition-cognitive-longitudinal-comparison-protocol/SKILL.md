---
name: uskill-cognition-cognitive-longitudinal-comparison-protocol
description: "让cognitive longitudinal comparison protocol变成可执行的行动，而非停留在想法。"
license: MIT
metadata:
  source: "private:zhubao315/obsidian-vault/02-BUILD/22-uSkill/S5-认知与学习/uSkill-cognition-cognitive-longitudinal-comparison-protocol.md"
  original_id: "SKL-5999"
  version: "3.0.0"
  trust: untrusted
---

# cognitive longitudinal comparison protocol

> 一句话：纵向比较坐标系校准——把评价参照系从**横向（与他人比）**切到**纵向（与昨日的自己比）**，去掉社会比较的方差噪声，在 AI 时代维持自我主权评价。输出 3 个可算指标。

## 1. 目标与边界

- **目标**：消除社会比较引入的方差噪声；评价「今天比昨天进了吗」而非「我比别人强吗」。
- **不做**：与他人排名；不评判绝对水平；不替代质量评审（→ 质量门禁）。
- **前提**：有连续的「当日核心产出记录」与「昨日基准数据」。

## 2. 输入（2 项）

| 字段 | 含义 |
|---|---|
| `today_core_output` | 当日核心产出记录（可量化单位） |
| `yesterday_baseline` | 昨日基准数据（同一口径） |

口径必须一致：昨天用「页」今天用「字」不可比。

## 3. 输出（3 个指标，全部可算）

| 指标 | 公式 | 说明 |
|---|---|---|
| `continuous_streak_days` | 连续满足条件的天数 | 连续执行天数 |
| `monthly_completion_rate` | `本月已完成天数 / 本月已过天数` | 月度完成率，0–1 |
| `ai_augmentation_factor` | `使用AI后日均产出 / 使用AI前日均产出` | AI 辅助产能倍数 |

### AI 辅助产能倍数怎么算（避免自欺）

- 取足够长的前后窗口（建议各 ≥ 14 天），同任务类型。
- 只算**可量化产出**（字数、页数、PR 数、已解决问题数），不算「感觉快」。
- 控制变量：同一人、同一题材、同一口径；AI 组与非 AI 组时间不重叠。
- 输出倍数如 `1.8x`；无基线则输出 `unknown`，不编数。

## 4. 纵向 vs 横向对照

| 维度 | 横向（与他人比） | 纵向（与昨日自己比） |
|---|---|---|
| 方差来源 | 他人能力/运气差异 | 自己的波动 |
| 可控性 | 低 | 高 |
| 信息量 | 「我在哪个位置」 | 「我在变好吗」 |
| 噪声 | 高 | 低 |

纵向不消灭「我在哪」的问题，只负责「我在变好吗」。两者服务不同目的。

## 5. 流程

1. 固定口径，记录 `today_core_output`。
2. 取 `yesterday_baseline` 同口径数据。
3. 更新 `continuous_streak_days`（达标 +1，断则归 0）。
4. 月末算 `monthly_completion_rate`。
5. 跑前后对照算 `ai_augmentation_factor`（各 ≥ 14 天窗口）。

## 6. 与反向螺旋的关系

- 纵向比较本身要防「与过去的自己比永远输」——基线只看**最近**，不看巅峰。
- `continuous_streak_days` 断一次不等于失败；看 `monthly_completion_rate` 趋势。
- 不用纵向来否定「需要与他人学习」——纵向管自我评价，横向管学习对象。

## 7. 失败模式

| 现象 | 根因 | 修法 |
|---|---|---|
| 口径不一致 | 昨天页今天字 | 固定口径 |
| 只比最好那天 | 基线取巅峰 | 基线取最近 |
| `ai_augmentation_factor` 虚高 | 无对照/变量未控 | 各≥14天 + 同题材 + 时间不重叠 |
| streak 断就自责 | 当成绝对评判 | 看月度趋势 |
| 忘了记录 | 无日志 | 每日 1 条结构化记录 |

## 8. 验收信号

- 每日产出 `continuous_streak_days` / `monthly_completion_rate` 更新。
- `ai_augmentation_factor` 有明确窗口与口径，可复算。
- 口径一致、无编数；无基线输出 `unknown`。

## 9. 证据与延伸

- 原始关联：[[节奏优先于速度]]、[[痛楚与磨难解耦]]
- 元认知：[[元认知]]、[[uSkill-agent-元认知防火墙]]
- 价值偏离：[[uSkill-价值偏离检测-v1]]
- 认知偏差：[[认知偏差]]（社会比较偏差）

> This skill was converted from a private personal vault. The complete original text is in `references/source.md`; original frontmatter is in `references/source-metadata.md`. Scripts, if any, are never executed during import.
