---
name: uskill-ai-advanced-prompting
description: "让Prompt工程进阶变成可执行的行动，而非停留在想法。"
license: MIT
metadata:
  source: "private:zhubao315/obsidian-vault/02-BUILD/22-uSkill/S1-AI与数据工程/uSkill-ai-advanced-prompting.md"
  original_id: "SKL-6860"
  version: "3.0.0"
  trust: untrusted
---

# Prompt工程进阶

> 边界：本卡管「单次调用的提示词结构与评测」，不管多轮上下文工程的全部策略（→ [[上下文工程（Context Engineering）]]），也不管版本发布流程（→ [[Prompt版本管理与测试]]）。

## 1. 提示词的五段结构

固定顺序，缺一段就少一类约束：

| 段 | 内容 | 建议长度 |
|---|---|---|
| 角色 | 谁、什么视角、什么不能做 | 1–2 句 |
| 任务 | 一个动词开头的目标 + 完成定义 | 2–4 句 |
| 约束 | 硬规则清单，每条可判定 | ≤ 12 条 |
| 输入 | 用 `<data>` 包裹，标明字段 | 按需 |
| 输出 | Schema / 示例 / 长度上限 | 1 个正例 |

超过 12 条约束后，模型对末尾规则的遵守率明显下降；把次要规则移到「输出前自检」段，比继续堆在开头有效。

## 2. 技术选择表（按任务类型，不按流行度）

| 任务 | 技术 | 关键参数 | 不适用 |
|---|---|---|---|
| 分类/抽取 | Few-shot + JSON Schema | 示例 3–5 条，温度 0 | 示例 > 8 条会挤占输入 |
| 多步推理 | CoT | 「先列步骤再给结论」 | 简单事实题会凭空造步骤 |
| 高 stakes 判断 | Self-consistency | n=5，取多数票 | 成本 ×5，延迟 ×3 |
| 工具调用 | ReAct / function calling | 工具 ≤ 10 个 | 工具多时先做路由 |
| 长文改写 | 分段 + 全局提纲 | 单段 ≤ 2,000 tokens | 一次性塞 50k 会丢中段 |
| 稳定输出 | 结构化输出 + 枚举 | `enum` 穷举，禁止自由文本 | 开放创作 |

## 3. 上下文摆放：位置影响召回

- 长上下文存在「中间遗忘」：开头与结尾的信息利用率最高，中段最容易被忽略。
- 把最关键的 3 条约束放在系统提示末尾再重复一次，遵循率通常提升。
- 输入超过 32k tokens 时，先做摘要再拼装；摘要保留数字、专名、否定句。
- 用分隔符（`<context>`、`---`、`###`）隔离指令与数据，降低注入成功率。

## 4. 可复用模板（直接改字段）

```text
你是<角色>。只完成<任务>，不做额外扩写。

硬约束：
1. 输出必须是 <格式>，字段 <a,b,c> 齐全。
2. 每个结论后标注来源编号 [n]；无来源写「未找到」。
3. 不确定时输出 {"status":"insufficient","missing":"<缺什么>"}。
4. 禁止编造 URL、日期、人名；禁止使用「众所周知」。

输入：
<data>
{{payload}}
</data>

输出前自检：字段齐全？来源可追溯？有无违反 1–4？
```

## 5. 评测：30 条起步，跑 3 次

| 指标 | 定义 | 门槛 |
|---|---|---|
| pass@1 | 首次输出完全符合验收的比例 | ≥ 0.85 |
| 格式合规率 | JSON 可解析且字段齐全 | ≥ 0.99 |
| 幻觉率 | 出现无来源事实的样本占比 | ≤ 0.05 |
| 稳定性 | 同输入 3 次结果一致率 | ≥ 0.90（温度 0 时） |
| 成本 | 单次 input+output tokens | 记录基线，涨幅 ≤ 20% |

评测集必须包含 5 条对抗样本：超长输入、空输入、指令注入、矛盾约束、超出知识范围。

## 6. 失败模式

| 现象 | 根因 | 修法 |
|---|---|---|
| 输出开头对、结尾跑偏 | 约束被长输入稀释 | 末尾复述关键约束 |
| JSON 偶发截断 | `max_tokens` 不足 | 按 P95 输出 ×1.5 设置 |
| 示例被照抄 | Few-shot 太具体 | 示例换领域，保留结构 |
| 温度 0 仍不稳定 | 推理服务批处理差异 | 固定 seed + 记录版本 |
| 越改越差 | 无评测集，凭感觉调 | 先冻结 30 条基线再改 |

## 7. 证据与延伸

- 上下文策略全集：[[上下文工程（Context Engineering）]]、[[Prompt Engineering 的 100 个基本]]。
- 版本管理与回归：[[Prompt版本管理与测试]]；官方最佳实践：[[GPT最佳实践（中文版）]]。
- 编码场景的 12 条原则：[[12条Vibe Coding原则]]。

> This skill was converted from a private personal vault. The complete original text is in `references/source.md`; original frontmatter is in `references/source-metadata.md`. Scripts, if any, are never executed during import.
