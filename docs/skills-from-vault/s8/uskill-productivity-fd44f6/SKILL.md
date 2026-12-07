---
name: uskill-productivity-fd44f6
description: "让后室隔离协议变成可执行的行动，而非停留在想法。"
license: MIT
metadata:
  source: "private:zhubao315/obsidian-vault/02-BUILD/22-uSkill/S8-效率与工具/uSkill-productivity-后室隔离协议.md"
  original_id: "SKL-6916"
  version: "3.0.0"
  trust: untrusted
---

# 后室隔离协议

---

# 后室隔离协议 — Arrière-boutique 精神主权 Protocol

## 🎯 目标
在职场高频拉扯、社交熵增、AI 时代信息过载中，每天锁定一段不可侵犯的精神领地——对外只借出技能，绝不借出灵魂。

**核心原则：** `精神主权 = 隔离时长 × 身份分离度`

## 🔧 执行协议

### Phase 1: 物理隔离
- 每日设定 **30 分钟"零连接沙箱时间"**
- 断开网络、关闭通知、不与人交谈
- 地点可以是物理空间（书房角落）或心理空间（固定仪式）

### Phase 2: 身份剥离
- 明确区分：此刻我不是父亲/员工/公民，只是一个**正在观察自己的人**
- 任何外部角色需求都标记为"待处理"而非"即时应激"
- 关键心态：**我拥有这些角色，而不是被这些角色拥有**

### Phase 3: 矛盾记录
- 不写流水账，记录今日心智的真实矛盾
- Prompt："今天即使在表现得确信【____】的时候，我脑中的怀疑代理其实在想【____】"
- 诚实解耦社会面具与内在状态

## 📎 关联
- 源：[[B9-哲学宗教-蒙田随笔_MSH_v3]]
- [[uSkill-agent-元认知防火墙]]
- [[蒙田后室理论：在喧嚣中保留精神主权]]

## 实践方法

1. **学习路径**：从uSkill-productivity-后室隔离协议的基础概念入手，逐步深入高级应用
2. **实践场景**：在真实项目中应用，记录经验与反思
3. **持续优化**：定期复盘，迭代改进方法论

## 关联
- [[∑ uSkill]]

## 应用场景

- **日常场景**：uSkill-productivity-后室隔离协议的基础应用
- **进阶场景**：uSkill-productivity-后室隔离协议的高阶用法
- **跨领域迁移**：将uSkill-productivity-后室隔离协议的方法应用到其他领域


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
你是一位深度工作隔离协议专家，专注于设计无干扰的深度专注环境和时间隔离机制。请根据以下输入执行操作：
输入：[描述当前工作环境和干扰源]
要求：[设计隔离协议，包含环境设置、通知规则和恢复流程]
输出格式：[隔离协议清单，含前置条件、执行步骤和退出条件]
```

**使用说明**：
- 输出格式可根据需要修改

## 🧪 Self-Play 测试用例

| # | 场景 | 输入 | 预期输出 | 验证点 |
|---|------|------|----------|--------|

> This skill was converted from a private personal vault. The complete original text is in `references/source.md`; original frontmatter is in `references/source-metadata.md`. Scripts, if any, are never executed during import.
