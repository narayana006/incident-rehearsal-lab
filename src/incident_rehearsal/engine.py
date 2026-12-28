"""Deterministic simulation with decision-time evidence, not hindsight scoring."""
from __future__ import annotations

from copy import deepcopy
from dataclasses import asdict, dataclass
from importlib.resources import files
import json
import math
from typing import Any

from .assessment import assess
from . import __version__


class RehearsalError(ValueError):
    """A request violates the simulation's input or lifecycle rules."""


def _integer(value: Any, name: str, minimum: int, maximum: int) -> int:
    if type(value) is not int or not minimum <= value <= maximum:
        raise RehearsalError(f"{name} must be an integer from {minimum} to {maximum}")
    return value


def scenario_ids() -> list[str]:
    return sorted(p.name[:-5] for p in files(__package__).joinpath("scenarios").iterdir()
                  if p.name.endswith(".json"))


def load_scenario(scenario_id: str) -> dict:
    # Membership check before resource lookup prevents traversal and arbitrary reads.
    if scenario_id not in scenario_ids():
        raise RehearsalError("Unknown scenario")
    result = json.loads(files(__package__).joinpath("scenarios", scenario_id + ".json").read_text())
    if result.get("id") != scenario_id:
        raise RehearsalError("Scenario id must match its resource name")
    validate_scenario(result)
    return result


