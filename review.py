"""Find successful interactive sign-ins following repeated failures."""
import json
import sys
from collections import defaultdict, deque
from datetime import datetime, timedelta
from pathlib import Path


def review(events):
    history = defaultdict(deque)
    seen = {}
    for event in events:
        if event.get("IsInteractive") is not True:
            continue
        for field in ("Id", "UserId", "AppId", "ResultType", "TimeGenerated"):
            if not isinstance(event.get(field), str) or not event[field].strip():
                raise ValueError(f"Missing or invalid {field}")
        if not event["ResultType"].isdigit():
            raise ValueError("Expected numeric result code")
        if seen.setdefault(event["Id"], event) != event:
            raise ValueError("Conflicting duplicate sign-in")

    def timestamp(event):
        time = datetime.fromisoformat(event["TimeGenerated"].replace("Z", "+00:00"))
        if time.tzinfo is None:
            raise ValueError("Time zone required")
        return time

    for event in sorted(seen.values(), key=timestamp):
        now = timestamp(event)
        key = (event["UserId"], event["AppId"])
        recent = history[key]
        while recent and recent[0][0] < now - timedelta(minutes=10):
            recent.popleft()
        if event["ResultType"] != "0":
            recent.append((now, event["Id"]))
            continue
        earlier = [ref for time, ref in recent if time < now]
        if len(earlier) >= 3:
            yield {"user": key[0], "app": key[1], "success": event["Id"],
                   "prior_failures": earlier, "time": event["TimeGenerated"]}


if __name__ == "__main__":
    try:
        data = json.loads(Path(sys.argv[1]).read_text(encoding="utf-8"))
        print(json.dumps(list(review(data)), indent=2))
    except (IndexError, OSError, ValueError, TypeError, AttributeError) as error:
        sys.exit(f"Expected a JSON array of sign-ins. {error}")
