"""Opt-in missing-report diagnostics."""
def inspect_silent(states, selected, excluded, now, hours):
    findings = []
    for state in states:
        if state.entity_id not in selected or state.entity_id in excluded:
            continue
        if state.state in ("unknown", "unavailable"):
            continue
        reported = getattr(state, "last_reported", None)
        if reported is not None and (now - reported).total_seconds() >= hours * 3600:
            findings.append({"entity": state.entity_id, "type": "silent_sensor", "severity": "warning"})
    return findings

def summarize(incidents):
    categories = {}
    for item in incidents:
        key = item["type"]
        categories[key] = categories.get(key, 0) + 1
    return categories
