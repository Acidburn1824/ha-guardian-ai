import voluptuous as vol
from homeassistant.helpers import selector
from homeassistant import config_entries
from .const import DOMAIN

class GuardianConfigFlow(config_entries.ConfigFlow, domain=DOMAIN):
    VERSION = 1

    async def async_step_user(self, user_input=None):
        await self.async_set_unique_id(DOMAIN)
        self._abort_if_unique_id_configured()
        if user_input is not None:
            return self.async_create_entry(title="HA Guardian AI", data={})
        return self.async_show_form(step_id="user")

    @staticmethod
    def async_get_options_flow(config_entry):
        return GuardianOptionsFlow()

class GuardianOptionsFlow(config_entries.OptionsFlow):
    async def async_step_init(self, user_input=None):
        if user_input is not None:
            return self.async_create_entry(title="", data=user_input)
        options = self.config_entry.options
        agent = options.get("ai_agent")
        agent_key = vol.Optional("ai_agent", default=agent) if agent else vol.Optional("ai_agent")
        return self.async_show_form(step_id="init", data_schema=vol.Schema({
            vol.Optional("excluded_entities", default=options.get("excluded_entities", [])): selector.EntitySelector(selector.EntitySelectorConfig(multiple=True)),
            vol.Required("battery_threshold", default=options.get("battery_threshold", 15)): vol.All(vol.Coerce(int), vol.Range(min=0, max=100)),
            vol.Required("unavailable_minutes", default=options.get("unavailable_minutes", 15)): vol.All(vol.Coerce(int), vol.Range(min=5, max=1440)),
            vol.Optional("silent_entities", default=options.get("silent_entities", [])): selector.EntitySelector(selector.EntitySelectorConfig(domain="sensor", multiple=True)),
            vol.Required("silent_hours", default=options.get("silent_hours", 24)): vol.All(vol.Coerce(int), vol.Range(min=1, max=720)),
            vol.Optional("watched_entities", default=options.get("watched_entities", [])): selector.EntitySelector(selector.EntitySelectorConfig(multiple=True)),
            vol.Required("idle_hours", default=options.get("idle_hours", 168)): vol.All(vol.Coerce(int), vol.Range(min=1, max=2160)),
            vol.Required("notify_new", default=options.get("notify_new", False)): bool,
            vol.Required("ai_enabled", default=options.get("ai_enabled", False)): bool,
            agent_key: selector.EntitySelector(selector.EntitySelectorConfig(domain="conversation")),
            vol.Optional("ai_include_ids", default=options.get("ai_include_ids", False)): bool,
            vol.Optional("expected_entities", default=options.get("expected_entities", [])): selector.EntitySelector(selector.EntitySelectorConfig(multiple=True)),
            vol.Optional("resource_entities", default=options.get("resource_entities", [])): selector.EntitySelector(selector.EntitySelectorConfig(domain="sensor", multiple=True)),
            vol.Required("resource_threshold", default=options.get("resource_threshold", 90)): vol.All(vol.Coerce(int), vol.Range(min=1, max=100)),
            vol.Optional("learning_entities", default=options.get("learning_entities", [])): selector.EntitySelector(selector.EntitySelectorConfig(domain="sensor", multiple=True)),
            vol.Optional("exclusive_entities", default=options.get("exclusive_entities", [])): selector.EntitySelector(selector.EntitySelectorConfig(multiple=True)),
            vol.Required("ignore_hidden", default=options.get("ignore_hidden", True)): bool,
        }))
