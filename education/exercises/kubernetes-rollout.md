# A rollout with healthy old replicas

Difficulty: beginner. Estimated learner time: 25 minutes.

A synthetic Kubernetes-style rollout leaves new replicas unready while old replicas still serve checkout. Choose a bounded correction using a verified revision and customer checks.

Learning objective: Separate rollout readiness from customer recovery and verify revision compatibility before rolling back.

Start `incident-lab serve --scenario kubernetes-rollout --port 0`. Use the student workbook. Explain at least two plausible hypotheses, cite released observations, bound your proposed action and state an independent recovery check. Finish and export JSON plus a readable report. If evidence is insufficient, explain why waiting or escalation is justified. Do not inspect the instructor discussion during assessment.
