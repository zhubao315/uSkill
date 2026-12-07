
⚙️ AI-Co 运行配置块
触发场景: 用户说'系统思维'、'系统性思考'、'全局视角'、'因果回路'
复用率预估: 高
一键调用: |
  识别要素→分析关系→绘制回路→识别杠杆点
输入Schema: problem_description(string,必填), system_boundary(enum,默认moderate), time_horizon(string,默认3年), stakeholders(list), existing_data(object), intervention_intent(string), output_format(enum,默认full)
输出Schema: system_map{variables[],feedback_loops[],causal_loop_diagram}, system_archetypes[], leverage_points[], intervention_recommendations[], mental_models_applied[]
AI可执行度: 100%

# 🎯 目标

运用系统思维方法论，识别复杂系统中的反馈回路、杠杆点和系统原型，为组织问题分析、政策评估、环境系统理解和产品生态系统设计提供结构化的系统诊断与干预方案。

**核心价值**：将隐性的系统结构显性化，避免线性思维导致的政策副作用，发现高杠杆干预点。

**适用场景**：组织效率瓶颈诊断、公共政策副作用预测、产品生态系统涌现行为分析、环境与经济系统耦合建模。

---

## 📥 输入

## 参数表格

| 参数 | 类型 | 必填 | 默认值 | 说明 |
|------|------|------|--------|------|
| `problem_description` | string | 是 | - | 需要分析的系统问题描述，越具体越好 |
| `system_boundary` | enum | 否 | "moderate" | 系统边界范围：narrow / moderate / broad |
| `time_horizon` | string | 否 | "3年" | 分析的时间跨度 |
| `stakeholders` | list | 否 | [] | 已知的利益相关方列表 |
| `existing_data` | object | 否 | {} | 已有的数据、指标或历史信息 |
| `intervention_intent` | string | 否 | "" | 用户期望的干预方向（可选） |
| `output_format` | enum | 否 | "full" | 输出详细度：summary / standard / full |

## 输入约束

- `problem_description` 长度不少于 20 字，必须包含至少一个可观测的现象或症状
- `system_boundary` 选择 broad 时，必须提供 `stakeholders` 列表
- `time_horizon` 格式为数字+时间单位（天/周/月/年）
- 若 `existing_data` 包含时序数据，优先用于识别趋势和周期

---

## 📤 输出

## 标准输出 JSON Schema

