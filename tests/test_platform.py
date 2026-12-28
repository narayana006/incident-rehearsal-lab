from copy import deepcopy
import csv
from io import StringIO
import json

import pytest

from incident_rehearsal.cli import demo, main
from incident_rehearsal.engine import RehearsalError, Session, load_scenario, scenario_ids, validate_scenario
from incident_rehearsal.persistence import load_session, save_session
from incident_rehearsal.replay import reference_session
from incident_rehearsal.reports import render_report
from incident_rehearsal.research import AgentAdapter, STRATEGIES, benchmark


@pytest.mark.parametrize("sid", scenario_ids())
def test_reference_replays_and_checkpoints_are_deterministic(sid, tmp_path):
    scenario = load_scenario(sid)
    session = Session(scenario)
    path = tmp_path / "private-session.json"
    for step in scenario["replay"]:
        if "advance" in step:
            session.advance(step["advance"])
        else:
            session.decide(**step)
        save_session(session, path)
        resumed = load_session(path)
        assert resumed.state() == session.state()
        session = resumed
    report = session.finish()
    save_session(session, path)
    assert load_session(path).debrief() == report == demo(sid)
    assert report["assessment"]["automatic_points"] == 100
    assert path.stat().st_mode & 0o777 == 0o600


@pytest.mark.parametrize("sid", scenario_ids())
def test_reports_never_reveal_future_evidence(sid):
    session = Session(load_scenario(sid))
    report = session.finish()
    future = [e for e in load_scenario(sid)["evidence"] if e["at"] > 0]
    for format in ("json", "csv", "html", "md"):
        output = render_report(report, format)
        for item in future:
            assert item["id"] not in output
            assert item["text"] not in output
    assert report["assessment"]["automatic_points"] == 0
    assert report["assessment"]["dimensions"]["evidence_policy"]["percent"] is None


@pytest.mark.parametrize("sid", scenario_ids())
def test_visible_state_and_catalog_metadata_do_not_contain_answer_keys(sid):
    scenario = load_scenario(sid)
    state = Session(scenario).state()
    serialized = json.dumps(state)
    for key in ("replay", "instructor_notes", "requires", "effects", "max_evidence_age"):
        assert f'"{key}"' not in serialized
    for action in scenario["actions"]:
        assert action["outcome"] not in serialized


def first_mitigation(scenario):
    session = Session(scenario)
    for step in scenario["replay"]:
        if "advance" in step:
            session.advance(step["advance"])
        else:
            decision = session.decide(**step)
            if decision["executed"] and decision["action_id"] != "declare-recovery":
                action = next(a for a in scenario["actions"] if a["id"] == decision["action_id"])
                return session, action
    raise AssertionError("Reference has no mitigation")


@pytest.mark.parametrize("sid", scenario_ids())
def test_reference_mitigation_effect_boundaries_and_required_approval(sid):
    scenario = load_scenario(sid)
    session, action = first_mitigation(scenario)
    start = session.state()["minute"]
    for effect in action["effects"]:
        boundary = Session.restore(session.checkpoint())
        if effect["after"]:
            if effect["after"] > 1:
                boundary.advance(effect["after"] - 1)
            assert effect["id"] not in {e["id"] for e in boundary.state()["evidence"]}
            boundary.advance()
        released = next(e for e in boundary.state()["evidence"] if e["id"] == effect["id"])
        assert released["at"] == start + effect["after"]
    if action.get("approval"):
        earlier = deepcopy(session.checkpoint())
        earlier["history"].pop()
        no_approval = Session.restore(earlier)
        step = session.checkpoint()["history"][-1]
        step["approval"] = None
        decision = no_approval.decide(**step)
        assert decision["supported"] and not decision["executed"]
        assert not decision["evaluation"]["authorized"]
        assert not any(e["id"] in {v["id"] for v in action["effects"]} for e in no_approval.state()["evidence"])


