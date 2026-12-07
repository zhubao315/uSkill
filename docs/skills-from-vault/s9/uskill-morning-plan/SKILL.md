---
name: uskill-morning-plan
description: "让晨间计划生成 Agent — 实施手册变成可执行的行动，而非停留在想法。"
license: MIT
metadata:
  source: "private:zhubao315/obsidian-vault/02-BUILD/22-uSkill/S9-专业领域与智能体/uSkill-morning-plan.md"
  original_id: "SKL-5310"
  version: "3.0.0"
  trust: untrusted
---

# 晨间计划生成 Agent — 实施手册

description: |
  当用户需要生成每日计划时使用此 Skill。
  触发词包括：'晨间计划'、'今日计划'、'今天干什么'、'安排今天'。

---

# 🌅 uSkill-310: 晨间计划生成

## 🎯 目标

> 每日 06:30 自动生成当日三件事 + 日程安排，确保每天聚焦最重要的事。

**适用场景**：每日晨间计划制定、工作日安排、任务优先级排序。

---

## 📥 输入

| 参数 | 类型 | 必填 | 说明 |
|------|------|:----:|------|
| `yesterday_review` | `object` | ❌ | 昨日复盘数据 |
| `weekly_goals` | `array` | ✅ | 本周目标列表 |
| `fixed_items` | `array` | ❌ | 固定事项（会议等） |

---

## 📤 输出

```json
{
  "top_3": [{"task": "string", "priority": "P0|P1|P2", "est_min": "number"}],
  "schedule": [{"time": "string", "task": "string", "duration_min": "number"}],
  "notes": ["string"]
}
```

---

## 📝 Prompt 模板

### 标准生成 Prompt

```
你是晨间计划Agent。请生成今日计划。

【昨日复盘】{yesterday_review}
【本周目标】{weekly_goals}
【固定事项】{fixed_items}

【计划规则】
1. 从本周目标提取今日最重要的3件事
2. P0：最重要的事（必须完成）
3. P1：第二重要（尽量完成）
4. P2：第三重要（有空再做）
5. 高精力时段（上午）→ P0任务
6. 低精力时段（下午）→ P1/P2任务

【输出格式】
按标准 JSON 输出，包含 top_3、schedule、notes。
```

---

## ⚠️ 异常处理

| 异常场景 | 处理方式 | 降级策略 |
|----------|----------|----------|
| 本周目标缺失 | 基于昨日复盘推断 | 输出通用计划 |
| 固定事项过多(>50%时间) | P2任务延后 | 标注"时间紧张" |
| 昨日P0未完成 | 今日优先处理 | 标注"继承任务" |

---

## 💡 使用示例

### 示例 1：正常计划生成

**输入**：
```json
{
  "weekly_goals": ["完成OKR复盘", "跑步3次", "阅读1本书"],
  "fixed_items": [{"time": "10:00", "task": "团队周会", "duration_min": 60}],
  "yesterday_review": {"completed": ["跑步"], "missed": ["OKR复盘"]}
}
```

**输出**：
```json
{
  "top_3": [
    {"task": "完成OKR复盘", "priority": "P0", "est_min": 60},
    {"task": "跑步13km", "priority": "P1", "est_min": 70},
    {"task": "阅读30页", "priority": "P2", "est_min": 30}
  ],
  "schedule": [
    {"time": "09:00", "task": "完成OKR复盘", "duration_min": 60},
    {"time": "10:00", "task": "团队周会", "duration_min": 60},
    {"time": "14:00", "task": "跑步13km", "duration_min": 70},
    {"time": "16:00", "task": "阅读30页", "duration_min": 30}
  ],
  "notes": ["昨日OKR复盘未完成，今日优先处理"]
}
```

### 示例 2：时间紧张场景（边界）

**输入**：
```json
{
  "weekly_goals": ["交付项目A", "准备演讲"],
  "fixed_items": [
    {"time": "09:00", "task": "客户会议", "duration_min": 120},
    {"time": "14:00", "task": "项目评审", "duration_min": 180}
  ]
}
```

**输出**：
```json
{
  "notes": ["今日固定事项占70%时间，P2任务可能需延后"]
}
```

---

## 🧪 Self-Play 测试

| # | 场景 | 期望 |
|---|------|------|
| 1 | 正常输入 | 3件事+日程 |
| 2 | 目标缺失 | 推断+警告 |
| 3 | 固定事项多 | 调整P2 |
| 4 | 昨日未完成 | 优先处理 |
| 5 | 精力低 | 减负建议 |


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

*版本：v2.0 · 2026-06-29 升级*


---


---

> This skill was converted from a private personal vault. The complete original text is in `references/source.md`; original frontmatter is in `references/source-metadata.md`. Scripts, if any, are never executed during import.
