# RAG Eval Auditor, a Claude Skill

Your RAG demo answers beautifully. Does it refuse when the data is missing,
stale, or restricted? This skill makes Claude audit that, with golden cases,
retrieval and faithfulness metrics, a failure taxonomy, and CI eval gates.

Built by [Maulik Patel](https://github.com/maupatel), Senior Data Analyst
moving into AI data product work. Companion project:
[MetricShield](https://github.com/maupatel/metricshield-governed-analytics-agent),
a governed analytics agent that can refuse.

## Install in one minute

Claude Code, personal skill for every project:

```bash
git clone https://github.com/maupatel/claude-skill-rag-eval-auditor.git
mkdir -p ~/.claude/skills
cp -R claude-skill-rag-eval-auditor/skills/rag-eval-auditor ~/.claude/skills/
```

Project skill your team gets with the repo: copy the same folder into
`.claude/skills/` inside your project. Codex and Copilot read
`.agents/skills/`; copy or symlink the folder there.

Then ask Claude: "Audit my RAG system before we ship" or run
`/rag-eval-auditor`.

## What it does

- Behavior spec first: allowed sources, constraints, failure modes, fallback
- Golden set design: direct, stale trap, restricted leak, missing data,
  ambiguity, no-answer cases, each with expected behavior
- Permission and freshness gate before ranking, so restricted and superseded
  docs never enter the index view
- Retrieval metrics split from generation metrics: recall@k, MRR,
  faithfulness, citation precision, abstention accuracy
- Failure taxonomy with a fix per bucket, CI gates that block regressions
- LLM judge validation against human grades before you trust the judge

## Try the scorer without Claude

```bash
python3 skills/rag-eval-auditor/scripts/score_evals.py \
  --golden skills/rag-eval-auditor/examples/golden.jsonl \
  --results skills/rag-eval-auditor/examples/results.jsonl
```

Pure Python 3.10+, no dependencies.

## Contribute

Good first issues are labelled. Useful contributions: new failure-taxonomy
buckets with examples, golden-case templates for your domain, scorer metrics
(nDCG, citation precision), and install fixes for other agent tools.
See [CONTRIBUTING.md](CONTRIBUTING.md).

If this saved you from shipping a confident hallucination, a star helps
other builders find it.

MIT licensed. Synthetic examples only, no employer data.
