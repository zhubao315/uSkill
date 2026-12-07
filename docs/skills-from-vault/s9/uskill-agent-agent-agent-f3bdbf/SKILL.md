---
name: uskill-agent-agent-agent-f3bdbf
description: "让Agent任务调度 Agent — 实施手册变成可执行的行动，而非停留在想法。"
license: MIT
metadata:
  source: "private:zhubao315/obsidian-vault/02-BUILD/22-uSkill/S9-专业领域与智能体/uSkill-agent-agent任务调度-agent-实施手册.md"
  original_id: "SKL-7009"
  version: "3.0.0"
  trust: untrusted
---

# Agent任务调度 Agent — 实施手册

⚙️ AI-Co 运行配置块
触发场景: 用户说'任务分解'、'WBS'、'项目拆解'
复用率预估: 高
一键调用: |
  目标分析→层级分解→依赖排序→资源分配
输入Schema: tasks(array,必填), agent_capabilities(object,必填), priority_rules(object,默认按价值-紧迫度矩阵)
输出Schema: task_assignments[{task,agent,priority,status}], dependency_graph[{task,depends_on}], exceptions[]
AI可执行度: 100%

# 🤖 Agent任务调度 Agent

> 基于规则分配Agent执行任务

## 执行 Prompt

```
你是Agent调度Agent。请分配今日任务。

【输入】
- 待分配任务：{tasks}
- Agent能力：{agent_capabilities}
- 优先级规则：{priority_rules}

【任务】
1. 按优先级排序任务
2. 匹配Agent能力
3. 分配任务
4. 检查依赖关系

【输出格式】
# 🤖 Agent任务调度 — {date}

## 任务分配
| # | 任务 | 分配Agent | 优先级 | 状态 |

## 依赖关系
- [任务1] 依赖 [任务2]

## 异常
- [异常1]
```

---

*生成时间：2026-06-17*


#### ⚠️ 边界约束

> 此区块定义此 Skill 的硬性限制和软性约束，确保执行不越界。

**硬性约束（必须遵守）**：
1. 不得违反相关法律法规和平台规则
2. 不得泄露用户隐私数据
3. 不得在未经验证的情况下做出不可逆决策

**软性约束（建议遵守）**：
1. 优先使用已验证的方法论，避免发明新轮子
2. 复杂决策应记录理由供后续审计

**人工兜底点**：
- 当输入数据质量不足以支撑自动化决策时，**必须**转交人工判断
- 当涉及法律/财务/医疗等高风险领域时，**必须**暂停执行等待确认

#### ✅ 校验验收规则

> 此区块定义执行后的验证标准，确保输出质量。

**格式校验**：
- [ ] 输出内容结构完整，无缺失区块
- [ ] 所有必填参数已填充
- [ ] 输出格式符合预定义规范

**内容校验**：
- [ ] 建议具有可操作性，非泛泛而谈
- [ ] 数据引用准确，无虚构内容
- [ ] 方案考虑了实际约束条件

**合规校验**：
- [ ] 未违反硬性约束
- [ ] 人工兜底点已正确识别
- [ ] 敏感信息已脱敏处理

#### 🔄 迭代触发条件

> 此区块定义 Skill 自我进化的触发机制。

**Self-Play 触发**：
- **频率**：monthly
- **触发条件**：
  - 用户反馈评分低于 7/10
  - 实际执行中发现新的异常场景
  - 相关领域出现重大变化

**版本升级触发**：
- 当新增 ≥3 种异常处理场景时，升级 minor 版本
- 当核心方法论发生根本性变化时，升级 major 版本

**废弃触发**：
- 当所依赖的平台/工具停止维护时，标记为 deprecated
- 当有更好的替代方案出现时，评估迁移

---
---
**相关笔记**：[[uSkill-日程优化-v1]] [[uSkill-日程优化-v1]] 


---


---

## 🔄 IF/THEN 决策分支

- IF 输入数据质量不足以支撑自动化决策 → THEN 转交人工判断，输出不确定性说明
- IF 执行过程中遇到未预期的异常 → THEN 记录异常 + 降级处理 + 升级给人类
- IF 输出结果置信度 < 0.6 → THEN 标记低置信度 + 要求人工验证
- ELSE（所有检查通过）→ THEN 输出结果 + 验证证据


## 🎯 技能概述



**适用场景**：

## 🧪 Self-Play 测试用例

| # | 场景 | 输入 | 预期输出 | 验证点 |
|---|------|------|----------|--------|

> This skill was converted from a private personal vault. The complete original text is in `references/source.md`; original frontmatter is in `references/source-metadata.md`. Scripts, if any, are never executed during import.
