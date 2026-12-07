---
name: uskill-code-review
description: "让代码审查 Agent — 实施手册变成可执行的行动，而非停留在想法。"
license: MIT
metadata:
  source: "private:zhubao315/obsidian-vault/02-BUILD/22-uSkill/S9-专业领域与智能体/uSkill-code-review.md"
  original_id: "SKL-5312"
  version: "3.0.0"
  trust: untrusted
---

# 代码审查 Agent — 实施手册

description: |
  当用户需要审查代码质量时使用此 Skill。
  触发词包括：'代码审查'、'code review'、'代码检查'、'CR'。

---

# 🔍 uSkill-312: 代码审查

## 🎯 目标

> 基于 CONVENTIONS 审查代码规范、潜在bug、性能问题，输出结构化审查报告。

---

## 📥 输入

| 参数 | 类型 | 必填 | 说明 |
|------|------|:----:|------|
| `code` | `string` | ✅ | 待审查代码 |
| `language` | `string` | ❌ | 编程语言（自动检测） |
| `conventions` | `string` | ❌ | 审查规则文件路径 |

---

## 📤 输出

```json
{
  "score": "number (0-10)",
  "issues": [{"severity": "critical|major|minor", "line": "number", "description": "string", "suggestion": "string"}],
  "verdict": "approve|request_changes|needs_discussion"
}
```

---

## 📝 Prompt 模板

### 标准审查 Prompt

```
你是代码审查Agent。请审查以下代码。

【代码】
{code}

【编程语言】{language}

【审查规则】{conventions}

【审查维度】
1. 规范检查：命名、格式、注释
2. 缺陷检测：bug、安全漏洞、逻辑错误
3. 性能分析：复杂度、资源泄漏
4. 测试覆盖：测试用例完整性

【严重度分级】
- critical：安全漏洞、数据丢失风险
- major：逻辑错误、性能问题
- minor：规范不符、建议改进

【输出格式】
按标准 JSON 输出，包含 score、issues、verdict。
```

---

## ⚠️ 异常处理

| 异常场景 | 处理方式 | 降级策略 |
|----------|----------|----------|
| 代码过长(>500行) | 分段审查 | 每段独立评分后取平均 |
| 未知语言 | 通用规范检查 | 仅检查格式和注释 |
| 无法解析 | 输出"代码格式异常" | 跳过该文件 |

---

## 💡 使用示例

### 示例 1：优质代码

**输入**：
```python
def calculate_avg(numbers: list[float]) -> float:
    """计算列表平均值"""
    if not numbers:
        return 0.0
    return sum(numbers) / len(numbers)
```

**输出**：
```json
{
  "score": 9,
  "issues": [],
  "verdict": "approve"
}
```

### 示例 2：有安全漏洞

**输入**：
```python
def get_user(name):
    query = "SELECT * FROM users WHERE name = '" + name + "'"
    return db.execute(query)
```

**输出**：
```json
{
  "score": 3,
  "issues": [
    {"severity": "critical", "line": 2, "description": "SQL注入漏洞：直接拼接用户输入", "suggestion": "使用参数化查询"}
  ],
  "verdict": "request_changes"
}
```

---

## 🧪 Self-Play 测试

| # | 场景 | 期望 |
|---|------|------|
| 1 | 优质代码 | score≥8, approve |
| 2 | 有安全漏洞 | critical issue |
| 3 | 性能问题 | major issue |
| 4 | 代码过长 | 分段审查 |
| 5 | 未知语言 | 通用检查 |

---

*版本：v2.0 · 2026-06-29 升级*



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

## 关联

- [[uSkill]] — 技能总览


---


---

## 🔄 IF/THEN 决策分支

- IF 输入数据质量不足以支撑自动化决策 → THEN 转交人工判断，输出不确定性说明
- IF 执行过程中遇到未预期的异常 → THEN 记录异常 + 降级处理 + 升级给人类
- IF 输出结果置信度 < 0.6 → THEN 标记低置信度 + 要求人工验证
- ELSE（所有检查通过）→ THEN 输出结果 + 验证证据

> This skill was converted from a private personal vault. The complete original text is in `references/source.md`; original frontmatter is in `references/source-metadata.md`. Scripts, if any, are never executed during import.
