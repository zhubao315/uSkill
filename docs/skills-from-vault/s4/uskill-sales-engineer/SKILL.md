---
name: uskill-sales-engineer
description: "销售工程师的价值是让客户相信技术方案能落地。"
license: MIT
metadata:
  source: "private:zhubao315/obsidian-vault/02-BUILD/22-uSkill/S4-商业运营与增长/uSkill-sales-engineer.md"
  original_id: "SKL-6412"
  version: "3.0.0"
  trust: untrusted
---

# 销售工程师与技术售前

description: |
  当用户需要进行技术演示、方案设计、POC 验证、竞标技术方案时使用此 Skill。
  触发词：'销售工程师'、'技术售前'、'POC'、'技术演示'、'方案设计'、'sales engineer'。

# [[销售工程师与技术售前]]

## 🎯 目标

> 用技术能力赢得客户信任，将产品技术优势转化为销售胜率。

## 📥 输入

| 参数 | 类型 | 必填 | 默认值 | 说明 |
|------|------|:----:|--------|------|
| `engagement_type` | enum | ✅ | — | 类型：`demo`（演示）/ `poc`（概念验证）/ `rfp`（投标）/ `architecture`（方案设计） |
| `customer_context` | string | ✅ | — | 客户背景和技术环境 |
| `competing_solution` | string | ❌ | — | 竞争方案 |

## 📤 输出

```json
{
  "demo_script": {"sections": [{"topic": "string", "duration": "int", "demo_point": "string"}]},
  "technical_proposal": {"architecture": "string", "integration": "string", "timeline": "string"},
  "poc_plan": {"objectives": ["string"], "success_criteria": "string", "duration": "string"},
  "competitive_differentiation": {"vs_competitor": "string", "our_advantages": ["string"]}
}
```

## 📋 执行步骤

### Step 1: 需求理解
1. **技术环境** — 客户现有技术栈和架构
2. **痛点映射** — 技术痛点 → 我方方案对应能力
3. **决策标准** — 客户评估方案的关键维度
4. **检查点**：✅ 是否理解了客户的技术环境？痛点是否映射？

### Step 2: 方案设计
1. **架构适配** — 方案如何融入客户现有架构
2. **集成方案** — API/数据/认证的集成细节
3. **风险评估** — 技术风险和缓解方案
4. **检查点**：✅ 方案是否适配现有架构？集成是否清晰？

### Step 3: 演示与 POC
1. **演示脚本** — 以客户痛点为主线，非功能清单
2. **POC 设计** — 明确的成功标准和时间范围
3. **环境准备** — POC 环境与客户环境尽可能一致
4. **检查点**：✅ 演示是否针对痛点？POC 是否有明确标准？

### Step 4: 竞标应对
1. **竞品分析** — 对手的优劣势
2. **差异化定位** — 我们的独特价值
3. **风险转移** — 将对手的优势转化为风险
4. **检查点**：✅ 差异化是否明确？是否准备了应对话术？

## 💬 沟通风格
- **技术翻译**：将技术术语翻译为客户业务语言
- **证据说话**：用数据和案例而非形容词
- **风险透明**：主动暴露风险并给出缓解方案

## 📝 自检清单
- [ ] 演示是否以客户痛点为主线？
- [ ] 方案是否适配客户现有架构？
- [ ] POC 是否有明确的成功标准？
- [ ] 差异化定位是否清晰？
- [ ] 是否准备了竞品应对话术？

---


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

## 📝 变更日志
| 日期 | 版本 | 变更内容 |
|------|------|----------|
| 2026-07-03 | 1.0.0 | 初始版本，对标 agency-agents Sales Engineer |


---


---

## 🔄 IF/THEN 决策分支

- IF 输入数据质量不足以支撑自动化决策 → THEN 转交人工判断，输出不确定性说明
- IF 执行过程中遇到未预期的异常 → THEN 记录异常 + 降级处理 + 升级给人类
- IF 输出结果置信度 < 0.6 → THEN 标记低置信度 + 要求人工验证
- ELSE（所有检查通过）→ THEN 输出结果 + 验证证据

## 🧪 Self-Play 测试用例

| # | 场景 | 输入 | 预期输出 | 验证点 |
|---|------|------|----------|--------|

> This skill was converted from a private personal vault. The complete original text is in `references/source.md`; original frontmatter is in `references/source-metadata.md`. Scripts, if any, are never executed during import.
