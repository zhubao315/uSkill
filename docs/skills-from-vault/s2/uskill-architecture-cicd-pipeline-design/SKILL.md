---
name: uskill-architecture-cicd-pipeline-design
description: "CICD流水线设计"
license: MIT
metadata:
  source: "private:zhubao315/obsidian-vault/02-BUILD/22-uSkill/S2-技术架构与安全/uSkill-architecture-cicd-pipeline-design.md"
  original_id: ""
  version: "3.0"
  trust: untrusted
---

# CICD流水线设计

# CICD流水线设计

> 构建自动化从代码提交到生产部署的全链路交付流水线。

## 流水线阶段

```
代码提交 → 构建 → 单元测试 → 集成测试 → 安全扫描 → 预发布 → 灰度发布 → 全量发布
```

## 核心实践

| 实践 | 说明 |
|------|------|
| ** trunk-based 开发** | 主干开发，短生命分支（<1天） |
| **自动化测试** | 覆盖率 ≥ 80%，流水线门禁 |
| **基础设施即代码** | Terraform/Pulumi 管理环境 |
| **蓝绿/金丝雀发布** | 降低发布风险，支持快速回滚 |
| **Feature Flag** | 代码部署与功能发布解耦 |

## 工具链选型

| 阶段 | 工具选项 |
|------|---------|
| CI | GitHub Actions, GitLab CI, Jenkins |
| 构建 | Docker, BuildKit, Kaniko |
| 测试 | Jest, Pytest, Cypress |
| 部署 | ArgoCD, Flux, Spinnaker |
| 监控 | Prometheus, Datadog, Sentry |

## 设计原则

1. **快速反馈**：构建 < 10min，测试 < 20min
2. **可重复**：环境无关，随时可重跑
3. **可观测**：每阶段有日志和指标
4. **可回滚**：任何版本都能一键回退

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

## 🧪 Self-Play 测试用例

| # | 场景 | 输入 | 预期输出 | 验证点 |
|---|------|------|----------|--------|

## 相关

- `GitOps`
- [[Kubernetes]]
- [[DevOps文化]]

---

## 📥 输入 Schema

| 参数 | 类型 | 必填 | 说明 |
|------|------|:----:|------|
| input_data | string | ✅ | 核心输入数据 |
| context | string | ❌ | 上下文信息 |
| options | object | ❌ | 可选配置参数 |

## 📤 输出 Schema

| 字段 | 类型 | 说明 |
|------|------|------|
| result | string | 分析/执行结果 |
| confidence | number | 置信度（0-1） |
| summary | string | 结果摘要 |

## 🔄 IF/THEN 决策分支

## ⚠️ 异常处理

| 异常类型 | 触发条件 | 处理方式 |
|---------|---------|---------|
| 输入缺失 | 必填参数为空 | 提示用户补充输入 |
| 格式错误 | 输入格式不符合要求 | 给出格式示例 + 重新输入 |
| 执行超时 | 单次执行超过阈值 | 降级处理 + 记录日志 |
| 结果异常 | 输出明显不合理 | 标记异常 + 人工复核 |

## ✅ 质量自检

- [ ] 核心内容完整无遗漏
- [ ] 符合相关规范要求

## 💡 使用示例

**场景 1**：标准操作 — 按流程执行，输出符合预期的结果
**场景 2**：异常处理 — 遇到边界情况时的降级处理
**场景 3**：批量执行 — 多个输入的批处理模式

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

## 📝 Prompt 模板

```
请根据以下输入执行操作：
```

## 🎯 技能概述

> 本技能提供标准化操作流程，帮助用户高效完成相关任务。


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

---

> This skill was converted from a private personal vault. The complete original text is in `references/source.md`; original frontmatter is in `references/source-metadata.md`. Scripts, if any, are never executed during import.
