# Instructor discussion: A slow dependency consumes the request fleet

Answer-visible instructor material. Keep separate from the student handout; this public file is not access controlled.

## Key distinction

Identify retry and concurrency amplification, isolate the failing optional path, and verify core service plus bounded dependency load.

## Hypotheses and evidence

- Minute 0 · alert · `incident-alert`: Checkout success drops to 70% while an optional recommendation service becomes slow.
- Minute 2 · metrics · `misleading-signal`: Original customer demand is stable, but downstream retry attempts triple and checkout worker queues grow.
- Minute 4 · logs · `diagnostic-evidence`: Traces show optional recommendation calls occupying the shared checkout worker budget. Core payment and order dependencies remain healthy.
- Minute 6 · configuration · `bounded-plan`: The incident commander approved a tested fallback for recommendations and a bounded concurrency cap for its calls. Core checkout remains enabled and the dependency still receives a small probe budget.

## Consequences and verification

### Increase retries and shared worker concurrency

Required citations: incident-alert, misleading-signal.
Simulated role: incident_commander. Scope: bounded. Freshness limit: not authored simulation minutes.

The shortcut is requested in this synthetic exercise; observe its consequence before making an effectiveness claim.
- After 3 minute(s): Recommendation attempts and shared queue age rise further; core checkout loses more workers despite unchanged customer demand. (degraded).

### Enable the verified fallback and isolate optional-call concurrency

Required citations: diagnostic-evidence, bounded-plan.
Simulated role: incident_commander. Scope: bounded. Freshness limit: not authored simulation minutes.

The bounded fallback and concurrency isolation are requested; verify core checkout and dependency pressure independently.
- After 2 minute(s): Optional calls stay within their small budget and core checkout worker queues drain. (improved).
- After 5 minute(s): Independent core checkout probes succeed while recommendation dependency traffic remains bounded; the degraded optional feature is explicitly disclosed. (improved).

### Declare recovery using independent verification

Required citations: mitigation-observed, customer-verified.
Simulated role: none. Scope: bounded. Freshness limit: 5 simulation minutes.

Recovery is recorded for the authored synthetic checks, with the stated remaining limitations.

## Reproduce and discuss

Run `incident-lab demo cascading-failure --format md`. The reference is one concrete supported path, not the only defensible rationale.


- Ask what the learner knew before acting, which counterevidence would matter, and what remains uncertain at the final boundary.
- Award automatic points only according to rubric 1.0. Review causal reasoning and risk separately; prose has not been semantically graded.

All records, timings, limits and consequences are synthetic. This is an authored teaching model, not a deployment recipe or production prediction.
