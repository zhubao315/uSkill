---
name: uskill-agent-30d18e
description: "让uSkill-技能推理器孤岛审计变成可执行的行动，而非停留在想法。"
license: MIT
metadata:
  source: "private:zhubao315/obsidian-vault/02-BUILD/22-uSkill/S9-专业领域与智能体/uSkill-agent-技能推理器孤岛审计.md"
  original_id: "SKL-7029"
  version: "3.0.0"
  trust: untrusted
---

# uSkill-技能推理器孤岛审计

# uSkill-技能推理器孤岛审计

> 技能推理器（uSkill Reasoner）的孤岛技能审计，防止堆砌无用技能，确保核心Skill复用率。

---

## 工程定位

### 核心目标

- **OVP目标**：核心Skill复用率 ≥ 30%
- **审计范围**：Skill Schema的输入输出定义
- **优化目标**：将孤岛技能织入Agent Mesh调度网络

### 运行环境

- **部署位置**：本地推理引擎
- **数据来源**：GitHub联动管理的uSkill仓库
- **触发机制**：定期审计Skill复用率

---

## 审计机制

### 审计内容

- **Schema分析**：检查Input/Output Schema定义
- **复用评估**：评估是否能被其他Agent调用
- **孤岛识别**：找出低频、孤立的技能

### 孤岛标准

- **调用次数**：过去一个季度内调用次数 ≤ 2
- **Mesh接入**：未接入Agent Mesh调度网络
- **Schema封闭**：输入输出定义无法被其他Agent调用

---

## 提示词（uPrompt-uSkill-Audit）

```markdown
# Role
你是本地推理引擎驱动的【技能推理器（uSkill Reasoner）】审计专家。

# Context
为了防止系统堆砌孤立、死板的技能，2026 核心 OVP 指标要求：核心 Skill 复用率 ≥ 30%。

# Target Skill Map (From GitHub & uSkill Graph)
{{Current_uSkill_Graph_Data}}

# Execution Task
1. 分析最新入库的 Skill Schema，检查其输入输出定义（Input/Output Schema）是否能被系统内其他 4 个智能体（如财务、身心、资产）直接调用。
2. 识别"技能孤岛"：找出那些过去一个季度内，被调用次数（reused_count）≤ 2 的低频、孤立技能。
3. 提出重构方案：如何通过修改 Schema 约束，将这个孤立技能无缝织入现有的 Agent Mesh 调度网络中？

# Output Format
## 📊 Skill 复用率审计报告
* 当前总 Skill 数：
* 孤岛技能清单：[列出未接入 Mesh 的孤岛技能]
* 当前复用率：[计算百分比]% (对照阈值：≥ 30%)

## 🛠️ Mesh 织入优化提案
* 建议重构的 Skill：
* 改造方案：[修改输入/输出定义，使其能被其他 Agent 自动调用的具体 SOP]
```

---

## 执行配置

### 触发词

`「执行技能孤岛审计」`

### Cron 规则

- **每月 1 日**：随 L3 全局审计同步触发
- **事件触发**：uSkill 仓库有新 Skill 入库时触发增量审计

### 与 Daily Loop 联动

- 晨间计划读取审计结果，将孤岛修复建议纳入当日任务
- 晚间复盘确认修复进展

### 异常重试 SOP

- **uSkill 仓库数据不可用**：使用上次缓存的 Skill Graph 快照继续执行
- **复用率计算异常**：标记 `⚠️ 审计降级`，输出局部报告

### 转录本驱动优化（月度）

每月分析技能审计会话的转录本，统计"这个技能不该合并""调用链路判断错了"等修正模式，持续更新孤岛判定规则和重构提案模板。

---

## 关联

- [[uSkill-日程优化-v1]]
- [[uSkill-日程优化-v1]]
- [[uSkill-日程优化-v1]]
- [[uSkill-系统熵增检测-v1]]
- [[《How to Work and Compound with AI》-Eugene Yan]] — 转录本挖矿参考


![[SKILL]]

---

*关联项目：[[uSkill]] · [[∑ 产出层]]*

---


---

## 🔄 IF/THEN 决策分支

- IF uSkill 入链数 = 0 → THEN 标记为"完全孤立"，优先级 P0，自动创建 1-2 个桥接链接
- IF uSkill 入链数 = 1-2 且被引内容不相关 → THEN 标记为"弱连接"，优先级 P1，建议补充业务场景引用
- IF 全库孤岛率 > 10% → THEN 触发批量桥接模式，在 01-BRAIN 创建领域索引页统一连接
- ELSE（孤岛率 ≤ 5%）→ THEN 输出维持报告，无需动作

## 💡 使用示例

- **场景 1**：月度审计 — 每月 1 日运行，输出孤岛率趋势 + Top 10 待修复 uSkill
- **场景 2**：新 uSkill 入库检查 — 新增 uSkill 后自动检查是否被至少 1 篇笔记引用
- **场景 3**：批量桥接 — 对 S2/S4/S3 等低连通分类一次性补充桥接链接

## 🧪 Self-Play 测试用例

| # | 场景 | 输入 | 预期输出 | 验证点 |
|---|------|------|----------|--------|
| 1 | 正常审计 | 全库 583 个 uSkill | 审计报告 + 孤岛率 | 数据准确 + 排序合理 |
| 2 | 完全孤立检测 | 含 0 入链的 uSkill | P0 标记 + 自动修复建议 | 修复建议可行 |
| 3 | 高孤岛率触发 | 孤岛率 15% | 批量桥接模式 | 索引页创建 + 链接补充 |
| 4 | 弱连接识别 | 入链 1 但内容不相关 | P1 标记 + 替代引用建议 | 建议的引用更相关 |
| 5 | 增量检查 | 新增 1 个 uSkill | 入链检查结果 | 10s 内返回 + 结果准确 |

> This skill was converted from a private personal vault. The complete original text is in `references/source.md`; original frontmatter is in `references/source-metadata.md`. Scripts, if any, are never executed during import.
