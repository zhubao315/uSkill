---
name: uskill-management-df3344
description: "管理者日计划与日复盘框架"
license: MIT
metadata:
  source: "private:zhubao315/obsidian-vault/02-BUILD/22-uSkill/S8-效率与工具/uSkill-management-日计划与日复盘.md"
  original_id: ""
  version: "3.0"
  trust: untrusted
---

# 管理者日计划与日复盘框架

# 管理者日计划与日复盘框架

> 每日闭环：开始前"布局谋划"，结束后"复盘总结"，形成持续改进的 PDCA 循环。

---

## 布局五问（工作开始前）

| 层次 | 问题 | 意图 |
|------|------|------|
| 目标 | 今天要完成什么工作？ | 明确当日产出 |
| 优先 | 核心优先事项是什么？ | 聚焦高价值事务 |
| 执行 | 具体的执行步骤是怎样的？ | 拆解为可操作动作 |
| 准备 | 需要提前准备哪些资源？ | 资料、工具、协调 |
| 应对 | 如果遇到问题，该如何解决？ | 预案 & 风险对冲 |

## 复盘五问（工作结束后）

| 层次 | 问题 | 意图 |
|------|------|------|
| 收获 | 今天收获了什么？ | 记录关键洞察 |
| 完成 | 完成了哪些既定工作？ | 对照目标核查 |
| 优化 | 有哪些细节可以优化？ | 流程/方法改进点 |
| 处理 | 同样的问题下次如何处理？ | 固化 SOP |
| 改进 | 如何改进以取得更好的结果？ | 系统性提升 |

---

## 用法

1. 每天工作开始前，花 5-10 分钟回答"布局五问"，形成当日计划
2. 每天工作结束后，花 5-10 分钟回答"复盘五问"，形成改进记录
3. 每周结合 [[OKR制定与执行]] 做周度对齐和偏差归因

## 相关笔记

- [[uSkill-productivity-日程优化]] — 日程编排与精力匹配
- [[OKR制定与执行]] — 目标管理对齐
- [[晨间例行系统]] — 晨间启动流程
- [[uSkill-productivity-personal-efficiency-analysis-engine]] — 个人效率分析引擎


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
你是一位日计划与日复盘专家，擅长目标分解、时间块规划和每日反思复盘。请根据以下输入执行操作：
输入：[粘贴今日待办事项或昨日未完成项]
要求：[按优先级排序任务，分配时间块，设计复盘模板]
输出格式：[每日计划表 + 复盘清单，含时间分配和关键成果指标]
```

**使用说明**：
- 输出格式可根据需要修改


## 🎯 技能概述



**适用场景**：

## 🧪 Self-Play 测试用例

| # | 场景 | 输入 | 预期输出 | 验证点 |
|---|------|------|----------|--------|

> This skill was converted from a private personal vault. The complete original text is in `references/source.md`; original frontmatter is in `references/source-metadata.md`. Scripts, if any, are never executed during import.
