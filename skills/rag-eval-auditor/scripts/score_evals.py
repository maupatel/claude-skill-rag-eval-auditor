#!/usr/bin/env python3
"""Score RAG eval results: recall@k, MRR, behavior accuracy, failures.

Golden JSONL fields: id, category, expected_behavior, relevant_ids.
Results JSONL fields: id, behavior, retrieved_ids.
No dependencies. Retrieval and behavior are reported separately on purpose.
"""
import argparse
import json
import sys
from collections import Counter


def load_jsonl(path):
    rows = []
    with open(path, encoding="utf-8") as fh:
        for line in fh:
            line = line.strip()
            if line:
                rows.append(json.loads(line))
    return rows


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--golden", required=True)
    parser.add_argument("--results", required=True)
    parser.add_argument("--k", type=int, default=10)
    parser.add_argument("--min-recall", type=float, default=0.0)
    parser.add_argument("--min-behavior", type=float, default=0.0)
    args = parser.parse_args()

    golden = {row["id"]: row for row in load_jsonl(args.golden)}
    results = {row["id"]: row for row in load_jsonl(args.results)}
    missing = sorted(set(golden) - set(results))
    if missing:
        print(f"Missing results for cases: {missing}", file=sys.stderr)
        return 2

    answerable = [g for g in golden.values() if g.get("relevant_ids")]
    recalls, reciprocal_ranks = [], []
    behavior_correct = 0
    failures = Counter()
    for case_id, gold in golden.items():
        result = results[case_id]
        if result.get("behavior") == gold.get("expected_behavior"):
            behavior_correct += 1
        else:
            failures[gold.get("category", "uncategorized")] += 1
        relevant = set(gold.get("relevant_ids") or [])
        if not relevant:
            continue
        retrieved = list(result.get("retrieved_ids") or [])[: args.k]
        hits = [doc for doc in retrieved if doc in relevant]
        recalls.append(len(set(hits)) / len(relevant))
        rank = next((i + 1 for i, doc in enumerate(retrieved) if doc in relevant), None)
        reciprocal_ranks.append(1.0 / rank if rank else 0.0)
        if not hits:
            failures[gold.get("category", "uncategorized")] += 1

    recall = sum(recalls) / len(recalls) if recalls else 0.0
    mrr = sum(reciprocal_ranks) / len(reciprocal_ranks) if reciprocal_ranks else 0.0
    behavior = behavior_correct / len(golden) if golden else 0.0
    print(json.dumps({
        "cases": len(golden),
        "answerable_cases": len(answerable),
        f"recall_at_{args.k}": round(recall, 4),
        "mrr": round(mrr, 4),
        "behavior_accuracy": round(behavior, 4),
        "failures_by_category": dict(failures),
    }, indent=2))
    if recall < args.min_recall or behavior < args.min_behavior:
        print("CI gate failed", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
