"""Pure, conservative diagnostics and read-only recommendations."""
TIPS = {
    "missing_entity": "Check the selected entity registry entry and automation references.",
    "resource_high": "Review resource utilization and sustained load.",
    "unusual_reading": "Compare the reading with the recent baseline and actual conditions.",
    "exclusive_overlap": "Review the configured mutually exclusive devices and automation traces.",
    "unavailable": "Check integration connectivity, power and recent logs.",
    "low_battery": "Check or replace the battery.",
    "disabled_automation": "Check whether the automation was intentionally disabled.",
    "silent_sensor": "Check reporting interval and device connectivity.",
    "unknown_sensor": "Check the sensor source and integration logs.",
    "idle_automation": "Check triggers and traces; inactivity alone is not a failure.",
}
def inspect_extra(states, excluded, watched, now, hours):
    result = []
    for s in states:
        if s.entity_id in excluded or s.entity_id not in watched:
            continue
        if s.entity_id.startswith("automation.") and s.state == "on":
            last = s.attributes.get("last_triggered")
            if last is not None and hasattr(last, "tzinfo") and last.tzinfo is not None:
                if (now-last).total_seconds() >= hours*3600:
                    result.append({"entity":s.entity_id,"type":"idle_automation","severity":"info"})
        elif s.entity_id.startswith("sensor.") and s.state == "unknown":
            result.append({"entity":s.entity_id,"type":"unknown_sensor","severity":"info"})
    return result

def report(incidents):
    return [{**x, "recommendation": TIPS.get(x["type"], "Review the entity in Home Assistant.")} for x in incidents]

def anonymize(incidents, include_ids=False):
    return [{"type":x["type"],"severity":x["severity"], **({"entity":x["entity"]} if include_ids else {})} for x in incidents[:50]]

def new_warnings(previous, active):
    old = {(x["entity"],x["type"]) for x in previous if x["severity"]=="warning"}
    return [x for x in active if x["severity"]=="warning" and (x["entity"],x["type"]) not in old]
