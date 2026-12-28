# Implementation delivery — 0.2.0 candidate

Branch: `codex/v0.2-training-platform`. The published v0.1.0 release is preserved. This file inventories the reviewable source work; publication requires maintainer approval.

## Milestones and design

M1: versioned schema/replays, graph reachability, true effect horizons, optional freshness and delegation, immutable evaluation records, opt-in replay-based JSON persistence. M2: 15 distinct incident topics, public context/topology, source/observation times, logs/diffs, instructor notes and reference solutions, including two regional recovery paths. M3: accessible local command center, source-filtered timeline, released synthetic charts, action panel, journal and readable debriefs. M4: transparent policy milestones plus separately human-reviewed reasoning, state-only research adapter, four disclosed baseline strategies and raw results. M5: complete course and exercise materials. M6: 0.2 package metadata, discovery-based CI, wheel/container checks and validation. M7: offline static introductory sample, explicit publication gate and genuine-adoption measurement plan.

The Python engine remains standard-library-only. No real commands or infrastructure actions, external models, wildcard listener, accounts or paid services were introduced. Checkpoints embed private answers and are version-specific. Source is open; instructor keys and checkpoints are not anti-cheating protections. See [architecture](architecture.md), [intentional compatibility changes](../CHANGELOG.md), [actual validation](../VALIDATION.md), and [remaining limits](limitations.md).

## Review artifacts

- [Before screenshot](screenshots/before-v0.1.png), [after screenshot](screenshots/after-v0.2.png), [debrief](screenshots/debrief-v0.2.png), [mobile](screenshots/mobile-v0.2.png), [static sample](screenshots/static-demo.png).
- [Raw benchmark JSON/CSV and reproduction](../benchmarks/README.md). Heuristic: 15 recoveries with 12 observed adverse effects; reference: 15 recoveries with none. These policies have unequal information and are not a model-superiority study.
- [Synthetic student reports](../examples/README.md) and [instructor discussion](../examples/instructor-kafka.md).
- [Installation/demo commands](quick-start.md), [instructor kit](../education/README.md), [release checklist](release-checklist.md), and [adoption plan](adoption-measurement.md).

## Remaining review and risks

Subject-matter and independent instructor review is still needed. Rubric weights have not been educationally validated; scores can coexist with harmful decisions and reasoning remains human-reviewed. The dependency check is not a complete temporal planner. Checkpoints are not tamperproof. Local amd64 execution was emulated; the subsequent verification-only GitHub workflow passed on both native amd64 and arm64 runners, with publishing skipped. Automated accessibility scans are not full conformance testing. The static demo and 0.2 artifacts are prepared locally; no new release, public container, DOI, institutional use or endorsement is claimed.

## Complete changed-file inventory

