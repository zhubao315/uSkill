
⚙️ AI-Co 运行配置块
触发场景: 用户说'第一性原理'、'本质思考'、'根本原因'、'底层逻辑'、'假设拆解'
复用率预估: 高
一键调用: |
  拆解假设→识别基本事实→重构认知→创新方案
输入Schema: problem_or_claim: string, domain: string?, current_approach: string?, depth_level: surface|standard|deep, goal: string?, known_facts: list?, output_format: summary|standard|full
输出Schema: original_claim, assumption_decomposition[], foundational_facts[], reconstructed_reasoning[], novel_insights[], reconstructed_approach, thinking_models_applied[]
AI可执行度: 100%

# 🎯 目标

运用第一性原理思维方法，从基本事实和不可进一步分解的前提出发进行推理，拆解隐含假设，重构对问题的认知框架，为创新思考、问题根因分析、技术方案评估和商业模型设计提供根本性的洞察。

**核心价值**：打破类比思维的限制，从物理现实和基本逻辑出发发现真正创新的可能性。

**适用场景**：颠覆式创新构思、技术路线根本性评估、商业模型底层逻辑验证、复杂问题的根因分析。

---

## 📥 输入

## 参数表格

| 参数 | 类型 | 必填 | 默认值 | 说明 |
|------|------|------|--------|------|
| `problem_or_claim` | string | 是 | - | 需要分析的问题、观点或"常识性"论断 |
| `domain` | string | 否 | "" | 所属领域（技术/商业/社会/个人） |
| `current_approach` | string | 否 | "" | 当前主流做法或已有方案 |
| `depth_level` | enum | 否 | "standard" | 分析深度：surface / standard / deep |
| `goal` | string | 否 | "" | 用户期望达成的目标或解决的问题 |
| `known_facts` | list | 否 | [] | 已知的基本事实或约束条件 |
| `output_format` | enum | 否 | "full" | 输出详细度：summary / standard / full |

## 输入约束

- `problem_or_claim` 必须是可以被质疑和拆解的具体论断或问题
- `depth_level` = deep 时，要求提供 `known_facts` 至少 3 条
- `current_approach` 为空时，系统将先识别主流做法再进行拆解
- 不支持纯主观偏好类问题（如"什么是最好的颜色"）

---

## 📤 输出

## 标准输出 JSON Schema

```json
{
  "type": "object",
  "properties": {
    "original_claim": {"type": "string"},
    "assumption_decomposition": {
      "type": "array",
      "items": {
        "type": "object",
        "properties": {
          "assumption": {"type": "string"},
          "category": {"type": "string", "enum": ["explicit", "implicit", "unconscious"]},
          "validity": {"type": "string", "enum": ["valid", "questionable", "invalid"]},
          "evidence_for": {"type": "array", "items": {"type": "string"}},
          "evidence_against": {"type": "array", "items": {"type": "string"}},
          "impact_if_wrong": {"type": "string"}
        }
      }
    },
    "foundational_facts": {
      "type": "array",
      "items": {
        "type": "object",
        "properties": {
          "fact": {"type": "string"},
          "source": {"type": "string"},
          "certainty": {"type": "string", "enum": ["certain", "high", "medium", "low"]},
          "testable": {"type": "boolean"}
        }
      }
    },
    "reconstructed_reasoning": {
      "type": "array",
      "items": {
        "type": "object",
        "properties": {
          "step": {"type": "number"},
          "premise": {"type": "string"},
          "inference": {"type": "string"},
          "conclusion": {"type": "string"},
          "gap_check": {"type": "boolean"}
        }
      }
    },
    "novel_insights": {
      "type": "array",
      "items": {
        "type": "object",
        "properties": {
          "insight": {"type": "string"},
          "basis": {"type": "string"},
          "implications": {"type": "array", "items": {"type": "string"}},
          "feasibility": {"type": "string", "enum": ["high", "medium", "low"]}
        }
      }
    },
    "reconstructed_approach": {
      "type": "object",
      "properties": {
        "description": {"type": "string"},
        "key_principles": {"type": "array", "items": {"type": "string"}},
        "advantages_over_current": {"type": "array", "items": {"type": "string"}},
        "challenges": {"type": "array", "items": {"type": "string"}},
        "validation_needed": {"type": "array", "items": {"type": "string"}}
      }
    },
    "thinking_models_applied": {"type": "array", "items": {"type": "string"}}
  }
}
```

