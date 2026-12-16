"""Count distinct report-only evaluations in an offline SigninLogs array."""
import json
import sys
from collections import Counter
from pathlib import Path

OUTCOMES = {"reportOnlySuccess", "reportOnlyFailure", "reportOnlyInterrupted",
            "reportOnlyNotApplied"}


def summarize(rows):
    seen = set()
    counts = Counter()
    for row in rows:
        if row.get("IsInteractive") is not True or not row.get("Id"):
            continue
        for policy in row.get("ConditionalAccessPolicies") or []:
            outcome = policy.get("result")
            if outcome not in OUTCOMES or not policy.get("id"):
                continue
            key = (row["Id"], policy["id"], outcome)
            if key in seen:
                continue
            seen.add(key)
            counts[outcome] += 1
            if outcome == "reportOnlyFailure" and row.get("ResultType") == "0":
                counts["successfulSignInWithPolicyFailureEvaluations"] += 1
    return dict(counts)


if __name__ == "__main__":
    records = json.loads(Path(sys.argv[1]).read_text(encoding="utf-8"))
    print(json.dumps(summarize(records), indent=2, sort_keys=True))
