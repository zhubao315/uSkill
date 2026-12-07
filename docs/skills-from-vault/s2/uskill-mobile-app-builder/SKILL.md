---
name: uskill-mobile-app-builder
description: "移动端不是桌面端的缩水版——是完全不同的交互范式。"
license: MIT
metadata:
  source: "private:zhubao315/obsidian-vault/02-BUILD/22-uSkill/S2-技术架构与安全/uSkill-mobile-app-builder.md"
  original_id: "SKL-6501"
  version: "3.0.0"
  trust: untrusted
---

# 移动应用开发

description: |
  当用户需要开发 iOS/Android 应用、跨平台开发、移动端性能优化时使用此 Skill。
  触发词：'移动开发'、'iOS'、'Android'、'React Native'、'Flutter'、'移动端优化'。

# 移动应用开发

## 🎯 目标
构建在低端设备上也能流畅运行的移动应用。

## 📥 输入
| 参数 | 类型 | 必填 | 默认值 | 说明 |
|------|------|:----:|--------|------|
| `platform` | enum | ✅ | — | `ios` / `android` / `cross_platform` |
| `framework` | enum | ❌ | `"flutter"` | `native` / `react_native` / `flutter` / `swiftui` |
| `app_type` | enum | ❌ | `"consumer"` | `consumer` / `enterprise` / `tool` |

## 📋 执行步骤
1. **平台适配** — 遵循 iOS HIG / Material Design
2. **性能优化** — 启动时间 <2s、内存控制、帧率稳定
3. **离线支持** — 无网络时的降级体验
4. **触控设计** — 目标 ≥44pt、手势自然、反馈及时
5. **发布流程** — 应用商店审核要点、元数据优化

## 📝 自检清单
- [ ] 低端设备是否测试过？
- [ ] 启动时间是否 <2s？
- [ ] 触控目标是否 ≥44pt？
- [ ] 离线场景是否有降级？
- [ ] 应用商店元数据是否优化？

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
| 2026-07-03 | 1.0.0 | 初始版本 |


---


---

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

> This skill was converted from a private personal vault. The complete original text is in `references/source.md`; original frontmatter is in `references/source-metadata.md`. Scripts, if any, are never executed during import.
