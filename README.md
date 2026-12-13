<p align="center"><img src="logo.png" alt="HA Guardian AI logo" width="220"></p>
<h1 align="center">HA Guardian AI</h1>
<p align="center"><strong>Home Assistant automatise votre maison. Guardian AI vérifie qu'elle fonctionne vraiment.</strong></p>
<p align="center"><a href="https://github.com/Acidburn1824/ha-guardian-ai/releases"><img alt="Release" src="https://img.shields.io/github/v/release/Acidburn1824/ha-guardian-ai?include_prereleases"></a> <a href="LICENSE"><img alt="MIT" src="https://img.shields.io/badge/license-MIT-blue"></a> <a href="https://github.com/Acidburn1824/ha-guardian-ai/actions"><img alt="Tests" src="https://github.com/Acidburn1824/ha-guardian-ai/actions/workflows/guardian-tests.yml/badge.svg"></a> <img alt="HACS custom repository" src="https://img.shields.io/badge/HACS-custom-orange"></p>

[🇫🇷 Français](#français) | [🇬🇧 English](#english) | [Changelog](CHANGELOG.md) | [Issues](https://github.com/Acidburn1824/ha-guardian-ai/issues)

## Français

Guardian AI est une intégration communautaire open source de surveillance et de diagnostic. Elle fonctionne localement sans abonnement, sans YAML pour l'intégration et sans IA obligatoire.

**V0.4.0 Alpha — Guardian Brain** : démarrage, surveillance, historique et première analyse OpenAI Conversation validés sur une installation réelle. Les notifications et la carte V0.4.0 restent à valider en conditions réelles. Le projet est expérimental.

| Fonction | Description |
|---|---|
| Surveillance | Contrôle des états toutes les cinq minutes, diagnostic manuel |
| Indisponibilité | Délai configurable, 15 minutes par défaut |
| Batteries | Seuil configurable, 15 % par défaut |
| Automatisations | Désactivation signalée; inactivité configurable sur sélection |
| Capteurs | Détection opt-in des rapports absents et états inconnus |
| Historique | 200 incidents clôturés conservés localement |
| Notifications | Notification HA facultative lors de nouvelles alertes |
| Guardian Brain | Analyse manuelle facultative via un agent conversationnel HA |
| Carte Lovelace | Compteurs, détails, recommandations et analyse IA |

### Installation

[![Ajouter le dépôt personnalisé](https://my.home-assistant.io/badges/hacs_repository.svg)](https://my.home-assistant.io/redirect/hacs_repository/?owner=Acidburn1824&repository=ha-guardian-ai&category=integration)

1. Dans HACS, ajouter `https://github.com/Acidburn1824/ha-guardian-ai` comme dépôt personnalisé de catégorie Intégration. Sur les versions équipées du Marketplace, utiliser l'ajout depuis un lien.
2. Télécharger Guardian AI puis redémarrer Home Assistant.
3. Paramètres → Appareils et services → Ajouter une intégration → HA Guardian AI.
4. Régler les exclusions, seuils et capteurs surveillés dans les options.

Le dépôt n'est pas encore inclus dans le catalogue officiel.

### Carte Lovelace

Dans les ressources des tableaux de bord, ajouter (ou mettre à jour) le module JavaScript `/guardian_ai/guardian-ai-card.js?v=0.4.0`. Actualiser le navigateur puis ajouter une carte manuelle :

```yaml
type: custom:guardian-ai-card
```

La carte découvre les entités Guardian automatiquement. Aucun deuxième dépôt nécessaire.

### Guardian Brain et confidentialité

L'IA est désactivée par défaut. Configurer un agent conversationnel Home Assistant **sans autorisation de contrôle des appareils**, puis activer l'analyse IA dans Guardian et renseigner son identifiant (par exemple `conversation.openai_conversation`). Utiliser le bouton Analyser avec IA.

Guardian transmet uniquement les types et niveaux des 50 premiers incidents, sans identifiant d'entité, état détaillé ou clé API. Le fournisseur choisi peut facturer les requêtes et appliquer ses propres règles de confidentialité. L'analyse n'est pas conservée après redémarrage. Guardian n'exécute aucune réparation automatique.

### Interprétation et limites

Une valeur stable ne prouve pas une panne; la détection des rapports absents doit être activée uniquement pour les capteurs qui transmettent régulièrement. Une automatisation inactive n'est pas nécessairement défaillante. Une clôture par exclusion ou disparition de l'entité ne prouve pas sa réparation. La temporisation d'indisponibilité repart au redémarrage. Les attributs des alertes/informations sont limités à 100 incidents chacun, ceux de l'historique aux 20 derniers; les compteurs restent complets.

## English

HA Guardian AI is a free, open-source Home Assistant monitoring integration. Local monitoring requires no external service, subscription or YAML integration setup. AI is optional.

**V0.4.0 Alpha — Guardian Brain:** startup, monitoring, persistent history and an initial OpenAI Conversation analysis have been verified on one live installation. Notifications and the updated card still require live validation. This is experimental software.

Features: five-minute polling, manual scan, configurable unavailability and low-battery thresholds, exclusions, opt-in silent/unknown sensors and idle automations, local recommendations, persistent history (200 closed incidents), optional HA notifications, manual AI analysis and bundled dashboard card.

### Install and configure

Add `https://github.com/Acidburn1824/ha-guardian-ai` as a custom Integration repository in HACS (or add from link in Marketplace). Download, restart HA and add HA Guardian AI in Settings → Devices & services. Configure thresholds and selected entities in integration options. Official catalog inclusion is not yet granted.

Register `/guardian_ai/guardian-ai-card.js?v=0.4.0` as a dashboard JavaScript module and add the card using the YAML above. Update the existing resource rather than duplicating it.

### AI and privacy

AI is off by default. Configure a Home Assistant conversation agent **without device control permissions**, enable AI in Guardian options and enter the agent entity ID, then press Analyze with AI. Guardian sends only incident types and severities (up to 50). Provider privacy terms and charges may apply. Results are not persistent. No automatic repairs.

### Limitations

Stable readings or idle automations are not proof of failure. Select regularly reporting sensors for missing-report detection. Closed incidents can reflect exclusion or disappearance, not repair. Unavailability confirmation restarts on reload. Incident attributes are capped at 100 warnings/information each and 20 recent closed incidents; counts are complete.

## Roadmap / Feuille de route

- [x] Local monitoring, exclusions, persistent incident history
- [x] Opt-in missing reports and dashboard card
- [x] Optional AI, recommendations and notifications (0.4.0; validation ongoing)
- [ ] V1 beta: richer diagnostics, safer incident lifecycle, agent selector, card improvements
- [ ] Automation reference/conflict analysis and behavioral learning
- [ ] Official catalog submission after required checks and full release

## Tests & contributions

```bash
python -m unittest discover -s tests -v
node --check custom_components/guardian_ai/www/guardian-ai-card.js
```

[Report a bug / Signaler un problème](https://github.com/Acidburn1824/ha-guardian-ai/issues/new) · [Changelog](CHANGELOG.md)

Include HA and Guardian versions, reproduction steps and sanitized logs. / Indiquer les versions, les étapes de reproduction et des journaux sans données personnelles.

[MIT License](LICENSE) — Acidburn1824.
