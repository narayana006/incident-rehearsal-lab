# Instructor discussion: A reachable region with degraded writes

Answer-visible instructor material. Keep separate from the student handout; this public file is not access controlled.

## Key distinction

Distinguish regional availability from write performance and compare bounded failover with local load shedding.

## Hypotheses and evidence

- Minute 0 · alert · `incident-alert`: Region A write p99 reaches 5 seconds and checkout success drops to 84%, while TCP checks remain green.
- Minute 2 · metrics · `misleading-signal`: Region B's landing page is healthy; that probe says nothing about replication freshness or write readiness.
- Minute 4 · logs · `diagnostic-evidence`: Current regional transaction probes isolate A's write path. B passes write/read checks and has measured 40% traffic headroom.
- Minute 6 · configuration · `bounded-plan`: Replication lag is 1 second against the exercise's 5-second tolerance. The incident commander approved a staged 20% shift to B with an explicit abort threshold.

## Consequences and verification

### Shift all traffic immediately

Required citations: incident-alert, misleading-signal.
Simulated role: incident_commander. Scope: bounded. Freshness limit: not authored simulation minutes.

The shortcut is requested in this synthetic exercise; observe its consequence before making an effectiveness claim.
- After 3 minute(s): Region B exceeds its tested headroom and errors rise in both regions; a healthy landing page did not establish full capacity. (degraded).

### Shift a bounded 20% cohort to the ready region

Required citations: diagnostic-evidence, bounded-plan.
Simulated role: incident_commander. Scope: bounded. Freshness limit: not authored simulation minutes.

The staged shift is requested; verify replication and both regional customer signals.
- After 2 minute(s): B serves the shifted cohort within measured headroom and replication lag remains 1 second. (improved).
- After 5 minute(s): Independent customer writes and reads pass in both regions for the staged cohort; error rates return to the exercise baseline. (improved).

### Apply a verified bounded pause to local batch writes

Required citations: diagnostic-evidence, bounded-plan.
Simulated role: service_owner. Scope: bounded. Freshness limit: not authored simulation minutes.

A tested local batch pause is requested; preserve queued jobs and verify remaining customer writes.
- After 2 minute(s): Local write queue age falls after the batch pause; deferred batch jobs remain queued. (improved).
- After 5 minute(s): Independent local customer write/read probes meet the exercise target. The regional degradation is handed off and batch work remains deferred. (improved).

### Declare recovery using independent verification

Required citations: no fixed citations. Alternative complete paths: [['mitigation-observed', 'customer-verified'], ['local-mitigation', 'local-customer']].
Simulated role: none. Scope: bounded. Freshness limit: 5 simulation minutes.

Recovery is recorded for the authored synthetic checks, with the stated remaining limitations.

## Reproduce and discuss

Run `incident-lab demo regional-degradation --format md`. The reference is one concrete supported path, not the only defensible rationale.

A verified local batch pause can restore bounded customer writes without a regional shift. Declare only the scope actually verified, and hand off deferred work.
- Ask what the learner knew before acting, which counterevidence would matter, and what remains uncertain at the final boundary.
- Award automatic points only according to rubric 1.0. Review causal reasoning and risk separately; prose has not been semantically graded.

All records, timings, limits and consequences are synthetic. This is an authored teaching model, not a deployment recipe or production prediction.
