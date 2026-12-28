# A slow dependency consumes the request fleet

Difficulty: advanced. Estimated learner time: 55 minutes.

A synthetic recommendation dependency slows down and exhausts checkout workers. Contain the dependency's blast radius while preserving core checkout.

Learning objective: Identify retry and concurrency amplification, isolate the failing optional path, and verify core service plus bounded dependency load.

Start `incident-lab serve --scenario cascading-failure --port 0`. Use the student workbook. Explain at least two plausible hypotheses, cite released observations, bound your proposed action and state an independent recovery check. Finish and export JSON plus a readable report. If evidence is insufficient, explain why waiting or escalation is justified. Do not inspect the instructor discussion during assessment.
