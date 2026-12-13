<p align="center">
  <img src="logo.png" alt="HA Guardian AI logo" width="240">
</p>

# HA Guardian AI — 0.1.0 alpha

Local, read-only Home Assistant health monitor. No API key, YAML or external service. No AI yet.

## Installation (HACS)
Add `https://github.com/Acidburn1824/ha-guardian-ai` as a custom repository, category Integration. Download, restart Home Assistant, then Settings > Devices & services > Add integration > HA Guardian AI.

## Installation française
Dans HACS, ajouter le dépôt personnalisé ci-dessus, catégorie Intégration. Télécharger, redémarrer Home Assistant, puis Paramètres > Appareils et services > Ajouter une intégration > HA Guardian AI.

Three sensors: warnings, information and pending checks. Polling every five minutes. Unavailable entities require two consecutive observations. Battery threshold: 15%. Disabled automations are informational, not faults. Incident details are limited to 100 per sensor; counts are complete.

Alpha limitations: no exclusions UI, history, AI, repairs or notifications. Actual HA runtime and HACS installation not yet validated. Some intentionally offline devices may be reported.
