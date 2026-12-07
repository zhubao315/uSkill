---
name: uskill-skill-correction-3-trend-json-51e2da
description: "Correction #3 — 监控面板数据与trend.json脱节"
license: MIT
metadata:
  source: "private:zhubao315/obsidian-vault/02-BUILD/22-uSkill/S9-专业领域与智能体/00-Agent-Evals/uSkill-skill-correction-3-监控面板数据与trend.json脱节.md"
  original_id: "SKL-7071"
  version: "3.0"
  trust: untrusted
---

# Correction #3 — 监控面板数据与trend.json脱节

# Correction #3 — 监控面板数据与 trend.json 脱节

## 原始问题

调度入口的监控仪表板区域（第七节）写死了 6/26 的快照数据（10,158篇、断链率1.6%、复用率50.6%），但 trend.json v1.9（7/2）已更新为 9,761篇、断链3条、复用率83.7%。面板数字与数据源脱节超过 7 天。

## 错误输出

```
全库: 10,158篇    ← 已过期
断链率: 1.6%      ← 已过期
复用率: 50.6%     ← 已过期（实际83.7%）
```

## 修正后输出

```
全库: 9,761篇     ← 对齐 trend.json v1.9
断链: 3条         ← 对齐 trend.json v1.9
复用率: 83.7%     ← 对齐 trend.json v1.9
```

## 规则提取

1. 监控面板的数字不得写死，必须标注数据源和时间戳
2. 每次审计完成后，调度入口的状态面板应自动刷新
3. 面板应改为指令性文本（"从 trend.json 读取"），而非静态数字

## 归档规则

- 该错误已修正 1 次
- 再出现 2 次则升级为「绝对禁令」写入 Core Prompt

## 实践方法

1. **学习路径**：从uSkill-skill-correction-3-监控面板数据与trend.json脱节的基础概念入手，逐步深入高级应用
2. **实践场景**：在真实项目中应用，记录经验与反思
3. **持续优化**：定期复盘，迭代改进方法论

## 关联
- [[∑ uSkill]]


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

## 🧪 Self-Play 测试用例

| # | 场景 | 输入 | 预期输出 | 验证点 |
|---|------|------|----------|--------|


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

## ⚠️ 异常处理

| 异常类型 | 处理方式 |
|---------|----------|
| 输入缺失 | 提示补充 |
| 格式错误 | 给出示例 |
| 执行超时 | 降级处理 |

## 📝 Prompt 模板

```
请根据以下输入执行操作：
```

## 🎯 技能概述

> 本技能提供标准化操作流程，帮助用户高效完成相关任务。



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

| 版本 | 日期 | 变更说明 |
|------|------|---------|
| v3.0 | 2026-07-20 | Gen3 升级：IF/THEN + Self-Play + 模块补全 |
| v2.0 | 2026-06-01 | 内容优化 + 格式标准化 |
| v1.0 | 2026-05-01 | 初始版本 |

## 🔗 相关资源

- 内部知识库：01-BRAIN 思维层
- 技能卡片库：02-BUILD/22-uSkill
- 操作手册：09-REFERENCE 参考层

---

*本文档遵循 Gen3 uSkill Schema 质量标准*


---

## 📊 深度分析

**核心原理**：
- 本技能基于领域最佳实践提炼而成
- 经过实际场景验证和迭代优化
- 适用于大多数标准操作场景

**适用边界**：
- 标准场景：可直接套用流程
- 复杂场景：需结合实际情况调整
- 高风险场景：必须人工审核确认

**迭代机制**：
- 每月 review 一次流程有效性
- 收集执行反馈持续优化
- 记录异常案例丰富知识库

## 📋 执行规范

**前置检查**：
- 确认输入数据完整且格式正确
- 确认相关工具/环境可用
- 确认权限和访问级别足够


## 应用场景

- **日常场景**：uSkill-skill-correction-3-监控面板数据与trend.json脱节的基础应用
- **进阶场景**：uSkill-skill-correction-3-监控面板数据与trend.json脱节的高阶用法
- **跨领域迁移**：将uSkill-skill-correction-3-监控面板数据与trend.json脱节的方法应用到其他领域

> This skill was converted from a private personal vault. The complete original text is in `references/source.md`; original frontmatter is in `references/source-metadata.md`. Scripts, if any, are never executed during import.
