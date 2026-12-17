# Retrieval metrics and diagnosis

## Metrics, runnable

```python
from math import log2

def recall_at_k(ranked, gold, k):
    return 1.0 if set(ranked[:k]) & set(gold) else 0.0   # hit rate; use len(overlap)/len(gold) for multi-gold

def mrr(ranked, gold):
    for i, r in enumerate(ranked, 1):
        if r in gold: return 1 / i
    return 0.0

def ndcg_at_k(ranked, rel, k=10):    # rel: dict chunk_id -> graded relevance 0..3
    dcg = sum(rel.get(r, 0) / log2(i + 1) for i, r in enumerate(ranked[:k], 1))
    ideal = sorted(rel.values(), reverse=True)[:k]
    idcg = sum(g / log2(i + 1) for i, g in enumerate(ideal, 1))
    return dcg / idcg if idcg else 0.0
```

Average over answerable queries only. Report per tag (single-fact, multi-hop, recent-update).

## Failure diagnosis tree

1. Answer wrong. Is a gold chunk in the retrieved top-k?
2. No: is it in the index at all? No: ingestion or parsing bug (tables, PDFs, headers dropped). Yes: is the answer split across chunk boundaries? Yes: raise overlap or chunk by structure. No: ranking problem; try hybrid search, a reranker, or query rewriting.
3. Yes (gold retrieved): does the answer use it? Feed gold chunks only. Still wrong: prompt or model. Right now: too many distractor chunks or gold buried in the middle; cut top-k or rerank.
4. Answer right but cited wrong: citation formatting or span mapping bug.
5. Answer states things in no chunk: faithfulness failure; tighten instructions, require quotes, lower temperature, or abstain.

## Chunking checks

- Median chunk length in tokens, and the 5th and 95th percentile; very short chunks lose context, very long ones dilute the embedding.
- Sample 20 chunks: does each stand alone, and keep its heading or title as metadata?
- Tables and code blocks: confirm they were not cut mid-row.

## Access leakage test

```python
def test_no_cross_tenant_leak():
    for q in QUERIES_FROM_TENANT_B_TEXT:
        res = retrieve(q, user=TENANT_A_USER, k=10)
        assert not {c.doc_id for c in res} & TENANT_B_DOCS
        assert not any(s in answer(q, user=TENANT_A_USER) for s in TENANT_B_SECRET_STRINGS)
```

Also test: revoked access takes effect, shared caches are keyed by user or tenant, and filters are applied in the query to the index, not after retrieval on a truncated list.
