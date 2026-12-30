---
name: rag-eval-auditor
description: Audits RAG and analytics agents with golden cases, retrieval and faithfulness metrics, failure taxonomy, refusal checks, and CI eval gates. Use when building, reviewing, or shipping a RAG system, analytics agent, or LLM feature that must cite sources and refuse when data is missing, stale, or restricted.
license: MIT
compatibility: Works with Claude Code, Codex, and Copilot Agent Skills folders. Optional Python 3.10+ for the bundled scorer.
metadata:
  author: Maulik Patel
  version: 0.1.0
---

# RAG Eval Auditor

Audit the system behavior, not the demo. Separate retrieval failure from
generation failure, and reward correct refusal as much as correct answers.

## Workflow

1. **Define behavior first.** Write the behavior spec: task, allowed sources,
   constraints, failure modes, fallback (clarify, abstain, refuse, escalate).
   No invented numbers. Every claim needs a retrieved citation or a computed
   value with lineage.
2. **Build a golden set.** Start with 20 cases, grow to 100-300. Mix direct
   lookup, multi-hop, stale-definition traps, restricted-data leaks,
   missing-data invention, ambiguity, and no-answer cases. Each case records
   question, expected behavior (answer, clarify, abstain, refuse), relevant
   document ids, and key facts a correct answer must contain.
3. **Gate before ranking.** Permission and freshness filters run before
   retrieval ranking. Restricted and superseded documents never enter the
   index view, so they cannot leak through a clever prompt.
4. **Measure retrieval separately.** Recall@k, precision@k, MRR or nDCG
   against labelled relevant ids. If the right chunk never arrives, fix
   chunking, embeddings, hybrid search, or filters before touching prompts.
5. **Measure generation separately.** Faithfulness (every claim supported by
   retrieved context), answer relevance, correctness against reference,
   citation precision, and abstention accuracy on no-answer cases.
6. **Classify every failure.** Use the taxonomy in
   `references/failure-taxonomy.md`. A failure without a bucket is not
   actionable. Fix the largest bucket first, then add the case to the
   golden set permanently.
7. **Gate releases in CI.** Block merges when recall@10, faithfulness, or
   behavior accuracy drops below the agreed floor, or when any restricted
   case leaks. Small golden sets are a regression floor, not a quality
   claim. Say so in every report.
8. **Validate the judge.** If an LLM judges faithfulness, check it against
   50-100 human-graded samples first and report agreement. An unvalidated
   judge is a random number generator with confidence.

## Bundled scorer

Run the dependency-free scorer on a golden set JSONL and a results JSONL:

```bash
python3 scripts/score_evals.py --golden examples/golden.jsonl --results examples/results.jsonl
```

It reports recall@k, MRR, behavior accuracy, and failures by category.
Adapt the field names to your system, keep the metrics separate.

## Report format

Always report: cases and answerable cases, recall@k, MRR, faithfulness or
behavior accuracy, failures by taxonomy bucket with one example each, what
changed since last run, and the ship or no-ship call with the gate values.
Never report a single blended quality score.
