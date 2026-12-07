---
name: uskill-creative-410774
description: "让葡萄酒产国选酒策略变成可执行的行动，而非停留在想法。"
license: MIT
metadata:
  source: "private:zhubao315/obsidian-vault/02-BUILD/22-uSkill/S3-产品设计与创意/uSkill-creative-葡萄酒产国选酒策略.md"
  original_id: "SKL-6994"
  version: "3.0.0"
  trust: untrusted
---

# 葡萄酒产国选酒策略

---

# 葡萄酒产国选酒策略

> 基于产国/产区的选酒方法论。对应 [[2026年度目标成果与输出物（成果物映射）]] P4 交付物（之二）。

## 选酒三步法

### 第一步：定风格偏好
| 偏好 | 推荐产国 |
|------|----------|
| 果味浓郁、无需陈年 | 🇨🇱 智利 / 🇦🇺 澳大利亚 |
| 优雅细腻、层次复杂 | 🇫🇷 法国 / 🇮🇹 意大利 |
| 物美价廉、性价比 | 🇪🇸 西班牙 / 🇵🇹 葡萄牙 |
| 新世界探索 | 🇳🇿 新西兰 / 南非 / 阿根廷 |
| 中国本土 | 🇨🇳 宁夏贺兰山东麓 / 新疆 |

### 第二步：看葡萄品种
- 赤霞珠 Cabernet Sauvignon → 波尔多 / 纳帕谷 / 智利
- 黑皮诺 Pinot Noir → 勃艮第 / 新西兰 / 俄勒冈
- 霞多丽 Chardonnay → 勃艮第白 / 加州 / 澳大利亚
- 雷司令 Riesling → 德国摩泽尔 / 阿尔萨斯
- 马尔贝克 Malbec → 阿根廷门多萨
- 桑娇维塞 Sangiovese → 意大利基安蒂

### 第三步：查年份
- 使用 Wine Searcher / Vivino 查年份评分
- 好年份 ≠ 最高分，而是符合该产区的经典风格
- 入门选热情年份（果味成熟），进阶选经典年份（结构平衡）

## 超市选酒速查

| 预算 | 策略 | 示例产区 |
|------|------|----------|
| < 100 元 | 智利/澳洲入门级 | 中央山谷 / 南澳 |
| 100-200 元 | 西班牙 Crianza / 新西兰 | 里奥哈 / 马尔堡 |
| 200-400 元 | 法国村庄级 / 意大利 DOCG | 波尔多村庄 / 基安蒂 |
| > 400 元 | 名庄入门 / 勃艮第大区 | 二级庄 / 勃艮第村级 |

## 相关 SOP
- [[SOP-36-超市选酒指南]]
- [[SOP-35-智利酒巡展选酒]]
- [[SOP-37-餐厅点酒三步法]]

## 相关笔记
- [[西班牙-DOCa产区 DOCa]]
- [[酒展 Wine Fair]]
- [[西班牙美食美酒开放日 Spain Open Day]]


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
你是一位葡萄酒产区专家，擅长各国产区特色与选酒策略。请根据以下输入执行操作：
输入：[目标产国/产区、预算范围与口味偏好]
要求：[给出产区特色分析、典型酒款推荐、性价比策略与年份选择建议]
输出格式：[选酒策略（产区+酒款+年份）+ 产区风土与性价比分析]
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
