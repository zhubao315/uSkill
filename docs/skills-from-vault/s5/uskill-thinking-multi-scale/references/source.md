
# 🎯 目标

运用多尺度思考方法论，在时间、空间和抽象层级三个维度上进行系统分析，通过宏观与微观的交替视角，为战略规划、问题诊断、研究设计和系统分析提供层次化的洞察框架。

**核心价值**：避免单一尺度的盲点，发现跨尺度的涌现性质和约束关系。

**适用场景**：企业战略规划（公司-部门-团队-个人）、技术架构设计（系统-模块-组件-函数）、政策分析（国家-地区-社区-个人）、研究设计（理论-假设-实验-数据）。

---

## 📥 输入

## 参数表格

| 参数 | 类型 | 必填 | 默认值 | 说明 |
|------|------|------|--------|------|
| `problem_description` | string | 是 | - | 需要多尺度分析的问题描述 |
| `analysis_dimensions` | list | 否 | ["time", "space", "abstraction"] | 分析维度：time / space / abstraction |
| `primary_scale` | string | 否 | "" | 用户当前关注的主要尺度 |
| `scale_granularity` | enum | 否 | "standard" | 尺度粒度：coarse / standard / fine |
| `stakeholder_perspective` | string | 否 | "" | 利益相关方视角（可选） |
| `constraints` | list | 否 | [] | 已知的约束条件 |
| `output_format` | enum | 否 | "full" | 输出详细度：summary / standard / full |

## 输入约束

- `problem_description` 必须涉及多层次或多尺度的现象
- `analysis_dimensions` 至少包含 1 个维度
- `scale_granularity` = fine 时，每个维度至少 4 个尺度层级
- 不支持单一尺度即可解决的简单问题

---

## 📤 输出

## 标准输出 JSON Schema

