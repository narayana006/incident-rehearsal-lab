# Healthy CPU, exhausted connections

Difficulty: intermediate. Estimated learner time: 40 minutes.

A checkout service times out while host CPU stays low. Diagnose the bottleneck before expanding concurrency.

Learning objective: Use wait-time and connection ownership evidence to bound a mitigation and check throughput as well as saturation.

Start `incident-lab serve --scenario connection-pool --port 0`. Use the student workbook. Explain at least two plausible hypotheses, cite released observations, bound your proposed action and state an independent recovery check. Finish and export JSON plus a readable report. If evidence is insufficient, explain why waiting or escalation is justified. Do not inspect the instructor discussion during assessment.