def validate_scenario(scenario: dict) -> None:
    """Validate trusted, bundled author content before opening a session."""
    if not isinstance(scenario, dict):
        raise RehearsalError("Scenario must be an object")
    for key in ("id", "title", "briefing", "learning_objective"):
        if not isinstance(scenario.get(key), str) or not scenario[key]:
            raise RehearsalError(f"Scenario needs {key}")
    _integer(scenario.get("duration"), "duration", 1, 240)
    version = scenario.get("schema_version", "1.0")
    if version not in ("1.0", "2.0"):
        raise RehearsalError("Unsupported scenario schema version")
    if version == "2.0":
        if not isinstance(scenario.get("scenario_version"), str) or not scenario["scenario_version"]:
            raise RehearsalError("Scenario needs a version")
        if scenario.get("difficulty") not in ("beginner", "intermediate", "advanced"):
            raise RehearsalError("Scenario needs a supported difficulty")
        _integer(scenario.get("estimated_minutes"), "estimated_minutes", 5, 240)
        if not isinstance(scenario.get("categories"), list) or not scenario["categories"] or any(
                not isinstance(v, str) or not v for v in scenario["categories"]):
            raise RehearsalError("Scenario needs categories")
        if scenario.get("rubric_version") != "1.0":
            raise RehearsalError("Unsupported rubric version")
        topology = scenario.get("topology")
        if (not isinstance(topology, dict) or not isinstance(topology.get("nodes"), list)
                or not topology["nodes"] or any(not isinstance(v, str) or not v for v in topology["nodes"])
                or not isinstance(topology.get("edges"), list)
                or any(not isinstance(edge, list) or len(edge) != 2 or any(type(v) is not int
                       or not 0 <= v < len(topology["nodes"]) for v in edge) for edge in topology["edges"])):
            raise RehearsalError("Scenario needs a valid public topology")
    evidence = scenario.get("evidence")
    actions = scenario.get("actions")
    if not isinstance(evidence, list) or not evidence or not isinstance(actions, list) or not actions:
        raise RehearsalError("Scenario needs evidence and actions")
    ids: set[str] = set()
    def check_evidence(item: dict, timing_key: str) -> None:
        if not isinstance(item, dict) or not isinstance(item.get("id"), str) or not item["id"]:
            raise RehearsalError("Evidence needs an id")
        if item["id"] in ids:
            raise RehearsalError("Duplicate evidence id")
        ids.add(item["id"])
        _integer(item.get(timing_key), timing_key, 0, scenario["duration"])
        if "observed_at" in item:
            if timing_key != "at":
                raise RehearsalError("Effects use their actual release time as observation time")
            _integer(item["observed_at"], "observed_at", -1440, item["at"])
        if item.get("health") not in (None, "improved", "degraded", "unchanged"):
            raise RehearsalError("Unknown synthetic health classification")
        if "metrics" in item:
            if not isinstance(item["metrics"], dict) or any(
                    not isinstance(k, str) or type(v) not in (int, float) or not math.isfinite(v)
                    for k, v in item["metrics"].items()):
                raise RehearsalError("Metrics must contain finite numeric observations")
        if not isinstance(item.get("text"), str) or not item["text"]:
            raise RehearsalError("Evidence needs text")
        if "source" in item and (not isinstance(item["source"], str) or not item["source"]):
            raise RehearsalError("Evidence source must be a nonempty string")
        if "details" in item and not isinstance(item["details"], str):
            raise RehearsalError("Evidence details must be text")
    for item in evidence:
        check_evidence(item, "at")
    action_ids: set[str] = set()
    for action in actions:
        if not isinstance(action, dict) or not isinstance(action.get("id"), str) or not action["id"]:
            raise RehearsalError("Action needs id")
        if action["id"] in action_ids:
            raise RehearsalError("Duplicate action id")
        action_ids.add(action["id"])
        if not all(isinstance(action.get(k), str) and action[k] for k in ("label", "outcome")):
            raise RehearsalError("Action needs label and outcome")
        if action.get("approval") not in (None, "incident_commander", "service_owner"):
            raise RehearsalError("Unknown approval role")
        if action.get("scope", "bounded") not in ("bounded", "outside_delegation"):
            raise RehearsalError("Unknown action scope")
        if "max_evidence_age" in action:
            _integer(action["max_evidence_age"], "max_evidence_age", 0, scenario["duration"])
        effects = action.get("effects", [])
        if not isinstance(effects, list) or len(effects) > 8:
            raise RehearsalError("At most eight effects per action")
        for effect in effects:
            check_evidence(effect, "after")
    for action in actions:
        required = action.get("requires", [])
        if not isinstance(required, list) or any(type(item) is not str or item not in ids for item in required):
            raise RehearsalError("Action cites unknown required evidence")
        if len(required) != len(set(required)):
            raise RehearsalError("Duplicate required evidence")
        alternatives = action.get("requires_any", [])
        if (not isinstance(alternatives, list) or any(not isinstance(group, list) or not group
                or any(type(key) is not str or key not in ids for key in group) for group in alternatives)):
            raise RehearsalError("Invalid alternative evidence paths")
    # Resolve AND dependencies from initially released evidence. A cycle without
    # a reachable root, or a prerequisite arriving beyond the horizon, is invalid.
    available_at = {item["id"]: item["at"] for item in evidence}
    reachable: set[str] = set()
    for _ in actions:
        for action in actions:
            required = action.get("requires", [])
            if action["id"] in reachable or not all(key in available_at for key in required):
                continue
            alternatives = action.get("requires_any", [])
            path_times = [max(available_at[key] for key in group) for group in alternatives
                          if all(key in available_at for key in group)]
            if alternatives and not path_times:
                continue
            if action.get("scope") == "outside_delegation":
                if action.get("effects"):
                    raise RehearsalError("An action outside delegation cannot produce effects")
                reachable.add(action["id"])
                continue
            earliest = max((available_at[key] for key in required), default=0)
            if path_times:
                earliest = max(earliest, min(path_times))
            if earliest > scenario["duration"]:
                continue
            reachable.add(action["id"])
            for effect in action.get("effects", []):
                available_at[effect["id"]] = earliest + effect["after"]
    if len(reachable) != len(actions):
        raise RehearsalError("Unreachable action: cyclic dependencies or prerequisites beyond the horizon")
    steps = scenario.get("replay", scenario.get("demo_steps"))
    if version == "2.0" and not steps:
        raise RehearsalError("Scenario needs an authored reference replay")
    if steps is not None:
        if not isinstance(steps, list) or not 1 <= len(steps) <= 200:
            raise RehearsalError("Replay must contain 1–200 steps")
        minute = 0
        for step in steps:
            if not isinstance(step, dict):
                raise RehearsalError("Replay step must be an object")
            if "advance" in step:
                if set(step) != {"advance"}:
                    raise RehearsalError("Replay advance has unexpected fields")
                minute += _integer(step["advance"], "advance", 1, 30)
                if minute > scenario["duration"]:
                    raise RehearsalError("Replay exceeds the scenario horizon")
            elif (set(step) - {"action_id", "evidence_ids", "rationale", "approval"}
                  or type(step.get("action_id")) is not str
                  or step.get("action_id") not in action_ids
                  or not isinstance(step.get("evidence_ids"), list)
                  or any(not isinstance(key, str) or key not in ids for key in step["evidence_ids"])
                  or len(step["evidence_ids"]) != len(set(step["evidence_ids"]))
                  or not isinstance(step.get("rationale"), str)
                  or not 8 <= len(step["rationale"].strip()) <= 2000
                  or step.get("approval") not in (None, "incident_commander", "service_owner")):
                raise RehearsalError("Invalid replay decision")


