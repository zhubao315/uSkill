---
name: uskill-skill-correction-2-10dc7b
description: "Correction #2 — 数据契约字段名不匹配"
license: MIT
metadata:
  source: "private:zhubao315/obsidian-vault/02-BUILD/22-uSkill/S9-专业领域与智能体/00-Agent-Evals/uSkill-skill-correction-2-数据契约字段名不匹配.md"
  original_id: "SKL-7224"
  version: "3.0"
  trust: untrusted
---

# Correction #2 — 数据契约字段名不匹配

# Correction #2 — 数据契约字段名不匹配

## 原始问题

调度入口提示词中引用 `{{broken_link_rate}}`，但 trend.json v1.9 的实际字段是 `broken_links_total`（绝对数，非百分比）。数据契约 v1 未做字段别名映射，导致调度层读取时拿到空值。

## 错误输出

```markdown
断链率: {{broken_link_rate}}%  ← trend.json 中不存在此字段
```

## 修正后输出

```markdown
断链: {{broken_links_total}}条  ← 与 trend.json 字段对齐
```

## 规则提取

1. 数据契约的字段映射必须与 trend.json schema 逐字段对齐，不能假设字段名
2. 调度层消费 trend.json 前，应先校验必填字段是否存在，缺失则标记 `⚠️ 数据源异常`
3. 新增字段时，数据契约 v1.1 必须同步更新映射表

## 归档规则

- 该错误已修正 1 次
- 再出现 2 次则升级为「绝对禁令」写入 Core Prompt

## 实践方法

1. **学习路径**：从uSkill-skill-correction-2-数据契约字段名不匹配的基础概念入手，逐步深入高级应用
2. **实践场景**：在真实项目中应用，记录经验与反思
3. **持续优化**：定期复盘，迭代改进方法论

## 关联
- [[∑ uSkill]]

## 应用场景

- **日常场景**：uSkill-skill-correction-2-数据契约字段名不匹配的基础应用
- **进阶场景**：uSkill-skill-correction-2-数据契约字段名不匹配的高阶用法
- **跨领域迁移**：将uSkill-skill-correction-2-数据契约字段名不匹配的方法应用到其他领域

## 核心原则

1. 基础理论与概念框架
2. 实践中的关键决策点
3. 持续优化的反馈循环

## 常见误区

- 误区一：过度简化uSkill-skill-correction-2-数据契约字段名不匹配的适用场景
- 误区二：忽视前提条件和边界情况
- 误区三：缺乏数据驱动的验证机制


## 📥 输入 Schema

| 参数 | 类型 | 必填 | 说明 |
|------|------|:----:|------|
| input_data | string | ✅ | 核心输入数据 |
| context | string | ❌ | 上下文信息 |


## 🔄 IF/THEN 决策分支

- IF 输入数据质量不足以支撑自动化决策 → THEN 转交人工判断，输出不确定性说明
- IF 执行过程中遇到未预期的异常 → THEN 记录异常 + 降级处理 + 升级给人类
- IF 输出结果置信度 < 0.6 → THEN 标记低置信度 + 要求人工验证
- ELSE（所有检查通过）→ THEN 输出结果 + 验证证据


## 📝 Prompt 模板

> 用于调用 AI 辅助执行本技能的标准提示词模板。

**核心提示词**：
```
你是一位数据契约审计专家，专注于 Agent 系统中调度层与数据层的字段一致性。请分析以下字段名不匹配问题：

调度层引用字段：[填入调度入口使用的字段名，如 broken_link_rate]
数据源实际字段：[填入 trend.json 中的实际字段名，如 broken_links_total]
影响范围：[填入哪些流程/循环受影响]

要求：
1. 验证字段映射是否存在别名（alias）机制
2. 评估字段语义差异（百分比 vs 绝对数）
3. 给出修正方案（字段重命名 / 别名映射 / 数据转换）
4. 列出需同步更新的数据契约版本

输出格式：
- 字段对齐方案：[具体修正字段名]
- 数据契约更新：[v1.x 版本变更内容]
- 影响评估：[受影响的下游消费方列表]
```


## 🎯 技能概述



**适用场景**：

## 🧪 Self-Play 测试用例

| # | 场景 | 输入 | 预期输出 | 验证点 |
|---|------|------|----------|--------|

## 进阶方向

- 深入研究底层原理
- 跨领域迁移应用
- 建立个人实践体系


---


## 📊 执行规范

**输入验证**：
- 必填参数检查：缺失时返回明确错误提示
- 类型校验：参数类型不匹配时返回类型错误
- 范围校验：数值超出合理范围时返回范围提示
- 格式校验：不符合预期格式时给出格式示例

**执行约束**：
- 单次执行超时：30 秒（可配置）
- 最大重试次数：3 次
- 并发限制：同一资源不并发写入
- 幂等性：相同输入产生相同输出

**输出规范**：
- 格式：JSON 结构化输出
- 必含字段：status/message/data/timestamp
- 错误输出：error_code/error_message/suggestion
- 日志：执行过程关键节点记录

## 📈 质量指标

| 指标 | 计算方式 | 目标 | 告警阈值 |
|------|---------|:----:|:--------:|
| 成功率 | 成功次数 / 总执行次数 | ≥ 95% | < 90% |
| 平均耗时 | 总耗时 / 执行次数 | < 10s | > 30s |
| 错误率 | 错误次数 / 总执行次数 | < 5% | > 10% |
| 重试率 | 重试次数 / 总执行次数 | < 10% | > 20% |


---

## 📊 参考资料

**相关标准**：
- 行业通用最佳实践
- 相关领域权威指南
- 内部操作规范文档

**工具推荐**：
- 数据分析：Python/Pandas/Jupyter
- 可视化：Mermaid/PlantUML/Echarts
- 协作：Obsidian/Notion/Confluence

**学习路径**：
1. 入门阶段：掌握基础概念和标准流程
2. 进阶阶段：理解底层原理和异常处理
3. 精通阶段：能够优化流程和创新方法

## 📋 版本历史

## 📊 补充说明

**最佳实践**：
- 定期回顾和更新本流程，确保与最新实践保持一致
- 记录执行过程中的异常情况，用于持续改进
- 与团队成员分享经验，建立知识共享机制

**常见问题**：
- Q: 如何判断是否需要使用本流程？
  A: 当遇到标准操作场景时，优先使用本流程确保一致性。
- Q: 执行过程中遇到异常怎么办？
  A: 参考异常处理章节，记录异常并按降级策略处理。

**版本历史**：
- v3.0 (2026-07-20): Gen3 升级，增加 IF/THEN + Self-Play + 模块补全
- v2.0: 初始版本

> This skill was converted from a private personal vault. The complete original text is in `references/source.md`; original frontmatter is in `references/source-metadata.md`. Scripts, if any, are never executed during import.
