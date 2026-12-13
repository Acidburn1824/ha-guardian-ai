from datetime import timedelta
import logging
from time import monotonic
from homeassistant.helpers.storage import Store
from homeassistant.util import dt as dt_util
from .history import reconcile
from .attributes import health_score
from .watch import inspect_watch
from .advanced import inspect_silent, summarize
from .diagnostics import inspect_extra, report, new_warnings
from homeassistant.components import persistent_notification
from homeassistant.helpers.update_coordinator import DataUpdateCoordinator
from homeassistant.helpers import entity_registry as er
from .monitor import inspect_states

class GuardianCoordinator(DataUpdateCoordinator):
    def __init__(self, hass, entry):
        super().__init__(hass, logging.getLogger(__name__), name="Guardian AI", config_entry=entry, update_interval=timedelta(minutes=5))
        self.entry = entry
        self.first_seen = {}
        self.store = Store(hass, 1, f'guardian_ai.history.{entry.entry_id}')
        self.history = None
        self.samples = None
        self.sample_store = Store(hass, 1, f'guardian_ai.samples.{entry.entry_id}')
        self.last_sample = None
        self.ai_result = None
        self.ai_lock = False

    async def _async_update_data(self):
        registry = er.async_get(self.hass)
        options = self.entry.options
        excluded = set(options.get("excluded_entities", []))
        excluded.update(entity.entity_id for entity in er.async_entries_for_config_entry(registry, self.entry.entry_id))
        if options.get("ignore_hidden", True):
            excluded.update(entity.entity_id for entity in registry.entities.values() if entity.hidden_by is not None or entity.disabled_by is not None)
        states = self.hass.states.async_all()
        findings = inspect_states(states, excluded, options.get("battery_threshold", 15))
        findings.extend(inspect_silent(states, set(options.get("silent_entities", [])), excluded, dt_util.utcnow(), options.get("silent_hours", 24)))
        findings.extend(inspect_extra(states, excluded, set(options.get("watched_entities", [])), dt_util.utcnow(), options.get("idle_hours", 168)))
        if self.samples is None:
            self.samples = await self.sample_store.async_load() or {}
        extra, samples = inspect_watch(states, excluded, options, self.samples)
        findings.extend(extra)
        if self.last_sample is None or monotonic() - self.last_sample >= 300:
            if samples != self.samples:
                await self.sample_store.async_save(samples)
                self.samples = samples
            self.last_sample = monotonic()
        current = {x["entity"] for x in findings if x["type"] == "unavailable"}
        now = monotonic()
        self.first_seen = {eid: self.first_seen.get(eid, now) for eid in current}
        threshold = options.get("unavailable_minutes", 15) * 60
        confirmed = [x for x in findings if x["type"] != "unavailable" or now - self.first_seen[x["entity"]] >= threshold]
        pending = current - {x["entity"] for x in confirmed if x["type"] == "unavailable"}
        if self.history is None:
            self.history = await self.store.async_load() or {"active": [], "closed": []}
        active, closed = reconcile(self.history["active"], self.history["closed"], confirmed, {s.entity_id for s in states}, excluded, pending, dt_util.utcnow().isoformat())
        verified = [x for x in active if x.get("observation") not in ("not_observed", "pending")]
        uncertain = [x for x in active if x.get("observation") == "not_observed"]
        new = new_warnings(self.history["active"], verified)
        new_history = {"active": active, "closed": closed}
        if new_history != self.history:
            await self.store.async_save(new_history)
            self.history = new_history
        if new and options.get("notify_new", False):
            persistent_notification.async_create(self.hass,
                "\n".join(f"{x['entity']}: {x['type']}" for x in new[:20]),
                title="Guardian AI", notification_id=f"guardian_ai_{self.entry.entry_id}")
        return {"incidents": report(verified), "unobserved": uncertain, "health": health_score({s.entity_id for s in states if s.entity_id not in excluded}, verified, pending), "pending": len(pending), "closed": closed, "observed": sum(s.entity_id not in excluded for s in states), "categories": summarize(verified), "last_scan": dt_util.utcnow().isoformat()}
