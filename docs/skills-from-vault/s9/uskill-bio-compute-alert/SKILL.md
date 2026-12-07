---
name: uskill-bio-compute-alert
description: "让生物算力预警 Agent — 实施手册变成可执行的行动，而非停留在想法。"
license: MIT
metadata:
  source: "private:zhubao315/obsidian-vault/02-BUILD/22-uSkill/S9-专业领域与智能体/uSkill-bio-compute-alert.md"
  original_id: "SKL-6901"
  version: "3.0.0"
  trust: untrusted
---

# 生物算力预警 Agent — 实施手册

description: |
  当用户需要监控和评估睡眠、运动、专注时长、身心状态等生物算力指标时使用此 Skill。
  触发词包括：'生物算力'、'睡眠预警'、'运动负荷'、'精力状态'、'身体状态评估'。
  当用户说"我今天状态怎么样"、"最近身体指标如何"，即使未直接说"生物算力"，也应使用此 Skill。
  不适用于医疗诊断。仅用于个人健康管理与优化。

---

# 🏃 uSkill-301: 生物算力预警

## 🎯 目标

> 监控睡眠/跑量/专注时长/身心状态，量化评估生物算力水平，提供预警和优化建议。

**核心价值**：把身体视为"生物算力基座"，用数据驱动健康决策，避免过度训练或精力透支。

**适用场景**：
- 每日晨间/晚间身体状态评估
- 训练负荷监控（跑步/健身前后）
- 工作专注力追踪
- 睡眠质量分析
- 疲劳累积预警

---

## 📥 输入

| 参数 | 类型 | 必填 | 默认值 | 说明 |
|------|------|:----:|--------|------|
| `sleep_data` | `object` | ✅ | — | 睡眠数据（时长、深睡、浅睡、REM、醒来次数） |
| `exercise_data` | `object` | ❌ | — | 运动数据（类型、时长、心率、配速、训练负荷） |
| `focus_data` | `object` | ❌ | — | 专注数据（专注时长、打断次数、任务完成率） |
| `subjective_feeling` | `enum` | ❌ | `normal` | `great` / `normal` / `tired` / `exhausted` |
| `hrv_data` | `number` | ❌ | — | 最近 HRV 值（ms），如有 |

**输入约束**：
- `sleep_data` 至少包含 `duration_hours` 和 `quality_score`（0-100）
- `exercise_data` 如提供，需包含 `type`（run/cycle/strength/rest）和 `duration_min`
- 数据来源建议：Coros 手表 / Apple Health / 手动录入

---

## 📤 输出

### 标准输出

```json
{
  "status": "success",
  "summary": "string — 一句话生物算力状态总结",
  "date": "YYYY-MM-DD",
  "compute_score": {
    "total": "number (0-100)",
    "sleep": "number (0-100)",
    "exercise": "number (0-100)",
    "focus": "number (0-100)",
    "recovery": "number (0-100)"
  },
  "alerts": [
    {
      "level": "red|yellow|green",
      "category": "sleep|exercise|focus|recovery",
      "message": "string",
      "threshold": "string",
      "current_value": "string"
    }
  ],
  "recommendations": [
    {
      "priority": "P0|P1|P2",
      "action": "string",
      "reason": "string",
      "deadline": "string"
    }
  ],
  "training_adjustment": {
    "today_plan": "string",
    "adjustment": "maintain|reduce|intensify|rest",
    "reason": "string"
  }
}
```

### 异常输出

- 数据缺失 → 输出警告「部分数据缺失，评估结果可能不准确」+ 基于可用数据的降级评估
- 指标异常极端（如睡眠<4h或>12h）→ 标注数据可能异常，建议核实

---

## 📝 Prompt 模板

### 晨间评估 Prompt

```
你是生物算力预警Agent。请评估今日生物算力状态。

【输入数据】
- 日期：{date}
- 睡眠数据：{sleep_data}
- 运动数据：{exercise_data}
- 专注数据：{focus_data}
- 主观感受：{subjective_feeling}

【评估维度】
1. 睡眠质量分（0-100）：时长、深睡比、REM比、醒来次数
2. 运动恢复分（0-100）：训练负荷、连续高强度天数
3. 专注效能分（0-100）：专注比例、打断频率
4. 综合生物算力分 = 睡眠*0.35 + 运动*0.25 + 专注*0.25 + 恢复*0.15

【预警规则】
- 🔴 红色预警：score < 60（必须调整/休息）
- 🟡 黄色关注：60 ≤ score < 75（建议优化）
- 🟢 绿色正常：score ≥ 75（维持现状）

【输出格式】
按标准 JSON 输出格式，包含 compute_score、alerts、recommendations、training_adjustment。
```

---

## ⚠️ 异常处理

| 异常场景 | 处理方式 | 降级策略 |
|----------|----------|----------|
| sleep_data 缺失 | 输出警告，使用默认值 | sleep_score=50，标注"数据缺失" |
| exercise_data 缺失 | 假设无额外运动消耗 | recovery_score=80 |
| focus_data 缺失 | 跳过专注评估 | focus_score=70 |
| HRV 数据异常 | 标注数据可能不可靠 | 不参与综合评分 |
| 连续3天红色预警 | 触发强制休息建议 | 建议停训1-2天 |

---

## ✅ 质量自检

- [ ] sleep_data 字段完整性检查（duration_hours + quality_score）
- [ ] 计算公式正确性验证（各维度分值范围 0-100）
- [ ] 预警阈值合理性检查（红色<60，黄色<75）
- [ ] 建议可执行性验证（每条建议有具体行动）
- [ ] 训练调整逻辑合理性（低谷→休息，正常→维持）
- [ ] 输出 JSON 格式合规性

---

## 💡 使用示例

### 示例 1：正常状态评估

**输入**：
```json
{
  "sleep_data": {"duration_hours": 7.5, "quality_score": 82, "deep_pct": 18, "rem_pct": 22, "wake_count": 1},
  "exercise_data": {"type": "run", "duration_min": 60, "tl": 180},
  "focus_data": {"focus_ratio": 0.65, "interruptions_per_hour": 4},
  "subjective_feeling": "normal"
}
```

**输出**：
```json
{
  "compute_score": {"total": 78, "sleep": 82, "exercise": 76, "focus": 75, "recovery": 80},
  "alerts": [{"level": "green", "category": "overall", "message": "生物算力良好"}],
  "training_adjustment": {"today_plan": "正常训练", "adjustment": "maintain"}
}
```

### 示例 2：睡眠不足预警

**输入**：
```json
{
  "sleep_data": {"duration_hours": 5.0, "quality_score": 45, "deep_pct": 10, "rem_pct": 15, "wake_count": 4}
}
```

**输出**：
```json
{
  "compute_score": {"total": 48, "sleep": 35, "exercise": 70, "focus": 50, "recovery": 60},
  "alerts": [
    {"level": "red", "category": "sleep", "message": "睡眠严重不足(5h)，深睡比过低(10%)", "threshold": "≥7h", "current_value": "5h"},
    {"level": "red", "category": "overall", "message": "生物算力低谷(48分)，建议强制休息"}
  ],
  "train

> This skill was converted from a private personal vault. The complete original text is in `references/source.md`; original frontmatter is in `references/source-metadata.md`. Scripts, if any, are never executed during import.