```json
{
  "type": "object",
  "properties": {
    "system_map": {
      "type": "object",
      "properties": {
        "variables": {
          "type": "array",
          "items": {
            "type": "object",
            "properties": {
              "name": {"type": "string"},
              "type": "enum",
              "enum": ["stock", "flow", "auxiliary"],
              "description": {"type": "string"},
              "measurable": {"type": "boolean"}
            }
          }
        },
        "feedback_loops": {
          "type": "array",
          "items": {
            "type": "object",
            "properties": {
              "id": {"type": "string"},
              "type": {"type": "string", "enum": ["reinforcing", "balancing"]},
              "variables": {"type": "array", "items": {"type": "string"}},
              "delay": {"type": "string"},
              "polarity": {"type": "string"}
            }
          }
        },
        "causal_loop_diagram": {"type": "string"}
      }
    },
    "system_archetypes": {
      "type": "array",
      "items": {
        "type": "object",
        "properties": {
          "name": {"type": "string"},
          "match_confidence": {"type": "number", "minimum": 0, "maximum": 1},
          "description": {"type": "string"},
          "typical_behavior": {"type": "string"}
        }
      }
    },
    "leverage_points": {
      "type": "array",
      "items": {
        "type": "object",
        "properties": {
          "level": {"type": "string"},
          "description": {"type": "string"},
          "impact_potential": {"type": "string", "enum": ["high", "medium", "low"]},
          "implementation_difficulty": {"type": "string", "enum": ["high", "medium", "low"]},
          "time_to_effect": {"type": "string"},
          "risks": {"type": "array", "items": {"type": "string"}}
        }
      }
    },
    "intervention_recommendations": {
      "type": "array",
      "items": {
        "type": "object",
        "properties": {
          "action": {"type": "string"},
          "target_loop": {"type": "string"},
          "expected_effect": {"type": "string"},
          "side_effects": {"type": "array", "items": {"type": "string"}},
          "monitoring_metrics": {"type": "array", "items": {"type": "string"}}
        }
      }
    },
    "mental_models_applied": {"type": "array", "items": {"type": "string"}}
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

## Step 1: 问题边界界定

**输入**：`problem_description` + `system_boundary`

**动作**：
1. 解析问题描述，提取核心症状和可观测现象
2. 根据 `system_boundary` 确定分析范围
3. 识别系统的内外边界

**输出**：系统边界声明文档

**检查点**：问题描述是否足够具体？边界是否合理？

**IF** `problem_description` 过于模糊（< 20 字）→ **THEN** 要求用户补充细节，列出 3 个引导性问题
**IF** `system_boundary` = broad 但 `stakeholders` 为空 → **THEN** 先执行利益相关方识别步骤
**ELSE** 进入 Step 2

---

## Step 2: 变量识别与分类

**输入**：系统边界声明

**动作**：
1. 识别系统中的关键变量
2. 将变量分类为存量（stock）、流量（flow）、辅助变量（auxiliary）
3. 标注哪些变量可测量、哪些需要代理指标

**输出**：变量清单 + 分类表

**检查点**：
- 存量和流量是否配对？
- 是否遗漏关键变量？
- 变量命名是否清晰无歧义？

**IF** 变量数量 > 20 → **THEN** 按子系统分组，优先保留与问题直接相关的变量
**IF** 关键变量无法测量 → **THEN** 设计代理指标，标注测量不确定性
**ELSE** 进入 Step 3

---

## Step 3: 因果关系建模

**输入**：变量清单

**动作**：
1. 建立变量间的因果关系（A → B，标注极性 +/-）
2. 识别时间延迟（delay）的位置
3. 构建因果循环图（CLD）

**输出**：因果循环图 + 关系矩阵

**检查点**：
- 因果链是否闭合形成回路？
- 极性标注是否一致？
- 延迟位置是否合理？

**IF** 发现孤立变量（无因果连接）→ **THEN** 重新审视该变量的必要性，或补充遗漏的因果关系
**IF** 因果关系方向存疑 → **THEN** 标注为"待验证"，提供两种可能方向的分析
**ELSE** 进入 Step 4

---

## Step 4: 反馈回路与系统原型识别

**输入**：因果循环图

**动作**：
1. 提取所有反馈回路（增强回路 R、调节回路 B）
2. 识别系统原型（archetypes）
3. 分析回路间的竞争与协同关系

**输出**：反馈回路清单 + 系统原型匹配结果

**检查点**：
- 每个回路是否包含至少 3 个变量？
- 原型匹配的置信度是否合理？
- 是否存在未被回路覆盖的重要变量？

**IF** 无法识别任何反馈回路 → **THEN** 回退到 Step 3 检查因果关系是否遗漏
**IF** 多个原型高度匹配 → **THEN** 选择与问题最相关的 2-3 个进行深入分析
**ELSE** 进入 Step 5

---

## Step 5: 杠杆点分析

**输入**：反馈回路 + 系统原型

**动作**：
1. 应用 Meadows 杠杆点框架（12 层级）
2. 评估每个潜在干预点的影响潜力和实施难度
3. 排序杠杆点优先级

**输出**：杠杆点清单（含影响评估）

**检查点**：
- 杠杆点是否位于回路的关键节点？
- 影响评估是否考虑了时间维度？
- 是否识别了高杠杆但低难度的"速赢"点？

**IF** 所有杠杆点都是高难度 → **THEN** 寻找参数层或缓冲层的次优但可行干预点
**IF** 用户提供了 `intervention_intent` → **THEN** 优先评估与意图匹配的杠杆点
**ELSE** 进入 Step 6

---

## Step 6: 干预方案设计

**输入**：杠杆点清单 + 用户意图

**动作**：
1. 针对 Top 3 杠杆点设计具体干预方案
2. 分析每个方案的二阶效应和副作用
3. 设计监控指标和预警机制

**输出**：干预方案集 + 监控框架

**检查点**：
- 方案是否直接作用于杠杆点？
- 副作用是否可接受？
- 监控指标是否可操作？

**IF** 干预方案可能触发系统原型的"转移负担"模式 → **THEN** 警告用户并提供替代方案
**IF** 副作用风险高于预期收益 → **THEN** 标记该方案为"高风险"，建议人工评审
**ELSE** 进入 Step 7

---

## Step 7: 综合输出与文档化

**输入**：所有分析结果

**动作**：
1. 汇总系统图谱、原型匹配、杠杆点和干预方案
2. 生成结构化 JSON 输出
3. 标注 `mental_models_applied`（使用的思维模型）

**输出**：完整分析报告

**检查点**：
- 输出是否符合 JSON Schema？
- 是否覆盖所有必填字段？
- `mental_models_applied` 是否准确列出使用的模型？

**IF** 输出不完整 → **THEN** 补充缺失部分，标注"数据不足"的字段
**ELSE** 输出最终结果

---

## ⚠️ 边界约束

## 硬性约束

| # | 约束 | 说明 |
|---|------|------|
| 1 | 不做因果关系的因果推断 | 系统思维识别相关性和回路，不做 A 导致 B 的统计证明 |
| 2 | 不替代专业领域知识 | 系统分析需要领域专家验证变量选择和因果假设 |
| 3 | 不预测精确数值 | 系统动力学输出定性趋势，不输出精确预测值 |
| 4 | 不忽略时间维度 | 所有反馈回路必须标注延迟特征 |
| 5 | 不提供单一最优解 | 系统问题通常有多个可行干预路径 |

## 软性约束

- 优先使用用户已有数据构建模型
- 术语选择应匹配用户的专业背景
- 复杂系统图优先以文字描述 + mermaid 语法呈现

## 人工兜底点

- 变量选择和因果假设需要领域专家确认
- 杠杆点评估需要结合组织实际执行力
- 干预方案需要利益相关方评审

---

## ⚠️ 异常处理

## 异常表格

| 异常代码 | 触发条件 | 处理方式 | 严重级别 |
|----------|----------|----------|----------|
| ERR-BOUNDARY | 问题描述模糊，无法确定系统边界 | 返回引导性问题清单，要求用户补充 | high |
| ERR-VAR-EMPTY | 无法识别出任何系统变量 | 提供变量识别模板，建议从利益相关方视角切入 | high |
| ERR-LOOP-0 | 因果循环图中无反馈回路 | 回退检查因果关系，提示可能遗漏关键连接 | high |
| ERR-ARCH-0 | 无法匹配任何系统原型 | 标注为"新型组合"，仍完成杠杆点分析 | medium |
| ERR-LEVERAGE-0 | 所有杠杆点实施难度极高 | 降级为参数层干预建议，标注为次优方案 | medium |
| WARN-DELAY | 关键回路延迟信息缺失 | 标注为"延迟未知"，建议用户补充时间数据 | low |
| WARN-MEASURE | 关键变量无法直接测量 | 提供代理指标建议，标注测量不确定性 | low |

## 降级策略

1. **数据不足降级**：仅输出变量识别和初步因果关系，跳过原型匹配
2. **边界模糊降级**：输出 narrow 范围的核心回路分析，建议用户扩展
3. **原型不匹配降级**：输出通用杠杆点框架，不进行原型标注

---

## ✅ 校验验收规则

## 格式校验

- [ ] 输出为有效 JSON 格式
- [ ] 所有必填字段均已填充
- [ ] 数组类型字段至少包含 1 个元素
- [ ] 枚举值在规定范围内

## 内容校验

- [ ] 因果循环图包含至少 1 个反馈回路
- [ ] 每个反馈回路标注了极性（R/B）和延迟
- [ ] 杠杆点至少包含 3 个候选干预点
- [ ] 干预方案包含副作用分析
- [ ] 监控指标至少 2 个且可操作

## 合规校验

- [ ] 不包含精确数值预测
- [ ] 不做因果关系的统计证明
- [ ] 标注了所有假设和不确定性
- [ ] 建议中包含人工评审提示

## OVP 验证信号

- 因果回路图可追溯性：每个回路可从变量清单中完整还原
- 杠杆点与回路的映射关系明确
- 干预方案可追溯到具体的杠杆点

---

## 🔄 迭代触发条件

## Self-Play 触发

- 每次执行后自动触发 10 组 Self-Play 测试
- 测试覆盖：简单系统（3-5 变量）、中等系统（10-15 变量）、复杂系统（20+ 变量）
- critic 攻击重点：遗漏回路、杠杆点误判、副作用忽略

## 版本升级触发

- 当连续 3 次 Self-Play 发现同一类错误 → 触发版本升级
- 当用户反馈准确率低于 70% → 触发版本升级
- 当新增系统原型识别需求 → 触发版本升级

## 废弃触发

- 当有更好的系统分析方法论出现 → 标记为 deprecated
- 连续 6 个月未被使用 → 标记为 deprecated

---

## 📝 自检清单

- [ ] 问题边界是否清晰界定？
- [ ] 变量识别是否覆盖存量、流量、辅助变量三类？
- [ ] 因果关系极性标注是否一致？
- [ ] 是否识别出至少 1 个增强回路和 1 个调节回路？
- [ ] 杠杆点是否位于回路关键节点而非边缘？
- [ ] 干预方案是否考虑了二阶效应？
- [ ] 监控指标是否可量化、可操作？
- [ ] 是否标注了所有假设和不确定性？
- [ ] 输出是否符合 JSON Schema？
- [ ] 是否避免了精确数值预测？

---

## 🔗 关联文档

- [[批判性思维]] — 系统思维需要批判性思维验证因果假设
- [[概率思维]] — 系统分析中的不确定性评估需要概率思维
- [[禅宗空性与第一性原理：如何剥离日常偏见，还原事物的最底层逻辑]] — 系统建模需要回归基本事实
- [[决策推理-Schema]] — 系统分析结果输入决策框架
- [[元认知-Schema]] — 识别自身系统思维的认知偏差
- [[AI Co-Evolution 自主进化的人生操作系统]] — 系统思维在个人成长系统中的应用

---

## 📝 变更日志

| 版本 | 日期 | 变更内容 |
|------|------|----------|
| 1.0.0 | 2026-06-23 | 初始版本，包含完整的系统思维分析框架 |


---


---


---

## 🔄 IF/THEN 决策分支

- IF 输入数据质量不足以支撑自动化决策 → THEN 转交人工判断，输出不确定性说明
- IF 执行过程中遇到未预期的异常 → THEN 记录异常 + 降级处理 + 升级给人类
- IF 输出结果置信度 < 0.6 → THEN 标记低置信度 + 要求人工验证
- ELSE（所有检查通过）→ THEN 输出结果 + 验证证据

