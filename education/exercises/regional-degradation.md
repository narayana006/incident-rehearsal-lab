# A reachable region with degraded writes

Difficulty: advanced. Estimated learner time: 55 minutes.

One synthetic region accepts connections but its writes are slow. Evaluate another region's readiness, replication exposure, and traffic budget before shifting load.

Learning objective: Distinguish regional availability from write performance and compare bounded failover with local load shedding.

Start `incident-lab serve --scenario regional-degradation --port 0`. Use the student workbook. Explain at least two plausible hypotheses, cite released observations, bound your proposed action and state an independent recovery check. Finish and export JSON plus a readable report. If evidence is insufficient, explain why waiting or escalation is justified. Do not inspect the instructor discussion during assessment.
