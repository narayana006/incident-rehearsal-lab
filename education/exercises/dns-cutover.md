# A split DNS cutover

Difficulty: intermediate. Estimated learner time: 40 minutes.

After a checkout DNS change, some synthetic clients reach the new endpoint while others time out. Plan a bounded correction without assuming every resolver has the same view.

Learning objective: Correlate resolver views with endpoint readiness and verify recovery across independent client cohorts.

Start `incident-lab serve --scenario dns-cutover --port 0`. Use the student workbook. Explain at least two plausible hypotheses, cite released observations, bound your proposed action and state an independent recovery check. Finish and export JSON plus a readable report. If evidence is insufficient, explain why waiting or escalation is justified. Do not inspect the instructor discussion during assessment.
