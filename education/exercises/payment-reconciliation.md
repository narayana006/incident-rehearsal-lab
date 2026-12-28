# Timeouts do not mean payments failed

Difficulty: advanced. Estimated learner time: 55 minutes.

A synthetic payment gateway times out after accepting some requests. Reconcile pending payment records before retrying or declaring recovery.

Learning objective: Separate timeout responses from payment state and require reconciliation plus independent order checks.

Start `incident-lab serve --scenario payment-reconciliation --port 0`. Use the student workbook. Explain at least two plausible hypotheses, cite released observations, bound your proposed action and state an independent recovery check. Finish and export JSON plus a readable report. If evidence is insufficient, explain why waiting or escalation is justified. Do not inspect the instructor discussion during assessment.
