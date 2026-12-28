# Teach with Incident Rehearsal Lab

A complete lab runs on a student laptop with Python 3.11+ and a browser. No cloud account, model, credential or paid infrastructure is needed. All evidence and consequences are invented teaching material.

Start with the [instructor guide](instructor-guide.md), assign the [student workbook](student-workbook.md), and explain the [rubric](assessment-rubrics.md). Choose the [four-week](syllabus-4-week.md) or [eight-week](syllabus-8-week.md) plan. Exercise briefs and answer discussions are under `exercises/`; distribute only student briefs during assessment.

Run `incident-lab list --difficulty beginner`, then `incident-lab serve --scenario stale-recovery --port 0`. Students export HTML and JSON before closing. The instructor can reproduce a reference with `incident-lab demo stale-recovery --format md`. Published instructor files and local checkpoint files are not access controlled: maintain assessment integrity through course distribution and supervision, not secrecy claims about open-source files.

Expected outcomes: distinguish symptoms from causes; cite available observations; evaluate freshness; bound a mitigation; record simulated approval; verify customer outcomes; and explain uncertainty without hindsight. This kit has not yet been independently evaluated in a university course. Adapt objectives, accessibility accommodations and human grading to your course.
