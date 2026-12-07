---
name: uskill-v3-5233c0
description: "整合 addyosmani / taste-skill / claude-skills 三大框架精华，定义 uSkill v3 标准。"
license: MIT
metadata:
  source: "private:zhubao315/obsidian-vault/02-BUILD/22-uSkill/S9-专业领域与智能体/uSkill-v3-进化元技能.md"
  original_id: "SKL-V3-001"
  version: "3.0.0"
  trust: untrusted
---

# uSkill v3 进化元技能

# uSkill v3 进化元技能

> 整合三大 Agent Skills 框架精华，定义下一代 uSkill 标准

---

## 🎯 目标

将 addyosmani/agent-skills（流程纪律）、taste-skill（审美纪律）、claude-skills（规模纪律）的核心方法论融入 uSkill 体系，使每个技能都具备：

1. **反合理化能力**（from addyosmani）— 阻止 Agent 偷懒
2. **验证门禁能力**（from addyosmani + claude-skills）— 确保完成质量
3. **上下文感知能力**（from taste-skill）— 读懂用户真实意图
4. **状态机驱动能力**（from claude-skills）— 自治运行+预算控制

---

## 📐 uSkill v3 Frontmatter 标准

### v2（当前）→ v3（进化后）对比

```yaml
# v2 Frontmatter（当前）
---
title: "曝光三角"
name: "creative-曝光三角"
vibe: "把曝光三角讲成可执行的平衡游戏"
domain: "摄影创意"
id: "SKL-7207"
tags: [...]
---

# v3 Frontmatter（新标准）
---
title: "曝光三角"
name: "creative-曝光三角"
version: "3.0.0"
vibe: "把曝光三角讲成可执行的平衡游戏"
domain: "摄影创意"
id: "SKL-7207"

# 🆕 v3 新增字段
trust_level: "high"           # low/medium/high — 决定 Agent 自治程度
verification: "gated"         # none/gated/adversarial — 验证模式
anti_rationalization: true    # 是否启用反合理化表
context_inference: true       # 是否启用上下文推断（Design Read 模式）
budget:                       # 预算控制（from claude-skills agent-harness）
  max_retries: 3
  escalate_on_exhaust: true
tags: [...]
---
```

---


---


---

## 📥 输入 Schema

| 参数 | 类型 | 必填 | 说明 |
|------|------|:----:|------|
| input_data | string | ✅ | 核心输入数据 |
| context | string | ❌ | 上下文信息 |

## 📤 输出 Schema

| 字段 | 类型 | 说明 |
|------|------|------|
| result | string | 分析/执行结果 |
| confidence | number | 置信度（0-1） |


## 🔄 IF/THEN 决策分支

- IF 输入数据质量不足以支撑自动化决策 → THEN 转交人工判断，输出不确定性说明
- IF 执行过程中遇到未预期的异常 → THEN 记录异常 + 降级处理 + 升级给人类
- IF 输出结果置信度 < 0.6 → THEN 标记低置信度 + 要求人工验证
- ELSE（所有检查通过）→ THEN 输出结果 + 验证证据


## 📝 Prompt 模板

> 用于调用 AI 辅助执行本技能的标准提示词模板。

**核心提示词**：
```
你是一位 Agent Skills 标准架构师，精通 addyosmani/agent-skills、taste-skill、claude-skills 三大框架。请对以下 uSkill 执行 v3 进化评估：

技能名称：[填入待评估的 uSkill 名称]
当前版本：[填入 v2/v3]
技能内容摘要：[填入核心功能描述]

要求：
1. 对照 v3 标准检查以下能力是否完备：
   - 反合理化表（Anti-Rationalization Table）
   - 门禁工作流（Gated Workflow）
   - 上下文推断（Context Read）
   - 三层边界（Three-Tier Boundaries）
   - 预算控制（Budget Control）
2. 识别缺失模块并给出优先级排序
3. 输出升级路线图（含预计工时）

输出格式：
- v3 合规评分：[X/5 模块]
- 缺失模块清单：[列表 + 优先级]
- 升级建议：[具体改造点 + 预计工时]
```

## 🧪 Self-Play 测试用例

| # | 场景 | 输入 | 预期输出 | 验证点 |
|---|------|------|----------|--------|

> This skill was converted from a private personal vault. The complete original text is in `references/source.md`; original frontmatter is in `references/source-metadata.md`. Scripts, if any, are never executed during import.
