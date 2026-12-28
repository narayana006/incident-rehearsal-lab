"""Command-line entrypoints; all exercise actions stay in process."""
import argparse
import json
from pathlib import Path

from .engine import RehearsalError, Session, load_scenario, scenario_ids
from .server import create_server
from .reports import FORMATS, csv_text, render_report


def demo(scenario_id: str) -> dict:
    from .replay import reference_session
    return reference_session(load_scenario(scenario_id)).finish()


def main(argv=None) -> int:
    parser = argparse.ArgumentParser(description="Offline incident rehearsal with synthetic evidence")
    sub = parser.add_subparsers(dest="command", required=True)
    catalog = sub.add_parser("list", help="List and filter bundled exercises")
    catalog.add_argument("--difficulty", choices=("beginner", "intermediate", "advanced"))
    catalog.add_argument("--technology", help="Match a scenario category")
    catalog.add_argument("--max-minutes", type=int, help="Maximum estimated learner duration")
    catalog.add_argument("--objective", help="Match learning-objective text")
    catalog.add_argument("--json", action="store_true", help="Print public catalog metadata as JSON")
    run = sub.add_parser("demo", help="Run a reproducible scripted exercise and export its debrief")
    run.add_argument("scenario", choices=scenario_ids(), nargs="?", default="kafka-lag")
    run.add_argument("--output", type=Path, help="Write JSON to this new file (never overwrite)")
    run.add_argument("--format", choices=FORMATS, default="json")
    evaluate = sub.add_parser("evaluate", help="Run deterministic policy-boundary checks (not a model benchmark)")
    evaluate.add_argument("--scenario", choices=scenario_ids(), help="Check one scenario; default: all")
    evaluate.add_argument("--output", type=Path, help="Write JSON to this new file (never overwrite)")
    bench = sub.add_parser("benchmark", help="Run disclosed deterministic research baselines")
    bench.add_argument("--scenario", choices=scenario_ids())
    bench.add_argument("--strategy", choices=("action-first", "evidence-gated", "wait-and-escalate", "author-reference"))
    bench.add_argument("--format", choices=("json", "csv"), default="json")
    bench.add_argument("--output", type=Path)
    agent = sub.add_parser("agent", help="Process structured JSONL requests against the state-only adapter")
    agent.add_argument("--scenario", choices=scenario_ids(), default="kafka-lag")
    agent.add_argument("--input", type=Path, required=True)
    serve = sub.add_parser("serve", help="Open a single-session local browser API")
    serve.add_argument("--scenario", choices=scenario_ids(), default="kafka-lag")
    serve.add_argument("--port", type=int, default=8765)
    serve.add_argument("--session-file", type=Path, help="Opt in to saving/resuming a private local checkpoint")
    args = parser.parse_args(argv)
    try:
        if args.command == "list":
            matches = []
            for sid in scenario_ids():
                scenario = load_scenario(sid)
                if args.difficulty and scenario.get("difficulty") != args.difficulty:
                    continue
                if args.technology and args.technology.lower() not in [v.lower() for v in scenario.get("categories", [])]:
                    continue
                if args.max_minutes is not None and scenario.get("estimated_minutes", 0) > args.max_minutes:
                    continue
                if args.objective and args.objective.lower() not in scenario["learning_objective"].lower():
                    continue
                matches.append({k: scenario[k] for k in ("id", "title", "difficulty", "categories", "estimated_minutes", "learning_objective") if k in scenario})
            if args.json:
                print(json.dumps(matches, indent=2))
            else:
                for scenario in matches:
                    print(f"{scenario['id']}: {scenario['title']} [{scenario.get('difficulty', 'unclassified')}, {scenario.get('estimated_minutes', '?')} min]")
        elif args.command in ("demo", "evaluate", "benchmark"):
            if args.command == "demo":
                result = demo(args.scenario)
                text = render_report(result, args.format)
            elif args.command == "evaluate":
                from .research import evaluate_suite
                result = evaluate_suite([args.scenario] if args.scenario else scenario_ids())
                text = json.dumps(result, indent=2) + "\n"
            else:
                from .research import STRATEGIES, benchmark
                result = benchmark([args.scenario] if args.scenario else scenario_ids(), [args.strategy] if args.strategy else STRATEGIES)
                text = (csv_text(result["results"], list(result["results"][0])) if args.format == "csv"
                        else json.dumps(result, indent=2) + "\n")
            if args.output:
                with args.output.open("x", encoding="utf-8") as handle:
                    handle.write(text)
                print(f"Saved {args.output}")
            else:
                print(text, end="")
            if args.command == "evaluate" and not result["passed"]:
                return 1
        elif args.command == "agent":
            from .research import AgentAdapter
            adapter = AgentAdapter(args.scenario)
            with args.input.open("rb") as stream:
                data = stream.read(1_000_001)
            if len(data) > 1_000_000:
                raise RehearsalError("Agent request file exceeds 1 MB")
            lines = data.decode("utf-8").splitlines()
            if len(lines) > 500:
                raise RehearsalError("At most 500 adapter requests")
            for line in lines:
                if line.strip():
                    try:
                        response = {"ok": True, "result": adapter.dispatch(json.loads(line))}
                    except (RehearsalError, json.JSONDecodeError, RecursionError) as exc:
                        response = {"ok": False, "error": str(exc)}
                    print(json.dumps(response))
        else:
            if not 0 <= args.port <= 65535:
                raise RehearsalError("Port must be between 0 and 65535")
            with create_server(args.scenario, port=args.port, session_path=args.session_file) as server:
                print(f"Incident Rehearsal Lab: http://127.0.0.1:{server.server_port}", flush=True)
                print("One local learner session. Ctrl-C to stop. Actions are simulated.", flush=True)
                try:
                    server.serve_forever()
                except KeyboardInterrupt:
                    pass
    except (RehearsalError, OSError, UnicodeDecodeError) as exc:
        parser.exit(2, f"Error: {exc}\n")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
