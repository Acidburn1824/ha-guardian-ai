from homeassistant.components.sensor import SensorEntity
from homeassistant.helpers.update_coordinator import CoordinatorEntity
from .const import DOMAIN
from .attributes import bounded_incidents

async def async_setup_entry(hass, entry, async_add_entities):
    coordinator = hass.data[DOMAIN][entry.entry_id]
    async_add_entities([GuardianSensor(coordinator, entry.entry_id, key) for key in ("warnings", "information", "pending", "history", "overview", "brain", "unobserved", "health")])

class GuardianSensor(CoordinatorEntity, SensorEntity):
    _attr_has_entity_name = True
    _attr_icon = "mdi:shield-check"
    def __init__(self, coordinator, entry_id, key):
        super().__init__(coordinator)
        self.key = key
        self._attr_unique_id = f"{entry_id}_{key}"
        self._attr_translation_key = key
        if key == "health":
            self._attr_native_unit_of_measurement = "%"
        self._attr_device_info = {"identifiers": {(DOMAIN, entry_id)}, "name": "Guardian AI", "manufacturer": "HA Guardian AI"}

    @property
    def native_value(self):
        if self.key == "brain":
            return "ready" if self.coordinator.ai_result else "idle"
        if self.key == "overview":
            return self.coordinator.data["observed"]
        if self.key == "history":
            return len(self.coordinator.data["closed"])
        if self.key == "health":
            return self.coordinator.data["health"]
        if self.key == "unobserved":
            return len(self.coordinator.data["unobserved"])
        if self.key == "pending":
            return self.coordinator.data["pending"]
        severity = "warning" if self.key == "warnings" else "info"
        return sum(x["severity"] == severity for x in self.coordinator.data["incidents"])

    @property
    def extra_state_attributes(self):
        if self.key == "brain":
            return {"guardian_role": "brain", "analysis": self.coordinator.ai_result, "enabled": self.coordinator.entry.options.get("ai_enabled", False)}
        if self.key == "overview":
            return {"last_scan": self.coordinator.data["last_scan"], "categories": self.coordinator.data["categories"], "guardian_role": "overview"}
        if self.key == "history":
            return {"guardian_role": "history", **bounded_incidents(list(reversed(self.coordinator.data["closed"])), limit=20), "retention_limit": 200}
        if self.key == "health":
            return {"guardian_role": "health", "unobserved": len(self.coordinator.data["unobserved"]), "pending": self.coordinator.data["pending"]}
        if self.key == "unobserved":
            return {"guardian_role": "unobserved", **bounded_incidents(self.coordinator.data["unobserved"])}
        if self.key == "pending":
            return {"guardian_role": "pending"}
        severity = "warning" if self.key == "warnings" else "info"
        return {"guardian_role": self.key, **bounded_incidents([x for x in self.coordinator.data["incidents"] if x["severity"] == severity])}
