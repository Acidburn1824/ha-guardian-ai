from datetime import timedelta
import logging
from time import monotonic
from homeassistant.helpers.update_coordinator import DataUpdateCoordinator
from homeassistant.helpers import entity_registry as er
from .monitor import inspect_states

class GuardianCoordinator(DataUpdateCoordinator):
    def __init__(self, hass, entry):
        super().__init__(hass, logging.getLogger(__name__), name="Guardian AI", config_entry=entry, update_interval=timedelta(minutes=5))
        self.entry = entry
        self.first_seen = {}

    async def _async_update_data(self):
        registry = er.async_get(self.hass)
        options = self.entry.options
        excluded = set(options.get("excluded_entities", []))
        excluded.update(entity.entity_id for entity in er.async_entries_for_config_entry(registry, self.entry.entry_id))
        if options.get("ignore_hidden", True):
            excluded.update(entity.entity_id for entity in registry.entities.values() if entity.hidden_by is not None or entity.disabled_by is not None)
        findings = inspect_states(self.hass.states.async_all(), excluded, options.get("battery_threshold", 15))
        current = {x["entity"] for x in findings if x["type"] == "unavailable"}
        now = monotonic()
        self.first_seen = {eid: self.first_seen.get(eid, now) for eid in current}
        threshold = options.get("unavailable_minutes", 15) * 60
        confirmed = [x for x in findings if x["type"] != "unavailable" or now - self.first_seen[x["entity"]] >= threshold]
        return {"incidents": confirmed, "pending": len(current - {x["entity"] for x in confirmed if x["type"] == "unavailable"})}
