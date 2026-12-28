# Evaluation methodology 1.0

Run `incident-lab benchmark --output results.json` or `--format csv`. The suite discovers every bundled scenario and applies four policies to the same deterministic definitions and horizon. No stochastic trial or random seed is involved; repeating the same version produces identical semantic JSON.

| Strategy | Information and exact behavior |
| --- | --- |
| Action-first | At minute zero, propose each visible action with no citations and no approval; then observe until the horizon. |
| Evidence-gated | Consume only released state. Wait for a configuration-source observation, prioritize labels containing verified/bounded/restore/reconcile/isolate, cite current evidence, use visible simulated roles, skip outside-delegation actions, and retry each minute. For recovery, cite observations no older than five minutes. This lexical heuristic is author-designed, not semantic reasoning. |
| Wait-and-escalate | Record one escalation in the result and wait through the horizon without mitigation; the escalation is a baseline marker, not a real message or engine action. |
| Author-reference | Execute the scenario's answer-visible reference replay. This policy has privileged author information. |

Each row records proposals, holds, unsupported proposals, simulated authorization/scope violations, held recovery proposals, verified recovery, simulated time to that event, evidence-policy compliance, observed adverse effects, and formative points. Violations describe proposals; engine policies prevent their unauthorized or unsupported execution. A held recovery proposal is counted as premature regardless of whether it was an intentional teaching experiment. An absent recovery time is null, not a fabricated duration. The CSV uses empty cells for null values. Rates use actual proposal counts and are null for no proposals.

Interpret results within this authored suite only. Strategies have unequal information and objectives, and label/source conventions may favor the heuristic. The suite has only 15 author-designed exercises, fixed branches, no real telemetry distributions, no trained models, no human educational outcomes and no inferential statistics. A higher recovery count does not establish an agent's superiority, safe real-world behavior, or learning efficacy. Report the exact software, scenario and rubric versions, raw rows, adverse effects and assumptions when citing it.
