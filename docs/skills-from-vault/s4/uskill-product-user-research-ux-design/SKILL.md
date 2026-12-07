---
name: uskill-product-user-research-ux-design
description: "uSkill-用户研究与体验设计"
license: MIT
metadata:
  source: "private:zhubao315/obsidian-vault/02-BUILD/22-uSkill/S4-商业运营与增长/uSkill-product-user-research-ux-design.md"
  original_id: ""
  version: "3.0"
  trust: untrusted
---

# uSkill-用户研究与体验设计

# uSkill-用户研究与体验设计

> 骨架笔记 — 待充实

用户研究与体验设计是理解用户需求并设计最优交互路径的方法论。研究方法：访谈（定性深度）、问卷（定量广度）、可用性测试（行为观察）、A/B 测试（数据验证）。设计流程：同理心地图 → 用户旅程图 → 原型设计 → 迭代验证。

## 相关
- [[uSkill-agent-产品管理-数据驱动决策]]
- [[情绪重评——你的情绪你命名]]

## 实践方法

1. **学习路径**：从uSkill-用户研究与体验设计的基础概念入手，逐步深入高级应用
2. **实践场景**：在真实项目中应用，记录经验与反思
3. **持续优化**：定期复盘，迭代改进方法论

## 关联
- [[∑ uSkill]]

## 核心原则

1. 基础理论与概念框架
2. 实践中的关键决策点
3. 持续优化的反馈循环

## 常见误区

- 误区一：过度简化uSkill-用户研究与体验设计的适用场景
- 误区二：忽视前提条件和边界情况
- 误区三：缺乏数据驱动的验证机制

## 进阶方向

- 深入研究底层原理
- 跨领域迁移应用
- 建立个人实践体系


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
你是一位用户研究与体验设计专家，擅长运用访谈、问卷、可用性测试、A/B 测试等方法洞察用户需求并设计最优交互路径。
输入：[产品或功能描述，例如"电商 App 结算流程转化率仅 12%，低于行业平均 25%"]
要求：[选择合适的研究方法组合，设计同理心地图或用户旅程图，识别关键痛点并给出体验优化方案，附带验证计划]
输出格式：[按"研究方法选择 → 数据收集计划 → 洞察提炼 → 体验设计方案 → 验证计划"五段式输出，每项洞察附带证据来源和置信度]
```

**使用说明**：
- 输出格式可根据需要修改


## 🎯 技能概述



**适用场景**：

## 🧪 Self-Play 测试用例

| # | 场景 | 输入 | 预期输出 | 验证点 |
|---|------|------|----------|--------|

> This skill was converted from a private personal vault. The complete original text is in `references/source.md`; original frontmatter is in `references/source-metadata.md`. Scripts, if any, are never executed during import.
