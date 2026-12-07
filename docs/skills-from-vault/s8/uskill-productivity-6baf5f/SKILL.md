---
name: uskill-productivity-6baf5f
description: "让日程优化变成可执行的行动，而非停留在想法。"
license: MIT
metadata:
  source: "private:zhubao315/obsidian-vault/02-BUILD/22-uSkill/S8-效率与工具/uSkill-productivity-日程优化.md"
  original_id: "SKL-7078"
  version: "3.0.0"
  trust: untrusted
---

# 日程优化

---

# 日程优化

## 定义

通过时间块管理、优先级排序和精力匹配，优化每日时间分配的方法论。

## 核心原则

1. **精力匹配**：高精力时段安排深度工作
2. **时间块**：90分钟专注 + 15分钟休息
3. **缓冲区**：任务间预留 15 分钟缓冲
4. **批处理**：同类任务集中处理

## 相关

- [[GTD执行]]
- [[OKR 战略目标管理]]
- [[uSkill-agent-每日领域共生循环系统]]

## 实践方法

1. **学习路径**：从uSkill-productivity-日程优化的基础概念入手，逐步深入高级应用
2. **实践场景**：在真实项目中应用，记录经验与反思
3. **持续优化**：定期复盘，迭代改进方法论

## 关联
- [[∑ uSkill]]

## 应用场景

- **日常场景**：uSkill-productivity-日程优化的基础应用
- **进阶场景**：uSkill-productivity-日程优化的高阶用法

## 常见误区

- 误区一：过度简化适用场景
- 误区二：忽视前提假设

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
你是一位日程优化专家，擅长时间块规划、精力匹配和日程冲突消解。请根据以下输入执行操作：
输入：[粘贴当前日程安排或待规划的任务列表]
要求：[按精力曲线排列高价值任务，消除冲突，预留缓冲时间]
输出格式：[优化后的日程表，标注每段时间块的类型和预期产出]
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
