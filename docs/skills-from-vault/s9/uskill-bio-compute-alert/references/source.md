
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
  "training_adjustment": {"today_plan": "原定跑步", "adjustment": "rest", "reason": "睡眠不足，免疫力下降风险"}
}
```

### 示例 3：过训预警（边界场景）

**输入**：
```json
{
  "sleep_data": {"duration_hours": 7, "quality_score": 70},
  "exercise_data": {"type": "run", "duration_min": 90, "tl": 420}
}
```

**输出**：
```json
{
  "alerts": [
    {"level": "red", "category": "exercise", "message": "训练负荷过高(TL=420)，有过训风险", "threshold": "TL≤350", "current_value": "420"}
  ],
  "training_adjustment": {"adjustment": "rest", "reason": "高负荷后需恢复"}
}
```

---

## 🧪 Self-Play 测试

### 测试用例

| # | 场景 | 输入要点 | 期望输出 | 边界条件 |
|---|------|----------|----------|----------|
| 1 | 正常状态 | 睡7.5h+中等运动+正常专注 | 🟢 总分≥70，maintain | 无 |
| 2 | 睡眠不足 | 睡5h+深睡10% | 🔴 睡眠红色预警+建议休息 | 极端睡眠 |
| 3 | 连续过训 | TL>300连续2天 | 🔴 过训预警+强制休息 | 连续天数 |
| 4 | 数据缺失 | 仅提供睡眠数据 | 降级评估+警告 | 部分输入 |
| 5 | 全面低谷 | 睡5h+无运动+专注差 | 🔴 全维度红色+强制休息日 | 多维度叠加 |

### Critic 攻击

- "预警阈值是否太敏感？是否会频繁误报？"
- "建议是否足够具体？'早睡'不如'22:30前上床'可执行"
- "是否考虑了个体差异？不同人睡眠需求不同"

---

## 📊 版本记录

| 版本 | 日期 | 变更内容 | 验证结果 |
|------|------|----------|----------|
| v1.0 | 2026-06-17 | 初始 Prompt wrapper 版本 | — |
| v2.0 | 2026-06-29 | 升级为 Gen3 Schema：补齐 9 模块 | 待验证 |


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

*Agent可读性标记：search_keywords=[生物算力预警；睡眠监控；运动负荷；精力评估]；context_triggers=[健康管理；跑步训练；晨间习惯；疲劳预警]*


---


---