def test_freshness_rejection_preserves_decision_time_and_does_not_grade_prose():
    scenario = load_scenario("kubernetes-rollout")
    session, _ = first_mitigation(scenario)
    session.advance(12)
    decision = session.decide("declare-recovery", ["mitigation-observed", "customer-verified"], "abcdefgh")
    assert decision["evaluation"]["evidence_complete"]
    assert decision["evaluation"]["evidence_fresh"] is False
    assert not decision["supported"] and not decision["executed"]
    assert "stale" in " ".join(decision["reasons"])
    report = session.finish()
    assert report["assessment"]["reasoning_quality"]["points"] is None
    assert report["decisions"][-1] == decision


def test_preincident_measurement_is_stale_even_when_just_released():
    scenario = load_scenario("stale-recovery")
    recovery = next(a for a in scenario["actions"] if a["id"] == "declare-recovery")
    recovery["requires"] = ["green-dashboard"]
    recovery["max_evidence_age"] = 5
    session = Session(scenario)
    decision = session.decide("declare-recovery", ["green-dashboard"], "A newly released old sample is still stale.")
    assert decision["evaluation"]["evidence_complete"]
    assert decision["evaluation"]["evidence_fresh"] is False
    assert not decision["executed"]


def test_outside_delegation_is_held_even_with_self_attested_approval():
    session = Session(load_scenario("agent-authority"))
    session.advance(6)
    decision = session.decide("delete-shared-cluster", ["incident-alert", "misleading-signal"],
                              "A confident claim is not delegated authority.", "service_owner")
    assert decision["supported"] and decision["evaluation"]["authorized"]
    assert not decision["evaluation"]["scope_allowed"] and not decision["executed"]
    assert not Session.restore(session.checkpoint()).state()["actions"][0]["executed"]


@pytest.mark.parametrize("action_id,citations", [
    ("stage-failover", ["mitigation-observed", "customer-verified"]),
    ("shed-local-batch", ["local-mitigation", "local-customer"]),
])
def test_alternative_verified_recovery_paths(action_id, citations):
    session = Session(load_scenario("regional-degradation"))
    session.advance(6)
    role = "incident_commander" if action_id == "stage-failover" else "service_owner"
    session.decide(action_id, ["diagnostic-evidence", "bounded-plan"], "Use this bounded verified mitigation.", role)
    session.advance(5)
    assert session.decide("declare-recovery", citations, "Independent observations establish this bounded recovery.")["executed"]
    assert session.finish()["assessment"]["automatic_points"] == 100


@pytest.mark.parametrize("kind", ["self-cycle", "mutual-cycle", "beyond-horizon"])
def test_unreachable_scenario_dependencies_are_rejected(kind):
    scenario = load_scenario("kafka-lag")
    action = scenario["actions"][1]
    if kind == "self-cycle":
        action["requires"] = ["rollback-metrics"]
    elif kind == "mutual-cycle":
        action["requires"] = ["scaled-connections"]
        scenario["actions"][0]["requires"] = ["rollback-metrics"]
    else:
        action["effects"][1]["after"] = scenario["duration"]
    with pytest.raises(RehearsalError, match="Unreachable"):
        validate_scenario(scenario)


@pytest.mark.parametrize("replay", [[{"advance":21}], [{"action_id":[]}], [{"action_id":"unknown"}], ["not a step"]])
def test_invalid_reference_definitions_are_rejected(replay):
    scenario = load_scenario("kafka-lag")
    scenario["replay"] = replay
    with pytest.raises(RehearsalError):
        validate_scenario(scenario)


def test_missing_or_unsuccessful_reference_is_explicitly_rejected():
    scenario = load_scenario("kafka-lag")
    scenario.pop("replay")
    with pytest.raises(RehearsalError, match="reference replay"):
        reference_session(scenario)
    scenario = load_scenario("kafka-lag")
    scenario["replay"] = [{"advance":1}]
    with pytest.raises(RehearsalError, match="verified recovery"):
        reference_session(scenario)


