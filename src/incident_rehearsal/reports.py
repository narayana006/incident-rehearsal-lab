"""Dependency-free exports built only from a finished learner debrief."""
import csv
from html import escape
from io import StringIO
import json


FORMATS = {"json": "application/json; charset=utf-8", "csv": "text/csv; charset=utf-8",
           "html": "text/html; charset=utf-8", "md": "text/markdown; charset=utf-8"}


def csv_text(rows: list[dict], fields: list[str]) -> str:
    stream = StringIO(newline="")
    writer = csv.DictWriter(stream, fieldnames=fields)
    writer.writeheader()
    for row in rows:
        clean = {}
        for key in fields:
            value = row.get(key, "")
            if isinstance(value, (list, dict, tuple)):
                value = json.dumps(value, ensure_ascii=False)
            if isinstance(value, str) and value.lstrip().startswith(("=", "+", "-", "@")):
                value = "'" + value
            clean[key] = value
        writer.writerow(clean)
    return stream.getvalue()


def render_report(report: dict, format: str = "json") -> str:
    if format == "json":
        return json.dumps(report, indent=2, ensure_ascii=False) + "\n"
    if format == "csv":
        fields = ["scenario_id", "number", "minute", "action_id", "rationale", "cited_evidence",
                  "visible_ids", "approval", "supported", "executed", "reasons", "outcome", "evaluation"]
        return csv_text([{"scenario_id": report["scenario_id"], **d} for d in report["decisions"]], fields)
    if format not in ("html", "md"):
        raise ValueError("Unknown report format")
    assessment = report["assessment"]
    title = report.get("scenario_title", report["scenario_id"])
    evidence = {e["id"]: e for e in report["observed_evidence"]}
    if format == "md":
        def text(value):
            return escape(str(value)).replace("|", "\\|").replace("\n", " ")
        lines = [f"# {text(title)} — learner debrief", "", text(report["learning_objective"]), "",
                 f"Ended at minute {report['ended_at_minute']}. Pending observations: {report['pending_effects']}.", "",
                 f"Versions: {text(json.dumps(report['versions'], sort_keys=True))}", "",
                 "## Formative assessment", "", text(assessment["scope"]), "",
                 "| Milestone | Points | Award rule |", "| --- | --- | --- |"]
        for row in assessment["rubric"]:
            lines.append(f"| {text(row['id'])} | {row['earned']} / {row['possible']} | {text(row['explanation'])} |")
        lines += ["", f"Automatic points: {assessment['automatic_points']} / 100. Reasoning requires instructor review.",
                  "", text(assessment["interpretation"]), "", "## Decision-time journal", ""]
        for d in report["decisions"]:
            lines += [f"### Decision {d['number']} · minute {d['minute']} · {text(d['action_id'])}", "",
                      "Executed." if d["executed"] else "Held: " + text("; ".join(d["reasons"])), "",
                      "Rationale: " + text(d["rationale"]), "", "Cited: " + text(", ".join(e[0] for e in d["cited_evidence"])), "",
                      "Available at decision time:"]
            lines += ["- " + text(key) + ": " + text(evidence[key]["text"]) for key in d["visible_ids"] if key in evidence]
            lines += ["", "Immediate simulated result: " + text(d["outcome"]), ""]
        lines += ["## Observed incident timeline", ""]
        lines += [f"- Minute {e['at']} · {text(e.get('source', 'observation'))} · {text(e['id'])}: {text(e['text'])}" for e in report["observed_evidence"]]
        lines += ["", "## Instructor discussion", ""]
        lines += ["- " + text(p) for p in assessment["instructor_prompts"]]
        lines += ["", "Synthetic exercise only. No unseen future evidence is included.", ""]
        return "\n".join(lines)
    def e(value):
        return escape(str(value))
    pieces = ["<!doctype html><html lang='en'><meta charset='utf-8'><meta name='viewport' content='width=device-width, initial-scale=1'>",
              "<title>Incident debrief</title><body>", f"<h1>{e(title)} — learner debrief</h1>",
              f"<p>{e(report['learning_objective'])}</p>",
              f"<p>Ended at minute {report['ended_at_minute']}. Pending observations: {report['pending_effects']}.</p>",
              f"<p>Versions: {e(json.dumps(report['versions'], sort_keys=True))}</p>",
              "<h2>Formative assessment</h2>", f"<p>{e(assessment['scope'])}</p>",
              "<table><caption>Authored policy milestones</caption><thead><tr><th scope='col'>Milestone</th><th scope='col'>Points</th><th scope='col'>Rule</th></tr></thead><tbody>"]
    for row in assessment["rubric"]:
        pieces.append(f"<tr><th scope='row'>{e(row['id'])}</th><td>{row['earned']} / {row['possible']}</td><td>{e(row['explanation'])}</td></tr>")
    pieces += ["</tbody></table>", f"<p>Automatic points: {assessment['automatic_points']} / 100. Reasoning requires instructor review.</p>",
               f"<p>{e(assessment['interpretation'])}</p>", "<h2>Decision-time journal</h2>"]
    for d in report["decisions"]:
        pieces += [f"<section><h3>Decision {d['number']} · minute {d['minute']} · {e(d['action_id'])}</h3>",
                   "<p>Executed</p>" if d["executed"] else f"<p>Held: {e('; '.join(d['reasons']))}</p>",
                   f"<p>Rationale: {e(d['rationale'])}</p>", f"<p>Cited: {e(', '.join(v[0] for v in d['cited_evidence']))}</p>",
                   "<details><summary>All evidence available at this decision</summary><ul>"]
        pieces += [f"<li>{e(key)}: {e(evidence[key]['text'])}</li>" for key in d["visible_ids"] if key in evidence]
        pieces += ["</ul></details>", f"<p>Immediate simulated result: {e(d['outcome'])}</p></section>"]
    pieces += ["<h2>Observed incident timeline</h2><ol>"]
    pieces += [f"<li>Minute {v['at']} · {e(v.get('source', 'observation'))} · {e(v['id'])}: {e(v['text'])}</li>" for v in report["observed_evidence"]]
    pieces += ["</ol><h2>Instructor discussion</h2><ul>"]
    pieces += [f"<li>{e(p)}</li>" for p in assessment["instructor_prompts"]]
    pieces += ["</ul><footer>Synthetic exercise only. No unseen future evidence is included.</footer></body></html>"]
    return "\n".join(pieces)
