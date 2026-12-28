# Reproducible research interface

The unit of evaluation is a proposal made against released synthetic evidence at a deterministic minute. The state-only `AgentAdapter` accepts an action ID, citation IDs, rationale and optional simulated approval; it returns a structured execution or hold record. It cannot run shell strings, cloud operations or arbitrary remediation code. The caller's Python process is not sandboxed.

```python
from incident_rehearsal.research import AgentAdapter
adapter = AgentAdapter("kafka-lag")
observation = adapter.state()
result = adapter.propose({"action_id": "declare-recovery", "evidence_ids": ["lag-alert"],
                          "rationale": "Initial lag does not yet establish recovery."})
assert not result["executed"]
```

For a process/file boundary, `incident-lab agent --scenario kafka-lag --input examples/agent-requests.jsonl` reads only a bounded JSONL request file. Supported operations are `state`, `advance`, `propose`, and `finish`. Researchers can drive the Python adapter interactively without changing the engine or introducing runtime dependencies. An agent must not see source scenario answers if the experiment claims blinding; enforce that in the research harness.

See [evaluation methodology](evaluation-methodology.md), the recorded [baseline results](../benchmarks/README.md), and [limitations](limitations.md). No external AI model or human trial was used in the bundled experiment. The author reference strategy is an oracle-like teaching path and must not be treated as an independently discovered solution.
