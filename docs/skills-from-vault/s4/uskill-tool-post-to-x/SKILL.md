---
name: uskill-tool-post-to-x
description: "让X(Twitter)发布变成可执行的行动，而非停留在想法。"
license: MIT
metadata:
  source: "private:zhubao315/obsidian-vault/02-BUILD/22-uSkill/S4-商业运营与增长/uSkill-tool-post-to-x.md"
  original_id: "SKL-7098"
  version: "3.0.0"
  trust: untrusted
---

# X(Twitter)发布

description: |
  当用户需要社交媒体/X时使用此 Skill。
  触发词包括：'发推'、'发Twitter'、'post to X'、'tweet'、'share on X'。
  这是一个已安装的可执行工具参考卡片，指向实际工具：`baoyu-post-to-x`。

---

# 🐦 X(Twitter)发布

## 🎯 目标

> 发布内容和文章到X(Twitter)。支持普通帖子（图片/视频）和X Articles（长文Markdown）。

**工具类型**：已安装可执行技能 | **实际路径**：`~/.claude/skills/baoyu-post-to-x/SKILL.md`

---

## 📥 触发条件

| 条件 | 说明 |
|------|------|
| 触发词 | '发推'、'发Twitter'、'post to X'、'tweet'、'share on X' |
| 工具依赖 | Chrome Extension / CDP |
| 分类 | 社交媒体/X |

---

## 🔧 执行方式

此技能已作为 Claude Code skill 安装在 `~/.claude/skills/baoyu-post-to-x/` 目录下。

**调用方法**：在对话中使用 `/post-to-x` 或直接描述需求，Agent 会自动加载对应 skill 执行。

**完整文档**：`~/.claude/skills/baoyu-post-to-x/SKILL.md`

---

## 📋 与其他 uSkill 的关系

- **上游**：此工具可被 `uSkill-agent-循环工程统一调度入口` 调度使用
- **下游**：生成的内容可流入 `uWise` 知识词条或 `uRead` 读书笔记
- **协作**：与同类别 uSkill 配合使用，如配图类工具可组合使用

---

## 📝 自检清单

- [ ] 是否在正确的场景触发了此工具？
- [ ] 工具参数是否正确配置？
- [ ] 输出是否符合预期格式？
- [ ] 是否需要与其他工具组合使用？

---

*关联：[[uSkill-agent-循环工程统一调度入口]] · [[uSkill-agent-全局审计专项循环]] · [[Home]]*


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
