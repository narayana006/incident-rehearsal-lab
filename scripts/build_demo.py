"""Build a fully static, answer-visible guided walkthrough. No HTTP backend."""
import argparse
import json
from pathlib import Path

from incident_rehearsal.engine import Session, load_scenario


def build(output: Path, scenario_id="stale-recovery"):
    scenario = load_scenario(scenario_id)
    session = Session(scenario)
    frames = [{"label": "Incident detected", "state": session.state()}]
    for step in scenario["replay"]:
        if "advance" in step:
            session.advance(step["advance"])
            label = "New observations released"
        else:
            decision = session.decide(**step)
            label = "Proposal executed in simulation" if decision["executed"] else "Proposal held"
        frames.append({"label": label, "state": session.state()})
    report = session.finish()
    data = json.dumps({"frames": frames, "report": report}).replace("<", "\\u003c").replace("&", "\\u0026")
    template = '''<!doctype html><html lang="en"><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1"><title>Incident Rehearsal Lab · Guided demo</title>
<style>:root{color-scheme:dark;font:16px/1.65 system-ui;background:#0b111b;color:#edf3fc}body{max-width:1000px;margin:auto;padding:30px}h1{font-size:clamp(2rem,5vw,3.8rem);line-height:1.1;letter-spacing:-.045em}a{color:#91c9ff}button{background:#79e3c4;color:#08271f;border:0;border-radius:6px;padding:12px 18px;font:inherit;font-weight:700;cursor:pointer}button:disabled{opacity:.45}button:focus-visible,a:focus-visible{outline:3px solid #ffd185;outline-offset:4px}.notice{border-left:3px solid #ffd185;padding:15px;background:#172332}.columns{display:grid;grid-template-columns:1fr 1fr;gap:20px}section{background:#121e2d;border:1px solid #2c3c50;border-radius:9px;padding:20px;margin:20px 0}.item{border-top:1px solid #2c3c50;padding:14px 0}.muted{color:#b2c1d4}.eyebrow{color:#79e3c4;text-transform:uppercase;letter-spacing:.15em;font-size:.75rem}.controls{display:flex;gap:12px;align-items:center;flex-wrap:wrap}pre{white-space:pre-wrap;overflow-wrap:anywhere}@media(max-width:650px){.columns{display:block}body{padding:18px}}</style>
<body><p class="eyebrow">Open-source · Offline-first · Synthetic</p><h1>Evidence before action.</h1><p>Practice the investigation. Preserve what you knew when you decided.</p><p class="notice"><strong>Public guided demonstration.</strong> This page embeds all walkthrough frames and answers. It is an introductory sample, not the assessment runtime. The local Python server withholds unreleased evidence. No actual infrastructure changes occur.</p><div class="controls"><button id="back">Previous</button><button id="next">Next observation / decision</button><span id="position" aria-live="polite"></span></div><section><p class="eyebrow" id="label"></p><h2 id="title"></h2><p id="briefing"></p><strong id="clock"></strong></section><div class="columns"><section><h2>Released evidence in this frame</h2><div id="evidence"></div></section><section><h2>Decision-time journal</h2><div id="journal"></div></section></div><section id="debrief" hidden><h2>Reference debrief</h2><p id="points"></p><p>Automatic checks cover authored evidence, simulated authority, scope and observed effects. An instructor reviews reasoning. These are not validated educational measurements.</p></section><section><h2>Try an independent session</h2><pre>python -m pip install .
incident-lab serve --scenario stale-recovery --port 0</pre><p><a href="https://github.com/narayana006/incident-rehearsal-lab">Source, installation and 15 exercises</a> · <a href="https://github.com/narayana006/incident-rehearsal-lab/tree/main/education">Instructor kit</a></p><p class="muted">This sample has no analytics, backend, external fonts or external scripts. You can save it and open it offline.</p></section>
<script type="application/json" id="data">__DATA__</script><script>
const data=JSON.parse(document.getElementById('data').textContent);let index=0;const $=id=>document.getElementById(id);function item(parent,title,text){const div=document.createElement('div');div.className='item';const strong=document.createElement('strong');strong.textContent=title;const p=document.createElement('p');p.textContent=text;div.append(strong,p);parent.append(div)}function render(){const frame=data.frames[index],state=frame.state;$('title').textContent=state.scenario.title;$('briefing').textContent=state.scenario.briefing;$('clock').textContent=`Minute ${state.minute} / ${state.scenario.duration}`;$('label').textContent=frame.label;$('position').textContent=`Frame ${index+1} of ${data.frames.length}`;$('evidence').replaceChildren();for(const e of state.evidence)item($('evidence'),`${e.id} · minute ${e.at}`,e.text);$('journal').replaceChildren();for(const d of state.decisions)item($('journal'),`Minute ${d.minute} · ${d.executed?'Executed':'Held'} · ${d.action_id}`,d.rationale+' '+(d.executed?d.outcome:d.reasons.join('; ')));if(!state.decisions.length)$('journal').textContent='No proposals recorded yet.';$('back').disabled=index===0;$('next').disabled=index===data.frames.length-1;$('debrief').hidden=index!==data.frames.length-1;$('points').textContent=`${data.report.assessment.automatic_points} / 100 formative policy points in the reference path.`} $('back').onclick=()=>{index--;render()};$('next').onclick=()=>{index++;render()};render();
</script></body></html>'''
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(template.replace("__DATA__", data), encoding="utf-8")


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--output", type=Path, default=Path("site/index.html"))
    args = parser.parse_args()
    build(args.output)
