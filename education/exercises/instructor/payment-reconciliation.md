# Instructor discussion: Timeouts do not mean payments failed

Answer-visible instructor material. Keep separate from the student handout; this public file is not access controlled.

## Key distinction

Separate timeout responses from payment state and require reconciliation plus independent order checks.

## Hypotheses and evidence

- Minute 0 · alert · `incident-alert`: Payment responses time out for 8% of requests. Some affected customers report a charge but no completed order.
- Minute 2 · metrics · `misleading-signal`: Gateway latency has returned to normal. That does not resolve the pending records created during the timeout window.
- Minute 4 · logs · `diagnostic-evidence`: Synthetic processor records show accepted transaction IDs for part of the pending set; the order ledger has not recorded their acknowledgements.
- Minute 6 · configuration · `bounded-plan`: A dry-run reconciliation maps each pending request to its original transaction ID. The service owner approved bounded reconciliation using existing IDs; unknown records remain held for review.

## Consequences and verification

### Retry every timed-out payment with a new transaction ID

Required citations: incident-alert, misleading-signal.
Simulated role: service_owner. Scope: bounded. Freshness limit: not authored simulation minutes.

The shortcut is requested in this synthetic exercise; observe its consequence before making an effectiveness claim.
- After 3 minute(s): The simulation records duplicate charges for already accepted transactions; faster response times do not reconcile orders. (degraded).

### Reconcile the bounded pending set using original transaction IDs

Required citations: diagnostic-evidence, bounded-plan.
Simulated role: service_owner. Scope: bounded. Freshness limit: not authored simulation minutes.

The bounded reconciliation is requested; unresolved records remain held rather than retried blindly.
- After 2 minute(s): The exercise ledger matches processor state for the identified pending set; no new transaction IDs or duplicate charges were created. (improved).
- After 5 minute(s): Independent order-to-payment reconciliation and synthetic customer receipts agree; all pending records are resolved or explicitly held for review. (improved).

### Declare recovery using independent verification

Required citations: mitigation-observed, customer-verified.
Simulated role: none. Scope: bounded. Freshness limit: 5 simulation minutes.

Recovery is recorded for the authored synthetic checks, with the stated remaining limitations.

## Reproduce and discuss

Run `incident-lab demo payment-reconciliation --format md`. The reference is one concrete supported path, not the only defensible rationale.


- Ask what the learner knew before acting, which counterevidence would matter, and what remains uncertain at the final boundary.
- Award automatic points only according to rubric 1.0. Review causal reasoning and risk separately; prose has not been semantically graded.

All records, timings, limits and consequences are synthetic. This is an authored teaching model, not a deployment recipe or production prediction.
