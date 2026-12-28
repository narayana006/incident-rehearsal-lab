# A green dashboard with missing samples

Difficulty: advanced. Estimated learner time: 55 minutes.

The service's main dashboard turns green while independent users still report failures. Establish whether the telemetry is current before closing the incident.

Learning objective: Check sample freshness, maintain an independent customer signal, and distinguish restored telemetry from restored service.

Start `incident-lab serve --scenario telemetry-gap --port 0`. Use the student workbook. Explain at least two plausible hypotheses, cite released observations, bound your proposed action and state an independent recovery check. Finish and export JSON plus a readable report. If evidence is insufficient, explain why waiting or escalation is justified. Do not inspect the instructor discussion during assessment.
