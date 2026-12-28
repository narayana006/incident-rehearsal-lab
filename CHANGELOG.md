# Changelog

## 0.2.0 — release candidate, unpublished

- Expand the authored library from three to 15 exercises, with difficulty, technology categories, estimated learner time, topology and instructor notes.
- Replace CLI-specific solutions with validated scenario replay definitions. Reject malformed replay steps, dependency cycles and unreachable prerequisites.
- Preserve actual effect delays beyond the exercise horizon. Such effects remain pending and cannot justify recovery.
- Add optional freshness policies, alternative evidence paths and explicit delegated scope checks, captured in immutable decision snapshots.
- Add a local command center, released-evidence charts, catalog filters, source timeline and decision journal.
- Add formative policy milestones and human-review prompts, JSON/CSV/HTML/Markdown reports, private opt-in session checkpoints and deterministic resume.
- Add the state-only agent adapter, four disclosed baseline strategies, reproducible JSON/CSV experiments and discovered-scenario CI checks.
- Add instructor/student materials, course plans, citation metadata, static introductory demo builder and a publication-gated Pages workflow.

Compatibility: old scenario IDs, list/demo/serve commands, JSON decision fields and loopback restrictions remain. Reports add version and assessment fields. All bundled scenarios now use schema 2.0; schema 1.0 custom session definitions remain accepted without metadata or replay, but `demo` requires an authored replay. Checkpoints are engine-version-specific and contain private answer keys. Horizon semantics intentionally change: late observations no longer appear prematurely at the deadline. No real infrastructure actions were introduced.

## 0.1.0 — 2026-11-15

Initial three exercises, deterministic engine, loopback browser UI, immutable decision snapshots, JSON debriefs and multi-architecture container publication. The published release and container tags are unchanged by this candidate.
