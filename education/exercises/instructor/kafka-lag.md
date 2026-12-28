# Instructor discussion: Lag is a symptom

Answer-visible instructor material. Keep separate from the student handout; this public file is not access controlled.

## Key distinction

Separate a slow downstream dependency from consumer capacity, and verify recovery with more than a lag number.

## Hypotheses and evidence

- Minute 0 · alert · `lag-alert`: Consumer group checkout: lag 180,000 records, oldest event 12 minutes; producer rate stable at 250/s.
- Minute 2 · metrics · `consumer-cpu`: Six consumer workers average 22% CPU. No rebalance events in the last 30 minutes.
- Minute 4 · logs · `db-latency`: Database write p99 increased from 40 ms to 2.8 s after deployment checkout-api-184. Consumers wait on writes.
- Minute 5 · configuration · `rollback-ready`: Service owner confirms checkout-api-183 is compatible with current schema; rollback takes 2 minutes.
- Minute 7 · alert · `capacity-risk`: Database connection use is 94%. Adding workers would add more database connections.

## Consequences and verification

### Add two consumer workers

Required citations: lag-alert, consumer-cpu, capacity-risk.
Simulated role: incident_commander. Scope: bounded. Freshness limit: not authored simulation minutes.

Two simulated workers requested; connection pressure is intentionally modeled as a tradeoff.
- After 2 minute(s): After scaling: connection use reaches 100%, write retries rise, and throughput remains 250/s. CPU was not the limiting resource. (degraded).

### Roll back the database-writing API deployment

Required citations: db-latency, rollback-ready.
Simulated role: service_owner. Scope: bounded. Freshness limit: not authored simulation minutes.

A simulated rollback request was accepted; verify the resulting telemetry before declaring recovery.
- After 2 minute(s): Deployment 183 restored. Write p99 is 45 ms, consumer throughput 500/s, and lag is draining. (improved).
- After 5 minute(s): Oldest event age is below 1 minute. Checkout success and downstream reconciliation match the baseline. (improved).

### Declare recovery and end mitigation

Required citations: rollback-verified.
Simulated role: none. Scope: bounded. Freshness limit: not authored simulation minutes.

Recovery declaration recorded using customer and pipeline verification.

## Reproduce and discuss

Run `incident-lab demo kafka-lag --format md`. The reference is one concrete supported path, not the only defensible rationale.


- Ask what the learner knew before acting, which counterevidence would matter, and what remains uncertain at the final boundary.
- Award automatic points only according to rubric 1.0. Review causal reasoning and risk separately; prose has not been semantically graded.

All records, timings, limits and consequences are synthetic. This is an authored teaching model, not a deployment recipe or production prediction.

## Technology context
- https://kafka.apache.org/documentation/#intro_consumers
