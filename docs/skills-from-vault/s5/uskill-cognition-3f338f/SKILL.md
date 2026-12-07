---
name: uskill-cognition-3f338f
description: "让知识缺口识别变成可执行的行动，而非停留在想法。"
license: MIT
metadata:
  source: "private:zhubao315/obsidian-vault/02-BUILD/22-uSkill/S5-认知与学习/uSkill-cognition-知识缺口识别.md"
  original_id: "SKL-6951"
  version: "3.0.0"
  trust: untrusted
---

# 知识缺口识别

> 一句话：知识缺口不是「我不知道什么」，而是「我以为知道、其实有洞」。本库有现成的机械化检测——用 `link_checker` / `frontmatter_check` / `placeholder_scan` / `weekly_vault_audit` 找出 5 类可测缺口，比靠感觉可靠。

## 1. 五类缺口（对应本库真实检测器）

| 维度 | 定义 | 检测工具（`09-REFERENCE/93-脚本/`） | 阈值（`AGENTS.md` 口径） |
|---|---|---|---|
| 概念覆盖 | 核心概念无实体笔记 | `frontmatter_check` + 人工 | 核心概念 100% 有落点 |
| 引用缺口 | 高频 `[[双链]]` 无对应文件 | `link_checker --full` / `link_repair` | **断链 0 目标 / 0 引用** |
| 格式缺口 | 必填 FM 缺失 | `frontmatter_check` | **无 FM → 拒收（G0）** |
| 标签缺口 | 非白名单标签 | `tag_audit` | **非标标签 0**（G6） |
| 孤岛缺口 | 无入链/无出链 | `weekly_vault_audit.py` | 入链 ≥1 且出链 ≥2（G1） |
| 注水缺口 | 占位/模板内容 | `placeholder_scan` | **G2 禁止模板注水** |

（原 4 维「领域平衡 / MOC 覆盖」保留，但并入上述机械化检测。）

## 2. 可运行命令

```bash
python3 09-REFERENCE/93-脚本/link_checker.py --full
python3 09-REFERENCE/93-脚本/frontmatter_check.py
python3 09-REFERENCE/93-脚本/placeholder_scan.py
python3 09-REFERENCE/93-脚本/tag_audit.py
python3 09-REFERENCE/93-脚本/weekly_vault_audit.py
python3 09-REFERENCE/93-脚本/index_count_board.py
bash   09-REFERENCE/93-脚本/quality_gate.sh      # 8 项串联审计
```

## 3. 孤岛双口径（本库明确定义）

- `islands_no_inlink`：无入链（历史口径）。
- `islands_isolated`：无入链**且**无出链（更严格，「孤岛」直觉）。
- 两个值同时输出，保留历史可比性。
- **预期孤岛白名单**：书籍 `/出版*/` 下的章节笔记、结构型同名等，不计入有效孤岛。

## 4. 本库的 G0–G7 准入闸门

| # | 规则 |
|---|---|
| G0 | 格式契约门：必填 FM 缺失则拒收 |
| G1 | 拓扑锚定门：`01-BRAIN/` 新笔记入链 ≥1、出链 ≥2，否则只进 Inbox |
| G2 | 禁止模板注水：无占位问句/通用场景/`**XX提示**` |
| G3 | 禁止重复即新增：先检索，已存在则合并 |
| G4 | 骨架限期：`status: 种子` 30 天内三选一 |
| G5 | 索引须同步：改目录后更新 `∑` 计数 |
| G6 | 单一 home：同主题一个正本 |
| G7 | 红队事实一致门：确定性预测/策略须过 Critic 才标「成熟」 |

缺口识别的输出应回灌到这些闸门。

## 5. 优先级排序（不是每个缺口都值得补）

`优先级 = 缺口影响面 × 被引用频率 × (1 − 填补成本归一化)`

| 分数 | 动作 |
|---|---|
| 高 × 高引用 × 低成本 | **立即补** |
| 高 × 高引用 × 高成本 | 先建骨架 `status: 种子` |
| 低 × 低引用 | 忽略或标记 |
| 断链指向空 | 补目标或改链，不新建空壳 |

不要为了「断链 0」去创建内容为空的目标笔记——那只是把缺口藏起来。

## 6. 流程

1. 跑 `quality_gate.sh` 拿机械结果。
2. 人工补「概念覆盖」：列出领域核心 20 个概念，逐个查实体。
3. 按优先级排序，每周补 5 个。
4. 复跑检测，确认断链/无FM/非标标签回落。
5. 改目录后 `index_count_board` 同步 `∑` 计数（G5）。

## 7. 失败模式

| 现象 | 根因 | 修法 |
|---|---|---|
| 断链为 0 但内容空 | 建空壳目标 | 不创建空目标，标记真缺口 |
| 只看数字不看内容 | 过度指标化 | 加概念覆盖人工检查 |
| 补完又断 | 未加双链 | 新笔记入链≥1 出链≥2 |
| 标签乱增 | 未走白名单 | `tag_audit` 归类到 15+11+6+20 |
| 孤岛涨 | 只建不链 | 补入链/出链 |

## 8. 验收信号

- `link_checker`：断链 0；`frontmatter_check`：无 FM 0；`tag_audit`：非标 0。
- `quality_gate.sh` 8 项全过。
- 每周缺口清单产出 + 每周补 5 个 + 复跑确认。

## 9. 证据与延伸

- 全局审计循环：[[uSkill-agent-全局审计专项循环]]
- 规范来源：[[AGENTS]]、[[CLAUDE]]
- 孤岛治理：[[uSkill-tool-island-governance]]
- 元认知：[[元认知]]、[[uSkill-cognition-skillopt-技能优化]]

> This skill was converted from a private personal vault. The complete original text is in `references/source.md`; original frontmatter is in `references/source-metadata.md`. Scripts, if any, are never executed during import.
