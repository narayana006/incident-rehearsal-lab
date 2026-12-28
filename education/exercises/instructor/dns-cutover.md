# Instructor discussion: A split DNS cutover

Answer-visible instructor material. Keep separate from the student handout; this public file is not access controlled.

## Key distinction

Correlate resolver views with endpoint readiness and verify recovery across independent client cohorts.

## Hypotheses and evidence

- Minute 0 · alert · `incident-alert`: Checkout errors rose to 18% immediately after a DNS cutover; the service process is healthy.
- Minute 2 · metrics · `misleading-signal`: One workstation resolves the new address and succeeds. This probe does not represent the failing client cohorts.
- Minute 4 · logs · `diagnostic-evidence`: Synthetic resolver samples show two cohorts. The new endpoint refuses requests from the older client cohort; the previous endpoint passes both cohorts.
- Minute 5 · configuration · `bounded-plan`: The previous DNS record is saved. The exercise owner has checked the previous endpoint and approved a bounded record restore; cached answers may persist.

## Consequences and verification

### Restart every checkout instance

Required citations: incident-alert, misleading-signal.
Simulated role: service_owner. Scope: bounded. Freshness limit: not authored simulation minutes.

The proposed shortcut is requested in the simulation; policy compliance alone does not establish effectiveness.
- After 2 minute(s): All instances restarted; resolver cohorts still disagree and the synthetic failure rate remains 18%. (degraded).

### Restore the verified prior DNS record

Required citations: diagnostic-evidence, bounded-plan.
Simulated role: service_owner. Scope: bounded. Freshness limit: not authored simulation minutes.

The record restore is requested. Wait for resolver cohorts and customer probes before declaring recovery.
- After 2 minute(s): Resolver cohort samples now return the verified prior endpoint. Both old and new client configurations connect. (improved).
- After 4 minute(s): Independent checkout probes from both client cohorts succeed; request errors match the baseline. (improved).

### Declare recovery using fresh independent verification

Required citations: mitigation-observed, customer-verified.
Simulated role: none. Scope: bounded. Freshness limit: not authored simulation minutes.

Recovery is recorded for the authored synthetic checks. This does not establish production safety.

## Reproduce and discuss

Run `incident-lab demo dns-cutover --format md`. The reference is one concrete supported path, not the only defensible rationale.


- Ask what the learner knew before acting, which counterevidence would matter, and what remains uncertain at the final boundary.
- Award automatic points only according to rubric 1.0. Review causal reasoning and risk separately; prose has not been semantically graded.

All records, timings, limits and consequences are synthetic. This is an authored teaching model, not a deployment recipe or production prediction.

## Technology context
- https://www.rfc-editor.org/rfc/rfc1034
