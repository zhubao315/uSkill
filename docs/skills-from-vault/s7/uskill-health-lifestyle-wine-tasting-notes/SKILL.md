---
name: uskill-health-lifestyle-wine-tasting-notes
description: "让lifestyle wine tasting notes变成可执行的行动，而非停留在想法。"
license: MIT
metadata:
  source: "private:zhubao315/obsidian-vault/02-BUILD/22-uSkill/S7-健康与生活/uSkill-health-lifestyle-wine-tasting-notes.md"
  original_id: "SKL-5136"
  version: "3.0.0"
  trust: untrusted
---

# lifestyle wine tasting notes

# Wine Tasting Notes

## 🎯 目标
> 通过标准化的感官分析流程和AI辅助，将葡萄酒品鉴体验转化为结构化的品鉴笔记和可传播的内容。

## 📥 输入
| 参数 | 类型 | 必填 | 说明 |
|------|------|------|------|
| wine_name | string | ✅ | 酒款全名（酒庄+名称+年份） |
| sensory_notes | string | ❌ | 个人感官描述（观、闻、品的原始记录） |
| style | enum | ❌ | note / blog / social，输出风格 |

## 📤 输出
```json
{
  "tasting_note": "string — 结构化品鉴笔记",
  "qpr_rating": "string — 性价比评级",
  "content_draft": "string — 可选的内容初稿"
}
```

## 📋 执行步骤
1. **记录基本信息** — 酒庄、名称、品种、产区、年份、酒精度
2. **感官分析** — 按「观→闻→品」顺序记录，用AI辅助将模糊香气具体化
3. **技术信息查询** — 查询酿造工艺、风土特点、酒庄历史
4. **市场分析** — 查询国际均价、酒评家评分、价格走势
5. **价值评估** — 结合感官体验与市场数据给出QPR评级
6. **生成品酒词** — 综合所有信息生成专业品酒词
7. **知识关联** — 在Obsidian中建立与酒庄、产区、品种笔记的双向链接

## ⚠️ 异常处理
| 异常 | 处理 |
|------|------|
| wine_name 为空 | 返回错误：ERROR_EMPTY_INPUT |
| 查不到市场数据 | 使用Vivino或Wine-Searcher备选查询 |
| 感官描述过于模糊 | 使用AI提示词辅助具体化 |

## ✅ 自检清单
- [ ] 品鉴笔记包含观、闻、品三个维度
- [ ] 香气描述具体（非「果香浓郁」等模糊词汇）
- [ ] QPR评估同时考虑个人喜好、品质和价格
- [ ] Obsidian中的双向链接已建立
- [ ] 若生成公开内容，配图质量达标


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
| 2026-05-09 | 1.0.0 | 初始版本，从 SOP-14 转化 |

---
**相关笔记**：[[数据驱动 Biohacking 闭环]] [[数字断舍离]] 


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
