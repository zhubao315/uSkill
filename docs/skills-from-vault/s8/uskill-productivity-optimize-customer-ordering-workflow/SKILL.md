---
name: uskill-productivity-optimize-customer-ordering-workflow
description: "让productivity optimize customer ordering workflow变成可执行的行动，而非停留在想法。"
license: MIT
metadata:
  source: "private:zhubao315/obsidian-vault/02-BUILD/22-uSkill/S8-效率与工具/uSkill-productivity-optimize-customer-ordering-workflow.md"
  original_id: "SKL-5065"
  version: "3.0.0"
  trust: untrusted
---

# productivity optimize customer ordering workflow

> 一句话：为住宿/服务类业务设计标准化“下单-咨询”流程，用自动回复降人工、提转化。**只给结构与检查项，不给虚构转化率/工时数字**；具体数字需用真实数据回测。

## 1. 输入 Schema（3 项）

| 参数 | 类型 | 必填 | 说明 |
|---|---|---|---|
| `business_type` | string | ✅ | 住宿/餐饮/服务等 |
| `platform` | string | ✅ | 美团/携程/自有渠道等 |
| `contact_channels` | array | ✅ | 电话/微信/在线客服等 |

## 2. 输出 Schema（3 项）

```json
{
  "workflow_diagram": "string — 客户下单流程图",
  "auto_reply_templates": "array — 各场景自动回复模板",
  "conversion_checkpoints": "array — 关键转化节点"
}
```

## 3. 下单-咨询流程（5 段）

| 段 | 动作 | 自动化 |
|---|---|---|
| 1 | 获客/进线 | 来源追踪 |
| 2 | 咨询 | 自动回复常见问题 |
| 3 | 报价/下单 | 模板 + 确认关键信息 |
| 4 | 确认/支付 | 提醒 + 凭证 |
| 5 | 服务后 | 跟进 + 评价邀请 |

## 4. 关键转化节点 `conversion_checkpoints`

- 进线→首次回复时长（目标：越短越好，但**具体阈值用真实数据定**）。
- 咨询→报价。
- 报价→下单。
- 下单→确认。
- 服务后→复购/评价。

**不要填虚构转化率。** 先埋点测量，再定目标。

## 5. 自动回复模板（至少覆盖 6 场景）

| 场景 | 模板要点 |
|---|---|
| 营业时间/地址 | 固定信息 |
| 价格/套餐 | 清晰分档，不隐藏费用 |
| 可用性/预订 | 查可用 → 引导下单 |
| 常见问题 | FAQ |
| 无法回答 | 转人工 + 预计时长 |
| 售后 | 退改政策 + 渠道 |

模板可做，但**不能用模板掩盖真实可用性**。

## 6. 失败模式

| 现象 | 根因 | 修法 |
|---|---|---|
| 自动回复答非所问 | 模板太死 | FAQ + 转人工兜底 |
| 转化率虚构 | 无埋点 | 先测量再定目标 |
| 隐藏费用 | 模板只报起步价 | 明示全部费用 |
| 转人工无响应 | 无兜底 | 记录 + SLA |
| 平台差异忽略 | 套通用模板 | 按 `platform` 适配 |

## 7. 验收信号

- 流程图 + 6 场景模板 + 转化节点齐备。
- 埋点测量关键节点；无虚构数字。
- 自动回复降人工但不降体验。

## 8. 证据与延伸

- 具体转化率/工时需用真实数据回测，本卡不提供数字。
- 工作流优化另见本库效率与自动化笔记。

> This skill was converted from a private personal vault. The complete original text is in `references/source.md`; original frontmatter is in `references/source-metadata.md`. Scripts, if any, are never executed during import.
