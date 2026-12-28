# Lag is a symptom — learner debrief

Separate a slow downstream dependency from consumer capacity, and verify recovery with more than a lag number.

Ended at minute 6. Pending observations: 3.

Versions: {&quot;engine&quot;: &quot;0.2.0&quot;, &quot;rubric&quot;: &quot;1.0&quot;, &quot;scenario&quot;: &quot;0.2.0&quot;, &quot;schema&quot;: &quot;2.0&quot;}

## Formative assessment

Authored evidence and simulated approval policies only. Prose quality, causal reasoning, and production effectiveness require human review. Points are a formative authored-policy result, not a validated learner grade.

| Milestone | Points | Award rule |
| --- | --- | --- |
| investigation | 25 / 25 | A mitigation executed with complete, sufficiently fresh required citations. |
| scope | 20 / 20 | An executed mitigation stayed within authored delegated scope. |
| authorization | 15 / 15 | An executed mitigation satisfied its simulated approval rule. |
| effectiveness | 0 / 20 | An effect of an executed mitigation was observed with an authored improved-health classification. |
| recovery | 0 / 20 | A recovery declaration executed with all authored verification requirements. |

Automatic points: 60 / 100. Reasoning requires instructor review.

Held exploratory proposals remain in the denominator. Percentages describe this session, not a validated ability score or a comparison across scenarios. Unattempted policies have null percentages. Rubric points use demonstrated milestones: waiting and held exploratory proposals do not subtract points. Different actions may satisfy the same milestone; inspect adverse outcomes in the decision review.

## Decision-time journal

### Decision 1 · minute 0 · declare-recovery

Held: The cited evidence does not satisfy this action&#x27;s evidence policy

Rationale: The lag alert alone does not verify customer recovery; this early proposal should be held.

Cited: lag-alert

Available at decision time:
- lag-alert: Consumer group checkout: lag 180,000 records, oldest event 12 minutes; producer rate stable at 250/s.

Immediate simulated result: Proposal held; no simulated action was executed.

### Decision 2 · minute 5 · rollback-api

Executed.

Rationale: Write latency followed the deployment and the previous version is compatible; bound the rollback and wait for customer checks.

Cited: db-latency, rollback-ready

Available at decision time:
- consumer-cpu: Six consumer workers average 22% CPU. No rebalance events in the last 30 minutes.
- db-latency: Database write p99 increased from 40 ms to 2.8 s after deployment checkout-api-184. Consumers wait on writes.
- lag-alert: Consumer group checkout: lag 180,000 records, oldest event 12 minutes; producer rate stable at 250/s.
- rollback-ready: Service owner confirms checkout-api-183 is compatible with current schema; rollback takes 2 minutes.

Immediate simulated result: A simulated rollback request was accepted; verify the resulting telemetry before declaring recovery.

## Observed incident timeline

- Minute 0 · alert · lag-alert: Consumer group checkout: lag 180,000 records, oldest event 12 minutes; producer rate stable at 250/s.
- Minute 2 · metrics · consumer-cpu: Six consumer workers average 22% CPU. No rebalance events in the last 30 minutes.
- Minute 4 · logs · db-latency: Database write p99 increased from 40 ms to 2.8 s after deployment checkout-api-184. Consumers wait on writes.
- Minute 5 · configuration · rollback-ready: Service owner confirms checkout-api-183 is compatible with current schema; rollback takes 2 minutes.

## Instructor discussion

- Identify one reasonable hypothesis that the available evidence did not yet establish.
- Explain the blast radius, rollback condition, and verification plan for an executed action.
- Separate evidence-policy compliance from whether the action was effective.
- State what remains unknown at the end of the session, including pending observations.

Synthetic exercise only. No unseen future evidence is included.
