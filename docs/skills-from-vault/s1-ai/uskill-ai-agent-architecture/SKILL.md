---
name: uskill-ai-agent-architecture
description: "让Agent架构设计变成可执行的行动，而非停留在想法。"
license: MIT
metadata:
  source: "private:zhubao315/obsidian-vault/02-BUILD/22-uSkill/S1-AI与数据工程/uSkill-ai-agent-architecture.md"
  original_id: "SKL-6868"
  version: "3.0.0"
  trust: untrusted
---

# Agent架构设计

> 边界：本卡只管「单 Agent 拓扑选型 + 运行时预算」，不管多 Agent 组织设计（→ [[Claude官方多智能体模式-Advisor与Orchestrator]]）与工具协议细节（→ [[MCP协议与AI Agent工具生态]]）。

## 1. 模式选择：先数步数，再谈架构

| 判据 | 阈值 | 选型 | 理由 |
|---|---|---|---|
| 工具调用步数 | ≤ 5 步 | ReAct | 规划开销 > 收益 |
| 工具调用步数 | 6–20 步且有依赖 | Plan-and-Execute | 先出 DAG，再逐步执行 |
| 并行子任务 | ≥ 2 个互不依赖 | Orchestrator-Worker | 墙钟时间按 max(子任务) 而非 sum |
| 输出质量门 | 有明确验收标准 | Reflection（最多 3 轮） | 每轮 +1 次 LLM 调用，成本 ×2 |
| 需要多种专业视角 | ≥ 2 个领域 | Multi-Agent | 单上下文装不下两套规则 |

反例：3 步以内的检索问答上多 Agent，延迟从 2s 涨到 9s，成功率不变——[[Agent架构设计模式]] 已记录同类误判。

## 2. 输入契约（5 字段）

- `task`：一句话目标 + 可验证完成条件（例：产出含 5 条带 URL 证据的对比表）。
- `tools`：工具清单，每项含 `name` / JSON Schema / 超时 / 是否幂等。
- `budget`：`max_steps`（默认 10）、`max_tokens`（默认 60k）、`max_usd`（默认 0.30）、`deadline_s`（默认 120）。
- `memory_scope`：`none` / `session` / `longterm`，默认 `session`。
- `risk_level`：`low` / `medium` / `high`；`high` 时任何写操作必须人工确认。

## 3. 运行时骨架（可执行伪代码）

```python
def run(task, tools, budget):
    ctx = [system_prompt, task]
    for step in range(budget.max_steps):
        msg = llm.chat(ctx, tools=tools.schema(), temperature=0.2)
        if msg.tool_calls:
            for call in msg.tool_calls:
                if not tools.allows(call.name):          # 白名单，防工具幻觉
                    ctx.append(tool_error(call, "TOOL_NOT_ALLOWED")); continue
                result = tools.call(call, timeout=30, retries=2)
                ctx.append(tool_result(call.id, truncate(result, 4000)))
        else:
            return msg.content
        if tokens(ctx) > budget.max_tokens * 0.7:      # 70% 触发压缩，不是 100%
            ctx = compress(ctx, keep_last=6)
    raise BudgetExceeded(f"steps={budget.max_steps}")
```

关键数值：工具结果单条截断 4,000 tokens；历史保留最近 6 轮；上下文用到 70% 就压缩，留 30% 给下一轮工具返回。

## 4. 工具设计 6 条硬规则

1. 命名用 `动词_名词`：`search_web`、`create_issue`，不用 `tool1`。
2. 描述 ≤ 1,024 字符，必须写清「什么时候不要用」。
3. 参数全部 JSON Schema，枚举值穷举；禁止 `object` 裸类型。
4. 写操作带 `idempotency_key`，服务端 24h 去重。
5. 超时 30s、重试 2 次、指数退避 1s/2s；第 3 次失败返回结构化错误而非抛异常。
6. 单次返回 ≤ 4,000 tokens，超出分页并给 `next_cursor`。

踩坑：工具描述写「执行代码」而不写沙箱边界，模型会把 `rm -rf` 也送进去——[[Agent沙箱深度对比与开源替代]] 有沙箱选型对照。

## 5. 记忆四层与容量

| 层 | 存储 | 容量 | 淘汰 |
|---|---|---|---|
| Working | 上下文窗口 | ≤ 70% window | 压缩摘要 |
| Episodic | `runs/*.jsonl` | 90 天 | 按天归档 |
| Semantic | 向量库 | 10 万 chunk 起 | 相似度 < 0.75 不回注 |
| Procedural | 技能卡 `SKL-*` | 489 张 | 季度复审 |

长期记忆写入前必须过三问：是否可复用到 ≥ 3 个任务？是否含 PII？是否有时间戳与来源？三问缺一不写。

## 6. 失败模式与处置

| 症状 | 根因 | 处置 |
|---|---|---|
| 同一工具连调 5 次 | 参数被模型改写漂移 | 锁定参数 + 回放上次成功参数 |
| 第 8 步后质量骤降 | 上下文腐烂（context rot） | 触发压缩，重注入任务卡 |
| 工具名不存在 | 工具幻觉 | 白名单校验 + 返回可用工具列表 |
| 重复下单/重复发信 | 重试非幂等 | `idempotency_key` + 服务端去重 |
| 死循环不收敛 | 无终止判据 | `max_steps=10` + 连续 2 轮无新信息即停 |

## 7. 验收信号（可测）

- 任务成功率 ≥ 85%（30 条黄金用例，跑 3 次取均值）。
- 工具调用成功率 ≥ 98%，`TOOL_NOT_ALLOWED` 占比 < 1%。
- P95 端到端延迟 ≤ 15s；单任务成本 ≤ $0.30。
- 预算超限必须显式报 `BudgetExceeded`，不允许静默截断。

## 8. 证据与延伸

- 模式对照与代码骨架：[[Agent架构设计模式]]、[[从零搭建一个Agent系统]]。
- 术语边界（Harness / Scaffold / Agent）：[[Agent术语Glossary（Harness-Scaffold-Agent边界）]]。
- 评测方法：[[Agent Eval（Agent 系统评测）]]；本库运行时契约见 `09-REFERENCE/93-脚本/agent_runtime.py`。

> This skill was converted from a private personal vault. The complete original text is in `references/source.md`; original frontmatter is in `references/source-metadata.md`. Scripts, if any, are never executed during import.
