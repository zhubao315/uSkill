
description: |
  当用户需要通过闭环优化 Skill 文档时使用此 Skill：分析执行失败案例、对照 Gen3 标准
  （[[Skill开发完全规范]]、[[P0升级清单]]）识别缺陷、生成针对性修订并更新文档。
  触发词包括：'Skill优化'、'技能优化'、'Skill改进'、'执行失败分析'、'Gen3 升级'、'文档重构'。
  即使用户没有明确说"优化"，只要意图涉及"这个 Agent 老出错/不达标/要升级到 Gen3"，也应触发。
  不适用：从零新建一个完全无关的 Skill（那走创作流程而非优化流程）。

---

# 🔧 uSkill-7105: SkillOpt 技能优化（Gen3）

## 🎯 目标

> 通过分析执行失败案例与 Gen3 审计缺口，定位 Skill 文档根因缺陷，生成对齐
> [[P0升级清单]] 9 模块标准的修订方案并闭环验证，让 Skill 越用越准。

**适用场景**：`uSkill_upgrade_audit.py` 不达标项的修复、运行期 failure_cases 复盘、
把旧版 Gen2/Gen1 文档升级为 Gen3 Schema。

---

## 📥 输入

| 参数 | 类型 | 必填 | 说明 |
|------|------|:----:|------|
| `skill_doc` | `string` | ✅ | 待优化的 Skill 文档路径 |
| `execution_feedback` | `string` | ✅ | 执行反馈（成功/失败/部分成功 + 现象） |
| `failure_cases` | `array` | ❌ | 失败案例详情（输入/实际输出/期望） |
| `target_standard` | `string` | ❌ | 目标标准，默认 `Gen3` |

---

## 📤 输出

```json
{
  "root_cause": "string",
  "gen3_gap": [{"check": "9模块|IF/THEN|Self-Play|行数|Frontmatter", "passed": "bool", "detail": "string"}],
  "issues": [{"type": "定义不清|流程缺失|边界遗漏|Prompt缺陷|Schema不符", "severity": "P0|P1|P2", "description": "string", "section": "string"}],
  "optimizations": [{"section": "string", "change": "string", "reason": "string"}],
  "verification": {"before_score": "number", "after_score": "number", "rerun_cmd": "string"}
}
```

---

## 📝 Prompt 模板

### 标准优化 Prompt

```
你是 Skill 优化 Agent。请对照 Gen3 标准优化以下 Skill。

【Skill 文档】{skill_doc}
【执行反馈】{execution_feedback}
【失败案例】{failure_cases}
【目标标准】{target_standard}

【优化维度】
1. Gen3 合规：9 模块 / IF≥3 / Self-Play≥5 / ≥200 行 / Frontmatter 齐全
2. 定义清晰度：概念是否精确、无歧义
3. 流程完整性：步骤是否有遗漏、是否有决策分支
4. 边界覆盖：异常是否处理、人工兜底是否明确
5. Prompt 准确性：模板槽位与指令是否有效

【硬性要求】
- 每条优化必须具体到 section，并说明修改原因
- 修订后必须可经 uSkill_upgrade_audit.py 验证

【输出格式】
严格按标准 JSON 输出，包含 root_cause、gen3_gap、issues、optimizations、verification。
```

---

## ⚠️ 异常处理

| 异常场景 | 处理方式 | 降级策略 |
|----------|----------|----------|
| 反馈信息不足 | 请求补充或仅做静态审计 | 基于文档本身分析 Gen3 gap |
| 无法定位缺陷 | 标"需进一步调查" | 输出通用改进建议清单 |
| 多个问题并存 | 按严重度排序 | 优先修复 P0（Gen3 硬约束） |
| 审计脚本缺失 | 改用人工清单核对 | 逐项比对 9 模块标准 |
| 修订引入新冲突 | 回滚该次 edit | 保留上一版并记录冲突原因 |

---

## ✅ 质量自检

- [ ] gen3_gap 覆盖全部 5 项硬约束且结论明确
- [ ] 每条 issue 都定位到具体 section
- [ ] 每条 optimization 含 change + reason，非泛泛而谈
- [ ] 涉及 Frontmatter 的改动已校验字段齐全
- [ ] verification 含可复跑的 rerun_cmd 与前后分对比
- [ ] 无虚构失败案例，引用真实现象

---

## 💡 使用示例

### 示例 1：Gen3 模块缺失

**输入**：
```json
{
  "skill_doc": "uSkill-邮件处理-v1.md",
  "execution_feedback": "审计未通过：仅 198 行，缺 ✅质量自检 模块",
  "failure_cases": ["uSkill_upgrade_audit 报 missing_module=质量自检"]
}
```

