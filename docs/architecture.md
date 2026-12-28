# Architecture

```mermaid
flowchart TD
  Human[Learner command center] --> HTTP[Loopback HTTP adapter]
  Agent[State-only research adapter] --> Engine[Deterministic Session]
  CLI[CLI and authored replays] --> Engine
  HTTP --> Engine
  Schema[Versioned scenario validation] --> Engine
  Engine --> Record[Immutable decision snapshots]
  Engine --> Clock[Explicit clock and delayed observations]
  Record --> Reports[JSON CSV HTML Markdown debriefs]
  Engine --> Local[Opt-in private JSON checkpoint]
  Reports --> Review[Instructor reasoning review]
```

`engine.py` owns evidence release, AND/alternative evidence policies, freshness, scope, approval, one-execution limits and session locking. Actions are data, never commands. `replay.py` executes scenario-owned reference definitions; no scenario-specific branching is needed in the CLI. `assessment.py` applies transparent milestone rules to observed effects. `research.py` exposes sanitized state and structured proposals, and runs disclosed deterministic baselines. `reports.py` renders finished learner records only. `persistence.py` restores an embedded scenario by replaying validated commands instead of trusting serialized scores.

The HTTP boundary exposes only public context, released observations, visible action metadata and decision records. It never exposes replays, requirements, delayed effect text, answer discussions or checkpoints. The browser uses system fonts, inline nonce-authorized code, local SVG and same-origin requests. There is one session per process. Source files and checkpoints remain inspectable by the host; this is not an anti-cheating or process sandbox system.

Schema validation computes dependency reachability from initial evidence and rejects unrooted cycles or prerequisites only achievable beyond the horizon. This is not a general temporal planner: freshness windows and alternative actions can impose scheduling constraints. Every bundled reference replay is executed by validation tests to establish one concrete reachable path.
