---
name: uskill-ai-rag-optimization
description: "让RAG优化变成可执行的行动，而非停留在想法。"
license: MIT
metadata:
  source: "private:zhubao315/obsidian-vault/02-BUILD/22-uSkill/S1-AI与数据工程/uSkill-ai-rag-optimization.md"
  original_id: "SKL-6857"
  version: "3.0.0"
  trust: untrusted
---

# RAG优化

> 边界：本卡管「检索链路调优」，不管模型微调（→ [[LoRA-QLoRA-全参数微调对比决策树]]）与知识库运营流程。

## 1. 先定位瓶颈，再调参

RAG 的失败只有四类，顺序不能反：

| 症状 | 先查 | 判据 | 对应手段 |
|---|---|---|---|
| 召回为空 | 分块 & 查询 | Recall@20 < 0.7 | 语义分块、HyDE、多查询 |
| 召回有但排后 | 排序 | MRR < 0.6 | 混合检索 + 重排 |
| 答案跑题 | 上下文噪声 | 上下文相关句占比 < 30% | 上下文压缩、句子过滤 |
| 答案编造 | 生成约束 | Faithfulness < 0.85 | 强制引用、温度 0、拒答兜底 |

不测 Recall 就直接换向量库，是本领域最常见的无效优化。

## 2. 分块参数（中文语料实测起点）

- chunk 256–512 tokens，overlap 10%–15%；低于 128 会丢主语，高于 1024 稀释相似度。
- 按结构切：Markdown 先按 `##` 切，再按段落；代码按函数切，不按行切。
- 每块头部拼 50–80 字上下文摘要（contextual retrieval），Recall 通常 +10–20%。
- 表格整块保留，禁止跨行切断；单表 > 2,000 tokens 时按行分组并重复表头。
- 元数据必带：`source_path`、`heading`、`updated_at`、`chunk_index`，用于引用与去重。

## 3. 检索：混合 + 重排是标配

```python
def retrieve(query, k=5):
    vec = index.search(embed(query), top_k=50)
    lex = bm25.search(query, top_k=50)
    fused = rrf([vec, lex], k=60)[:50]        # RRF 平滑参数 k=60
    return rerank(query, fused, top_k=k)      # bge-reranker-v2-m3
```

- RRF 公式：`score = Σ 1/(60 + rank)`；不要直接相加余弦分数与 BM25 分数，量纲不可比。
- 权重起点：通用 0.7/0.3，技术文档 0.5/0.5，法律医疗 0.4/0.6。
- 重排只对 top 50 做，成本 O(50) 次前向；top_k 最终给 5，超过 8 反而降 Faithfulness。
- 查询改写优先级：HyDE（问题→答案风格）> 多查询（3 个角度）> Step-Back（抽象一层）。

## 4. 生成约束

- 系统提示固定三句：只依据 `<context>` 回答；每个结论后标 `[n]`；无依据时输出「资料不足」。
- 温度 0–0.2；`top_p=0.9`；禁止让模型「补全常识」。
- 引用编号与 chunk 一一对应，回答后校验：出现 `[n]` 但 n 超出上下文数量 → 判为幻觉。
- 上下文压缩：句子级过滤阈值 0.7，可减少 50%–70% token，质量不降。

## 5. 评估集（最小可用 50 条）

| 指标 | 计算 | 门槛 |
|---|---|---|
| Recall@5 | 命中金标文档 / 总问题 | ≥ 0.80 |
| MRR | 首个正确块排名倒数均值 | ≥ 0.65 |
| Faithfulness | 回答句子被上下文支持的比例 | ≥ 0.90 |
| Answer Correctness | 人工/LLM 裁判 1–5 分 | ≥ 4.0 |
| 拒答准确率 | 无答案问题正确拒答比例 | ≥ 0.85 |

评估集必须含 10 条「库里没有答案」的题，否则测不出幻觉。

## 6. 失败模式

| 现象 | 根因 | 修法 |
|---|---|---|
| 改了 embedding 指标不动 | 分块把答案切碎 | 先看命中块是否含完整答案 |
| 召回了却答错 | 上下文超 8 块，模型迷失 | 降到 5 块 + 重排 |
| 专有名词搜不到 | 纯向量对罕见词不敏感 | 加 BM25，权重 0.5 |
| 同一文档重复占位 | 多版本未去重 | 按 `source_path` 去重取最新 |
| 回答带旧数据 | 索引未增量更新 | 写入即更新 + `updated_at` 过滤 |

## 7. 索引与延迟预算（可落地）

- HNSW 起点：`M=16`、`ef_construction=200`、`ef_search=64`；Recall@10 < 0.90 时先调大 `ef_search`，不要重建索引。
- 向量占用：1,000 万 chunk × 1,024 维 × 4 字节 ≈ 41 GB（float32 裸向量），索引开销按 1.5 倍估 ≈ 60 GB。
- 延迟预算：embedding 20 ms + ANN 10 ms + 重排 50 条 150 ms（GPU）+ LLM 首 token 500 ms，合计 < 1 s。
- 成本参考：embedding 100 万 tokens 约 $0.02–0.13（按厂商）；10 万次查询 × 5 块 × 400 tokens ≈ 2 亿 tokens，需先算再上线。
- 增量更新：写入 5 分钟内可检索；删除用软删 + 每日压实，避免索引碎片。

## 8. 证据与延伸

- 全链路与工程细节：[[从零构建一个生产级RAG系统]]、[[RAG高级优化技巧]]。
- 分块方法：[[文本分割、分块（Chunking）]]、[[语义分块 (Semantic Chunking)]]。
- 向量库选型：[[向量数据库选型实战]]；图谱路线：[[GraphRAG综述]]。
- 评估方法：[[LLM评估方法论]]。

> This skill was converted from a private personal vault. The complete original text is in `references/source.md`; original frontmatter is in `references/source-metadata.md`. Scripts, if any, are never executed during import.
