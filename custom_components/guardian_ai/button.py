"""Manual refresh button."""
from homeassistant.components.button import ButtonEntity
from homeassistant.helpers.update_coordinator import CoordinatorEntity
from .const import DOMAIN

async def async_setup_entry(hass, entry, async_add_entities):
    async_add_entities([GuardianButton(hass.data[DOMAIN][entry.entry_id], entry)])

class GuardianButton(CoordinatorEntity, ButtonEntity):
    _attr_has_entity_name = True
    _attr_translation_key = "scan"
    _attr_icon = "mdi:shield-search"
    _attr_extra_state_attributes = {"guardian_role": "scan"}
    def __init__(self, coordinator, entry):
        super().__init__(coordinator)
        self._attr_unique_id = f"{entry.entry_id}_scan"
        self._attr_device_info = {"identifiers": {(DOMAIN, entry.entry_id)}, "name": "Guardian AI", "manufacturer": "HA Guardian AI"}

    async def async_press(self):
        await self.coordinator.async_request_refresh()
