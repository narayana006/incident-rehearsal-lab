"""Installed-wheel smoke check, runnable from outside the source tree."""
from incident_rehearsal.cli import demo
from incident_rehearsal.engine import scenario_ids
from incident_rehearsal.reports import render_report
from incident_rehearsal.research import evaluate_suite

ids = scenario_ids()
assert len(ids) >= 15
for sid in ids:
    report = demo(sid)
    assert report["assessment"]["automatic_points"] == 100, sid
    for format in ("json", "csv", "html", "md"):
        assert render_report(report, format), (sid, format)
assert evaluate_suite(ids)["passed"]
print(f"Installed package: {len(ids)} reference replays and four export formats passed.")
