---
name: uskill-value-drift-detect
description: "让价值偏离检测 Agent — 实施手册变成可执行的行动，而非停留在想法。"
license: MIT
metadata:
  source: "private:zhubao315/obsidian-vault/02-BUILD/22-uSkill/S9-专业领域与智能体/uSkill-value-drift-detect.md"
  original_id: "SKL-5313"
  version: "3.0.0"
  trust: untrusted
---

# 价值偏离检测 Agent — 实施手册

description: |
  当用户需要检测项目/商业动作与核心价值的偏离时使用此 Skill。
  触发词包括：'价值偏离'、'目标偏离'、'初心检查'、'对齐检查'。

---

# 🎯 uSkill-313: 价值偏离检测

## 🎯 目标

> 检测项目/商业动作与本体目标的偏离，确保行动始终对齐核心价值。

---

## 📥 输入

| 参数 | 类型 | 必填 | 说明 |
|------|------|:----:|------|
| `core_values` | `array` | ✅ | 核心价值/目标列表 |
| `recent_actions` | `array` | ✅ | 近期行动/决策列表 |

---

## 📤 输出

```json
{
  "aligned": [{"action": "string", "value": "string", "alignment": "strong|moderate|weak"}],
  "drifted": [{"action": "string", "value": "string", "drift_level": "high|medium|low", "suggestion": "string"}],
  "overall_alignment": "number (0-100%)"
}
```

---

## 📝 Prompt 模板

### 标准检测 Prompt

```
你是价值偏离检测Agent。请检测以下行动是否偏离核心价值。

【核心价值】
{core_values}

【近期行动】
{recent_actions}

【检测维度】
逐项对比每个行动是否对齐核心价值。

【偏离分级】
- high：直接违反核心价值
- medium：与核心价值不完全一致
- low：与核心价值无关联但不冲突

【输出格式】
按标准 JSON 输出，包含 aligned、drifted、overall_alignment。
```

---

## ⚠️ 异常处理

| 异常场景 | 处理方式 | 降级策略 |
|----------|----------|----------|
| 价值定义模糊 | 请求澄清 | 基于字面意思推断 |
| 行动信息不足 | 基于已有信息评估 | 标注"信息不完整" |
| 无偏离 | 输出"完全对齐" | 无需纠偏建议 |

---

## 💡 使用示例

### 示例 1：完全对齐

**输入**：
```json
{
  "core_values": ["用户至上", "长期主义"],
  "recent_actions": ["投入100万改进用户体验", "研发3年期新产品"]
}
```

**输出**：
```json
{
  "aligned": [
    {"action": "投入100万改进用户体验", "value": "用户至上", "alignment": "strong"},
    {"action": "研发3年期新产品", "value": "长期主义", "alignment": "strong"}
  ],
  "drifted": [],
  "overall_alignment": 100
}
```

### 示例 2：存在偏离

**输入**：
```json
{
  "core_values": ["用户至上", "长期主义"],
  "recent_actions": ["砍掉不盈利产品线", "裁员20%", "推出低价竞争策略"]
}
```

**输出**：
```json
{
  "drifted": [
    {"action": "裁员20%", "value": "用户至上", "drift_level": "medium", "suggestion": "评估裁员对用户服务质量的影响"},
    {"action": "推出低价竞争策略", "value": "长期主义", "drift_level": "low", "suggestion": "评估低价策略是否损害品牌长期价值"}
  ],
  "overall_alignment": 50
}
```

---

## 🧪 Self-Play 测试

| # | 场景 | 期望 |
|---|------|------|
| 1 | 完全对齐 | 100%对齐 |
| 2 | 轻微偏离 | low drift |
| 3 | 严重偏离 | high drift+纠偏 |
| 4 | 价值模糊 | 请求澄清 |
| 5 | 行动不足 | 降级评估 |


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