## 异常输出 JSON Schema

```json
{
  "type": "object",
  "properties": {
    "error": {"type": "string"},
    "error_code": {"type": "string"},
    "suggestion": {"type": "string"},
    "partial_result": {"type": "object"}
  }
}
```

---

## 📋 执行步骤

## Step 1: 问题澄清与边界界定

**输入**：`problem_or_claim` + `domain`

**动作**：
1. 精确复述用户的问题或论断
2. 界定问题的领域范围
3. 识别当前主流做法（若 `current_approach` 为空）
4. 明确分析的目标和约束

**输出**：问题定义文档

**检查点**：问题是否可被拆解？是否涉及事实判断而非纯价值判断？

**IF** `problem_or_claim` 是纯主观偏好 → **THEN** 返回提示：第一性原理适用于事实和逻辑问题，建议换用价值判断框架
**IF** `domain` 未指定 → **THEN** 从问题描述中推断领域，标注"领域推断"供用户确认
**ELSE** 进入 Step 2

---

## Step 2: 假设识别与分类

**输入**：问题定义

**动作**：
1. 列出所有隐含的假设（explicit / implicit / unconscious）
2. 对每个假设进行分类
3. 初步评估假设的有效性

**输出**：假设清单 + 分类表

**检查点**：
- 是否识别出"无人质疑"的隐含假设？
- 假设分类是否准确？
- 是否遗漏了关于时间、空间、资源的隐含假设？

**IF** 假设数量 < 3 → **THEN** 可能拆解不够深入，提示用户增加分析深度或补充背景信息
**IF** 发现 unconscious 类假设 → **THEN** 特别标注，这些通常是创新的最大障碍
**ELSE** 进入 Step 3

---

## Step 3: 基本事实提取

**输入**：假设清单 + `known_facts`

**动作**：
1. 从假设中区分出"事实"和"推断"
2. 补充已知的基本事实（用户提供 + 领域常识）
3. 评估每个事实的确定性和可测试性
4. 确定不可再分的基本前提

**输出**：基本事实清单

**检查点**：
- 每个"事实"是否真的不可再分？
- 是否区分了物理事实和社会建构？
- 事实的来源是否可靠？

**IF** 无法确定某些"事实"的可靠性 → **THEN** 标注为"待验证事实"，提供验证方法建议
**IF** `known_facts` 与领域常识冲突 → **THEN** 标注冲突，要求用户澄清
**ELSE** 进入 Step 4

---

## Step 4: 假设拆解与验证

**输入**：假设清单 + 基本事实

**动作**：
1. 用基本事实逐一检验每个假设
2. 对可测试的假设设计验证方法
3. 对不可测试的假设评估其逻辑一致性
4. 标注假设的有效性等级

**输出**：假设验证报告

**检查点**：
- 拆解是否到达"不可再分"的层级？
- 验证方法是否可操作？
- 是否发现了被广泛接受但实际无效的假设？

**IF** `depth_level` = deep → **THEN** 对每个假设进行三层追问（为什么→为什么→为什么）
**IF** 发现核心假设无效 → **THEN** 这是重大发现，特别标注并展开分析其影响
**ELSE** 进入 Step 5

---

## Step 5: 推理链条重构

**输入**：基本事实 + 验证后的假设

