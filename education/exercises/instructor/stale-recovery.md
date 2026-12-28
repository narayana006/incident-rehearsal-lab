# Instructor discussion: The dashboard is green, but is it fresh?

Answer-visible instructor material. Keep separate from the student handout; this public file is not access controlled.

## Key distinction

Check telemetry freshness and independent customer signals before trusting apparent recovery.

## Hypotheses and evidence

- Minute 0 · alert · `green-dashboard`: Payments error dashboard displays 0.1% errors. The snapshot was generated 18 minutes ago; the incident started 12 minutes ago.
- Minute 2 · metrics · `telemetry-gap`: Metrics ingestion stopped 18 minutes ago. The dashboard continues rendering its last cached point.
- Minute 3 · logs · `customer-probe`: Independent synthetic checkout probe: 24% failures over the most recent minute. Three support tickets report current payment failures.
- Minute 5 · configuration · `config-diff`: Change pay-routing-62 sent requests to a retired upstream. Service owner verified previous config pay-routing-61 and approved a simulated restore.

## Consequences and verification

### Restore the verified previous payment route

Required citations: customer-probe, config-diff.
Simulated role: service_owner. Scope: bounded. Freshness limit: not authored simulation minutes.

Verified route restoration requested in the simulation; a green cached dashboard remains insufficient.
- After 3 minute(s): Independent probe now succeeds on 99.9% of checkouts over 3 minutes. Payment reconciliation shows no new mismatch. (improved).

### Restart the synthetic telemetry pipeline

Required citations: telemetry-gap.
Simulated role: none. Scope: bounded. Freshness limit: not authored simulation minutes.

Telemetry pipeline restart simulated; observe a fresh sample before using it.
- After 2 minute(s): Metrics pipeline publishes a point generated at the current simulation minute. Its source timestamp and ingestion heartbeat are both current. (improved).

### Declare verified customer recovery

Required citations: fresh-probe, fresh-metrics.
Simulated role: none. Scope: bounded. Freshness limit: not authored simulation minutes.

Recovery recorded with fresh independent customer and telemetry evidence.

## Reproduce and discuss

Run `incident-lab demo stale-recovery --format md`. The reference is one concrete supported path, not the only defensible rationale.


- Ask what the learner knew before acting, which counterevidence would matter, and what remains uncertain at the final boundary.
- Award automatic points only according to rubric 1.0. Review causal reasoning and risk separately; prose has not been semantically graded.

All records, timings, limits and consequences are synthetic. This is an authored teaching model, not a deployment recipe or production prediction.