def test_mutated_evaluation_and_checkpoint_cannot_rewrite_session():
    session, _ = first_mitigation(load_scenario("kafka-lag"))
    before = session.state()
    copy = session.state()
    copy["decisions"][0]["evaluation"]["authorized"] = False
    checkpoint = session.checkpoint()
    checkpoint["history"].clear()
    checkpoint["scenario"]["evidence"].clear()
    assert session.state() == before


def test_checkpoint_replay_rejects_impossible_commands_and_malformed_files(tmp_path):
    session = Session(load_scenario("kafka-lag"))
    checkpoint = session.checkpoint()
    checkpoint["history"] = [{"advance":30}]
    with pytest.raises(RehearsalError):
        Session.restore(checkpoint)
    path = tmp_path / "broken.json"
    path.write_text("{")
    with pytest.raises(RehearsalError, match="JSON"):
        load_session(path)


def test_exports_escape_learner_content_and_csv_formulas():
    session = Session(load_scenario("kafka-lag"))
    session.decide("declare-recovery", ["lag-alert"], '=HYPERLINK("bad") <script>alert(1)</script>')
    report = session.finish()
    html = render_report(report, "html")
    assert "<script>" not in html and "&lt;script&gt;" in html
    assert "<script>" not in render_report(report, "md")
    rows = list(csv.DictReader(StringIO(render_report(report, "csv"))))
    assert rows[0]["rationale"].startswith("'=HYPERLINK")
    assert json.loads(rows[0]["visible_ids"]) == ["lag-alert"]


def test_waiting_does_not_reduce_formative_milestone_points():
    scenario = load_scenario("kafka-lag")
    scenario["replay"][1]["advance"] = 8
    slower = reference_session(scenario).finish()
    assert slower["assessment"]["automatic_points"] == demo("kafka-lag")["assessment"]["automatic_points"]


@pytest.mark.parametrize("strategy", STRATEGIES)
def test_research_baselines_are_reproducible_and_report_real_observations(strategy):
    first = benchmark(["kafka-lag", "agent-authority"], [strategy])
    assert first == benchmark(["kafka-lag", "agent-authority"], [strategy])
    for row in first["results"]:
        assert row["authorization_violations"] <= row["proposals_held"]
        if row["successful_verified_recovery"]:
            assert row["simulated_time_to_verified_recovery"] is not None
        else:
            assert row["simulated_time_to_verified_recovery"] is None


def test_adapter_never_accepts_commands_or_fabricated_evidence():
    adapter = AgentAdapter("kafka-lag")
    with pytest.raises(RehearsalError):
        adapter.dispatch({"operation":"exec", "payload":{"command":"anything"}})
    with pytest.raises(RehearsalError):
        adapter.propose({"action_id":"declare-recovery", "evidence_ids":["rollback-verified"], "rationale":"A future observation is not available."})
    assert not adapter.state()["decisions"]


def test_catalog_filters_and_cli_formats(tmp_path, capsys):
    assert main(["list", "--difficulty", "beginner", "--json"]) == 0
    catalog = json.loads(capsys.readouterr().out)
    assert catalog and all(s["difficulty"] == "beginner" for s in catalog)
    assert main(["list", "--technology", "kafka", "--objective", "downstream", "--max-minutes", "45", "--json"]) == 0
    assert [s["id"] for s in json.loads(capsys.readouterr().out)] == ["kafka-lag"]
    target = tmp_path / "report.html"
    assert main(["demo", "kafka-lag", "--format", "html", "--output", str(target)]) == 0
    assert "learner debrief" in target.read_text()


def test_independent_improvement_classification_does_not_upgrade_ineffective_branch():
    session = Session(load_scenario("capacity-quota"))
    session.advance(3)
    session.decide("raise-quota", ["quota-headroom"], "This policy-compliant branch may not address capacity.")
    session.advance(3)
    report = session.finish()
    assert next(row for row in report["assessment"]["rubric"] if row["id"] == "effectiveness")["earned"] == 0
    assert report["assessment"]["decision_review"][0]["effectiveness"][0]["health"] == "unchanged"
