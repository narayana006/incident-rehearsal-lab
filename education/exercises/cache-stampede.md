# The synchronized cache miss

Difficulty: intermediate. Estimated learner time: 40 minutes.

Checkout latency spikes after a large group of cache entries expires together. Protect the backing store while restoring useful cache behavior.

Learning objective: Connect cache misses to backing-store load and choose a controlled refill rather than increasing concurrency blindly.

Start `incident-lab serve --scenario cache-stampede --port 0`. Use the student workbook. Explain at least two plausible hypotheses, cite released observations, bound your proposed action and state an independent recovery check. Finish and export JSON plus a readable report. If evidence is insufficient, explain why waiting or escalation is justified. Do not inspect the instructor discussion during assessment.
