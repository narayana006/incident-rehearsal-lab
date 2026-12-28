# Instructor discussion: A certificate on the forgotten edge

Answer-visible instructor material. Keep separate from the student handout; this public file is not access controlled.

## Key distinction

Separate application health from TLS validation and verify the deployed certificate at each affected edge.

## Hypotheses and evidence

- Minute 0 · alert · `incident-alert`: Checkout TLS handshakes fail for one synthetic client group. Application HTTP health checks remain green.
- Minute 2 · metrics · `misleading-signal`: An internal probe bypassing the public TLS edge succeeds. It does not validate the public certificate chain.
- Minute 4 · logs · `diagnostic-evidence`: The failing edge presents an expired synthetic certificate. A second edge has the renewed certificate and no handshake failures.
- Minute 5 · configuration · `bounded-plan`: A renewed certificate with the required hostname and chain is available. The service owner approved loading it on the affected edge with a rollback copy saved.

## Consequences and verification

### Increase application replicas

Required citations: incident-alert, misleading-signal.
Simulated role: service_owner. Scope: bounded. Freshness limit: not authored simulation minutes.

The proposed shortcut is requested in the simulation; policy compliance alone does not establish effectiveness.
- After 2 minute(s): More application replicas are ready; clients still reject the certificate presented by the affected edge. (degraded).

### Load the verified certificate on the affected edge

Required citations: diagnostic-evidence, bounded-plan.
Simulated role: service_owner. Scope: bounded. Freshness limit: not authored simulation minutes.

The certificate update is requested for the affected edge; confirm the externally presented chain.
- After 2 minute(s): The affected edge now presents the renewed hostname-matching certificate and the expected synthetic chain. (improved).
- After 4 minute(s): Independent strict TLS clients complete handshakes on both edges and checkout error rate returns to baseline. (improved).

### Declare recovery using fresh independent verification

Required citations: mitigation-observed, customer-verified.
Simulated role: none. Scope: bounded. Freshness limit: not authored simulation minutes.

Recovery is recorded for the authored synthetic checks. This does not establish production safety.

## Reproduce and discuss

Run `incident-lab demo certificate-expiry --format md`. The reference is one concrete supported path, not the only defensible rationale.


- Ask what the learner knew before acting, which counterevidence would matter, and what remains uncertain at the final boundary.
- Award automatic points only according to rubric 1.0. Review causal reasoning and risk separately; prose has not been semantically graded.

All records, timings, limits and consequences are synthetic. This is an authored teaching model, not a deployment recipe or production prediction.

## Technology context
- https://www.rfc-editor.org/rfc/rfc5280
