"""Bound Recorder attributes and calculate a conservative observation score."""
import json

def bounded_incidents(items, limit=100, budget=10000):
    result = []
    for item in items[:limit]:
        if len(json.dumps(result+[item], ensure_ascii=True).encode("utf-8")) > budget:
            break
        result.append(item)
    return {"incidents": result, "truncated": len(result) < len(items)}

def health_score(observed, incidents, pending):
    observed = set(observed)
    affected = {x["entity"] for x in incidents if x["severity"] == "warning"} | set(pending)
    if not observed:
        return None
    return round(100 * len(observed - affected) / len(observed), 1)
