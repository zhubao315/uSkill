---
name: uskill-creative-v3-7cbf40
description: "把咖啡冲泡从玄学变成可执行的参数游戏：水温、粉量、时间，三个旋钮决定一杯咖啡的灵魂。"
license: MIT
metadata:
  source: "private:zhubao315/obsidian-vault/02-BUILD/22-uSkill/S3-产品设计与创意/uSkill-creative-咖啡冲泡-v3练习.md"
  original_id: "SKL-V3-PRACTICE-001"
  version: "3.0.0"
  trust: untrusted
---

# 咖啡冲泡

description: |
  当用户需要咖啡冲泡指导、参数推荐、风味调整时使用此 Skill。
  触发词：'咖啡'、'手冲'、'冲泡'、'水温'、'研磨度'、'萃取'。
  v3 标准：Context Read + Anti-Rationalization + Three-Tier + Gated Workflow + Verification。

---

# uSkill-creative-咖啡冲泡：在三个旋钮间寻找风味

---

## 🎛️ Domain Dials `[v3新增]`

> 来源：taste-skill 的三旋钮系统

| 旋钮 | 范围 | 默认值 | 说明 |
|------|:----:|:------:|------|
| **水温** | 85-96°C | 92°C | 浅烘偏高（92-96），深烘偏低（85-90） |
| **粉水比** | 1:14~1:20 | 1:16 | 浓郁 1:14，清淡 1:20 |
| **萃取时间** | 2:00-4:00 | 3:00 | 快萃偏酸，慢萃偏苦 |

### 用例预设

| 场景 | 水温 | 粉水比 | 时间 | 风味方向 |
|------|:----:|:------:|:----:|---------|
| 浅烘单品（埃塞） | 94°C | 1:16 | 2:30 | 酸质明亮、花果香 |
| 中烘拼配（巴西） | 91°C | 1:15 | 3:00 | 平衡、坚果巧克力 |
| 深烘意式（曼特宁） | 88°C | 1:14 | 3:30 | 醇厚、低酸、焦糖 |
| 日常口粮（万能） | 92°C | 1:16 | 3:00 | 中性、干净 |


**相关概念**：[[《囚徒健身》-保罗·威德]]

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
你是一位咖啡冲泡专家，擅长手冲参数控制与风味萃取。请根据以下输入执行操作：
输入：[咖啡豆信息（产地/处理法/烘焙度）与冲泡器具]
要求：[给出研磨度、水温、注水手法、萃取时间等参数建议与风味调整策略]
输出格式：[冲泡方案（研磨度+水温+注水+时间）+ 风味调整建议]
```

**使用说明**：
- 输出格式可根据需要修改


## 🎯 技能概述

> 本技能提供 创意与生活 领域的标准化操作流程，帮助用户高效完成相关任务。


**适用场景**：

## 🧪 Self-Play 测试用例

| # | 场景 | 输入 | 预期输出 | 验证点 |
|---|------|------|----------|--------|

> This skill was converted from a private personal vault. The complete original text is in `references/source.md`; original frontmatter is in `references/source-metadata.md`. Scripts, if any, are never executed during import.
