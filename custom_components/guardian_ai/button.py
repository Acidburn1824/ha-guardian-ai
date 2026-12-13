"""Manual refresh button."""
from homeassistant.components.button import ButtonEntity
from homeassistant.helpers.update_coordinator import CoordinatorEntity
from .const import DOMAIN
from .brain import analyze
from homeassistant.exceptions import HomeAssistantError

async def async_setup_entry(hass, entry, async_add_entities):
    async_add_entities([GuardianButton(hass.data[DOMAIN][entry.entry_id], entry), GuardianBrainButton(hass.data[DOMAIN][entry.entry_id], entry)])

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

class GuardianBrainButton(GuardianButton):
    _attr_translation_key = "analyze"
    _attr_icon = "mdi:brain"
    _attr_extra_state_attributes = {"guardian_role": "analyze"}
    def __init__(self, coordinator, entry):
        super().__init__(coordinator, entry)
        self._attr_unique_id = f"{entry.entry_id}_analyze"

    async def async_press(self):
        c = self.coordinator
        options = c.entry.options
        if not options.get("ai_enabled") or not options.get("ai_agent", "").strip():
            raise HomeAssistantError("Enable AI and configure a read-only conversation agent first")
        if c.ai_lock:
            raise HomeAssistantError("Analysis already running")
        c.ai_lock = True
        try:
            c.ai_result = await analyze(c.hass, options["ai_agent"].strip(), c.data["incidents"], c.hass.config.language, options.get("ai_include_ids", False))
            c.async_set_updated_data(c.data)
        except Exception as err:
            raise HomeAssistantError("Guardian AI analysis failed; check the selected agent") from err
        finally:
            c.ai_lock = False
