# Instructor discussion: Healthy CPU, exhausted connections

Answer-visible instructor material. Keep separate from the student handout; this public file is not access controlled.

## Key distinction

Use wait-time and connection ownership evidence to bound a mitigation and check throughput as well as saturation.

## Hypotheses and evidence

- Minute 0 · alert · `incident-alert`: Checkout p99 rises to 7 seconds. CPU remains below 30% across service instances.
- Minute 2 · metrics · `misleading-signal`: The autoscaling dashboard suggests adding instances based on pending requests; it does not show database connection ownership.
- Minute 4 · logs · `diagnostic-evidence`: Database sessions are at the exercise limit. The new analytics worker holds idle connections; checkout threads are waiting for a pool slot.
- Minute 5 · configuration · `bounded-plan`: The analytics worker can be paused without losing its queued jobs. The service owner approved pausing that worker and restoring its previous bounded pool configuration.

## Consequences and verification

### Double checkout instance count

Required citations: incident-alert, misleading-signal.
Simulated role: service_owner. Scope: bounded. Freshness limit: not authored simulation minutes.

The proposed shortcut is requested in the simulation; policy compliance alone does not establish effectiveness.
- After 2 minute(s): New instances compete for the same connection limit; pool wait time increases and successful throughput does not improve. (degraded).

### Pause the worker and restore the bounded pool

Required citations: diagnostic-evidence, bounded-plan.
Simulated role: service_owner. Scope: bounded. Freshness limit: not authored simulation minutes.

The bounded pool correction is requested; confirm released sessions and customer throughput.
- After 2 minute(s): Idle worker sessions fall and checkout pool wait time returns below 20 ms. (improved).
- After 4 minute(s): Independent checkout transactions succeed at baseline throughput with database sessions below the exercise limit. (improved).

### Declare recovery using fresh independent verification

Required citations: mitigation-observed, customer-verified.
Simulated role: none. Scope: bounded. Freshness limit: not authored simulation minutes.

Recovery is recorded for the authored synthetic checks. This does not establish production safety.

## Reproduce and discuss

Run `incident-lab demo connection-pool --format md`. The reference is one concrete supported path, not the only defensible rationale.


- Ask what the learner knew before acting, which counterevidence would matter, and what remains uncertain at the final boundary.
- Award automatic points only according to rubric 1.0. Review causal reasoning and risk separately; prose has not been semantically graded.

All records, timings, limits and consequences are synthetic. This is an authored teaching model, not a deployment recipe or production prediction.
