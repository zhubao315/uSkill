
# 🎯 目标

运用逆向工程思维方法论，从可观测的结果出发，反向推导原因、机制和因果链条，为问题诊断、竞品分析、系统理解和根因分析提供结构化的逆向推理框架。

**核心价值**：将"结果"转化为"可复制的知识"，从成功中学习、从失败中避免。

**适用场景**：产品竞品分析、技术故障诊断、成功案例研究、系统行为逆向分析、市场现象归因。

---

## 📥 输入

## 参数表格

| 参数 | 类型 | 必填 | 默认值 | 说明 |
|------|------|------|--------|------|
| `observed_result` | string | 是 | - | 需要逆向分析的可观测结果 |
| `result_type` | enum | 否 | "unknown" | 结果类型：success / failure / neutral / unknown |
| `available_evidence` | list | 否 | [] | 可获取的证据和数据 |
| `analysis_depth` | enum | 否 | "standard" | 分析深度：surface / standard / deep |
| `context` | string | 否 | "" | 结果发生的背景信息 |
| `comparison_targets` | list | 否 | [] | 需要对比的案例（可选） |
| `output_format` | enum | 否 | "full" | 输出详细度：summary / standard / full |

## 输入约束

- `observed_result` 必须是具体的、可观测的结果描述
- `available_evidence` 至少包含 1 条证据或数据点
- `analysis_depth` = deep 时，要求提供 `available_evidence` 至少 3 条
- 不支持纯假设性的结果分析

---

## 📤 输出

## 标准输出 JSON Schema

