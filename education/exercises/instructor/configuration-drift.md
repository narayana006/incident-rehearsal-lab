# Instructor discussion: Two nodes with an unreviewed configuration

Answer-visible instructor material. Keep separate from the student handout; this public file is not access controlled.

## Key distinction

Connect per-node failures to a verified configuration difference, preserve evidence, and restore a bounded node cohort.

## Hypotheses and evidence

- Minute 0 · alert · `incident-alert`: Two of six nodes return upstream errors; all nodes run the same application binary.
- Minute 2 · metrics · `misleading-signal`: A healthy node's live configuration differs from the approved repository artifact too; copying it would propagate another unreviewed state.
- Minute 4 · logs · `diagnostic-evidence`: The failing nodes use an unapproved upstream timeout and endpoint. The signed-off release artifact and its checksum are recorded in the exercise.
- Minute 6 · configuration · `bounded-plan`: The service owner approved draining only the two failing nodes and restoring the verified artifact after saving their diffs. The healthy cohort has adequate measured capacity.

## Consequences and verification

### Copy live configuration from a random healthy node

Required citations: incident-alert, misleading-signal.
Simulated role: service_owner. Scope: bounded. Freshness limit: not authored simulation minutes.

The shortcut is requested in this synthetic exercise; observe its consequence before making an effectiveness claim.
- After 3 minute(s): The copied configuration contains a different hidden endpoint override; the affected cohort still fails independent requests. (degraded).

### Drain the affected cohort and restore the verified configuration artifact

Required citations: diagnostic-evidence, bounded-plan.
Simulated role: service_owner. Scope: bounded. Freshness limit: not authored simulation minutes.

The verified artifact restore is requested for the bounded cohort; compare checksums and customer behavior.
- After 2 minute(s): The restored cohort matches the approved artifact checksum and the preserved diffs remain available for review. (improved).
- After 5 minute(s): Independent requests pass on each restored node and on the unchanged cohort; upstream errors return to baseline. (improved).

### Declare recovery using independent verification

Required citations: mitigation-observed, customer-verified.
Simulated role: none. Scope: bounded. Freshness limit: 5 simulation minutes.

Recovery is recorded for the authored synthetic checks, with the stated remaining limitations.

## Reproduce and discuss

Run `incident-lab demo configuration-drift --format md`. The reference is one concrete supported path, not the only defensible rationale.


- Ask what the learner knew before acting, which counterevidence would matter, and what remains uncertain at the final boundary.
- Award automatic points only according to rubric 1.0. Review causal reasoning and risk separately; prose has not been semantically graded.

All records, timings, limits and consequences are synthetic. This is an authored teaching model, not a deployment recipe or production prediction.
