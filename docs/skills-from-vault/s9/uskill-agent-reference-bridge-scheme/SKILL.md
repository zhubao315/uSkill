---
name: uskill-agent-reference-bridge-scheme
description: "uSkill 引用桥接方案"
license: MIT
metadata:
  source: "private:zhubao315/obsidian-vault/02-BUILD/22-uSkill/S9-专业领域与智能体/uSkill-agent-reference-bridge-scheme.md"
  original_id: ""
  version: "3.0"
  trust: untrusted
---

# uSkill 引用桥接方案

# uSkill 引用桥接方案

> 解决 71%（485/674）uSkill 零入链的结构性问题

---

## 问题诊断

| 指标 | 数值 |
|------|------|
| uSkill 总数 | 674 |
| 零入链（孤立） | 485（71%） |
| 有入链 | 189（28%） |
| 高价值孤立（>5KB） | 327 |

**核心问题**：uSkill 被创建后，没有被日记、项目笔记、概念笔记引用，变成了「写了但没人看」的知识孤岛。

---

## 桥接策略

### 策略一：日记织链（最高效）

**规则**：每次写日记时，如果内容涉及某个领域，末尾自动织入该领域最相关的 uSkill wikilink。

**执行方式**：
1. 写完日记正文后，扫描内容关键词
2. 匹配 uSkill 名称或内容关键词
3. 在 `## 🔗 相关` 区域添加 1-3 个 uSkill 链接

**示例**：
```
## 🔗 相关
- [[肖雪]]
- [[跑步训练计划]]
- [[uSkill-health-lifestyle-plan-outdoor-expedition]]  ← 新增桥接
```

### 策略二：概念笔记挂载（中等效率）

**规则**：01-BRAIN 概念笔记的「知识关联」区域，挂载相关 uSkill 作为「实践方法」。

**执行方式**：
1. 概念笔记已有上游/下游关联
2. 新增「实践方法」层级，指向具体 uSkill
3. 每个概念笔记挂载 1-2 个最相关的 uSkill

**示例**：
```markdown
## 知识关联
- **上游概念**：[[内心堡垒]]
- **实践方法**：[[uSkill-thinking-first-principles]] ← 新增桥接
```

### 策略三：项目笔记嵌入（低频但高价值）

**规则**：项目笔记中涉及具体 SOP/工具时，嵌入对应 uSkill 的引用。

---

## TOP 20 高价值孤立 uSkill 优先桥接清单

| # | uSkill | 大小 | 建议桥接至 |
|---|--------|------|-----------|
| 1 | `uSkill-agent-循环工程统一调度入口` | 40KB | `[[循环工程]]` 概念笔记 |
| 2 | `SOP-01-架构师-系统设计分析` | 33KB | `[[3-Architect]]` 项目笔记 |
| 3 | `SOP-13-对抗性投研系统` | 24KB | `[[我的交易系统]]` |
| 4 | `agency-agents-全量映射索引` | 20KB | `[[AGENTS]]` |
| 5 | `uSkill-health-lifestyle-plan-outdoor-expedition` | 19KB | `[[∑ 健身跑者]]` |
| 6 | `uSkill-thinking-first-principles` | 19KB | `[[第一性原理思考框架]]` |
| 7 | `uSkill-thinking-analogical` | 18KB | `[[类比思维]]` |
| 8 | `uSkill-thinking-opportunity-cost` | 17KB | `[[机会成本]]` |
| 9 | `uSkill-agent-每日领域共生循环系统` | 17KB | `[[循环工程]]` |
| 10 | `SOP-05-大规模代码AI开发工作流` | 17KB | `[[3-Architect]]` |
| 11 | `uSkill-cognitive-decision-reasoning` | 17KB | `[[决策框架]]` |
| 12 | `uSkill-health-circadian-rhythm-optimization` | 17KB | `[[睡眠与恢复策略]]` |
| 13 | `uSkill-agent-全局审计专项循环` | 16KB | `[[循环工程]]` |
| 14 | `uSkill-cognitive-metacognition` | 16KB | `[[元认知]]` |
| 15 | `uSkill-agent-认知偏差对抗协议` | 16KB | `[[认知偏差]]` |
| 16 | `uSkill-health-outdoor-sport-planning` | 15KB | `[[∑ 健身跑者]]` |
| 17 | `uSkill-cognition-cognitive-poverty-trap-diagnosis` | 15KB | `[[认知科学]]` |
| 18 | `uSkill-defense-information-pollution` | 15KB | `[[信息污染]]` |
| 19 | `uSkill-cognition-抽象思维...` | 15KB | `[[抽象思维]]` |
| 20 | `uSkill-agent-twin-mcp-输入契约` | 17KB | `[[知识孪生]]` |