**输出**：
```json
{
  "root_cause": "文档在重构时遗漏了 ✅ 质量自检 模块，且总行数不足 200",
  "gen3_gap": [{"check": "9模块", "passed": false, "detail": "缺 ✅质量自检"}, {"check": "行数", "passed": false, "detail": "198<200"}],
  "issues": [{"type": "Schema不符", "severity": "P0", "description": "缺少质量自检 checklist", "section": "✅ 质量自检"}],
  "optimizations": [
    {"section": "✅ 质量自检", "change": "新增输出结构/内容/合规三类 checklist（≥6 项）", "reason": "满足 Gen3 9 模块硬约束"},
    {"section": "全文", "change": "扩充使用示例至 2 个边界场景，+12 行", "reason": "行数达 200 阈值"}
  ],
  "verification": {"before_score": 71, "after_score": 100, "rerun_cmd": "python3 uSkill_upgrade_audit.py uSkill-邮件处理-v1.md"}
}
```

### 示例 2：执行超时（边界）

**输入**：
```json
{
  "skill_doc": "风控Agent",
  "execution_feedback": "风控 Agent 执行超时（连续 3 次 >30s）",
  "failure_cases": ["遍历全部规则导致超时"]
}
```

**输出**：
```json
{
  "root_cause": "规则匹配逻辑过于复杂，每次执行需遍历全部规则且无超时保护",
  "gen3_gap": [{"check": "IF/THEN", "passed": true, "detail": "分支足够"}, {"check": "边界覆盖", "passed": false, "detail": "缺超时异常处理"}],
  "issues": [{"type": "边界遗漏", "severity": "P0", "description": "执行流程缺少超时/中断分支", "section": "🔄 执行流程"}],
  "optimizations": [
    {"section": "🔄 执行流程", "change": "增加：IF 单次执行>10s 则中断并降级为简单规则", "reason": "避免无限等待"},
    {"section": "⚠️ 异常处理", "change": "增加超时行：记录日志+降级", "reason": "保证可用性"}
  ],
  "verification": {"before_score": 68, "after_score": 94, "rerun_cmd": "python3 uSkill_upgrade_audit.py 风控Agent"}
}
```

---

## 🧪 Self-Play 测试

| # | 场景 | 期望 |
|---|------|------|
| 1 | 模块缺失 | 标 P0 gap + 补模块 |
| 2 | 定义不清 | 重写定义到 section |
| 3 | 流程缺失 | 补充步骤 + 分支 |
| 4 | 边界遗漏 | 补异常处理 |
| 5 | 执行超时 | 加超时分支 |
| 6 | 已达标 | "质量达标"结论 |

---

#### ⚠️ 边界约束

**硬性约束（必须遵守）**：
1. 不得未经确认直接删除原文档，须保留可回滚版本
2. 不得泄露用户隐私数据
3. 修订不得破坏既有合规（如 AGENTS.md 硬约束），**必须**先审计再改

**软性约束（建议遵守）**：
1. 优先对齐已验证的 Gen3 Schema，而非临场发明结构
2. 复杂决策应记录理由供后续审计

**人工兜底点**：
- 当优化涉及其他 Agent/循环的核心契约时，**必须**转人工确认
- 当涉及法律/财务/医疗等高风险领域时，**必须**暂停执行等待确认

#### ✅ 校验验收规则

**格式校验**：
- [ ] 输出结构完整，无缺失区块
- [ ] 所有必填参数已填充
- [ ] 输出格式符合预定义 JSON 规范

**内容校验**：
- [ ] 建议具有可操作性，非泛泛而谈
- [ ] 数据引用准确，无虚构内容
- [ ] 方案考虑了实际约束条件

**合规校验**：
- [ ] 未违反硬性约束
- [ ] 人工兜底点已正确识别
- [ ] 敏感信息已脱敏处理

#### 🔄 迭代触发条件

**Self-Play 触发**：
- **频率**：monthly
- **触发条件**：
  - 用户反馈评分低于 7/10
  - 实际执行中发现新的异常场景
  - Gen3 标准本身发生变更

**版本升级触发**：
- 当新增 ≥3 种异常处理场景时，升级 minor 版本
- 当核心方法论发生根本性变化时，升级 major 版本

**废弃触发**：
- 当所依赖的审计脚本停止维护时，标记为 deprecated
- 当有更好的替代方案出现时，评估迁移

---
---

*版本：v2.0 · 2026-07-08 Gen3 升级*


---


---

