"""Conservative, opt-in checks. No device actions."""
from math import isfinite
from statistics import median

def number(value):
    try:
        n = float(value)
        return n if isfinite(n) else None
    except (ValueError, TypeError):
        return None

def inspect_watch(states, excluded, options, samples):
    by_id = {s.entity_id: s for s in states if s.entity_id not in excluded}
    findings = []
    updated = {}
    for eid in options.get("expected_entities", []):
        if eid not in excluded and eid not in by_id:
            findings.append({"entity": eid, "type": "missing_entity", "severity": "info"})
    for eid in options.get("resource_entities", []):
        s = by_id.get(eid)
        if s is None or s.attributes.get("unit_of_measurement") != "%":
            continue
        n = number(s.state)
        if n is not None and options.get("resource_threshold", 90) <= n <= 100:
            findings.append({"entity": eid, "type": "resource_high", "severity": "warning", "value": n})
    for eid in options.get("learning_entities", []):
        if eid in excluded:
            continue
        s = by_id.get(eid)
        n = number(s.state) if s else None
        old = samples.get(eid, {})
        unit = s.attributes.get("unit_of_measurement") if s else old.get("unit")
        values = old.get("values", [])[-288:] if old.get("unit") == unit else []
        if n is not None:
            if len(values) >= 24:
                center = median(values)
                mad = median(abs(v-center) for v in values)
                floor = max(abs(center)*0.20, 1.0)
                if abs(n-center) > max(6*mad, floor):
                    findings.append({"entity": eid, "type": "unusual_reading", "severity": "info", "value": n})
            values = (values+[n])[-288:]
        updated[eid] = {"unit": unit, "values": values}
    group = [eid for eid in options.get("exclusive_entities", []) if eid in by_id and by_id[eid].state == "on"]
    if len(group) > 1:
        for eid in group:
            findings.append({"entity": eid, "type": "exclusive_overlap", "severity": "info"})
    return findings, updated
