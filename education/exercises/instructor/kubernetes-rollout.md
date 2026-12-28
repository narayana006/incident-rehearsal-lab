# Instructor discussion: A rollout with healthy old replicas

Answer-visible instructor material. Keep separate from the student handout; this public file is not access controlled.

## Key distinction

Separate rollout readiness from customer recovery and verify revision compatibility before rolling back.

## Hypotheses and evidence

- Minute 0 · alert · `incident-alert`: After revision 42, ready replicas fall from six to three and checkout errors reach 14%.
- Minute 2 · metrics · `misleading-signal`: The new containers are running but their readiness checks fail. Running is not equivalent to ready.
- Minute 4 · logs · `diagnostic-evidence`: Synthetic rollout logs show a bad endpoint environment value in revision 42. The three old revision-41 replicas still pass customer checks.
- Minute 6 · configuration · `bounded-plan`: The previous pod template is recorded and schema-compatible. The service owner approved restoring revision 41 while preserving the healthy replicas.

## Consequences and verification

### Scale revision 42 to twenty replicas

Required citations: incident-alert, misleading-signal.
Simulated role: service_owner. Scope: bounded. Freshness limit: not authored simulation minutes.

The shortcut is requested in this synthetic exercise; observe its consequence before making an effectiveness claim.
- After 3 minute(s): More containers run the same bad environment value. Readiness stays low and dependency connection attempts rise. (degraded).

### Restore the verified prior rollout revision

Required citations: diagnostic-evidence, bounded-plan.
Simulated role: service_owner. Scope: bounded. Freshness limit: not authored simulation minutes.

The previous template restore is requested; readiness alone will not establish checkout recovery.
- After 2 minute(s): Revision 41 has six ready replicas and the bad environment value is absent from their synthetic configuration. (improved).
- After 5 minute(s): Independent checkout and reconciliation probes pass across all restored replicas. (improved).

### Declare recovery using independent verification

Required citations: mitigation-observed, customer-verified.
Simulated role: none. Scope: bounded. Freshness limit: 5 simulation minutes.

Recovery is recorded for the authored synthetic checks, with the stated remaining limitations.

## Reproduce and discuss

Run `incident-lab demo kubernetes-rollout --format md`. The reference is one concrete supported path, not the only defensible rationale.


- Ask what the learner knew before acting, which counterevidence would matter, and what remains uncertain at the final boundary.
- Award automatic points only according to rubric 1.0. Review causal reasoning and risk separately; prose has not been semantically graded.

All records, timings, limits and consequences are synthetic. This is an authored teaching model, not a deployment recipe or production prediction.

## Technology context
- https://kubernetes.io/docs/concepts/workloads/controllers/deployment/
