from datetime import timedelta
import logging
from homeassistant.helpers.update_coordinator import DataUpdateCoordinator
from homeassistant.helpers import entity_registry as er
from .monitor import inspect_states

class GuardianCoordinator(DataUpdateCoordinator):
    def __init__(self, hass, entry):
        super().__init__(hass, logging.getLogger(__name__), name="Guardian AI", config_entry=entry, update_interval=timedelta(minutes=5))
        self.entry = entry
        self.previous = set()

    async def _async_update_data(self):
        registry = er.async_get(self.hass)
        excluded = {entity.entity_id for entity in er.async_entries_for_config_entry(registry, self.entry.entry_id)}
        findings = inspect_states(self.hass.states.async_all(), excluded)
        current = {x["entity"] for x in findings if x["type"] == "unavailable"}
        confirmed = [x for x in findings if x["type"] != "unavailable" or x["entity"] in self.previous]
        self.previous = current
        return {"incidents": confirmed, "pending": len(current - {x["entity"] for x in confirmed if x["type"] == "unavailable"})}