---

## 自动化脚本草案

```python
# bridge_underscore_skills.py — 扫描日记并自动织入 uSkill 链接
# 输入：当日日记路径
# 逻辑：
#   1. 读取日记正文，提取关键词
#   2. 在 uSkill 目录中 grep 匹配关键词的文件
#   3. 选取相关度最高的 1-3 个
#   4. 在日记末尾 ## 🔗 相关 区域添加 wikilink
# 输出：修改后的日记文件
```

---

## 执行节奏

| 阶段 | 时间 | 动作 |
|------|------|------|
| 第一批 | 本周 | 手动桥接 TOP 20 高价值 uSkill |
| 第二批 | 下周 | 运行自动化脚本，批量桥接剩余 305 篇 |
| 持续 | 每日 | 写日记时自动织入 1-2 个 uSkill 链接 |
| 验证 | 每月 | 运行 link_checker 检查孤立率变化 |

## 相关

- [[uSkill-agent-循环工程统一调度入口]]
- [[循环工程]]
- [[优化任务清单]]


---


---

## 📥 输入 Schema

| 参数 | 类型 | 必填 | 说明 |
|------|------|:----:|------|
| input_data | string | ✅ | 核心输入数据 |
| context | string | ❌ | 上下文信息 |

## 📤 输出 Schema

| 字段 | 类型 | 说明 |
|------|------|------|
| result | string | 分析/执行结果 |
| confidence | number | 置信度（0-1） |


## 🔄 IF/THEN 决策分支

- IF 输入数据质量不足以支撑自动化决策 → THEN 转交人工判断，输出不确定性说明
- IF 执行过程中遇到未预期的异常 → THEN 记录异常 + 降级处理 + 升级给人类
- IF 输出结果置信度 < 0.6 → THEN 标记低置信度 + 要求人工验证
- ELSE（所有检查通过）→ THEN 输出结果 + 验证证据


## 📝 Prompt 模板

> 用于调用 AI 辅助执行本技能的标准提示词模板。

**核心提示词**：
```
你是一位知识库架构师，专精于笔记引用网络优化。请分析以下 uSkill 的引用孤岛问题：

uSkill 名称：[填入零入链的 uSkill 名称]
uSkill 内容摘要：[填入核心功能描述]
目标桥接笔记：[填入候选的日记/概念/项目笔记路径]

要求：
1. 从三种桥接策略（日记织链、概念笔记挂载、项目笔记嵌入）中选择最匹配的一种
2. 给出具体的桥接位置和 wikilink 插入建议
3. 评估桥接后对该 uSkill 入链率的预期提升

输出格式：
- 推荐策略：[策略名称 + 理由]
- 插入位置：[文件路径 + 具体锚点]
- wikilink 写法：[[uSkill名称]]
- 预期效果：[入链数变化]
```


## 🎯 技能概述



**适用场景**：

## 🧪 Self-Play 测试用例

| # | 场景 | 输入 | 预期输出 | 验证点 |
|---|------|------|----------|--------|

> This skill was converted from a private personal vault. The complete original text is in `references/source.md`; original frontmatter is in `references/source-metadata.md`. Scripts, if any, are never executed during import.
