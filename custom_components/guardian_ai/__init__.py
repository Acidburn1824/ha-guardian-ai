from pathlib import Path
from homeassistant.components.http import StaticPathConfig
from .const import DOMAIN
from .coordinator import GuardianCoordinator

async def _options_updated(hass, entry):
    await hass.config_entries.async_reload(entry.entry_id)

async def async_setup_entry(hass, entry):
    if not hass.data.get(f"{DOMAIN}_static"):
        await hass.http.async_register_static_paths([StaticPathConfig("/guardian_ai", str(Path(__file__).parent / "www"), False)])
        hass.data[f"{DOMAIN}_static"] = True
    coordinator = GuardianCoordinator(hass, entry)
    await coordinator.async_config_entry_first_refresh()
    hass.data.setdefault(DOMAIN, {})[entry.entry_id] = coordinator
    await hass.config_entries.async_forward_entry_setups(entry, ["sensor", "button"])
    entry.async_on_unload(entry.add_update_listener(_options_updated))
    return True

async def async_unload_entry(hass, entry):
    if await hass.config_entries.async_unload_platforms(entry, ["sensor", "button"]):
        hass.data[DOMAIN].pop(entry.entry_id, None)
        return True
    return False
