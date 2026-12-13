<p align="center"><img src="logo.png" alt="HA Guardian AI logo" width="220"></p>
<h1 align="center">HA Guardian AI</h1>
<p align="center"><strong>Home Assistant automatise votre maison. Guardian AI vérifie qu'elle fonctionne vraiment.</strong></p>
<p align="center"><a href="https://github.com/Acidburn1824/ha-guardian-ai/releases"><img alt="Release" src="https://img.shields.io/github/v/release/Acidburn1824/ha-guardian-ai?include_prereleases"></a> <a href="LICENSE"><img alt="MIT" src="https://img.shields.io/badge/license-MIT-blue"></a> <a href="https://github.com/Acidburn1824/ha-guardian-ai/actions"><img alt="Tests" src="https://github.com/Acidburn1824/ha-guardian-ai/actions/workflows/guardian-tests.yml/badge.svg"></a> <img alt="HACS custom repository" src="https://img.shields.io/badge/HACS-custom-orange"></p>

[🇫🇷 Français](#français) | [🇬🇧 English](#english) | [Changelog](CHANGELOG.md) | [Issues](https://github.com/Acidburn1824/ha-guardian-ai/issues)

## Français

Guardian AI est une intégration communautaire open source de surveillance et de diagnostic. Elle fonctionne localement sans abonnement, sans YAML pour l'intégration et sans IA obligatoire.

**Version actuelle : V1.0.0-beta.3 — Guardian AI.** Tests de la bêta 3 en cours de validation. Les fonctions de base et une première analyse IA ont été validées sur Home Assistant en V0.4.0 ; la validation réelle de la V1 reste à compléter.

| Fonction | Description |
|---|---|
| Surveillance | Contrôle des états toutes les cinq minutes, diagnostic manuel |
| Indisponibilité | Délai configurable, 15 minutes par défaut |
| Batteries | Seuil configurable, 15 % par défaut |
| Automatisations | Désactivation signalée; inactivité configurable sur sélection |
| Capteurs | Détection opt-in des rapports absents et états inconnus |
| Historique | 200 incidents clôturés conservés localement |
| Notifications | Notification HA facultative lors de nouvelles alertes |
| Guardian Brain 2.0 | Sélecteur d'agent IA, partage facultatif des identifiants |
| Guardian Watch | Apprentissage statistique local des capteurs numériques sélectionnés |
| Guardian Automation | Entités attendues manquantes et groupe d'exclusion mutuelle |
| Guardian System | Seuil de charge des capteurs système existants |
| Guardian Repair | Recommandations de diagnostic sans réparation automatique |
| Carte Lovelace | Compteurs, détails, recommandations et analyse IA |

### Installation

[![Ajouter le dépôt personnalisé](https://my.home-assistant.io/badges/hacs_repository.svg)](https://my.home-assistant.io/redirect/hacs_repository/?owner=Acidburn1824&repository=ha-guardian-ai&category=integration)

1. Dans HACS, ajouter `https://github.com/Acidburn1824/ha-guardian-ai` comme dépôt personnalisé de catégorie Intégration. Sur les versions équipées du Marketplace, utiliser l'ajout depuis un lien.
2. Télécharger Guardian AI puis redémarrer Home Assistant.
3. Paramètres → Appareils et services → Ajouter une intégration → HA Guardian AI.
4. Régler les exclusions, seuils et capteurs surveillés dans les options.

Le dépôt n'est pas encore inclus dans le catalogue officiel.

**Versions HACS :** privilégier les releases GitHub. Si HACS affiche un identifiant de commit, ouvrir le menu du dépôt → Retélécharger → Besoin d'une autre version ? → Release, puis sélectionner la version publiée (pré-release pour les bêta).

### Carte Lovelace

Dans les ressources des tableaux de bord, ajouter (ou mettre à jour) le module JavaScript `/guardian_ai/guardian-ai-card.js?v=1.0.0-beta.3`. Actualiser le navigateur puis ajouter une carte manuelle :

```yaml
type: custom:guardian-ai-card
```

La carte découvre les entités Guardian automatiquement. Aucun deuxième dépôt nécessaire.

### Guardian Brain et confidentialité

L'IA est désactivée par défaut. Configurer un agent conversationnel Home Assistant **sans autorisation de contrôle des appareils**, puis activer l'analyse IA dans Guardian et sélectionner cet agent (par exemple `conversation.openai_conversation`). Utiliser le bouton Analyser avec IA.

Par défaut, Guardian transmet uniquement les types et niveaux des 50 premiers incidents. L'envoi des identifiants d'entités est facultatif et nécessite une activation explicite. Aucun état détaillé ni clé API n'est transmis par Guardian. Le fournisseur choisi peut facturer les requêtes et appliquer ses propres règles de confidentialité. L'analyse n'est pas conservée après redémarrage. Guardian n'exécute aucune réparation automatique.

### Interprétation et limites

Une valeur stable ne prouve pas une panne; la détection des rapports absents doit être activée uniquement pour les capteurs qui transmettent régulièrement. Une automatisation inactive n'est pas nécessairement défaillante. Une clôture par exclusion ou disparition de l'entité ne prouve pas sa réparation. La temporisation d'indisponibilité repart au redémarrage. Les attributs sont limités à 10 000 octets de données d'incidents, avec au maximum 100 incidents par capteur (20 pour l'historique). Les compteurs restent complets.

## English

HA Guardian AI is a free, open-source Home Assistant monitoring integration. Local monitoring requires no external service, subscription or YAML integration setup. AI is optional.

**Current release: V1.0.0-beta.3 — Guardian AI.** Beta 3 automated checks pending. Core monitoring and initial AI analysis were verified on a live installation in V0.4.0; V1 live validation remains pending.

Features: five-minute polling, manual scan, configurable unavailability and low-battery thresholds, exclusions, opt-in silent/unknown sensors and idle automations, local recommendations, persistent history (200 closed incidents), optional HA notifications, manual AI analysis and bundled dashboard card.

### Install and configure

Add `https://github.com/Acidburn1824/ha-guardian-ai` as a custom Integration repository in HACS (or add from link in Marketplace). Download, restart HA and add HA Guardian AI in Settings → Devices & services. Configure thresholds and selected entities in integration options. Official catalog inclusion is not yet granted.

**HACS versions:** prefer GitHub releases. If HACS displays a commit hash, open the repository menu → Redownload → Need a different version? → Release and select the published version (including pre-releases for beta testing).

Register `/guardian_ai/guardian-ai-card.js?v=1.0.0-beta.3` as a dashboard JavaScript module and add the card using the YAML above. Update the existing resource rather than duplicating it.

### AI and privacy

AI is off by default. Configure a Home Assistant conversation agent **without device control permissions**, enable AI in Guardian options and select the agent, then press Analyze with AI. By default, Guardian sends only incident types and severities (up to 50). Entity IDs are included only with explicit opt-in. Provider privacy terms and charges may apply. Results are not persistent. No automatic repairs.

### Limitations

Stable readings or idle automations are not proof of failure. Select regularly reporting sensors for missing-report detection. Closed incidents can reflect exclusion or disappearance, not repair. Unavailability confirmation restarts on reload. Incident attributes are capped at a 10,000-byte incident payload and at most 100 records (20 for history); counts are complete.

## V1.0.0-beta.3 — Nouveautés / What's new

FR : contrôles opt-in des entités attendues, groupe d'exclusion mutuelle (états on simultanés), seuil de charge pour capteurs système en %, apprentissage local des mesures numériques (24 observations minimum, historique glissant de 288 échantillons, médiane et dispersion robuste), conservation des incidents lorsque l'entité disparaît, sélecteur d'agent IA et option explicite d'envoi des identifiants. Les noms restent privés par défaut. Les nouveaux contrôles sont des indices, pas des preuves de panne. Les capteurs système doivent déjà exister. Pas d'inspection automatique du YAML des automatisations ni de réparation automatique. Ressource carte manuelle : /guardian_ai/guardian-ai-card.js?v=1.0.0-beta.3.

EN: opt-in expected-entity checks, one mutually exclusive on-state group, percentage resource threshold, local numeric baseline (24 minimum observations, 288 rolling samples, median and robust dispersion), retained incidents when entities disappear, AI agent selector and explicit entity-ID sharing option. IDs private by default. Findings are hints, not proof of failure. Existing system sensors required. No automatic automation YAML inspection or repairs. Manual card resource as above. Beta runtime validation pending.

## Beta 2 — Corrections / Fixes

FR : incidents non observés conservés séparément, exclus des alertes confirmées et de l'IA. Les indisponibilités en attente restent en attente. Attributs bornés pour le Recorder. Nouveau capteur et jauge de santé : pourcentage des entités observées sans alerte confirmée ni contrôle en attente, dédupliquées par identifiant. Les incidents non observés sont affichés séparément. Ce score ne garantit pas le fonctionnement de tous les appareils.

EN: unobserved incidents retained separately, excluded from confirmed warnings and AI input. Pending unavailable states remain pending. Byte-bounded Recorder attributes. New health sensor and gauge: percentage of observed entities without confirmed warnings or pending checks, deduplicated by entity ID. Unobserved incidents displayed separately. Score is not a guarantee of correct device operation.

## Beta 3 — Carte / Dashboard

FR : jauge circulaire animée avec couleur selon le score, retour immédiat lors des clics, boutons désactivés pendant l'action, indication de réussite ou d'échec, rendu limité aux changements des entités Guardian. Le temps de traitement serveur ou du fournisseur IA reste inchangé. Le score reste limité aux entités observées ; le nombre d'entités peut varier au démarrage.

EN: animated circular color-coded health gauge, immediate busy feedback, buttons disabled during requests, success/failure status and redraws limited to Guardian entity changes. Server and AI provider processing times are unchanged. Score covers observed entities only; the count can vary during startup.

## Roadmap / Feuille de route

- [x] Local monitoring, exclusions, persistent incident history
- [x] Opt-in missing reports and dashboard card
- [x] Optional AI, recommendations and notifications (0.4.0; validation ongoing)
- [x] V1 beta development: richer opt-in diagnostics, incident lifecycle, agent selector
- [ ] V1 beta runtime and UI validation
- [x] Opt-in numerical baseline learning and selected mutual-exclusion checks
- [ ] Automatic automation reference/conflict analysis and automatic card registration
- [ ] Official catalog submission after required checks and full release

## Tests & contributions

```bash
python -m unittest discover -s tests -v
node --check custom_components/guardian_ai/www/guardian-ai-card.js
```

[Report a bug / Signaler un problème](https://github.com/Acidburn1824/ha-guardian-ai/issues/new) · [Changelog](CHANGELOG.md)

Include HA and Guardian versions, reproduction steps and sanitized logs. / Indiquer les versions, les étapes de reproduction et des journaux sans données personnelles.

[MIT License](LICENSE) — Acidburn1824.
