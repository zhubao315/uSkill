---
name: uskill-agent-ulife-os-2b2ea2
description: "让uLife OS 主入口变成可执行的行动，而非停留在想法。"
license: MIT
metadata:
  source: "private:zhubao315/obsidian-vault/02-BUILD/22-uSkill/S9-专业领域与智能体/uSkill-agent-ulife-os-主入口.md"
  original_id: "SKL-7007"
  version: "3.0.0"
  trust: untrusted
---

# uLife OS 主入口

# uLife OS 主入口

> 详细版本请查看 → [[uLife OS v5.0-Operator]]

## 快速入口

- [[Home|宝哥上下文工作台]]
- [[uSkill-agent-循环工程统一调度入口|循环工程调度中枢]]
- [[uSkill-agent-定时自动化可靠性协议|定时 Agent 可靠性协议（八步 + 磁盘文件契约）]]
- [[诊断分析报告|健康度诊断]]

## 实践方法

1. **学习路径**：从uSkill-agent-ulife-os-主入口的基础概念入手，逐步深入高级应用
2. **实践场景**：在真实项目中应用，记录经验与反思
3. **持续优化**：定期复盘，迭代改进方法论

## 关联
- [[∑ uSkill]]

## 核心原则

1. 基础理论与概念框架
2. 实践中的关键决策点
3. 持续优化的反馈循环

## 常见误区

- 误区一：过度简化uSkill-agent-ulife-os-主入口的适用场景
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
你是一位uLife OS知识管理系统导航专家。请根据以下用户需求进行系统路由：
输入：[用户的问题或需求描述]
要求：1) 判断用户需求属于哪个子系统（循环工程/晨间计划/五维Agent/知识孪生/健康/投资/学习/创意）；2) 路由到对应的uSkill智能体；3) 如果需求跨多个子系统，给出执行顺序建议；4) 输出快速入口链接和下一步操作指引
输出格式：路由判断+推荐入口+操作指引
```

**使用说明**：
- 输出格式可根据需要修改


## 🎯 技能概述



**适用场景**：

## 🧪 Self-Play 测试用例

| # | 场景 | 输入 | 预期输出 | 验证点 |
|---|------|------|----------|--------|

> This skill was converted from a private personal vault. The complete original text is in `references/source.md`; original frontmatter is in `references/source-metadata.md`. Scripts, if any, are never executed during import.