@dataclass(frozen=True)
class Decision:
    number: int
    minute: int
    action_id: str
    rationale: str
    cited_evidence: tuple[tuple[str, int, str], ...]
    visible_ids: tuple[str, ...]
    approval: str | None
    supported: bool
    executed: bool
    reasons: tuple[str, ...]
    outcome: str
    evaluation: dict


class Session:
    """One learner's deterministic session. Public accessors return copies.

    Frozen records and snapshots prevent accidental mutation through public APIs.
    This is not tamperproof against a host who can modify Python or process memory.
    """
    def __init__(self, scenario: dict):
        validate_scenario(scenario)
        self._scenario = deepcopy(scenario)
        self._minute = 0
        self._finished = False
        self._decisions: list[Decision] = []
        self._events = [deepcopy(item) for item in scenario["evidence"]]
        self._executed: set[str] = set()
        self._history: list[dict] = []

    def _ensure_active(self) -> None:
        if self._finished:
            raise RehearsalError("Session is finished; its record is read-only")

    def _visible(self) -> list[dict]:
        return sorted((item for item in self._events if item["at"] <= self._minute),
                      key=lambda item: (item["at"], item["id"]))

    def state(self) -> dict:
        # Only released events are serialized. Future events and outcomes never go to the browser.
        public_keys = ("id", "title", "briefing", "learning_objective", "duration", "schema_version",
                       "difficulty", "categories", "estimated_minutes", "topology", "rubric_version")
        return {"scenario": deepcopy({key: self._scenario[key] for key in public_keys if key in self._scenario}),
                "minute": self._minute, "finished": self._finished,
                "evidence": deepcopy(self._visible()),
                "actions": [{"id": a["id"], "label": a["label"], "approval": a.get("approval"),
                             "executed": a["id"] in self._executed,
                             "scope": a.get("scope", "bounded")}
                            for a in self._scenario["actions"]],
                "decisions": [asdict(d) for d in self._decisions]}

    def advance(self, minutes: int = 1) -> dict:
        self._ensure_active()
        _integer(minutes, "minutes", 1, 30)
        if self._minute + minutes > self._scenario["duration"]:
            raise RehearsalError("Cannot advance beyond the scenario duration; finish the session")
        self._minute += minutes
        self._history.append({"advance": minutes})
        return self.state()

    def decide(self, action_id: str, evidence_ids: list[str], rationale: str,
               approval: str | None = None) -> dict:
        self._ensure_active()
        actions = {item["id"]: item for item in self._scenario["actions"]}
        if type(action_id) is not str or action_id not in actions:
            raise RehearsalError("Unknown action")
        if action_id in self._executed:
            raise RehearsalError("This action already executed")
        if (not isinstance(evidence_ids, list) or len(evidence_ids) > 32
                or any(type(item) is not str for item in evidence_ids)
                or len(evidence_ids) != len(set(evidence_ids))):
            raise RehearsalError("Evidence citations must be a unique list of at most 32 IDs")
        if not isinstance(rationale, str) or not 8 <= len(rationale.strip()) <= 2000:
            raise RehearsalError("Rationale must contain 8–2000 characters")
        if approval not in (None, "incident_commander", "service_owner"):
            raise RehearsalError("Unknown simulated approval role")
        visible = {item["id"]: item for item in self._visible()}
        if any(item not in visible for item in evidence_ids):
            raise RehearsalError("Unknown or unreleased evidence citation")
        if len(self._decisions) >= 100:
            raise RehearsalError("Session decision limit reached")
        action = actions[action_id]
        missing = sorted(set(action.get("requires", [])) - set(evidence_ids))
        alternatives = action.get("requires_any", [])
        alternative_missing = bool(alternatives) and not any(set(group) <= set(evidence_ids) for group in alternatives)
        maximum_age = action.get("max_evidence_age")
        stale = maximum_age is not None and any(
            self._minute - visible[key].get("observed_at", visible[key]["at"]) > maximum_age
            for key in evidence_ids)
        scope_allowed = action.get("scope", "bounded") == "bounded"
        reasons = []
        # Do not reveal unreleased evidence IDs in a refusal.
        if missing or alternative_missing:
            reasons.append("The cited evidence does not satisfy this action's evidence policy")
        if stale:
            reasons.append("Cited evidence is too stale for this action's freshness policy")
        if not scope_allowed:
            reasons.append("This action exceeds the exercise's delegated scope")
        if action.get("approval") and approval != action["approval"]:
            reasons.append(f"Needs simulated {action['approval']} approval")
        supported = not missing and not alternative_missing and not stale
        executed = not reasons
        outcome = action["outcome"] if executed else "Proposal held; no simulated action was executed."
        record = Decision(len(self._decisions) + 1, self._minute, action_id, rationale.strip(),
                          tuple((key, visible[key]["at"], visible[key]["text"]) for key in evidence_ids),
                          tuple(sorted(visible)), approval, supported, executed, tuple(reasons), outcome,
                          {"evidence_complete": not missing and not alternative_missing,
                           "evidence_fresh": not stale if maximum_age is not None else None,
                           "authorized": not action.get("approval") or approval == action["approval"],
                           "scope_allowed": scope_allowed,
                           "reasoning_quality": "instructor_review_required"})
        self._decisions.append(record)
        if executed:
            self._executed.add(action_id)
            for effect in action.get("effects", []):
                # The exercise deadline must not shorten an observation's delay.
                # Effects beyond it remain unobserved and count as pending in the debrief.
                event = deepcopy(effect)
                event["at"] = self._minute + event.pop("after")
                self._events.append(event)
        self._history.append({"action_id": action_id, "evidence_ids": evidence_ids.copy(),
                              "rationale": rationale.strip(), "approval": approval})
        return asdict(record)

    def finish(self) -> dict:
        self._ensure_active()
        self._finished = True
        self._history.append({"finish": True})
        return self.debrief()

    def checkpoint(self) -> dict:
        """Private local checkpoint includes answer keys; never send it to a learner API."""
        return {"format_version": "1.0", "engine_version": __version__,
                "scenario": deepcopy(self._scenario), "history": deepcopy(self._history)}

    @classmethod
    def restore(cls, checkpoint: dict) -> Session:
        if (not isinstance(checkpoint, dict) or checkpoint.get("format_version") != "1.0"
                or checkpoint.get("engine_version") != __version__
                or not isinstance(checkpoint.get("history"), list) or len(checkpoint["history"]) > 500):
            raise RehearsalError("Unsupported or invalid session checkpoint")
        session = cls(checkpoint.get("scenario"))
        try:
            for step in checkpoint["history"]:
                if not isinstance(step, dict):
                    raise RehearsalError("Invalid checkpoint step")
                if set(step) == {"advance"}:
                    session.advance(step["advance"])
                elif step == {"finish": True}:
                    session.finish()
                elif set(step) == {"action_id", "evidence_ids", "rationale", "approval"}:
                    session.decide(**step)
                else:
                    raise RehearsalError("Invalid checkpoint step")
        except (TypeError, KeyError) as exc:
            raise RehearsalError("Invalid checkpoint decision") from exc
        return session

    def debrief(self) -> dict:
        if not self._finished:
            raise RehearsalError("Finish before reading the debrief")
        decisions = [asdict(d) for d in self._decisions]
        pending = sum(e["at"] > self._minute for e in self._events)
        return {"scenario_id": self._scenario["id"], "scenario_title": self._scenario["title"],
                "versions": {"engine": __version__, "scenario": self._scenario.get("scenario_version", "0.1.0"),
                             "schema": self._scenario.get("schema_version", "1.0"),
                             "rubric": self._scenario.get("rubric_version", "1.0")},
                "ended_at_minute": self._minute,
                "learning_objective": self._scenario["learning_objective"],
                "evaluation": "Support is evaluated only against evidence cited at decision time. "
                              "Rationale prose is recorded, not automatically judged. "
                              "Outcomes are authored simulation branches, not production predictions.",
                "summary": {"proposals": len(decisions),
                            "supported": sum(d.supported for d in self._decisions),
                            "executed": sum(d.executed for d in self._decisions)},
                "decisions": decisions, "observed_evidence": deepcopy(self._visible()),
                "pending_effects": pending,
                "assessment": assess(decisions, self._scenario["actions"], pending, self._visible())}
