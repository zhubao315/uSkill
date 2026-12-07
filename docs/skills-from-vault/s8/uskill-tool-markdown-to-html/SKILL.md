---
name: uskill-tool-markdown-to-html
description: "让Markdown转文档变成可执行的行动，HTML 与专业 Word 一键产出。"
license: MIT
metadata:
  source: "private:zhubao315/obsidian-vault/02-BUILD/22-uSkill/S8-效率与工具/uSkill-tool-markdown-to-html.md"
  original_id: "SKL-7104"
  version: "3.1.0"
  trust: untrusted
---

# Markdown转文档（HTML·Word）

description: |
  当用户需要文档/格式转换时使用此 Skill。
  触发词包括：'markdown转html'、'md转html'、'convert md to html'、'微信外链转底部引用'、
  '转word'、'转docx'、'md转word'、'技术方案word'、'生成word文档'。
  v3.1.0 起指向库内本地组件：`09-REFERENCE/93-脚本/md_to_docx.py`
  （Markdown → 封面 + 目录 + 中文专业版式的 .docx；HTML 走 pandoc 单行）。

---

# 🌐 Markdown转文档（HTML · Word）

## 🎯 目标

> 将 Markdown 转换为可交付文档：**Word（.docx，封面 + 目录 + 中文专业版式）** 或 带样式 HTML（兼容微信主题）。

**工具类型**：库内本地组件（v3.1.0 升级） | **实际路径**：`09-REFERENCE/93-脚本/md_to_docx.py`

> ⚠️ v3.0.0 指向的 `~/.claude/skills/baoyu-markdown-to-html` 已不存在（死链），本版改为本地 pandoc + python-docx 组件，离线可用、验收内置。

---

## 📥 触发条件

| 条件 | 说明 |
|------|------|
| 触发词 | 'markdown转html'、'md转html'、'转word'、'md转docx'、'技术方案word'、'生成word文档' |
| 工具依赖 | pandoc ≥2.x + python-docx ≥1.0（组件自动校验，缺失即报错） |
| 分类 | 文档/格式转换 |

---

## 🔧 执行方式

**Word 技术方案（主能力）**：

```bash
python3 09-REFERENCE/93-脚本/md_to_docx.py INPUT.md [-o OUT.docx] \
    [--title 封面标题] [--subtitle "技术方案 · v1.0"] [--date YYYY-MM-DD] \
    [--header 页眉] [--no-toc] [--toc-depth 2] [--force-ref]
```

- 自动预处理：去 YAML frontmatter · `[[wikilink]]` → 纯文本 · 首个 H1 提为封面标题 · 其余标题提升一级（避开代码围栏）
- 自动版式：A4 · 封面独立页 · 目录（打开时自动更新域）· 黑体标题 / 宋体正文 1.5 倍行距 · 表格网格 + 表头底纹 + 跨页重复 · 页眉 + 页脚页码
- 样式缓存：`.runtime/cache/md_to_docx/reference_v1.docx`（`--force-ref` 重建）
- 内置验收：封面/目录/页眉/页码四项 + 段落表格计数，失败非零退出

**HTML（辅助能力）**：

```bash
pandoc INPUT.md -f gfm -s -o OUTPUT.html --metadata title="标题"
```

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
