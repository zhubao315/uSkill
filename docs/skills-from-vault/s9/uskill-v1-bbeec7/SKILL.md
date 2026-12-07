---
name: uskill-v1-bbeec7
description: "uSkill-价值偏离检测-v1"
license: MIT
metadata:
  source: "private:zhubao315/obsidian-vault/02-BUILD/22-uSkill/S9-专业领域与智能体/uSkill-价值偏离检测-v1.md"
  original_id: ""
  version: "1.0.0"
  trust: untrusted
---

# uSkill-价值偏离检测-v1

<!-- O-83 桥接卡 2026-09-07：承接库内 3 处引用。v1 旧名桥接，检测"计划 vs 实际价值产出"的偏离 -->

> 一句话：价值偏离检测 = 每周用一次 15 分钟的「计划 vs 实际」对账，找出**低价值忙碌**——忙了一周，产出与本周承诺对不上。它是 [[uSkill-agent-周报复盘-agent-实施手册]] 的审计探针，不是产出本身。

## 1. 定义与边界

- **价值偏离**：计划承诺（周目标/里程碑/验收）与实际产出之间的差距。
- **低价值忙碌**：时间花得满，但偏离量为正——忙的不是承诺的事。
- **不检测**：产出质量高低（→ 质量门禁 / [[uSkill-agent-全局审计专项循环]]）；只检测「产出是否对齐承诺」。
- **不替代**：目标设定（→ [[uSkill-agent-元认知防火墙]]）；只检测偏离，不重设目标。

## 2. 输入（3 项，缺一不做）

| 字段 | 含义 | 来源 |
|---|---|---|
| `planned` | 本周承诺的任务与验收标准 | 周计划 / 周报草稿 |
| `actual` | 本周真实产出（文件、提交、决策、交付） | 产出记录 / git / 笔记 |
| `time_spent` | 实际投入时间分布 | 时间记录 / 日历 |

缺 `planned` 无法计算偏离；缺 `actual` 无法对账；缺 `time_spent` 无法识别精力错配。

## 3. 偏离归因（固定 3 类，不加别的）

| 类型 | 判据 | 典型信号 | 纠偏动作 |
|---|---|---|---|
| 目标漂移 | 在做非本周承诺的事 | 新任务占比 > 30%，承诺项未动 | 砍掉漂移项，恢复原计划 |
| 精力错配 | 时间花在低价值/可委派事项 | 低价值占比 > 40% | 交还/自动化/砍掉 |
| 外部打断 | 被打断导致承诺未完成 | 打断次数 > 5/天，承诺项被推迟 | 预留专注时段，批量处理打断 |

一周只选**占比最高的 1 个**类型纠偏，不要同时改 3 件事。

## 4. 输出（4 项）

1. `deviation_score`：0–100，越高越偏离。`= 未完成承诺占比 × 50 + 新增非计划占比 × 30 + 低价值占比 × 20`。
2. `attribution`：目标漂移 / 精力错配 / 外部打断。
3. `top1_fix`：下周唯一 1 项纠偏。
4. `carryover`：未完成项自动进入下周 `planned`。

`deviation_score < 20` 健康；`20–50` 关注；`> 50` 本周基本在做非承诺的事。

## 5. 触发与节奏

- 节奏：每周 1 次，周报前 15 分钟；月末额外跑 1 次看趋势。
- 触发条件：周报生成时；或 `deviation_score > 50` 连续 2 周。
- 输入来自上一轮周报 + 本周产出；输出回灌下一轮周计划。
- 不足 1 周数据时输出 `unknown`，不强行打分。

## 6. 与主循环的关系

| 组件 | 角色 |
|---|---|
| [[uSkill-agent-周报复盘-agent-实施手册]] | 主调循环，调用本卡作审计探针 |
| [[uSkill-agent-全局审计专项循环]] | 审计总线，汇总多个探针 |
| [[uSkill-agent-元认知防火墙]] | 目标设定上游 |
| [[uSkill-价值偏离检测-v1]] | 本卡（v1 旧名桥接） |

## 7. 失败模式

| 现象 | 根因 | 修法 |
|---|---|---|
| 分数永远低 | `planned` 写得太松 | 承诺必须可验收 |
| 每周都在漂移 | 承诺 > 容量 | 周计划按 70% 容量排 |
| 只看分数不改 | 无 `top1_fix` 落地 | 强制下周 1 项落地 |
| 打断永远归因给外部 | 未预留专注时段 | 加 2h 深度工作块 |
| 对不上账 | 产出未结构化记录 | 产出落盘 + 命名规范 |

## 8. 验收信号

- 每周产出 `deviation_score` + `attribution` + `top1_fix` 3 件套。
- 连续 4 周 `deviation_score` 呈下降趋势。
- `carryover` 自动进入下周计划，无遗漏。

## 9. 证据与延伸

- 周报循环：[[uSkill-agent-周报复盘-agent-实施手册]]
- 全局审计：[[uSkill-agent-全局审计专项循环]]
- 元认知：[[uSkill-agent-元认知防火墙]]

> This skill was converted from a private personal vault. The complete original text is in `references/source.md`; original frontmatter is in `references/source-metadata.md`. Scripts, if any, are never executed during import.