```json
{
  "type": "object",
  "properties": {
    "scale_framework": {
      "type": "object",
      "properties": {
        "dimensions": {
          "type": "array",
          "items": {
            "type": "object",
            "properties": {
              "dimension": {"type": "string", "enum": ["time", "space", "abstraction"]},
              "scales": {
                "type": "array",
                "items": {
                  "type": "object",
                  "properties": {
                    "name": {"type": "string"},
                    "level": {"type": "number"},
                    "description": {"type": "string"},
                    "key_elements": {"type": "array", "items": {"type": "string"}}
                  }
                }
              }
            }
          }
        },
        "scale_interactions": {
          "type": "array",
          "items": {
            "type": "object",
            "properties": {
              "scales": {"type": "array", "items": {"type": "string"}},
              "interaction_type": {"type": "string", "enum": ["constraint", "emergence", "feedback", "alignment"]},
              "description": {"type": "string"}
            }
          }
        }
      }
    },
    "multi_scale_analysis": {
      "type": "array",
      "items": {
        "type": "object",
        "properties": {
          "dimension": {"type": "string"},
          "scale_level": {"type": "string"},
          "analysis": {"type": "string"},
          "key_insights": {"type": "array", "items": {"type": "string"}},
          "cross_scale_effects": {"type": "array", "items": {"type": "string"}}
        }
      }
    },
    "scale_conflicts": {
      "type": "array",
      "items": {
        "type": "object",
        "properties": {
          "conflict": {"type": "string"},
          "scales_involved": {"type": "array", "items": {"type": "string"}},
          "tension_type": {"type": "string", "enum": ["optimization", "timing", "priority", "resource"]},
          "resolution_approach": {"type": "string"}
        }
      }
    },
    "emergent_properties": {
      "type": "array",
      "items": {
        "type": "object",
        "properties": {
          "property": {"type": "string"},
          "emerging_from": {"type": "string"},
          "scale": {"type": "string"},
          "significance": {"type": "string", "enum": ["high", "medium", "low"]}
        }
      }
    },
    "scale_specific_recommendations": {
      "type": "array",
      "items": {
        "type": "object",
        "properties": {
          "scale": {"type": "string"},
          "recommendation": {"type": "string"},
          "rationale": {"type": "string"},
          "trade_offs": {"type": "array", "items": {"type": "string"}}
        }
      }
    },
    "integration_synthesis": {
      "type": "object",
      "properties": {
        "cross_scale_insights": {"type": "array", "items": {"type": "string"}},
        "leverage_points": {"type": "array", "items": {"type": "string"}},
        "implementation_priorities": {"type": "array", "items": {"type": "string"}},
        "monitoring_framework": {"type": "array", "items": {"type": "string"}}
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

## Step 1: 问题多尺度建模

**输入**：`problem_description` + `analysis_dimensions`

**动作**：
1. 识别问题涉及的所有分析维度
2. 为每个维度定义尺度层级
3. 确定每个尺度的关键元素
4. 识别尺度间的交互关系

**输出**：多尺度框架文档

**检查点**：
- 尺度层级是否合理？
- 是否遗漏了重要尺度？
- 尺度间交互是否明确？

**IF** `analysis_dimensions` 为空 → **THEN** 从问题描述中推断维度
**IF** `primary_scale` 提供 → **THEN** 以此为中心展开分析
**ELSE** 进入 Step 2

---

## Step 2: 时间维度分析

**输入**：多尺度框架 + 时间维度

**动作**：
1. 按时间尺度组织分析（即时/日/周/月/季/年/十年）
2. 识别每个时间尺度的关键特征
3. 分析时间尺度间的依赖关系
4. 识别时间延迟和临界点

**输出**：时间维度多尺度分析

**检查点**：
- 时间尺度是否覆盖问题相关范围？
- 是否识别了关键时间延迟？
- 长期和短期分析是否平衡？

**IF** `scale_granularity` = fine → **THEN** 至少 5 个时间尺度层级
**IF** 问题涉及快速变化 → **THEN** 加强即时和短期分析
**ELSE** 进入 Step 3

---

## Step 3: 空间维度分析

**输入**：多尺度框架 + 空间维度

**动作**：
1. 按空间尺度组织分析（个体/团队/部门/组织/行业/社会）
2. 识别每个空间尺度的关键特征
3. 分析空间尺度间的包含和影响关系
4. 识别空间聚集和扩散效应

**输出**：空间维度多尺度分析

**检查点**：
- 空间尺度是否覆盖问题相关范围？
- 是否识别了关键的空间交互？
- 全局和局部分析是否平衡？

**IF** `stakeholder_perspective` 提供 → **THEN** 从该视角切入分析
**IF** 问题涉及网络效应 → **THEN** 加强跨尺度交互分析
**ELSE** 进入 Step 4

---

## Step 4: 抽象层级分析

**输入**：多尺度框架 + 抽象维度

**动作**：
1. 按抽象层级组织分析（数据/信息/知识/智慧/原则）
2. 识别每个抽象层级的关键特征
3. 分析抽象层级间的归纳和演绎关系
4. 识别跨层级的模式和原理

**输出**：抽象维度多尺度分析

**检查点**：
- 抽象层级是否合理？
- 是否识别了跨层级模式？
- 具体和抽象分析是否平衡？

**IF** 问题偏技术 → **THEN** 加强数据和信息层分析
**IF** 问题偏战略 → **THEN** 加强知识和智慧层分析
**ELSE** 进入 Step 5

---

## Step 5: 尺度冲突识别

**输入**：三个维度的多尺度分析

**动作**：
1. 识别不同尺度间的优化冲突
2. 识别时间尺度间的优先级冲突
3. 识别空间尺度间的资源冲突
4. 设计冲突解决策略

**输出**：尺度冲突清单 + 解决策略

**检查点**：
- 是否识别了所有主要冲突？
- 冲突类型是否准确分类？
- 解决策略是否可行？

**IF** 冲突无法解决 → **THEN** 标注为"需权衡"，提供权衡框架
**IF** 冲突涉及硬约束 → **THEN** 标注为"需遵守"，不提供违反约束的方案
**ELSE** 进入 Step 6

---

## Step 6: 涌现性质识别

**输入**：多尺度分析 + 尺度冲突

**动作**：
1. 识别从低层尺度涌现的高层性质
2. 分析涌现性质的意义和影响
3. 识别跨尺度的杠杆点
4. 评估涌现性质的可控性

**输出**：涌现性质清单

**检查点**：
- 涌现性质是否真正源于跨尺度交互？
- 涌现性质是否具有实际意义？
- 杠杆点是否位于关键尺度？

**IF** 无法识别涌现性质 → **THEN** 重新检查尺度间交互
**IF** 涌现性质不可控 → **THEN** 标注为"需适应"，建议调整预期
**ELSE** 进入 Step 7

---

## Step 7: 综合输出与文档化

**输入**：所有分析结果

**动作**：
1. 汇总多尺度分析、冲突、涌现性质和建议
2. 生成跨尺度综合洞察
3. 设计监控框架
4. 生成结构化 JSON 输出
5. 标注 `thinking_models_applied`

**输出**：完整分析报告

**检查点**：
- 输出是否符合 JSON Schema？
- 尺度分析是否全面？
- 综合建议是否整合了多尺度洞察？

**IF** 输出不完整 → **THEN** 补充缺失部分
**ELSE** 输出最终结果

---

## ⚠️ 边界约束

## 硬性约束

| # | 约束 | 说明 |
|---|------|------|
| 1 | 不忽略任何重要尺度 | 分析必须覆盖所有相关尺度层级 |
| 2 | 不偏重单一尺度 | 宏观和微观分析必须平衡 |
| 3 | 不假设尺度间独立 | 必须分析尺度间的交互关系 |
| 4 | 不忽略涌现性质 | 低层到高层的涌现必须被识别 |
| 5 | 不忽视时间维度 | 空间和抽象分析必须结合时间尺度 |

## 软性约束

- 尺度层级数量 3-7 个（避免过少或过多）
- 每个尺度的分析深度应与其重要性匹配
- 跨尺度洞察应优先于单尺度洞察

## 人工兜底点

- 尺度划分需要领域专家确认
- 涌现性质的评估需要实证验证
- 冲突解决策略需要利益相关方评审

---

## ⚠️ 异常处理

## 异常表格

| 异常代码 | 触发条件 | 处理方式 | 严重级别 |
|----------|----------|----------|----------|
| ERR-SCALE-MISS | 遗漏重要尺度层级 | 补充遗漏尺度，重新分析 | high |
| ERR-CONFLICT-UNRESOLVED | 尺度冲突无法解决 | 标注为"需权衡"，提供权衡框架 | medium |
| ERR-EMERGENCE-UNIDENTIFIED | 无法识别涌现性质 | 重新检查尺度间交互，标注"可能无涌现" | medium |
| ERR-DIMENSION-EMPTY | 某维度分析为空 | 补充该维度分析或标注"不适用" | medium |
| WARN-SCALE-IMBALANCED | 尺度分析不平衡 | 建议加强薄弱尺度的分析 | low |
| WARN-CROSS-SCALE-WEAK | 跨尺度洞察不足 | 建议增加尺度间交互分析 | low |
| WARN-ABSTRACTION-MISSING | 缺少抽象层级分析 | 建议补充抽象维度 | low |

## 降级策略

1. **维度不足降级**：仅完成可用维度的分析，标注"部分维度缺失"
2. **粒度不足降级**：使用标准粒度，标注"建议细化"
3. **冲突未解降级**：输出冲突分析但不提供解决方案

---

## ✅ 校验验收规则

## 格式校验

- [ ] 输出为有效 JSON 格式
- [ ] 所有必填字段均已填充
- [ ] 每个维度至少 3 个尺度层级
- [ ] 枚举值在规定范围内

## 内容校验

- [ ] 时间、空间、抽象三个维度均有分析
- [ ] 尺度间交互关系被识别
- [ ] 至少识别 1 个尺度冲突
- [ ] 至少识别 1 个涌现性质
- [ ] 综合建议整合了多尺度洞察

## 合规校验

- [ ] 不忽略任何重要尺度
- [ ] 宏观和微观分析平衡
- [ ] 标注了所有不确定性
- [ ] 建议中包含人工审查提示

## OVP 验证信号

- 尺度切换覆盖完整性：三个维度均有分析
- 跨尺度一致性验证：不同尺度的分析不矛盾
- 涌现性质可追溯性：涌现性质可追溯到尺度交互

---

## 🔄 迭代触发条件

## Self-Play 触发

- 每次执行后自动触发 10 组 Self-Play 测试
- 测试覆盖：战略规划、技术架构、政策分析、研究设计
- critic 攻击重点：尺度遗漏、分析不平衡、涌现忽略

## 版本升级触发

- 当连续 3 次 Self-Play 发现同一类尺度遗漏 → 触发版本升级
- 当用户反馈分析不平衡 → 触发版本升级
- 当新增分析维度需求 → 触发版本升级

## 废弃触发

- 当有更好的多尺度分析方法出现 → 标记为 deprecated
- 连续 6 个月未被使用 → 标记为 deprecated

---

## 📝 自检清单

- [ ] 是否覆盖了时间、空间、抽象三个维度？
- [ ] 每个维度是否至少 3 个尺度层级？
- [ ] 尺度间交互关系是否被识别？
- [ ] 是否识别了尺度冲突？
- [ ] 是否识别了涌现性质？
- [ ] 宏观和微观分析是否平衡？
- [ ] 输出是否符合 JSON Schema？
- [ ] 是否标注了所有不确定性？
- [ ] 综合建议是否整合了多尺度洞察？
- [ ] 是否提供了监控框架？

---

## 🔗 关联文档

- [[生态系统思维]] — 多尺度思考是系统思维的重要组成部分
- [[二阶思维]] — 多尺度分析可以揭示二阶效应
- [[禅宗空性与第一性原理：如何剥离日常偏见，还原事物的最底层逻辑]] — 不同抽象层级的分析需要回归基本事实
- [[决策推理-Schema]] — 多尺度分析结果输入决策框架
- [[元认知-Schema]] — 识别自身思维的尺度偏差
- [[概率思维]] — 不同尺度的不确定性评估

---

## 📝 变更日志

| 版本 | 日期 | 变更内容 |
|------|------|----------|
| 1.0.0 | 2026-06-23 | 初始版本，包含完整的多尺度思考分析框架 |


---


---


---

## 🔄 IF/THEN 决策分支

- IF 输入数据质量不足以支撑自动化决策 → THEN 转交人工判断，输出不确定性说明
- IF 执行过程中遇到未预期的异常 → THEN 记录异常 + 降级处理 + 升级给人类
- IF 输出结果置信度 < 0.6 → THEN 标记低置信度 + 要求人工验证
- ELSE（所有检查通过）→ THEN 输出结果 + 验证证据

