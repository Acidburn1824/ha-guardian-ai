from homeassistant.components.sensor import SensorEntity
from homeassistant.helpers.update_coordinator import CoordinatorEntity
from .const import DOMAIN

async def async_setup_entry(hass, entry, async_add_entities):
    coordinator = hass.data[DOMAIN][entry.entry_id]
    async_add_entities([GuardianSensor(coordinator, entry.entry_id, key) for key in ("warnings", "information", "pending", "history", "overview", "brain")])

class GuardianSensor(CoordinatorEntity, SensorEntity):
    _attr_has_entity_name = True
    _attr_icon = "mdi:shield-check"
    def __init__(self, coordinator, entry_id, key):
        super().__init__(coordinator)
        self.key = key
        self._attr_unique_id = f"{entry_id}_{key}"
        self._attr_translation_key = key
        self._attr_device_info = {"identifiers": {(DOMAIN, entry_id)}, "name": "Guardian AI", "manufacturer": "HA Guardian AI"}

    @property
    def native_value(self):
        if self.key == "brain":
            return "ready" if self.coordinator.ai_result else "idle"
        if self.key == "overview":
            return self.coordinator.data["observed"]
        if self.key == "history":
            return len(self.coordinator.data["closed"])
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
            return {"guardian_role": "history", "incidents": list(reversed(self.coordinator.data["closed"][-20:])), "retention_limit": 200}
        if self.key == "pending":
            return {"guardian_role": "pending"}
        severity = "warning" if self.key == "warnings" else "info"
        return {"guardian_role": self.key, "incidents": [x for x in self.coordinator.data["incidents"] if x["severity"] == severity][:100], "truncated": self.native_value > 100}
