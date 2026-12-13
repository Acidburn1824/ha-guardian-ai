"""Pure incident lifecycle tracking; timestamps are UTC ISO strings."""
def reconcile(active, closed, findings, observed, excluded, pending, now, limit=200):
    previous = {(x["entity"], x["type"]): x for x in active}
    current = {(x["entity"], x["type"]): x for x in findings}
    result = []
    archive = list(closed)
    for key, finding in current.items():
        old = previous.pop(key, None)
        result.append({**finding, "first_detected": old["first_detected"] if old else now})
    for key, old in previous.items():
        eid, kind = key
        if eid in pending and kind == "unavailable" and eid not in excluded:
            result.append({**old, "observation": "pending"})
            continue
        if eid not in observed and eid not in excluded and kind != "missing_entity":
            result.append({**old, "observation": "not_observed"})
            continue
        reason = "excluded" if eid in excluded else "not_observed" if eid not in observed else "no_longer_detected"
        archive.append({**old, "closed_at": now, "closure_reason": reason})
    return result, archive[-limit:]
