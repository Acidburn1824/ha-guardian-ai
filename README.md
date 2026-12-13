<p align="center">
  <img src="logo.png" alt="HA Guardian AI logo" width="240">
</p>

<h1 align="center">HA Guardian AI</h1>
<p align="center"><strong>Home Assistant automatise votre maison. Guardian AI vérifie qu'elle fonctionne vraiment.</strong></p>
<p align="center">
  <img alt="Version" src="https://img.shields.io/badge/version-0.4.0--alpha-orange">
  <img alt="License" src="https://img.shields.io/badge/license-MIT-blue">
  <img alt="HACS" src="https://img.shields.io/badge/HACS-custom-orange">
  <img alt="Privacy" src="https://img.shields.io/badge/privacy-local-green">
</p>

[🇫🇷 Français](#français) | [🇬🇧 English](#english) | [Changelog](CHANGELOG.md) | [Issues](https://github.com/Acidburn1824/ha-guardian-ai/issues)

## Français

HA Guardian AI est une intégration communautaire open source de surveillance et de diagnostic pour Home Assistant. Notre ambition : détecter les anomalies et, à terme, vérifier les résultats réels des automatisations.

> **Version 0.4.0 Alpha :** surveillance locale en lecture seule. Le moteur IA n'est pas encore intégré. La V0.1.0 a été installée avec succès sur une première instance ; la V0.3.0 reste à valider en conditions réelles.

### Fonctionnalités disponibles

| Fonctionnalité | Description |
|---|---|
| Surveillance | Analyse des états toutes les 5 minutes |
| Entités indisponibles | Alerte après 15 minutes d'indisponibilité observée par défaut |
| Batteries faibles | Seuil de 15 % par défaut, personnalisable |
| Automatisations désactivées | Information, pas une panne |
| Exclusions | Sélection individuelle des entités à ignorer |
| Filtrage | Entités masquées ou désactivées ignorées par défaut |
| Configuration | Interface native, sans YAML |
| Confidentialité | Aucun service externe ni clé API nécessaire |

### Installation via HACS

1. Dans HACS, ouvrir le menu ⋮ puis **Dépôts personnalisés**.
2. Ajouter `https://github.com/Acidburn1824/ha-guardian-ai` en catégorie **Intégration**.
3. Rechercher HA Guardian AI et télécharger.
4. Redémarrer Home Assistant.
5. Ouvrir **Paramètres → Appareils et services → Ajouter une intégration**, puis rechercher HA Guardian AI.

HACS est utilisé en mode dépôt personnalisé : le projet ne figure pas encore dans son catalogue officiel.

### Configuration et capteurs

Dans **Paramètres → Appareils et services → HA Guardian AI**, ouvrir les options de l'intégration pour régler le seuil de batterie, le délai d'indisponibilité, les exclusions et le filtrage.

| Capteur | Signification |
|---|---|
| Alertes | Indisponibilités confirmées et batteries faibles |
| Informations | Automatisations désactivées |
| Contrôles en attente | Entités indisponibles dont le délai de confirmation n'est pas atteint |
| Historique des incidents | Jusqu'à 200 incidents clôturés, dont les 20 derniers dans les attributs |

L'historique est enregistré localement et survit aux redémarrages. Les dates correspondent aux observations de Guardian, non aux dates exactes de panne. Une clôture peut signifier une exclusion ou une entité disparue, pas nécessairement une réparation.

Les attributs des capteurs Alertes et Informations contiennent jusqu'à 100 incidents chacun. Les compteurs restent complets. La confirmation d'indisponibilité repart à zéro au redémarrage de l'intégration.

### Feuille de route

- [x] V0.1.0 — moteur de surveillance locale
- [x] V0.1.1 — exclusions et seuils configurables
- [x] V0.2.0 — historique persistant des incidents
- [x] V0.3.0 — détection opt-in des capteurs silencieux, vue générale, bouton diagnostic, carte Lovelace expérimentale
- [ ] Analyse IA optionnelle, locale ou distante
- [ ] V0.4 — apprentissage des comportements habituels
- [ ] Éditeur graphique et enrichissement de la carte
- [ ] V1.0 — version stable et candidature au catalogue HACS

Les fonctionnalités futures sont des objectifs, pas des fonctionnalités disponibles. Aucune réparation automatique n'est exécutée par cette version.

## English

HA Guardian AI is an open-source, read-only health monitoring integration for Home Assistant. Its long-term goal is to detect abnormal behavior and verify actual automation outcomes.

**Current version: 0.3.0 alpha.** No AI engine, API key, YAML or external service is required. Version 0.1.0 was installed successfully on one HA instance; 0.3.0 runtime validation is pending.

### Features

- Local polling every five minutes.
- Unavailability warnings after a configurable observed duration (15 minutes by default).
- Configurable low-battery threshold (15% by default).
- Disabled automations reported as information, not faults.
- Individual entity exclusions and optional hidden/disabled entity filtering.
- Native configuration UI and French/English translations.

### Installation

In HACS, add `https://github.com/Acidburn1824/ha-guardian-ai` as a custom repository, category **Integration**. Download HA Guardian AI, restart Home Assistant, then go to **Settings → Devices & services → Add integration → HA Guardian AI**.

Use the integration options to adjust monitoring thresholds and exclusions. Five sensors report warnings, information, pending checks and incident history. Warning and information sensor attributes list up to 100 incidents each; totals are not truncated. The unavailability confirmation timer resets when the integration restarts.

### Roadmap

Persistent incident history is now available (200 closed records, last 20 exposed as attributes). Advanced diagnostics, optional local/cloud AI, behavioral learning, repair suggestions and a dedicated dashboard card are planned, not implemented. Official HACS listing is a future goal.

## Contribuer / Contributing

Les retours de la communauté sont les bienvenus ! / Community feedback is welcome!

- [Signaler un problème / Report a bug](https://github.com/Acidburn1824/ha-guardian-ai/issues/new)
- [Consulter les discussions et suggestions / Browse issues](https://github.com/Acidburn1824/ha-guardian-ai/issues)
- [Historique des versions / Changelog](CHANGELOG.md)

Pour les rapports de bugs, indiquez la version de Home Assistant, la version de Guardian AI, les symptômes et les étapes de reproduction. Supprimez les informations personnelles et les secrets des journaux avant publication.

For bug reports, include HA and Guardian AI versions, symptoms and reproduction steps. Remove personal information and secrets from logs before posting.

## Tests

```bash
python -m unittest discover -s tests -v
```

Unit tests are included; the additional 0.2.0 tests have not yet been verified in this development session.

## Licence / License

[MIT](LICENSE) — Acidburn1824.

## Carte Lovelace / Dashboard card

Après installation et redémarrage, ajouter la ressource JavaScript `/guardian_ai/guardian-ai-card.js` (module) dans les ressources du tableau de bord, puis ajouter une carte manuelle :

```yaml
type: custom:guardian-ai-card
```

La carte découvre les capteurs Guardian via leurs attributs. Les capteurs silencieux doivent être sélectionnés dans les options, et sont signalés si aucun rapport HA n'est reçu pendant le délai configuré (24 h par défaut). Une valeur stable n'est pas en elle-même une panne. Le bouton de diagnostic actualise les contrôles. Voir la section V0.4.0 pour l’IA et les notifications facultatives. Les conflits d’automatisations restent à développer. La carte et l'intégration 0.3.0 n'ont pas encore été validées sur HA.

After restart, register `/guardian_ai/guardian-ai-card.js` as a JavaScript module dashboard resource and use the YAML above. Opt-in silent sensor monitoring uses HA last_reported, not unchanged values. See V0.4.0 below for optional AI and notifications. Automation conflict diagnostics are not implemented. Runtime and UI validation pending.

## V0.4.0 Alpha — Guardian Brain (development)

**FR :** diagnostics locaux supplémentaires opt-in (capteurs inconnus, automatisations sans déclenchement récent), suggestions locales, notification persistante facultative des nouvelles alertes, date du dernier contrôle, carte enrichie. L'inactivité n'est pas une panne confirmée. L'IA est désactivée par défaut. Pour l'activer, configurer au préalable un agent conversationnel HA **sans accès au contrôle des appareils**, puis renseigner son identifiant `conversation.xxx` dans les options Guardian et utiliser le bouton d'analyse. Seuls les types et niveaux des 50 premiers incidents sont transmis par Guardian à l'agent; les règles de confidentialité et coûts de cet agent s'appliquent. Aucun correctif automatique. Analyse non persistante. La ressource de carte reste manuelle : `/guardian_ai/guardian-ai-card.js?v=0.4.0` (module). Mettre à jour la ressource existante, sans doublon. Les tests unitaires et de syntaxe du premier commit V0.4.0 ont réussi. La validation HA et navigateur reste nécessaire.

**EN:** opt-in unknown sensor and idle automation checks, local recommendations, optional persistent notifications for new warnings, last scan timestamp and enhanced card. Inactivity is not proof of failure. AI is disabled by default; configure a HA conversation agent **without device control access**, enter its `conversation.xxx` ID in Guardian options and press Analyze. Guardian sends only incident types and severities (max 50); agent privacy and cost policies apply. No automatic repairs. AI results are not persistent. Update the existing card module URL to `/guardian_ai/guardian-ai-card.js?v=0.4.0`. Initial V0.4.0 unit and syntax checks passed. HA and browser testing pending.

### Carte V0.4.0 / Card V0.4.0

Statut basé sur les alertes et contrôles réels, dernier diagnostic, détails qui restent ouverts pendant les rafraîchissements et recommandations traduites. / Real warning and pending status, last scan, preserved expanded sections and translated recommendations.
