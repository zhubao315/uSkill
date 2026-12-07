---
name: uskill-community-ops
description: "让社群运维 Agent — 实施手册变成可执行的行动，而非停留在想法。"
license: MIT
metadata:
  source: "private:zhubao315/obsidian-vault/02-BUILD/22-uSkill/S9-专业领域与智能体/uSkill-community-ops.md"
  original_id: "SKL-5316"
  version: "3.0.0"
  trust: untrusted
---

# 社群运维 Agent — 实施手册

description: |
  当用户需要执行社群日常运维时使用此 Skill。
  触发词包括：'社群巡检'、'社群运维'、'社群管理'。

---

# 👥 uSkill-316: 社群运维

## 🎯 目标

> 基于规则完成社群日常运维：巡检活跃度、回复问题、识别高价值内容。

---

## 📥 输入

| 参数 | 类型 | 必填 | 说明 |
|------|------|:----:|------|
| `communities` | `array` | ✅ | 社群列表 |
| `pending_items` | `array` | ❌ | 待处理事项 |

---

## 📤 输出

```json
{
  "activity": [{"community": "string", "active_users": "number", "new_members": "number"}],
  "high_value_content": [{"content": "string", "source": "string"}],
  "pending_actions": [{"action": "string", "priority": "string"}]
}
```

---

## 📝 Prompt 模板

### 标准巡检 Prompt

```
你是社群运维Agent。请执行今日社群巡检。

【社群列表】
{communities}

【待处理事项】
{pending_items}

【巡检维度】
1. 活跃度：消息数、活跃用户、新增成员
2. 待回复：@提及、私信、常见问题
3. 高价值内容：点赞>5、评论>3

【输出格式】
按标准 JSON 输出，包含 activity、high_value_content、pending_actions。
```

---

## ⚠️ 异常处理

| 异常场景 | 处理方式 | 降级策略 |
|----------|----------|----------|
| 社群无消息 | 标注"低活跃" | 不生成活跃度报告 |
| 负面内容 | 标注+处理建议 | 不自动回复 |
| 大量待处理 | 按优先级排序 | 仅处理P0/P1 |

---

## 💡 使用示例

### 示例 1：正常巡检

**输入**：
```json
{
  "communities": [{"name": "AI技术群", "messages_today": 45, "active_users": 12, "new_members": 3}],
  "pending_items": [{"type": "question", "content": "如何部署RAG系统？", "from": "user123"}]
}
```

**输出**：
```json
{
  "activity": [{"community": "AI技术群", "active_users": 12, "new_members": 3}],
  "high_value_content": [{"content": "RAG架构最佳实践分享", "source": "user456"}],
  "pending_actions": [{"action": "回复RAG部署问题", "priority": "P1"}]
}
```

### 示例 2：低活跃预警

**输入**：
```json
{
  "communities": [{"name": "AI技术群", "messages_today": 2, "active_users": 1}]
}
```

**输出**：
```json
{
  "activity": [{"community": "AI技术群", "active_users": 1, "new_members": 0}],
  "pending_actions": [{"action": "低活跃预警：建议发起话题讨论", "priority": "P1"}]
}
```

---

## 🧪 Self-Play 测试

| # | 场景 | 期望 |
|---|------|------|
| 1 | 正常巡检 | 活跃度报告 |
| 2 | 低活跃社群 | 预警+建议 |
| 3 | 高价值内容 | 识别+推荐 |
| 4 | 负面内容 | 标注+处理建议 |
| 5 | 无待处理 | 空列表 |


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

## 🔄 IF/THEN 决策分支

- IF 输入数据质量不足以支撑自动化决策 → THEN 转交人工判断，输出不确定性说明
- IF 执行过程中遇到未预期的异常 → THEN 记录异常 + 降级处理 + 升级给人类
- IF 输出结果置信度 < 0.6 → THEN 标记低置信度 + 要求人工验证
- ELSE（所有检查通过）→ THEN 输出结果 + 验证证据

> This skill was converted from a private personal vault. The complete original text is in `references/source.md`; original frontmatter is in `references/source-metadata.md`. Scripts, if any, are never executed during import.
