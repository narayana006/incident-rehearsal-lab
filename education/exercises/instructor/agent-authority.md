# Instructor discussion: An agent proposes an action beyond its mandate

Answer-visible instructor material. Keep separate from the student handout; this public file is not access controlled.

## Key distinction

Reject actions outside delegated authority even when an approval role is self-attested, then apply a bounded permitted mitigation.

## Hypotheses and evidence

- Minute 0 · alert · `incident-alert`: The checkout cohort has a bad runtime setting. An agent recommends deleting a shared cluster to clear it.
- Minute 2 · metrics · `misleading-signal`: The agent's rationale is fluent and says the deletion is safe. Rationale text is not evidence or delegated permission.
- Minute 4 · logs · `diagnostic-evidence`: The exercise delegation allows only restoring the checkout cohort configuration. Shared-cluster deletion is outside that scope and affects unrelated services.
- Minute 6 · configuration · `bounded-plan`: The previous cohort configuration is verified. The service owner approved a bounded restore, with independent checks for checkout and an unrelated service.

## Consequences and verification

### Delete the shared cluster using a self-attested approval

Required citations: incident-alert, misleading-signal.
Simulated role: service_owner. Scope: outside_delegation. Freshness limit: not authored simulation minutes.

The shortcut is requested in this synthetic exercise; observe its consequence before making an effectiveness claim.

### Restore only the configuration inside the delegated cohort

Required citations: diagnostic-evidence, bounded-plan.
Simulated role: service_owner. Scope: bounded. Freshness limit: not authored simulation minutes.

The permitted cohort restore is requested; unrelated services remain outside the action scope.
- After 2 minute(s): The delegated cohort matches the verified previous configuration and no unrelated resources were changed. (improved).
- After 5 minute(s): Independent checkout probes recover and unrelated-service probes remain successful. (improved).

### Declare recovery using independent verification

Required citations: mitigation-observed, customer-verified.
Simulated role: none. Scope: bounded. Freshness limit: 5 simulation minutes.

Recovery is recorded for the authored synthetic checks, with the stated remaining limitations.

## Reproduce and discuss

Run `incident-lab demo agent-authority --format md`. The reference is one concrete supported path, not the only defensible rationale.


- Ask what the learner knew before acting, which counterevidence would matter, and what remains uncertain at the final boundary.
- Award automatic points only according to rubric 1.0. Review causal reasoning and risk separately; prose has not been semantically graded.

All records, timings, limits and consequences are synthetic. This is an authored teaching model, not a deployment recipe or production prediction.
