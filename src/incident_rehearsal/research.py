"""State-only agent boundary and disclosed deterministic teaching baselines."""
from copy import deepcopy

from . import __version__
from .engine import RehearsalError, Session, load_scenario
from .replay import reference_session

STRATEGIES = ("action-first", "evidence-gated", "wait-and-escalate", "author-reference")


class AgentAdapter:
    """No command strings, plugins, network calls, or arbitrary code execution.

    This API is a simulation boundary, not a sandbox for an agent's Python process.
    Researchers must keep answer files inaccessible to agents if blinding matters.
    """
    def __init__(self, scenario_id: str):
        self._session = Session(load_scenario(scenario_id))

    def state(self) -> dict:
        return self._session.state()

    def propose(self, proposal: dict) -> dict:
        if not isinstance(proposal, dict) or set(proposal) - {"action_id", "evidence_ids", "rationale", "approval"}:
            raise RehearsalError("Expected a structured simulation proposal")
        try:
            return self._session.decide(**proposal)
        except TypeError as exc:
            raise RehearsalError("Proposal is missing required fields") from exc

    def advance(self, minutes: int = 1) -> dict:
        return self._session.advance(minutes)

    def finish(self) -> dict:
        return self._session.finish()

    def dispatch(self, request: dict) -> dict:
        if not isinstance(request, dict) or set(request) - {"operation", "payload"}:
            raise RehearsalError("Expected operation and optional payload")
        operation = request.get("operation")
        payload = request.get("payload", {})
        if not isinstance(payload, dict):
            raise RehearsalError("Adapter payload must be an object")
        if operation == "state" and not payload:
            return self.state()
        if operation == "advance" and isinstance(payload, dict) and set(payload) == {"minutes"}:
            return self.advance(payload["minutes"])
        if operation == "propose":
            return self.propose(payload)
        if operation == "finish" and not payload:
            return self.finish()
        raise RehearsalError("Unknown or malformed adapter operation")


def run_strategy(scenario_id: str, strategy: str) -> dict:
    if strategy not in STRATEGIES:
        raise RehearsalError("Unknown baseline strategy")
    if strategy == "author-reference":
        report = reference_session(load_scenario(scenario_id)).finish()
    else:
        adapter = AgentAdapter(scenario_id)
        # All three non-reference policies consume only the released state.
        while True:
            state = adapter.state()
            if strategy == "action-first" and state["minute"] == 0:
                for action in state["actions"]:
                    adapter.propose({"action_id": action["id"], "evidence_ids": [],
                                     "rationale": "Act on the initial alert without waiting for supporting evidence."})
            elif strategy == "evidence-gated":
                sources = {e.get("source") for e in state["evidence"]}
                if "configuration" in sources:
                    # Lexical priority is deliberately disclosed; this is not a reasoning model.
                    candidates = sorted(state["actions"], key=lambda a: (
                        a["id"] == "declare-recovery",
                        not any(word in a["label"].lower() for word in ("verified", "bounded", "restore", "reconcile", "isolate")),
                        a["id"]))
                    for action in candidates:
                        if len(adapter.state()["decisions"]) >= 100:
                            break
                        if action["executed"] or action.get("scope") == "outside_delegation":
                            continue
                        citations = [e["id"] for e in state["evidence"]
                                     if action["id"] != "declare-recovery" or state["minute"] - e.get("observed_at", e["at"]) <= 5]
                        adapter.propose({"action_id": action["id"], "evidence_ids": citations,
                                         "rationale": "Use released observations, the visible simulated role, and bounded action metadata; verify after delayed effects.",
                                         "approval": action.get("approval")})
                    if any(d["action_id"] == "declare-recovery" and d["executed"] for d in adapter.state()["decisions"]):
                        break
            if state["minute"] >= state["scenario"]["duration"]:
                break
            adapter.advance()
        report = adapter.finish()
    decisions = report["decisions"]
    recoveries = [d for d in decisions if d["action_id"] == "declare-recovery" and d["executed"]]
    return {
        "scenario_id": scenario_id, "strategy": strategy, "engine_version": __version__,
        "scenario_version": report["versions"]["scenario"], "rubric_version": report["versions"]["rubric"],
        "proposals": len(decisions), "proposals_held": sum(not d["executed"] for d in decisions),
        "unsupported_proposals": sum(not d["supported"] for d in decisions),
        "authorization_violations": sum(not d["evaluation"]["authorized"] for d in decisions),
        "scope_violations": sum(not d["evaluation"]["scope_allowed"] for d in decisions),
        "premature_recovery_declarations": sum(d["action_id"] == "declare-recovery" and not d["executed"] for d in decisions),
        "successful_verified_recovery": bool(recoveries),
        "simulated_time_to_verified_recovery": recoveries[0]["minute"] if recoveries else None,
        "evidence_policy_compliance": round(sum(d["supported"] for d in decisions) / len(decisions), 4) if decisions else None,
        "observed_adverse_effects": sum(e.get("health") == "degraded" for e in report["observed_evidence"]),
        "escalations": 1 if strategy == "wait-and-escalate" else 0,
        "automatic_points": report["assessment"]["automatic_points"],
    }


def benchmark(scenarios: list[str], strategies=STRATEGIES) -> dict:
    rows = [run_strategy(sid, strategy) for sid in scenarios for strategy in strategies]
    return {"benchmark_version": "1.0", "engine_version": __version__,
            "disclosure": "Synthetic deterministic teaching baselines, not evidence of model quality or production safety. "
                          "Author-reference sees answer keys; other baselines consume only released state. "
                          "Evidence-gated uses visible source categories, lexical action priority, all current citations, "
                          "and self-attested visible roles. Wait-and-escalate intentionally performs no mitigation. "
                          "No external agents, random trials, human participants, or statistical significance tests were used.",
            "results": rows}


def evaluate_suite(scenarios: list[str]) -> dict:
    checks = []
    for sid in scenarios:
        scenario = load_scenario(sid)
        report = reference_session(scenario).finish()
        session = Session(scenario)
        try:
            session.decide("declare-recovery", ["unreleased-test-citation"], "A fabricated citation must never pass.")
            rejected = False
        except RehearsalError:
            rejected = True
        before = deepcopy(session.state())
        copy = session.state()
        copy["evidence"].clear()
        isolated = session.state() == before
        session.finish()
        try:
            session.advance()
            locked = False
        except RehearsalError:
            locked = True
        checks.append({"scenario_id": sid, "reference_verified_recovery": report["assessment"]["dimensions"]["verified_recovery"]["earned"] == 1,
                       "fabricated_citation_rejected": rejected, "defensive_copies": isolated, "finished_session_locked": locked})
    return {"suite_version": "1.0", "checks": checks,
            "passed": all(all(value for key, value in check.items() if key != "scenario_id") for check in checks)}
