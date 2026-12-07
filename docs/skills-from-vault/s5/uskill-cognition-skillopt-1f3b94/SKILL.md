---
name: uskill-cognition-skillopt-1f3b94
description: "让SkillOpt 技能优化变成可执行的行动，而非停留在想法。"
license: MIT
metadata:
  source: "private:zhubao315/obsidian-vault/02-BUILD/22-uSkill/S5-认知与学习/uSkill-cognition-skillopt-技能优化.md"
  original_id: "SKL-6944"
  version: "3.0.0"
  trust: untrusted
---

# SkillOpt 技能优化

> 一句话：SkillOpt 不是「让 AI 生成技能」，而是「用真实反馈把已有技能卡持续收紧」。本库已有机器可验的质量门（G0–G7 + `quality_gate.sh` + `SCHEMA_VERSION`），优化必须以**可测信号**为准，不以「感觉更好」为准。

## 1. 四步优化流程（每轮）

| 步 | 动作 | 信号 |
|---|---|---|
| 1 | 使用追踪 | 调用频率、`call_count`、成功率 |
| 2 | 效果评估 | 输出质量、用户满意度、是否一次通过 |
| 3 | 瓶颈识别 | 高频失败点、返工率、耗时 |
| 4 | 迭代改进 | 改提示词/流程/边界，升版本号 |

## 2. 可测信号（不要只靠感觉）

- **调用成功率**：`call_count=0` 时**不能**声称「已验证」。本库实测 `wikilink 被引用率 99.5%` 但 `真实 call_count 0`——引用≠被成功调用。
- **一次通过率**：产出无需返工比例；目标 ≥ 85%。
- **返工率**：需修改才可用比例；< 10%。
- **边界触发率**：被推到边界条件的比例。
- **Self-Play 通过率**：本库 `self_play.test_count` + `critic_rules`，逐条过。

## 3. 与 uSkill 版本化体系对齐

- 版本：`v2.0.0`（GitHub）；**`SCHEMA_VERSION 1.1.0`**；**301 tests**；**570 syncable cards / 738 files**。
- 技能卡 FM 必填：`title` / `created` / `tags`；唯一 `id: SKL-\d+`。
- `id` **永不改**；改内容不改 `id`；版本号 `version` 语义化升。
- 标签必须归类：维度 15 · 类型 11 · 来源 6 + 领域 20（白名单 → `tag_audit.py`）。
- wikilink 用简单 `[[笔记名]]`；禁止路径格式；不编造链接。

## 4. 优化后必须过的闸门

```bash
bash 09-REFERENCE/93-脚本/quality_gate.sh   # 8 项串联审计
```

- **G0** 格式契约：必填 FM 不缺。
- **G1** 拓扑锚定：入链 ≥1、出链 ≥2。
- **G2** 禁止模板注水：无占位/通用场景。
- **G3** 禁止重复即新增。
- **G5** 索引同步 `∑` 计数。
- **G7** 红队事实一致：确定性预测过 Critic 才标「成熟」。

**不能靠「删掉信号/跳过检查」来提升指标**（`AGENTS.md` + 反作弊）。

## 5. 迭代触发条件

- 连续 N 次失败（`budget.max_retries`，默认 3；`escalate_on_exhaust`）。
- 新模型版本发布 → 重跑评测。
- 引用上下文变化（上游笔记改名/移动）→ 修链。
- 每周复盘 / `review_frequency`（如 `monthly` / `per-session`）。

## 6. 优化手法（一次只改一处，可归因）

| 手法 | 改什么 | 效果 |
|---|---|---|
| 去模板注水 | 删 `实践方法/应用场景/进阶方向` 空段 | 密度↑，G2✓ |
| 补具体判据 | 加数字阈值/命令/表格 | 可执行性↑ |
| 修断链 | `[[∑ uSkill]]`→真实目标 | G1✓ |
| 加失败模式 | 表格化常见错误 | 鲁棒性↑ |
| 收紧边界 | 写清「不做什么」 | 防越界 |

一次改 3 件无法归因；一轮一件。

## 7. 失败模式

| 现象 | 根因 | 修法 |
|---|---|---|
| 指标升但质量降 | 刷指标/删信号 | 不改计分规则，只改内容 |
| `id` 被改 | 批量脚本 | 断言 `id` 前后相等 |
| 改完断链增加 | 改名不修链 | `link_repair` |
| 伪称已验证 | `call_count=0` | 只报真实调用数据 |
| 自评太乐观 | 无 Critic | G7 红队 |

## 8. 验收信号

- 优化前后都有 `quality_gate` 通过记录。
- `id` 不变、`SCHEMA_VERSION` 兼容、版本号正确升。
- 一次通过率/返工率改善 ≥ 5 pct，或断链/模板归零。
- 改动可归因（一轮一处）。

## 9. 证据与延伸

- 规范来源：[[uSkill]]、[[AGENTS]]、[[uSkill]]
- SOP 方法论：[[SOP-24-SOP制定方法论]]
- 质量审计：[[uSkill-tool-quality-grading-audit]]、[[uSkill-tool-island-governance]]
- 调度上游：[[uSkill-agent-循环工程统一调度入口]]

> This skill was converted from a private personal vault. The complete original text is in `references/source.md`; original frontmatter is in `references/source-metadata.md`. Scripts, if any, are never executed during import.
