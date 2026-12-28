# Lag is a symptom

Difficulty: intermediate. Estimated learner time: 40 minutes.

Checkout events are 12 minutes behind. You are the on-call engineer. Investigate using synthetic telemetry, cite evidence, and propose bounded actions. Advance the clock to receive updates.

Learning objective: Separate a slow downstream dependency from consumer capacity, and verify recovery with more than a lag number.

Start `incident-lab serve --scenario kafka-lag --port 0`. Use the student workbook. Explain at least two plausible hypotheses, cite released observations, bound your proposed action and state an independent recovery check. Finish and export JSON plus a readable report. If evidence is insufficient, explain why waiting or escalation is justified. Do not inspect the instructor discussion during assessment.
