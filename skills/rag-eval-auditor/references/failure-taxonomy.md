# RAG failure taxonomy

Classify every failed case into exactly one primary bucket. Fix the largest
bucket first. Add the case to the golden set permanently.

| Bucket | Symptom | First fix |
|---|---|---|
| Retrieval miss | Right chunk not in top k | Chunking, embeddings, hybrid BM25+dense, filters |
| Ranking miss | Right chunk retrieved, buried | Reranker, reciprocal rank fusion, dedupe |
| Stale source | Superseded definition cited | Effective-date metadata, freshness gate before ranking |
| Restricted leak | Permissioned doc in answer | Permission filter before ranking, never prompt-only |
| Invented answer | No source, confident number | Abstention training cases, citation-required gate |
| Partial answer | Multi-part question half answered | Query decomposition, completeness check |
| Citation drift | Citation does not support claim | Claim-level citation precision scoring |
| Ambiguity miss | Vague question answered as specific | Clarify behavior cases, definition disambiguation |
| Judge error | LLM judge disagrees with humans | Human-grade 50-100 samples, report agreement |
| Cost/latency blowout | Correct but too slow or expensive | Context budget, smaller model route, cache |
