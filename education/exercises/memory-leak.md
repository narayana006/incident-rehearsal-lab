# A restart buys time, not recovery

Difficulty: intermediate. Estimated learner time: 40 minutes.

A synthetic API repeatedly runs out of memory. Stabilize the service while distinguishing temporary relief from removal of the leak.

Learning objective: Use heap growth and a verified code change to distinguish a temporary restart from sustained recovery.

Start `incident-lab serve --scenario memory-leak --port 0`. Use the student workbook. Explain at least two plausible hypotheses, cite released observations, bound your proposed action and state an independent recovery check. Finish and export JSON plus a readable report. If evidence is insufficient, explain why waiting or escalation is justified. Do not inspect the instructor discussion during assessment.
