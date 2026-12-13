# Changelog

## 1.0.0-beta.3
- Circular animated health gauge with reduced-motion support.
- Immediate action feedback, duplicate-click protection and success/error status.
- Skip redraws for unrelated Home Assistant state updates.
- No changes to monitoring or AI processing time. Runtime UI validation pending.

## 1.0.0-beta.2
- Separate unobserved incidents and pending confirmations from verified findings.
- Bound incident attributes by JSON byte size to reduce Recorder warnings.
- Add health score sensor and dashboard gauge, plus unobserved incident details.
- Add regression tests and update bilingual README.
- Runtime verification pending.

## 1.0.0-beta.1 — Development
- Opt-in expected entities, mutual exclusion group, system percentage thresholds, rolling numeric baseline.
- Retain incidents when observations disappear; mark them unobserved.
- Conversation agent selector and explicit entity-ID sharing opt-in.
- New diagnostics tests and bilingual documentation.
- Runtime verification pending; no automatic repairs or automation configuration parsing.

## 0.4.0 — Development alpha
- Opt-in idle automation and unknown sensor checks.
- Local recommendations and optional new-warning notifications.
- Manual conversation agent analysis, disabled by default, anonymized input.
- Enhanced card and options reload.
- Localized card recommendations, last-scan display, preserved expanded sections.
- AI request timeout (60 seconds).
- Startup, monitoring, history and initial OpenAI Conversation analysis verified on one live installation.
- Notification and updated card runtime validation pending; resource registration remains manual.
- Bilingual README refreshed and HACS/Hassfest validation workflows added.

## 0.3.0 — Alpha
- Opt-in missing sensor report detection.
- Overview sensor and manual diagnostic button.
- Experimental bundled Lovelace card with manual resource registration.
- AI, automation conflict analysis and notifications deferred.
- Runtime and UI tests pending.

## 0.2.0 — Alpha
- Persistent local incident history with first detection and closure timestamps.
- Distinguish exclusions, missing observations and cleared findings.
- New incident history sensor; retain up to 200 closed incidents.
- Existing sensor identifiers preserved.
- Runtime validation pending.

## 0.1.1 — Alpha
- Configurable entity exclusions and battery threshold.
- Configurable minimum observed unavailability duration (default 15 minutes).
- Ignore hidden and disabled registry entities by default.
- Preserve existing sensor IDs and branding.

## 0.1.0 — Alpha
- Initial local monitoring and HACS installation.
