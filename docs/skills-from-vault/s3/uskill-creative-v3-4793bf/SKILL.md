---
name: uskill-creative-v3-4793bf
description: "把曝光三角讲成可执行的平衡游戏：定死一个，其余两个围着它转。"
license: MIT
metadata:
  source: "private:zhubao315/obsidian-vault/02-BUILD/22-uSkill/S3-产品设计与创意/uSkill-creative-曝光三角-v3示范.md"
  original_id: "SKL-7234"
  version: "3.0.0"
  trust: untrusted
---

# 曝光三角（v3 升级示范）

description: |
  当用户需要理解光圈、快门、ISO 三者关系、在曝光与画质/景深/动感之间取舍时使用。
  触发词：'曝光三角'、'曝光补偿'、'直方图'、'过曝'、'欠曝'。
  v3 新增：上下文推断 + 反合理化 + 门禁工作流 + 验证证据。

---

# uSkill-creative-曝光三角 v3：在三个旋钮间寻找平衡

> 本文件是 **uSkill v3 升级示范**，展示如何将三大框架精华注入现有技能。
> 标注 `[v3新增]` 的模块来自三大框架，标注 `[保留]` 的模块来自原 v2。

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
你是一位摄影技术专家，擅长光圈、快门、ISO的协同控制与曝光原理讲解。请根据以下输入执行操作：
输入：[待演示的曝光三角场景或教学案例]
要求：[逐步演示曝光三角参数调整过程，展示不同组合对画面的影响]
输出格式：[教学演示方案（场景+参数变化+效果对比）+ 常见误区解析]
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
