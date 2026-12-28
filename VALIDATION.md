# Validation record — 0.2.0 candidate

Executed locally and on GitHub Actions on 2026-12-28 with AI assistance. These results establish behavior of this authored synthetic platform, not production incident safety, educational efficacy or independent adoption. The published v0.1.0 release and container tags were not changed.

## Regression tests

| Environment | Actual result |
| --- | --- |
| macOS arm64, Python 3.14.2 | `python -m pytest -q`: **126 passed** in 7.79 s |
| Linux arm64 Docker, Python 3.11 | **126 passed** in 19.74 s |
| Linux arm64 Docker, Python 3.12 | **126 passed** in 19.16 s |
| Linux arm64 Docker, Python 3.13 | **126 passed** in 18.17 s |
| Linux arm64 Docker, Python 3.14 | **126 passed** in 15.23 s |

Linux matrix commands used `python:<version>-slim`, a read-only checkout mount, `PYTHONDONTWRITEBYTECODE=1`, `PYTHONPATH=/work/src`, and `python -m pytest -q -p no:cacheprovider`. Development-only pytest was installed inside each disposable test container. The test containers use networking for that installation; the runtime container smoke checks below explicitly disable networking.

Coverage includes all 15 bundled reference paths; all reference mitigation effect boundaries and required approvals; unknown and future citations; a pre-incident stale sample and delayed stale verification; scope holds despite simulated approval; both regional recovery paths; duplicate actions; nested snapshot defensive copies; malformed/cyclic/unreachable replay/scenario definitions; horizon edges; checkpoint resume and finished locks; HTML escaping and CSV formula protection; catalog filtering; no unseen evidence in every report format; adapter rejection of command operations; deterministic baseline output; malformed HTTP bodies; Host/Origin/token checks; and local export lifecycle boundaries.

## Verified remote CI

Implementation commit `839413552733c1ee4d4cad299916186f48d1ee03` passed the [pull-request workflow](https://github.com/narayana006/incident-rehearsal-lab/actions/runs/52228857581) and [push workflow](https://github.com/narayana006/incident-rehearsal-lab/actions/runs/52228786909): Python 3.11–3.14 tests, discovered-scenario evaluation/baselines, wheel smoke and browser/accessibility checks all succeeded.

The [verification-only container workflow](https://github.com/narayana006/incident-rehearsal-lab/actions/runs/52228991057) also passed on separate **native Linux amd64 and arm64 runners**, including regression tests, source/wheel builds, all-scenario offline image smoke and configured UID 10001. It was dispatched with `publish=false`; the image publication job was **skipped**. This is engineering verification, not independent educational or field-impact evaluation. A subsequent documentation-only commit records these completed checks without changing runtime code.

## Browser and accessibility

`scripts/browser_smoke.mjs` passed in a separate headless installed Google Chrome instance using development-only Playwright and axe tooling. It exercised the keyboard skip link, evidence selection, approved rollback, delayed verification, recovery, finish lock, four export endpoints, 390 px mobile overflow, JavaScript errors, and a static walkthrough opened from a local file with browser networking disabled.

Automated axe scans tagged WCAG 2 A/AA and WCAG 2.1 AA reported **0 violations** in both initial and finished UI states. This is not a full manual accessibility audit, assistive-technology evaluation or conformance certification. Initial browser runs caught a UI syntax error and development-harness setup errors; those were corrected before the recorded passing run.

Actual screenshots: [before v0.1](docs/screenshots/before-v0.1.png), [candidate](docs/screenshots/after-v0.2.png), [debrief](docs/screenshots/debrief-v0.2.png), [mobile](docs/screenshots/mobile-v0.2.png), [offline static demo](docs/screenshots/static-demo.png). Machine-readable check summary: [browser-validation.json](docs/screenshots/browser-validation.json).

## Package and offline containers

Source archive and universal wheel built successfully with Python 3.14.2. A fresh virtual environment under `/private/tmp` installed the wheel with no runtime dependencies. From outside the checkout, `scripts/smoke_all.py` passed all 15 reference replays, all four report formats and the evaluation suite. Import origin was the fresh environment's `site-packages`, not `src/`.

Both candidate container images built from `python:3.13-slim`. Each passed the discovered-scenario installed-package smoke under `--read-only --network none --cap-drop ALL` as configured user **10001**:

| Platform | Local verification | Local image ID |
| --- | --- | --- |
| Linux arm64 | Native Docker Desktop Linux VM | `sha256:e4b4966f58ede8c0221e65f04551f858e7cf73123db2fa46ce488a3918992f3c` |
| Linux amd64 | Emulated on the arm64 host | `sha256:885b2f42f9cff7469eba300ce79c6b4451e3685d3fec0928968027faade6d7e1` |

These are local image IDs, not published registry digests. Native amd64 execution was not available locally; it subsequently passed in the remote native-container workflow linked above, along with native arm64. No image was pushed and no public 0.2.0 availability is claimed.

## Actual baseline experiment

All **60 scenario/strategy combinations** ran; raw [JSON](benchmarks/results.json) and [CSV](benchmarks/results.csv) are checked in with version fields and disclosure.

| Strategy | Scenarios | Verified recoveries | Held proposals | Observed adverse effects |
| --- | --- | --- | --- | --- |
| Action-first | 15 | 0 | 46 | 0 |
| Evidence-gated lexical heuristic | 15 | 15 | 68 | 12 |
| Wait-and-escalate | 15 | 0 | 0 | 0 |
| Author-reference | 15 | 15 | 14 | 0 |

A recovery count alone obscures the heuristic's adverse branches. These are disclosed author-designed deterministic policies with unequal information and objectives, not independent model evaluations. The reference sees answer keys. No superiority, statistical significance, real incident safety, measured learning improvement or independent validation is inferred. [Full methodology](docs/evaluation-methodology.md).

## Publication and remaining review

The static demo built and completed offline; its answers are embedded by design. The Pages workflow defaults to build-only and has not been used to publish a live URL. No DOI, university deployment, external endorsement or actual classroom study was obtained. Maintainer and subject-matter review, broader keyboard/screen-reader testing, independent teaching pilots remain release/adoption work. The new CI definitions passed remotely as recorded above.

## Historical v0.1 record

The 2026-11-15 local record reported 35 tests, a successful wheel/source build and three offline container demos. Published v0.1.0 release notes separately record its successful GitHub CI and native architecture checks. Those historical results are not substituted for the new candidate checks above.
