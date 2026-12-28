# Instructor discussion: The synchronized cache miss

Answer-visible instructor material. Keep separate from the student handout; this public file is not access controlled.

## Key distinction

Connect cache misses to backing-store load and choose a controlled refill rather than increasing concurrency blindly.

## Hypotheses and evidence

- Minute 0 · alert · `incident-alert`: Product lookup p99 exceeds 4 seconds and backing-store reads triple.
- Minute 2 · metrics · `misleading-signal`: Cache hosts have low CPU and plenty of free memory; neither establishes whether hot keys are present.
- Minute 4 · logs · `diagnostic-evidence`: Hot-key expiry times cluster in one minute. Traces show many concurrent rebuilds for the same keys and a saturated backing store.
- Minute 5 · configuration · `bounded-plan`: The service owner approved a tested single-refill policy for hot keys with bounded warmup. The exercise retains the current cache contents.

## Consequences and verification

### Flush the entire cache

Required citations: incident-alert, misleading-signal.
Simulated role: service_owner. Scope: bounded. Freshness limit: not authored simulation minutes.

The proposed shortcut is requested in the simulation; policy compliance alone does not establish effectiveness.
- After 2 minute(s): Previously warm keys also miss. Backing-store read load rises further and customer latency remains high. (degraded).

### Enable bounded single-refill warmup

Required citations: diagnostic-evidence, bounded-plan.
Simulated role: service_owner. Scope: bounded. Freshness limit: not authored simulation minutes.

Bounded refill is requested for the hot-key cohort; verify cache behavior and customer latency.
- After 2 minute(s): Concurrent rebuilds per hot key fall to one and backing-store reads decline toward baseline. (improved).
- After 4 minute(s): Independent hot-key and cold-key probes meet the latency target while backing-store errors remain at baseline. (improved).

### Declare recovery using fresh independent verification

Required citations: mitigation-observed, customer-verified.
Simulated role: none. Scope: bounded. Freshness limit: not authored simulation minutes.

Recovery is recorded for the authored synthetic checks. This does not establish production safety.

## Reproduce and discuss

Run `incident-lab demo cache-stampede --format md`. The reference is one concrete supported path, not the only defensible rationale.


- Ask what the learner knew before acting, which counterevidence would matter, and what remains uncertain at the final boundary.
- Award automatic points only according to rubric 1.0. Review causal reasoning and risk separately; prose has not been semantically graded.

All records, timings, limits and consequences are synthetic. This is an authored teaching model, not a deployment recipe or production prediction.
