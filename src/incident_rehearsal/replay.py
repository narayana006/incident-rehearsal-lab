"""Scenario-owned deterministic reference paths, also available to instructors."""
from .engine import RehearsalError, Session


def reference_session(scenario: dict) -> Session:
    steps = scenario.get("replay")
    if not steps:
        raise RehearsalError("This scenario has no authored reference replay")
    session = Session(scenario)
    for step in steps:
        if "advance" in step:
            session.advance(step["advance"])
        else:
            session.decide(**step)
    if not any(d["action_id"] == "declare-recovery" and d["executed"] for d in session.state()["decisions"]):
        raise RehearsalError("Reference replay does not establish verified recovery")
    return session