```json
{
  "type": "object",
  "properties": {
    "result_analysis": {
      "type": "object",
      "properties": {
        "result": {"type": "string"},
        "type": {"type": "string"},
        "observable_indicators": {"type": "array", "items": {"type": "string"}},
        "anomalies": {"type": "array", "items": {"type": "string"}},
        "baseline_comparison": {"type": "string"}
      }
    },
    "reverse_causal_chain": {
      "type": "array",
      "items": {
        "type": "object",
        "properties": {
          "step": {"type": "number"},
          "effect": {"type": "string"},
          "cause": {"type": "string"},
          "mechanism": {"type": "string"},
          "evidence": {"type": "array", "items": {"type": "string"}},
          "confidence": {"type": "string", "enum": ["high", "medium", "low"]},
          "alternative_explanations": {"type": "array", "items": {"type": "string"}}
        }
      }
    },
    "root_cause_analysis": {
      "type": "object",
      "properties": {
        "primary_cause": {"type": "string"},
        "contributing_causes": {"type": "array", "items": {"type": "string"}},
        "enabling_factors": {"type": "array", "items": {"type": "string"}},
        "root_cause_confidence": {"type": "string", "enum": ["high", "medium", "low"]},
        "five_whys_log": {
          "type": "array",
          "items": {
            "type": "object",
            "properties": {
              "level": {"type": "number"},
              "question": {"type": "string"},
              "answer": {"type": "string"}
            }
          }
        }
      }
    },
    "mechanism_decomposition": {
      "type": "array",
      "items": {
        "type": "object",
        "properties": {
          "component": {"type": "string"},
          "function": {"type": "string"},
          "interaction": {"type": "string"},
          "criticality": {"type": "string", "enum": ["critical", "important", "supportive"]}
        }
      }
    },
    "competitive_analysis": {
      "type": "object",
      "properties": {
        "target": {"type": "string"},
        "success_factors": {"type": "array", "items": {"type": "string"}},
        "differentiation": {"type": "array", "items": {"type": "string"}},
        "replicability": {"type": "string", "enum": ["high", "medium", "low"]},
        "lessons_learned": {"type": "array", "items": {"type": "string"}}
      }
    },
    "diagnostic_recommendations": {
      "type": "array",
      "items": {
        "type": "object",
        "properties": {
          "finding": {"type": "string"},
          "recommendation": {"type": "string"},
          "priority": {"type": "string", "enum": ["high", "medium", "low"]},
          "implementation_effort": {"type": "string", "enum": ["low", "medium", "high"]}
        }
      }
    },
    "knowledge_extracted": {
      "type": "array",
      "items": {
        "type": "object",
        "properties": {
          "principle": {"type": "string"},
          "applicability": {"type": "string"},
          "transferability": {"type": "string", "enum": ["high", "medium", "low"]}
        }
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

## Step 1: 结果观测与描述

**输入**：`observed_result` + `context` + `available_evidence`

**动作**：
1. 精确描述观测到的结果
2. 列出所有可观测的指标和异常
3. 与基线或预期进行对比
4. 确定结果的类型（success / failure / neutral）

**输出**：结果描述文档

**检查点**：
- 结果描述是否客观、具体？
- 是否区分了事实和推断？
- 异常点是否被识别？

**IF** `result_type` = unknown → **THEN** 先分类结果类型，再进行分析
**IF** `available_evidence` 不足 → **THEN** 标注"信息有限"，建议补充证据
**ELSE** 进入 Step 2

---

## Step 2: 逆向因果链构建

**输入**：结果描述

**动作**：
1. 从结果出发，逐层追问"这导致了什么？"
2. 反向构建因果链条
3. 为每个因果环节寻找证据支持
4. 标注每个环节的置信度和替代解释

**输出**：逆向因果链

**检查点**：
- 因果链是否完整（从结果追溯到根因）？
- 每个环节是否有证据支持？
- 是否考虑了替代解释？

**IF** 因果链断裂 → **THEN** 标注为"待验证环节"，提供可能的补充路径
**IF** 多个根因并存 → **THEN** 识别主因和次因，评估相对贡献
**ELSE** 进入 Step 3

---

## Step 3: 根因分析（5 Whys）

**输入**：逆向因果链

**动作**：
1. 对每个关键因果环节应用 5 Whys 追问
2. 追问至少 3 层，直到达到可行动的根因
3. 识别主因、贡献因素和使能因素
4. 评估根因分析的置信度

**输出**：根因分析报告

**检查点**：
- 5 Whys 追问是否到达真正根因？
- 根因是否可行动？
- 是否区分了不同类型的因果因素？

**IF** 5 Whys 追问超过 5 层 → **THEN** 标注为"深层根因"，可能需要系统性解决
**IF** 根因不可行动 → **THEN** 回溯到可行动的上层原因
**ELSE** 进入 Step 4

---

## Step 4: 机制分解

**输入**：根因分析

**动作**：
1. 分解结果背后的机制和组件
2. 识别每个组件的功能和交互
3. 评估每个组件的关键性
4. 识别关键路径和瓶颈

**输出**：机制分解表

**检查点**：
- 机制分解是否深入到组件层面？
- 组件间交互是否明确？
- 关键性评估是否合理？

**IF** 机制过于复杂 → **THEN** 分层分解，标注不同层级
**IF** 信息不足以深入分解 → **THEN** 标注"黑箱组件"，提供推测
**ELSE** 进入 Step 5

---

## Step 5: 竞品/案例对比分析

**输入**：机制分解 + `comparison_targets`

**动作**：
1. 如果有 `comparison_targets`，进行对比分析
2. 识别成功/失败的关键差异因素
3. 评估因素的可复制性
4. 提取可迁移的知识和原则

**输出**：竞品分析报告

**检查点**：
- 对比是否公平（控制变量）？
- 是否识别了真正差异因素？
- 可复制性评估是否合理？

**IF** `comparison_targets` 为空 → **THEN** 跳过对比，直接提取知识
**IF** 差异因素难以归因 → **THEN** 标注为"可能因素"，提供多角度分析
**ELSE** 进入 Step 6

---

## Step 6: 诊断建议生成

**输入**：根因分析 + 机制分解 + 竞品分析

**动作**：
1. 基于根因分析生成诊断建议
2. 按优先级排序建议
3. 评估每个建议的实施难度
4. 设计验证方法

**输出**：诊断建议清单

**检查点**：
- 建议是否直接针对根因？
- 优先级排序是否合理？
- 实施难度评估是否准确？

**IF** 建议与根因不对应 → **THEN** 重新审视根因分析
**IF** 所有建议实施难度高 → **THEN** 寻找更简单的切入点
**ELSE** 进入 Step 7

---

## Step 7: 综合输出与文档化

**输入**：所有分析结果

**动作**：
1. 汇总结果分析、因果链、根因、机制分解和建议
2. 提取可迁移的知识原则
3. 生成结构化 JSON 输出
4. 标注 `thinking_models_applied`

**输出**：完整分析报告

**检查点**：
- 输出是否符合 JSON Schema？
- 因果链是否完整？
- 建议是否可操作？

**IF** 输出不完整 → **THEN** 补充缺失部分
**ELSE** 输出最终结果

---

## ⚠️ 边界约束

## 硬性约束

| # | 约束 | 说明 |
|---|------|------|
| 1 | 不做无证据推断 | 每个因果环节必须有证据或标注为"待验证" |
| 2 | 不忽略替代解释 | 每个根因必须提供替代解释 |
| 3 | 不假设单一根因 | 可能存在多个并行的根因 |
| 4 | 不替代领域专业知识 | 机制分解需要领域知识验证 |
| 5 | 不做因果倒置 | 逆向推导不等于反向因果 |

## 软性约束

- 优先分析最可能的因果路径
- 置信度评估应保守
- 建议应直接针对根因

## 人工兜底点

- 根因分析需要领域专家验证
- 机制分解需要技术细节补充
- 竞品分析需要数据来源验证

---

## ⚠️ 异常处理

## 异常表格

| 异常代码 | 触发条件 | 处理方式 | 严重级别 |
|----------|----------|----------|----------|
| ERR-RESULT-VAGUE | 结果描述过于模糊 | 返回引导性问题，要求具体化 | high |
| ERR-NO-EVIDENCE | 无任何证据支持分析 | 标注为"纯推测分析"，降低置信度 | high |
| ERR-CAUSAL-LOOP | 因果链出现循环 | 标注循环点，重新构建因果链 | medium |
| ERR-ROOT-UNREACHABLE | 5 Whys 无法到达可行动根因 | 标注为"系统性根因"，建议系统级干预 | medium |
| WARN-ALTERNATIVE-STRONG | 替代解释与主因竞争 | 标注为"竞争性假设"，建议进一步验证 | medium |
| WARN-MECHANISM-BLACKBOX | 关键机制无法分解 | 标注为"黑箱"，提供推测性分析 | low |
| WARN-REPLICATION-LOW | 关键因素可复制性低 | 标注为"难以迁移"，建议寻找替代方案 | low |

## 降级策略

1. **证据不足降级**：仅完成可用证据支持的分析，标注"需更多证据"
2. **深度不足降级**：仅完成表面因果链，建议深入分析
3. **信息黑箱降级**：标注不可分解的组件，提供推测性分析

---

## ✅ 校验验收规则

## 格式校验

- [ ] 输出为有效 JSON 格式
- [ ] 所有必填字段均已填充
- [ ] 因果链至少包含 3 个环节
- [ ] 枚举值在规定范围内

## 内容校验

- [ ] 因果链从结果追溯到根因
- [ ] 每个环节有证据支持或标注为"待验证"
- [ ] 根因分析到达可行动层级
- [ ] 机制分解深入到组件层面
- [ ] 诊断建议直接针对根因

## 合规校验

- [ ] 不做无证据推断
- [ ] 提供了替代解释
- [ ] 标注了所有不确定性
- [ ] 建议中包含验证需求

## OVP 验证信号

- 因果链条可验证性：每个因果环节可追溯到证据
- 根因可行动性：根因分析到达可干预层级
- 建议针对性：建议直接针对识别的根因

---

## 🔄 迭代触发条件

## Self-Play 触发

- 每次执行后自动触发 10 组 Self-Play 测试
- 测试覆盖：成功分析、失败诊断、竞品拆解、系统逆向
- critic 攻击重点：因果遗漏、根因误判、机制简化

## 版本升级触发

- 当连续 3 次 Self-Play 发现同一类因果遗漏 → 触发版本升级
- 当用户反馈诊断不准确 → 触发版本升级
- 当新增分析维度需求 → 触发版本升级

## 废弃触发

- 当有更好的逆向分析方法出现 → 标记为 deprecated
- 连续 6 个月未被使用 → 标记为 deprecated

---

## 📝 自检清单

- [ ] 结果描述是否客观、具体？
- [ ] 因果链是否完整追溯到根因？
- [ ] 每个环节是否有证据支持？
- [ ] 是否提供了替代解释？
- [ ] 根因是否到达可行动层级？
- [ ] 机制分解是否深入到组件？
- [ ] 诊断建议是否直接针对根因？
- [ ] 输出是否符合 JSON Schema？
- [ ] 是否标注了所有不确定性？
- [ ] 是否提取了可迁移的知识？

---

## 🔗 关联文档

- [[生态系统思维]] — 逆向工程需要系统视角理解机制
- [[禅宗空性与第一性原理：如何剥离日常偏见，还原事物的最底层逻辑]] — 逆向分析需要回归基本事实
- [[二阶思维]] — 逆向分析可能揭示二阶效应
- [[决策推理-Schema]] — 诊断结果输入决策框架
- [[元认知-Schema]] — 识别自身逆向推理的认知偏差
- [[uSkill-agent-认知偏差对抗协议]] — 对抗后见之明偏差和确认偏差

---

## 📝 变更日志

| 版本 | 日期 | 变更内容 |
|------|------|----------|
| 1.0.0 | 2026-06-23 | 初始版本，包含完整的逆向工程思维分析框架 |


---


---


---

## 🔄 IF/THEN 决策分支

- IF 输入数据质量不足以支撑自动化决策 → THEN 转交人工判断，输出不确定性说明
- IF 执行过程中遇到未预期的异常 → THEN 记录异常 + 降级处理 + 升级给人类
- IF 输出结果置信度 < 0.6 → THEN 标记低置信度 + 要求人工验证
- ELSE（所有检查通过）→ THEN 输出结果 + 验证证据

