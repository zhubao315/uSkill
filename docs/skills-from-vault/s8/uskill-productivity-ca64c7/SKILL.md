---
name: uskill-productivity-ca64c7
description: "让全生命体征管理变成可执行的行动，而非停留在想法。"
license: MIT
metadata:
  source: "private:zhubao315/obsidian-vault/02-BUILD/22-uSkill/S8-效率与工具/uSkill-productivity-全生命体征管理.md"
  original_id: "SKL-7075"
  version: "3.0.0"
  trust: untrusted
---

# 全生命体征管理

---

# 全生命体征管理

> 基于可穿戴设备（Coros/Apple Watch）的日常生命体征监测与干预系统。对应 [[2026年度目标成果与输出物（成果物映射）]] M3 交付物。

## 核心指标

| 指标 | 设备 | 正常范围 | 干预阈值 |
|------|------|----------|----------|
| 静息心率 | Coros / AW | 55-70 bpm | >75 连续3天需关注 |
| HRV | Coros | 40-80 ms（个体差异大） | 低于基线20% 连续3天 |
| 睡眠时长 | Coros | 7-9 h | <6h 连续2天 |
| 深睡占比 | Coros | 15-25% | <12% |
| 晨起心率 | Coros AW | 比静息高5-10% | 高 > 15% 提示疲劳 |
| 步数 | AW | 8000-12000 | <5000 或 >20000 |

## 日检查流程
1. **晨起第一件事**：查看 Coros App → HRV + 静息心率 + 睡眠评分
2. **准备数据**：HRV 在基线范围内 → 绿色；连续走低 → 黄色预警
3. **决定今日运动强度**：HRV 高 → 可高强度训练；HRV 低 → 恢复/拉伸
4. **晚复盘**：写入今日日记，标注异常波动

## 长期趋势管理
- 每周看 HRV 7日移动平均（比单日值更有意义）
- 每月看深睡占比变化曲线
- 季度对比：训练周期 vs 恢复周期的体征差异

## 相关笔记
- [[马拉松训练体系]]
- [[uSkill-health-lifestyle-running-training-plan]]
- [[有氧基础 HRV]]
- [[Coros 数据体系]]

## 实践方法

1. **学习路径**：从uSkill-productivity-全生命体征管理的基础概念入手，逐步深入高级应用
2. **实践场景**：在真实项目中应用，记录经验与反思
3. **持续优化**：定期复盘，迭代改进方法论

## 关联
- [[∑ uSkill]]

## 应用场景

- **日常场景**：uSkill-productivity-全生命体征管理的基础应用
- **进阶场景**：uSkill-productivity-全生命体征管理的高阶用法
- **跨领域迁移**：将uSkill-productivity-全生命体征管理的方法应用到其他领域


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
你是一位全生命体征管理专家，专注于睡眠、运动、营养、压力等多维度健康指标的综合管理。请根据以下输入执行操作：
输入：[粘贴近期健康数据或自评问卷结果]
要求：[分析各维度状态，识别风险项，给出整合性改善建议]
输出格式：[生命体征仪表盘，含各维度评分、风险预警和行动建议]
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
