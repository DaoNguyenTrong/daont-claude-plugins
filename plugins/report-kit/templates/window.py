"""Filter normalized evidence from stdin by instant and unique source event."""
import json
import sys
from datetime import datetime


def instant(value):
    date = datetime.fromisoformat(value.replace("Z", "+00:00"))
    if date.tzinfo is None:
        sys.exit("Explicit timezone required")
    return date


data = json.load(sys.stdin)
start, end = instant(data["start"]), instant(data["end"])
if start >= end:
    sys.exit("Expected start before end")
events = {}
for event in data["events"]:
    if start <= instant(event["at"]) < end:
        key = (event["source"], event["id"])
        if key in events and events[key] != event:
            sys.exit(f"Conflicting evidence for {key}")
        events[key] = event
data["events"] = sorted(events.values(), key=lambda event: instant(event["at"]))
print(json.dumps(data, ensure_ascii=False))
