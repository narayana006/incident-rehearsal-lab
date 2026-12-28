# Scenario schema 2.0 and authoring

Bundle trusted author content under `src/incident_rehearsal/scenarios/<id>.json`. No HTTP upload, arbitrary file loader, executable hooks or cloud actions are supported. Every record is synthetic. A filename must match its `id`.

## Metadata

Required: `schema_version: "2.0"`, `scenario_version`, `rubric_version: "1.0"`, nonempty `id`, `title`, `briefing`, `learning_objective`, `difficulty` (`beginner`, `intermediate`, `advanced`), nonempty `categories`, `estimated_minutes` (5–240 learner minutes), `duration` (1–240 simulation minutes), `topology` with string `nodes` and indexed integer `edges`, initial `evidence`, `actions`, and a `replay`. Include `assumptions`, technology `references`, and `instructor_notes` for bundled exercises. The public context includes metadata and topology but excludes reference paths and instructor answers.

Schema 1.0 remains accepted for direct Session use without the added metadata. Demo execution now requires an explicit `replay`; missing definitions are errors rather than falling through to another scenario's solution.

## Evidence and observation time

Initial evidence: `{ "id": "probe", "at": 4, "observed_at": 3, "source": "customer-probe", "text": "Synthetic checkout failures", "metrics": {"customer_success_percent": 84} }`.

`at` is release time; `observed_at` is measurement time and defaults to `at`. Initial measurement times may predate the incident clock (down to minute -1440) and must not exceed release time. This represents stale pre-incident samples without mislabeling their measurement time. Source labels distinguish alerts, metrics, logs, configuration and independent probes. Optional `details` is plain text, suitable for synthetic logs or saved diffs. Optional numeric metrics must be finite. `health` may classify an authored observation as `improved`, `degraded` or `unchanged`; it is not an inferred production diagnosis.

Evidence IDs are globally unique across initial evidence and all action effects. Initial evidence is never rewritten. Delayed effects use `after` instead of `at`; their measurement time is the actual action minute plus delay. Their delay is never shortened by the exercise deadline. Effects beyond the horizon stay unavailable, cannot be cited and are counted as pending in learner debriefs without exposing IDs/text. An effect due exactly at the horizon becomes available when the clock reaches it. At most eight effects are permitted per action.

## Action policies

```json
{
  "id": "restore-route",
  "label": "Restore the verified prior route",
  "requires": ["customer-probe", "config-diff"],
  "approval": "service_owner",
  "scope": "bounded",
  "max_evidence_age": 5,
  "outcome": "Restore requested; customer verification is still needed.",
  "effects": [{"id": "fresh-probe", "after": 3, "source": "customer-probe",
               "health": "improved", "text": "Current synthetic checkout probes succeed."}]
}
```

`requires` is an AND list. Optional `requires_any` is an OR list of complete AND paths, for example `[["failover-probe", "failover-metrics"], ["local-probe", "local-metrics"]]`. Both fixed requirements and one alternative path must be satisfied. Every cited ID must already be released. Optional `max_evidence_age` rejects a proposal if any cited observation is older than that many simulation minutes, measured using observation time. Cite relevant fresh evidence rather than attaching every old observation.

`approval` may be absent, `incident_commander`, or `service_owner`. It is a simulated self-attested role, not authentication. `scope` defaults to `bounded`; `outside_delegation` is always held even with approval and cannot define executable effects. Scope is authored action metadata, not semantic parsing of a rationale.

`outcome` describes the immediate request acknowledgement and is released only on execution. It must not assert delayed recovery. Put independent verification in effects and require those observations for `declare-recovery`. Effectiveness points depend on actually released improved-health observations. An action that satisfies its policy can still be ineffective or harmful. Actions execute once; held proposals may be retried. There are at most 100 proposals per session. Clock advances are 1–30 minutes and cannot pass the horizon.

## Replay definitions

A `replay` has 1–200 entries, either `{ "advance": 3 }` or a structured decision with `action_id`, `evidence_ids`, `rationale`, and optional `approval`. The validator checks types, references, roles and horizon bounds. `reference_session` executes the definition and requires an executed recovery declaration. CI discovers and runs every bundled reference, including fresh installs.

Keep references in scenario data rather than branching on scenario IDs in Python. Include a premature held proposal where pedagogically useful, followed by investigation, a bounded approved intervention, delayed observation and independent verification. Reference solutions are visible in the source tree and instructor distribution, not sent to the learner API.

## Dependency and policy validation

The validator resolves initial evidence and action-effect prerequisites to reject unrooted dependency cycles and actions whose required observations can only arrive after the horizon. Alternative paths are reachable if one complete path is reachable. This graph check is not a complete temporal planner or proof that every freshness schedule is feasible. Execute each reference replay to establish a concrete supported path, and add tests for other advertised solutions.

Preserve privacy: no unreleased IDs, requirements, answers or effect text in public labels, briefings or hold reasons. Initial topology describes known system relationships, not hidden root causes. Never put actual credentials or real customer records in scenarios.

## Contribution checklist

Write a distinct engineering problem with competing hypotheses and observable consequences, not renamed service text. Add a student handout and an instructor discussion, explain the modeled simplifications, and cite authoritative technology documentation where real semantics are used. Test unknown/future citations, effect boundaries, stale evidence if required, missing approval, scope holds, duplicate execution, frozen snapshots, horizon behavior, recovery and every claimed alternative path. Version scenario and rubric changes. An instructor must still review reasoning quality.
