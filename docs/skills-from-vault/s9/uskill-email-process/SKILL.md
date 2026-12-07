---
name: uskill-email-process
description: "让邮件处理 Agent — 实施手册变成可执行的行动，而非停留在想法。"
license: MIT
metadata:
  source: "private:zhubao315/obsidian-vault/02-BUILD/22-uSkill/S9-专业领域与智能体/uSkill-email-process.md"
  original_id: "SKL-5311"
  version: "3.0.0"
  trust: untrusted
---

# 邮件处理 Agent — 实施手册

description: |
  当用户需要分类处理邮件时使用此 Skill。
  触发词包括：'邮件处理'、'邮件分类'、'收件箱整理'。

---

# 📧 uSkill-311: 邮件处理

## 🎯 目标

> 基于规则分类处理邮件，提升处理效率，确保重要邮件不遗漏。

---

## 📥 输入

| 参数 | 类型 | 必填 | 说明 |
|------|------|:----:|------|
| `emails` | `array` | ✅ | 邮件列表（发件人、主题、内容摘要） |
| `rules` | `array` | ❌ | 自定义处理规则 |

---

## 📤 输出

```json
{
  "summary": "string",
  "classified": [{"email": "string", "level": "P0|P1|P2|P3", "action": "string"}],
  "manual_required": [{"email": "string", "reason": "string"}]
}
```

---

## 📝 Prompt 模板

### 标准处理 Prompt

```
你是邮件处理Agent。请分类处理以下邮件。

【邮件列表】
{emails}

【处理规则】
{rules}

【分类标准】
- P0（紧急）：客户投诉、系统故障、法律通知 → 立即处理
- P1（重要）：上级指令、项目更新、会议邀请 → 今日处理
- P2（普通）：内部通知、周报提醒、日常沟通 → 本周处理
- P3（可忽略）：订阅邮件、广告、群发通知 → 可忽略

【红线规则】
- 不得自动发送任何回复
- 法律/合同类邮件必须人工处理
- 涉密邮件不得在报告中展示原文

【输出格式】
按标准 JSON 输出，包含 classified 和 manual_required。
```

---

## ⚠️ 异常处理

| 异常场景 | 处理方式 | 降级策略 |
|----------|----------|----------|
| 邮件内容不完整 | 基于主题和发件人推断 | 标注"内容待确认" |
| 规则冲突 | 取更高优先级 | 标注冲突规则 |
| 大量邮件(>50封) | 分批处理 | 先处理P0/P1 |
| 未知发件人 | 标注为P2 | 建议人工确认 |

---

## 💡 使用示例

### 示例 1：正常分类

**输入**：
```json
{
  "emails": [
    {"from": "client@company.com", "subject": "项目交付延迟投诉", "summary": "客户对延期不满"},
    {"from": "manager@company.com", "subject": "周报提醒", "summary": "请提交本周周报"},
    {"from": "newsletter@tech.com", "subject": "本周技术精选", "summary": "技术文章合集"}
  ]
}
```

**输出**：
```json
{
  "classified": [
    {"email": "项目交付延迟投诉", "level": "P0", "action": "立即回复客户+电话确认"},
    {"email": "周报提醒", "level": "P1", "action": "今日下班前提交"},
    {"email": "本周技术精选", "level": "P3", "action": "可忽略"}
  ],
  "manual_required": [{"email": "项目交付延迟投诉", "reason": "客户投诉需人工回复"}]
}
```

### 示例 2：法律邮件（边界场景）

**输入**：
```json
{
  "emails": [
    {"from": "legal@partner.com", "subject": "合同续签通知", "summary": "合同到期需续签"}
  ]
}
```

**输出**：
```json
{
  "classified": [{"email": "合同续签通知", "level": "P0", "action": "必须人工处理"}],
  "manual_required": [{"email": "合同续签通知", "reason": "法律/合同类，必须人工处理"}]
}
```

---

## 🧪 Self-Play 测试

| # | 场景 | 期望 |
|---|------|------|
| 1 | 正常分类 | P0-P3分级 |
| 2 | 法律邮件 | 标注人工处理 |
| 3 | 紧急+重要 | P0优先 |
| 4 | 内容模糊 | 推断+警告 |
| 5 | 大量邮件 | 批量分类 |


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
