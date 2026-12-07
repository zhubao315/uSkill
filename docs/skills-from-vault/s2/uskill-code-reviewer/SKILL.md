---
name: uskill-code-reviewer
description: "代码审查不是挑毛病——是帮队友写出更好的代码。"
license: MIT
metadata:
  source: "private:zhubao315/obsidian-vault/02-BUILD/22-uSkill/S2-技术架构与安全/uSkill-code-reviewer.md"
  original_id: "SKL-6403"
  version: "3.0.0"
  trust: untrusted
---

# 代码审查

> 一句话：结构化代码审查在合并前找缺陷、传递知识。核心是**每个问题必须落到 file:line + 严重级 + 可执行修复**，而不是“建议优化”。不替代自动化门禁，是它的补充。

## 1. 输入 Schema（2 项）

| 参数 | 类型 | 必填 | 默认 | 说明 |
|---|---|---|---|---|
| `review_scope` | enum | ❌ | `full` | `full` / `security` / `performance` / `quick` |
| `language` | string | ❌ | — | 编程语言，决定用哪套规则 |

## 2. 输出 Schema（JSON，5 类）

```json
{
  "review_report": {
    "correctness":   [{"file":"string","line":"int","issue":"string","severity":"string","fix":"string"}],
    "security":      [{"file":"string","line":"int","issue":"string","severity":"string","fix":"string"}],
    "performance":   [{"file":"string","line":"int","issue":"string","severity":"string","fix":"string"}],
    "maintainability":[{"file":"string","line":"int","issue":"string","severity":"string","fix":"string"}],
    "summary":       {"blocker":0,"major":0,"minor":0,"nit":0}
  }
}
```

## 3. 严重级四档（决定合并与否）

| 级 | 含义 | 合并策略 |
|---|---|---|
| blocker | 编译失败/崩溃/安全漏洞/数据丢失 | **阻断合并** |
| major | 功能错误/性能劣化/明显设计问题 | 合并前修复 |
| minor | 可读性/边界/小优化 | 可后续修 |
| nit | 风格/命名/格式 | 不阻断 |

**不要把所有东西都标 major。** 标 blocker 要能说出“不修会出什么事”。

## 4. 五维审查清单（每个文件逐项）

| 维度 | 看什么 | 常见问题 |
|---|---|---|
| 正确性 | 逻辑、边界、空值、并发 | off-by-one、null、竞态 |
| 安全 | 输入校验、鉴权、注入、密钥 | SQL/XSS、越权、硬编码密钥 |
| 性能 | 复杂度、N+1、内存 | O(n²)、循环内查询 |
| 可维护性 | 命名、重复、耦合 | 魔法数、长函数、过度抽象 |
| 可读性 | 结构、注释、一致 | 过深嵌套、误导命名 |

## 5. 与自动化门禁的关系

- 人审不替代：lint、类型检查、单测、覆盖率、SAST、依赖审计。
- 人审聚焦机器抓不到的：设计合理性、业务正确性、可维护性、上下文。
- 流水线门禁见 [[uSkill-ai-engineering-technical-cicd-pipeline-design]]。
- 不重复报告机器已报告的问题。

## 6. 失败模式

| 现象 | 根因 | 修法 |
|---|---|---|
| “建议优化”无下文 | 无 file:line/fix | 强制三元组 |
| 全标 major | 级别失效 | 四档 + blocker 要讲后果 |
| 只抓风格 | 忽略正确性 | 先正确/安全，再风格 |
| 重复 lint | 没看机器输出 | 先读 CI 结果 |
| 橡皮图章 | 无检查清单 | 五维逐项 |

## 7. 验收信号

- 每个问题 `file:line + severity + fix`。
- blocker=0 才允许合并；summary 四档数量可统计。
- 安全/正确性优先于风格。

## 8. 证据与延伸

- 代码审查规范见本库代码审查相关笔记。
- 流水线与门禁：[[uSkill-ai-engineering-technical-cicd-pipeline-design]]
- 全栈开发流程：[[uSkill-ai-engineering-technical-fullstack-tdd-development]]

> This skill was converted from a private personal vault. The complete original text is in `references/source.md`; original frontmatter is in `references/source-metadata.md`. Scripts, if any, are never executed during import.
