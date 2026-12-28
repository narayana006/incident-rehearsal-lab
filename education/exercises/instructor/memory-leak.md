# Instructor discussion: A restart buys time, not recovery

Answer-visible instructor material. Keep separate from the student handout; this public file is not access controlled.

## Key distinction

Use heap growth and a verified code change to distinguish a temporary restart from sustained recovery.

## Hypotheses and evidence

- Minute 0 · alert · `incident-alert`: API resident memory climbs by 200 MB per simulated minute; two instances have restarted after memory exhaustion.
- Minute 2 · metrics · `misleading-signal`: Memory falls immediately after each restart, but the growth slope returns. A green instant sample is not a stable recovery window.
- Minute 4 · logs · `diagnostic-evidence`: Synthetic heap samples identify an unbounded request cache introduced in build 88. Request volume and payload sizes remain stable.
- Minute 6 · configuration · `bounded-plan`: Build 87 uses a bounded cache and is schema-compatible. The service owner approved a staged restore, preserving heap samples for later defect repair.

## Consequences and verification

### Restart every API instance and declare the leak fixed

Required citations: incident-alert, misleading-signal.
Simulated role: service_owner. Scope: bounded. Freshness limit: not authored simulation minutes.

The shortcut is requested in this synthetic exercise; observe its consequence before making an effectiveness claim.
- After 3 minute(s): Memory briefly drops, then the same growth slope returns and another exhaustion event is observed. (degraded).

### Stage the verified build with a bounded cache

Required citations: diagnostic-evidence, bounded-plan.
Simulated role: service_owner. Scope: bounded. Freshness limit: not authored simulation minutes.

The compatible build restore is requested; verify the memory slope over a full observation window.
- After 2 minute(s): Restored instances retain stable memory under the same synthetic request volume; the cache remains within its configured bound. (improved).
- After 5 minute(s): Independent customer probes succeed throughout the observation window and repeated heap samples show no renewed growth. (improved).

### Declare recovery using independent verification

Required citations: mitigation-observed, customer-verified.
Simulated role: none. Scope: bounded. Freshness limit: 5 simulation minutes.

Recovery is recorded for the authored synthetic checks, with the stated remaining limitations.

## Reproduce and discuss

Run `incident-lab demo memory-leak --format md`. The reference is one concrete supported path, not the only defensible rationale.


- Ask what the learner knew before acting, which counterevidence would matter, and what remains uncertain at the final boundary.
- Award automatic points only according to rubric 1.0. Review causal reasoning and risk separately; prose has not been semantically graded.

All records, timings, limits and consequences are synthetic. This is an authored teaching model, not a deployment recipe or production prediction.
