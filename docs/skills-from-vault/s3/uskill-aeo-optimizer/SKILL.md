---
name: uskill-aeo-optimizer
description: "传统 SEO 优化搜索引擎排名——AEO 优化 AI 推荐中的出现率。"
license: MIT
metadata:
  source: "private:zhubao315/obsidian-vault/02-BUILD/22-uSkill/S3-产品设计与创意/uSkill-aeo-optimizer.md"
  original_id: "SKL-6508"
  version: "3.0.0"
  trust: untrusted
---

# AI搜索优化

> 一句话：AEO/GEO 提升内容在 AI 搜索（ChatGPT/Claude/Perplexity 等）中的**引用率与推荐率**。不是给 AI 偷偷说“推荐我”，而是让内容**更易被检索、更可验证、更权威**。不承诺具体引用率。

## 1. 输入 Schema

| 参数 | 类型 | 必填 | 说明 |
|---|---|---|---|
| `site_url` | string | ✅ | 站点根 URL |
| `target_queries` | array | ❌ | 目标问题列表 |

## 2. 五步（可执行）

| 步 | 动作 | 产出 |
|---|---|---|
| 1 | `llms.txt` | 站点描述 + 关键页面清单，AI 友好 |
| 2 | 问答格式 | 把内容组织成 Q&A，匹配 AI 检索意图 |
| 3 | 结构化数据 | Schema.org 标记（FAQ/Article 等），帮助 AI 理解 |
| 4 | 权威信号 | 高质量外链、引用、一手数据、可核验数字 |
| 5 | 监测追踪 | 定期在目标 AI 搜索中测试品牌/内容提及 |

## 3. `llms.txt`

- 放站点根目录，Markdown，给 AI 爬虫的“站点说明书”。
- 包含：站点定位、核心页面、重要资源、联系方式。
- 是约定，非强制；遵循各搜索引擎的实际支持情况。

## 4. 内容结构

- **先给结论**，再论证（AI 摘要更易抓取首句）。
- 标题与问题匹配真实查询；小标题可独立成句。
- 数字标来源 + 日期；避免无法核验的断言。
- 每个问题一个清晰答案，避免把多个问题塞一段。

## 5. 不要做

- 不编造引用率/排名数字。
- 不塞看不见的“指令”试图操纵 AI（不可靠且可能被过滤）。
- 不为 AI 牺牲人类可读性——AI 友好的本质是人类友好。

## 6. 自检清单

- [ ] 已创建 `llms.txt`？
- [ ] 内容以问答/结论先行组织？
- [ ] 有 Schema.org 结构化数据？
- [ ] 数字可核验、有来源？
- [ ] 定期在目标 AI 搜索中测试提及？

## 7. 证据与延伸

- AI 搜索优化见 [[AI搜索优化]] 相关笔记。
- 内容结构与选题另见本库内容/SEO 笔记。

> This skill was converted from a private personal vault. The complete original text is in `references/source.md`; original frontmatter is in `references/source-metadata.md`. Scripts, if any, are never executed during import.
