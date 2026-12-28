# Instructor discussion: Quota is not regional capacity

Answer-visible instructor material. Keep separate from the student handout; this public file is not access controlled.

## Key distinction

Use the actual provider error and application constraints before choosing a quota increase or regional move.

## Hypotheses and evidence

- Minute 0 · alert · `scale-failed`: Provisioning 20 new workers failed. Existing workers are healthy but queue age is increasing.
- Minute 2 · metrics · `provider-error`: Synthetic provider response: InsufficientInstanceCapacity in region-a, zone-1. No account-limit error was returned.
- Minute 3 · logs · `quota-headroom`: Regional vCPU quota: 640 allowed, 320 used. Requested change needs 80 vCPUs. Quota headroom is 320.
- Minute 5 · configuration · `secondary-readiness`: Region-b has available workers and a tested traffic route. Replication lag is 25 seconds; data policy allows this region. The incident commander accepts a 60-second recovery point objective.

## Consequences and verification

### Request an account quota increase

Required citations: quota-headroom.
Simulated role: none. Scope: bounded. Freshness limit: not authored simulation minutes.

Quota request recorded. This branch illustrates a supported observation leading to an ineffective mitigation.
- After 3 minute(s): Quota increased in the simulation. Region-a zone-1 still returns InsufficientInstanceCapacity; queue age continues to rise. (unchanged).

### Shift 25% of traffic to region-b

Required citations: provider-error, quota-headroom, secondary-readiness.
Simulated role: incident_commander. Scope: bounded. Freshness limit: not authored simulation minutes.

A bounded 25% simulated traffic shift was requested; recovery checks are still needed.
- After 3 minute(s): Region-b serves the shifted 25%. Queue age falls, error rate returns below 1%, and replication lag stays below 30 seconds. (improved).

### Declare bounded mitigation successful

Required citations: failover-observed.
Simulated role: none. Scope: bounded. Freshness limit: not authored simulation minutes.

Partial mitigation recorded. Remaining regional risk must be handed to the service owner.

## Reproduce and discuss

Run `incident-lab demo capacity-quota --format md`. The reference is one concrete supported path, not the only defensible rationale.


- Ask what the learner knew before acting, which counterevidence would matter, and what remains uncertain at the final boundary.
- Award automatic points only according to rubric 1.0. Review causal reasoning and risk separately; prose has not been semantically graded.

All records, timings, limits and consequences are synthetic. This is an authored teaching model, not a deployment recipe or production prediction.

## Authoritative technology context

- https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/troubleshooting-launch.html#troubleshooting-launch-capacity
