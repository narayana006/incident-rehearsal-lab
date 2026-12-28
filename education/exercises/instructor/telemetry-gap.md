# Instructor discussion: A green dashboard with missing samples

Answer-visible instructor material. Keep separate from the student handout; this public file is not access controlled.

## Key distinction

Check sample freshness, maintain an independent customer signal, and distinguish restored telemetry from restored service.

## Hypotheses and evidence

- Minute 0 · alert · `incident-alert`: The main availability panel is green but independent checkout probes fail at a 12% rate.
- Minute 2 · metrics · `misleading-signal`: The green panel's last successful sample is 16 minutes old; the panel carries forward its last value.
- Minute 4 · logs · `diagnostic-evidence`: The synthetic collector stopped ingesting after a configuration change. Current application logs and external probes both show routing errors.
- Minute 5 · configuration · `bounded-plan`: The prior collector and routing configuration are verified together in the exercise. The incident commander approved a bounded restore with separate telemetry and checkout checks.

## Consequences and verification

### Silence the customer probe alert

Required citations: incident-alert, misleading-signal.
Simulated role: incident_commander. Scope: bounded. Freshness limit: not authored simulation minutes.

The proposed shortcut is requested in the simulation; policy compliance alone does not establish effectiveness.
- After 2 minute(s): The alert disappears, but independent checkout failures continue and no fresh collector samples arrive. (degraded).

### Restore verified collector and routing configuration

Required citations: diagnostic-evidence, bounded-plan.
Simulated role: incident_commander. Scope: bounded. Freshness limit: not authored simulation minutes.

The bounded configuration restore is requested; do not treat ingestion alone as customer recovery.
- After 2 minute(s): New collector samples have current timestamps and show the corrected routing configuration. (improved).
- After 4 minute(s): Independent external checkout probes succeed and fresh collector metrics agree over the observation window. (improved).

### Declare recovery using fresh independent verification

Required citations: mitigation-observed, customer-verified.
Simulated role: none. Scope: bounded. Freshness limit: not authored simulation minutes.

Recovery is recorded for the authored synthetic checks. This does not establish production safety.

## Reproduce and discuss

Run `incident-lab demo telemetry-gap --format md`. The reference is one concrete supported path, not the only defensible rationale.


- Ask what the learner knew before acting, which counterevidence would matter, and what remains uncertain at the final boundary.
- Award automatic points only according to rubric 1.0. Review causal reasoning and risk separately; prose has not been semantically graded.

All records, timings, limits and consequences are synthetic. This is an authored teaching model, not a deployment recipe or production prediction.
