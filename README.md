<p align="center">
  <img src="logo.png" alt="HA Guardian AI logo" width="240">
</p>

# HA Guardian AI — 0.1.1 alpha

Local, read-only Home Assistant health monitor. No API key, YAML or external service. No AI yet.

## Installation (HACS)
Add `https://github.com/Acidburn1824/ha-guardian-ai` as a custom repository, category Integration. Download, restart Home Assistant, then Settings > Devices & services > Add integration > HA Guardian AI.

## Installation française
Dans HACS, ajouter le dépôt personnalisé ci-dessus, catégorie Intégration. Télécharger, redémarrer Home Assistant, puis Paramètres > Appareils et services > Ajouter une intégration > HA Guardian AI.

Three sensors: warnings, information and pending checks. Polling every five minutes. Unavailable entities must remain unavailable for 15 minutes by default. Battery threshold: 15%. Both thresholds, hidden-entity filtering and individual exclusions are configurable through integration options. Disabled automations are informational, not faults. Incident details are limited to 100 per sensor; counts are complete.

Alpha limitations: no history, AI, repairs or notifications. Initial 0.1.0 installation validated on one HA instance; 0.1.1 runtime validation pending. Some intentionally offline devices may be reported.
