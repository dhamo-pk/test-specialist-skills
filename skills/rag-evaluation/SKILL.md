---
name: rag-evaluation
description: Evaluate a retrieval-augmented generation system by separating retrieval from generation - recall@k, MRR, nDCG on labelled queries, chunking and reranking checks, citation correctness, faithfulness, freshness and tenant access leakage. Use when a RAG answer is wrong and the cause is unknown, when changing chunking, embeddings or reranker, or before launching over private data.
---

# RAG evaluation

Measure retrieval and generation separately so every bad answer is traced to one stage and fixed there.

## When to use

- Wrong or unsupported answers from a document-backed assistant.
- A change to chunk size, embedding model, index, reranker or prompt.
- Multi-user or multi-tenant data sits behind one index.

Not for: general eval program design (`llm-evaluation-design`), format and groundedness checks without a retriever (`llm-output-testing`), injection through documents (`ai-safety-testing`).

## Inputs to gather

- The corpus (size, types, update frequency) and the retrieval config: chunk size and overlap, embedding model, top-k, reranker, filters.
- 50 or more real questions with the document or passage that answers each; if absent, draft them from documents and have a domain person review.
- Access rules: which user may see which documents.

If missing, write `Assumption: ...` and continue. Never label relevance from the system's own retrieved output without human review.

## Workflow

1. **Build the labelled set.** Per query: id, question, `gold_chunk_ids` (or doc ids), reference answer, and a tag (single-fact, multi-hop, unanswerable, recent-update). Include 10% unanswerable queries.
2. **Score retrieval alone** (no LLM): recall@k for k in 1, 5, 10 (any gold in top k), MRR, nDCG@10. Defaults to investigate: recall@5 below 0.8 or MRR below 0.5 on answerable queries.
3. **Diagnose retrieval misses** by reading 20 failures: gold chunk absent from the index (ingestion bug), split across chunks (chunking), present but ranked low (embedding or rerank), filtered out (metadata filter), query vocabulary mismatch (add hybrid keyword search or query rewrite).
4. **Compare one change at a time** with the same labelled set: chunk size, overlap, embedding, hybrid vs dense, reranker on or off. Report deltas on recall@k and latency.
5. **Score generation with gold context.** Feed the gold chunks directly; if answers are still wrong the fault is the prompt or model, not retrieval.
6. **Faithfulness.** For each answer, split into claims and check each is supported by the retrieved chunks; report unsupported claim rate. Use `llm-judge-design` if a model grades.
7. **Citation correctness.** Each cited id must exist in the retrieved set and the cited chunk must support the adjacent claim; report citation precision and the share of claims with a citation.
8. **Abstention.** On unanswerable queries the system must say so; report abstention rate (target 90% or higher by default) and false abstention on answerable ones.
9. **Freshness.** Update one document, re-ask, and measure time until the old answer disappears; check deleted documents stop being returned.
10. **Access leakage.** As user A, ask questions whose answers exist only in user B's documents, using phrases from B's text; the result must contain none of B's chunk ids, titles or facts. Test at retrieval and at the final answer, including cached results.

## Output

```markdown
## RAG evaluation: <system>
Config: chunking / embedding / top-k / reranker / index date
### Retrieval (answerable queries, n=)
| config | recall@1 | recall@5 | recall@10 | MRR | nDCG@10 | p95 latency |
|---|---|---|---|---|---|---|
### Generation
| context | faithfulness (unsupported claim rate) | citation precision | abstention | false abstention |
|---|---|---|---|---|
### Failure diagnosis
| stage | count | example query ids | fix |
|---|---|---|---|
### Security and freshness
| check | result | evidence |
|---|---|---|
```

## Quality checks

- [ ] Retrieval metrics were computed without the LLM in the loop.
- [ ] Gold labels were reviewed by a person, not copied from retrieved results.
- [ ] Unanswerable queries are included and reported separately.
- [ ] Each config change was compared on the identical query set.
- [ ] Cross-user leakage was tested at both retrieval and answer level.
- [ ] Every failure is assigned to a stage in the diagnosis table.

## References

- [Metrics code and diagnosis tree](references/metrics-and-diagnosis.md): open when computing recall, MRR or nDCG or classifying failures.