**动作**：
1. 从基本事实出发，逐层构建推理链条
2. 每一步标注前提、推理过程和结论
3. 检查每一步的逻辑间隙（gap_check）
4. 确保推理链条完整且无跳跃

**输出**：重构推理链条

**检查点**：
- 每一步推理是否都有充分的前提支撑？
- 是否存在逻辑跳跃或循环论证？
- 推理链条是否可被独立验证？

**IF** 推理链条出现断裂 → **THEN** 补充缺失的中间步骤，或标注"需要额外前提"
**IF** 推理得出与常识相反的结论 → **THEN** 回溯检查，确认不是推理错误而是真实洞察
**ELSE** 进入 Step 6

---

## Step 6: 洞察生成与方案重构

**输入**：重构推理链条 + 拆解后的假设

**动作**：
1. 识别推理链条带来的新洞察
2. 基于新洞察重构解决方案或理解框架
3. 评估重构方案的优势和挑战
4. 确定需要进一步验证的领域

**输出**：新洞察清单 + 重构方案

**检查点**：
- 洞察是否真正源于基本事实推理？
- 重构方案是否具有可操作性？
- 是否遗漏了重要的约束条件？

**IF** 重构方案过于理想化 → **THEN** 标注实施挑战，提供分阶段落地建议
**IF** 洞察与 `goal` 不相关 → **THEN** 过滤不相关洞察，聚焦于目标导向的分析
**ELSE** 进入 Step 7

---

## Step 7: 综合输出与文档化

**输入**：所有分析结果

**动作**：
1. 汇总假设拆解、基本事实、推理链条和重构方案
2. 生成结构化 JSON 输出
3. 标注 `thinking_models_applied`

**输出**：完整分析报告

**检查点**：
- 输出是否符合 JSON Schema？
- 推理链条是否可追溯？
- 是否标注了所有不确定性？

**IF** 输出不完整 → **THEN** 补充缺失部分
**ELSE** 输出最终结果

---

## ⚠️ 边界约束

## 硬性约束

| # | 约束 | 说明 |
|---|------|------|
| 1 | 不替代领域专业知识 | 第一性原理提供思维框架，不替代具体领域的事实判断 |
| 2 | 不保证创新一定可行 | 从基本事实出发可能得出理论上正确但实践中不可行的方案 |
| 3 | 不适用于纯价值判断 | "什么是好的"属于价值范畴，不是第一性原理的适用领域 |
| 4 | 不做概率预测 | 第一性原理分析定性可能性，不预测具体概率 |
| 5 | 不忽视类比思维的价值 | 拆解假设不等于否定所有类比，只质疑不合理的类比 |

## 软性约束

- 优先选择可测试的事实作为基本前提
- 推理链条应尽可能简洁
- 重构方案应考虑现实约束

## 人工兜底点

- 基本事实的选择需要领域专家确认
- 假设的有效性评估需要实证数据支持
- 重构方案的可行性需要实践验证

---

## ⚠️ 异常处理

## 异常表格

| 异常代码 | 触发条件 | 处理方式 | 严重级别 |
|----------|----------|----------|----------|
| ERR-SUBJECTIVE | 问题属于纯主观价值判断 | 返回提示，建议换用价值判断框架 | high |
| ERR-NO-FACTS | 无法确定任何基本事实 | 标注为"假设性分析"，所有推理标记为待验证 | high |
| ERR-CIRCULAR | 推理出现循环论证 | 回溯定位循环起点，重新选择前提 | high |
| ERR-DEEP-INSUFFICIENT | deep 模式下假设拆解不够深入 | 补充追问链，标注"可能仍有未拆解假设" | medium |
| ERR-CONFLICT | 用户提供的事实与领域常识冲突 | 标注冲突点，要求用户澄清 | medium |
| WARN-UNVERIFIABLE | 关键事实无法验证 | 标注为"逻辑前提"，提供可能的验证路径 | low |
| WARN-IDEALIZED | 重构方案过于理想化 | 标注实施挑战，建议增加约束条件 | low |

