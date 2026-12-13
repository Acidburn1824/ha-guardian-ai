def inspect_states(states, excluded=(), battery_threshold=15):
    excluded = set(excluded)
    incidents = []
    for state in states:
        eid = state.entity_id
        if eid in excluded or eid.startswith("sensor.guardian_ai_"):
            continue
        domain = eid.split(".", 1)[0]
        if state.state == "unavailable" and domain in {"sensor", "binary_sensor", "switch", "light", "climate", "cover", "lock", "vacuum", "camera"}:
            incidents.append({"entity": eid, "type": "unavailable", "severity": "warning"})
        elif state.attributes.get("device_class") == "battery" and domain == "sensor" and state.attributes.get("unit_of_measurement") == "%":
            try:
                value = float(state.state)
                if 0 <= value <= battery_threshold:
                    incidents.append({"entity": eid, "type": "low_battery", "severity": "warning", "value": value})
            except (ValueError, TypeError):
                pass
        elif domain == "automation" and state.state == "off":
            incidents.append({"entity": eid, "type": "disabled_automation", "severity": "info"})
    return sorted(incidents, key=lambda x: (x["severity"] != "warning", x["entity"]))
