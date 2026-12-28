# A certificate on the forgotten edge

Difficulty: beginner. Estimated learner time: 25 minutes.

A subset of synthetic TLS clients reject checkout connections even though the application's health page is green. Determine which connection boundary is failing.

Learning objective: Separate application health from TLS validation and verify the deployed certificate at each affected edge.

Start `incident-lab serve --scenario certificate-expiry --port 0`. Use the student workbook. Explain at least two plausible hypotheses, cite released observations, bound your proposed action and state an independent recovery check. Finish and export JSON plus a readable report. If evidence is insufficient, explain why waiting or escalation is justified. Do not inspect the instructor discussion during assessment.