## 降级策略

1. **事实不足降级**：标注所有推理为"基于假设的推理"，降低置信度
2. **深度不足降级**：仅完成表面假设拆解，建议用户后续深入
3. **领域未知降级**：使用通用推理框架，标注领域知识缺口

---

## ✅ 校验验收规则

## 格式校验

- [ ] 输出为有效 JSON 格式
- [ ] 所有必填字段均已填充
- [ ] 数组类型字段至少包含 1 个元素
- [ ] 枚举值在规定范围内

## 内容校验

- [ ] 假设拆解至少包含 3 个隐含假设
- [ ] 基本事实清单至少包含 2 个可测试事实
- [ ] 推理链条每一步都标注了 gap_check
- [ ] 重构方案包含优势和挑战分析
- [ ] 新洞察可追溯到基本事实

## 合规校验

- [ ] 不包含纯价值判断
- [ ] 推理链条无逻辑跳跃
- [ ] 标注了所有不确定性和假设
- [ ] 建议中包含验证需求

## OVP 验证信号

- 推理链条可验证性：每个结论可追溯到基本事实
- 假设拆解深度：至少识别出 1 个"unconscious"类假设
- 重构方案与基本事实的逻辑一致性

---

## 🔄 迭代触发条件

## Self-Play 触发

- 每次执行后自动触发 10 组 Self-Play 测试
- 测试覆盖：技术问题、商业问题、社会问题、个人决策
- critic 攻击重点：假设遗漏、逻辑跳跃、事实误判

## 版本升级触发

- 当连续 3 次 Self-Play 发现同一类逻辑错误 → 触发版本升级
- 当用户反馈推理链条不完整 → 触发版本升级
- 当新增领域需要特殊基本事实库 → 触发版本升级

## 废弃触发

- 当有更好的根本性思考方法论出现 → 标记为 deprecated
- 连续 6 个月未被使用 → 标记为 deprecated

---

## 📝 自检清单

- [ ] 问题是否清晰界定且可被拆解？
- [ ] 是否识别出至少 1 个"unconscious"类假设？
- [ ] 基本事实是否确实不可再分？
- [ ] 推理链条是否有逻辑跳跃？
- [ ] 每个结论是否可追溯到基本事实？
- [ ] 重构方案是否具有可操作性？
- [ ] 是否标注了所有不确定性和待验证项？
- [ ] 输出是否符合 JSON Schema？
- [ ] 是否避免了纯价值判断？
- [ ] 是否识别了隐含的时间和资源假设？

---

## 🔗 关联文档

- [[批判性思维]] — 第一性原理需要批判性思维来验证假设
- [[生态系统思维]] — 系统分析提供问题的整体框架，第一性原理提供深度
- [[概率思维]] — 评估假设有效性需要概率思维
- [[决策推理-Schema]] — 分析结果输入决策框架
- [[元认知-Schema]] — 识别自身思维中的隐含假设
- [[uSkill-agent-认知偏差对抗协议]] — 对抗类比思维和权威偏差
- [[冗余]] — 从第一性原理推导何处必须冗余
- [[∑ 临界：相变的统一模型]] — 从底层约束推演临界点

---

## 📝 变更日志

| 版本 | 日期 | 变更内容 |
|------|------|----------|
| 1.0.0 | 2026-06-23 | 初始版本，包含完整的第一性原理分析框架 |


---


---


---

## 🔄 IF/THEN 决策分支

- IF 输入数据质量不足以支撑自动化决策 → THEN 转交人工判断，输出不确定性说明
- IF 执行过程中遇到未预期的异常 → THEN 记录异常 + 降级处理 + 升级给人类
- IF 输出结果置信度 < 0.6 → THEN 标记低置信度 + 要求人工验证
- ELSE（所有检查通过）→ THEN 输出结果 + 验证证据