- `.dockerignore`
- `.gitattributes`
- `.github/workflows/ci.yml`
- `.github/workflows/container-release.yml`
- `.github/workflows/demo-pages.yml`
- `.gitignore`
- `CHANGELOG.md`
- `CITATION.cff`
- `CODE_OF_CONDUCT.md`
- `CONTRIBUTING.md`
- `Dockerfile`
- `MANIFEST.in`
- `README.md`
- `SCENARIOS.md`
- `SECURITY.md`
- `VALIDATION.md`
- `benchmarks/README.md`
- `benchmarks/results.csv`
- `benchmarks/results.json`
- `docs/adoption-measurement.md`
- `docs/architecture.md`
- `docs/evaluation-methodology.md`
- `docs/implementation-delivery.md`
- `docs/limitations.md`
- `docs/quick-start.md`
- `docs/release-checklist.md`
- `docs/research-overview.md`
- `docs/roadmap.md`
- `docs/screenshots/after-v0.2.png`
- `docs/screenshots/before-v0.1.png`
- `docs/screenshots/browser-validation.json`
- `docs/screenshots/debrief-v0.2.png`
- `docs/screenshots/mobile-v0.2.png`
- `docs/screenshots/static-demo.png`
- `education/README.md`
- `education/assessment-rubrics.md`
- `education/exercises/agent-authority.md`
- `education/exercises/cache-stampede.md`
- `education/exercises/capacity-quota.md`
- `education/exercises/cascading-failure.md`
- `education/exercises/certificate-expiry.md`
- `education/exercises/configuration-drift.md`
- `education/exercises/connection-pool.md`
- `education/exercises/dns-cutover.md`
- `education/exercises/instructor/agent-authority.md`
- `education/exercises/instructor/cache-stampede.md`
- `education/exercises/instructor/capacity-quota.md`
- `education/exercises/instructor/cascading-failure.md`
- `education/exercises/instructor/certificate-expiry.md`
- `education/exercises/instructor/configuration-drift.md`
- `education/exercises/instructor/connection-pool.md`
- `education/exercises/instructor/dns-cutover.md`
- `education/exercises/instructor/kafka-lag.md`
- `education/exercises/instructor/kubernetes-rollout.md`
- `education/exercises/instructor/memory-leak.md`
- `education/exercises/instructor/payment-reconciliation.md`
- `education/exercises/instructor/regional-degradation.md`
- `education/exercises/instructor/stale-recovery.md`
- `education/exercises/instructor/telemetry-gap.md`
- `education/exercises/kafka-lag.md`
- `education/exercises/kubernetes-rollout.md`
- `education/exercises/memory-leak.md`
- `education/exercises/payment-reconciliation.md`
- `education/exercises/regional-degradation.md`
- `education/exercises/stale-recovery.md`
- `education/exercises/telemetry-gap.md`
- `education/instructor-guide.md`
- `education/lab-assignment-template.md`
- `education/student-workbook.md`
- `education/syllabus-4-week.md`
- `education/syllabus-8-week.md`
- `examples/README.md`
- `examples/agent-requests.jsonl`
- `examples/instructor-kafka.md`
- `examples/reference-kafka.html`
- `examples/student-kafka.csv`
- `examples/student-kafka.html`
- `examples/student-kafka.json`
- `examples/student-kafka.md`
- `pyproject.toml`
- `scripts/browser_smoke.mjs`
- `scripts/build_demo.py`
- `scripts/smoke_all.py`
- `src/incident_rehearsal/__init__.py`
- `src/incident_rehearsal/assessment.py`
- `src/incident_rehearsal/cli.py`
- `src/incident_rehearsal/engine.py`
- `src/incident_rehearsal/persistence.py`
- `src/incident_rehearsal/replay.py`
- `src/incident_rehearsal/reports.py`
- `src/incident_rehearsal/research.py`
- `src/incident_rehearsal/scenarios/agent-authority.json`
- `src/incident_rehearsal/scenarios/cache-stampede.json`
- `src/incident_rehearsal/scenarios/capacity-quota.json`
- `src/incident_rehearsal/scenarios/cascading-failure.json`
- `src/incident_rehearsal/scenarios/certificate-expiry.json`
- `src/incident_rehearsal/scenarios/configuration-drift.json`
- `src/incident_rehearsal/scenarios/connection-pool.json`
- `src/incident_rehearsal/scenarios/dns-cutover.json`
- `src/incident_rehearsal/scenarios/kafka-lag.json`
- `src/incident_rehearsal/scenarios/kubernetes-rollout.json`
- `src/incident_rehearsal/scenarios/memory-leak.json`
- `src/incident_rehearsal/scenarios/payment-reconciliation.json`
- `src/incident_rehearsal/scenarios/regional-degradation.json`
- `src/incident_rehearsal/scenarios/stale-recovery.json`
- `src/incident_rehearsal/scenarios/telemetry-gap.json`
- `src/incident_rehearsal/server.py`
- `src/incident_rehearsal/ui.html`
- `tests/test_engine.py`
- `tests/test_http.py`
- `tests/test_platform.py`
