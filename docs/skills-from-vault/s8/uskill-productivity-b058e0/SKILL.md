---
name: uskill-productivity-b058e0
description: "让晨间计划生成变成可执行的行动，而非停留在想法。"
license: MIT
metadata:
  source: "private:zhubao315/obsidian-vault/02-BUILD/22-uSkill/S8-效率与工具/uSkill-productivity-晨间计划生成.md"
  original_id: "SKL-7080"
  version: "3.0.0"
  trust: untrusted
---

# 晨间计划生成

---

# 晨间计划生成

## 定义

每日晨间自动生成当日行动计划的技能，基于四维身份和专项循环状态。

## 输入

- 四维身份领域数据
- 昨日未完成任务
- 专项循环状态
- 审计快照

## 输出

- 3 个跨维度关键任务
- 概要实施方案
- 优先级排序

## 相关

- [[uSkill-agent-每日领域共生循环系统]]
- [[uSkill-agent-循环工程统一调度入口]]

## 实践方法

1. **学习路径**：从uSkill-productivity-晨间计划生成的基础概念入手，逐步深入高级应用
2. **实践场景**：在真实项目中应用，记录经验与反思
3. **持续优化**：定期复盘，迭代改进方法论

## 关联
- [[∑ uSkill]]

## 应用场景

- **日常场景**：uSkill-productivity-晨间计划生成的基础应用
- **进阶场景**：uSkill-productivity-晨间计划生成的高阶用法

## 常见误区

- 误区一：过度简化适用场景
- 误区二：忽视前提假设

## 核心原则

1. 基础理论与概念框架
2. 实践中的关键决策点
3. 持续优化的反馈循环

## 进阶方向

- 深入研究底层原理
- 跨领域迁移应用
- 建立个人实践体系


---


---

## 🔄 IF/THEN 决策分支

- IF 输入数据质量不足以支撑自动化决策 → THEN 转交人工判断，输出不确定性说明
- IF 执行过程中遇到未预期的异常 → THEN 记录异常 + 降级处理 + 升级给人类
- IF 输出结果置信度 < 0.6 → THEN 标记低置信度 + 要求人工验证
- ELSE（所有检查通过）→ THEN 输出结果 + 验证证据


## 📝 Prompt 模板

> 用于调用 AI 辅助执行本技能的标准提示词模板。

**核心提示词**：
```
你是一位晨间计划生成专家，擅长在清晨黄金时段快速生成高产出日计划。请根据以下输入执行操作：
输入：[粘贴今日日历事件或待完成目标]
要求：[识别当日最关键的 3 件事，安排时间块，设定预期产出]
输出格式：[晨间计划卡，含首要任务、时间安排和预估产出]
```

**使用说明**：
- 输出格式可根据需要修改


## 🎯 技能概述

> 本技能提供 效率与管理 领域的标准化操作流程，帮助用户高效完成相关任务。


**适用场景**：

## 🧪 Self-Play 测试用例

| # | 场景 | 输入 | 预期输出 | 验证点 |
|---|------|------|----------|--------|

> This skill was converted from a private personal vault. The complete original text is in `references/source.md`; original frontmatter is in `references/source-metadata.md`. Scripts, if any, are never executed during import.
