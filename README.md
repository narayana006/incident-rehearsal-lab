# Incident Rehearsal Lab

An open-source, offline-first training and research platform for incident response. Investigate synthetic logs and metrics, propose bounded actions, and verify recovery using **the evidence available when you decided**.

For SRE teams, students, instructors and researchers. Python standard-library runtime. No cloud account, credentials, external model or real infrastructure changes.

**0.2.0 release candidate:** this source branch adds 15 exercises, a command center, formative rubrics, readable reports and reproducible baselines. It has not replaced the published v0.1.0 package or container. See [actual validation](VALIDATION.md) and the [release review checklist](docs/release-checklist.md).

![Local command center with released evidence and action proposal panel](docs/screenshots/after-v0.2.png)

## Try the candidate locally

Python 3.11 or newer:

```sh
python3 -m venv .venv
. .venv/bin/activate
python -m pip install .
incident-lab list --difficulty beginner
incident-lab serve --scenario stale-recovery --port 0
```

Open the printed `http://127.0.0.1:...` URL. Read observations and their timestamps, cite evidence, explain your rationale, record any simulated approval, and propose an action. Advance the explicit clock to receive delayed effects. Independently verify the recovery boundary, finish, and download JSON, CSV, HTML or Markdown.

```sh
incident-lab list --technology database --max-minutes 45
incident-lab demo kafka-lag --format html --output kafka-debrief.html
incident-lab evaluate
incident-lab benchmark --format csv --output baseline-results.csv
```

Files use exclusive creation; choose a fresh output name. [Full quick start](docs/quick-start.md).

## Decision-time evidence is the model

1. Only released observations reach the learner or state-only adapter. Future citation IDs are rejected.
2. Authored rules check evidence completeness, optional freshness, delegated scope and simulated approval. Unsupported proposals are recorded as held and have no effects.
3. Executed actions schedule synthetic observations after actual delays. The deadline never accelerates late effects; those observations remain pending and cannot support recovery.
4. Every decision freezes its minute, citations, visible IDs, rationale and policy results. Later evidence cannot rewrite the decision.
5. Recovery requires its own authored verification policy. A supported action may still be ineffective or harmful; inspect the observed consequences.
6. Finishing locks mutations. Learner reports include observed evidence only.

Formative rubric 1.0 awards authored-policy milestones for investigation (25), scope (20), approval (15), observed improvement (20), and recovery verification (20). Waiting and exploratory holds do not subtract milestone points. These weights are teaching defaults, not validated educational measurements. **Reasoning quality requires instructor review**; rationale prose is recorded, never semantically graded by the engine. [Exact scoring rules](education/assessment-rubrics.md).

## Scenario catalog

All incidents, metrics, limits and outcomes are synthetic. Estimated learner time is 25–55 minutes; simulation time moves only on request. Filter by difficulty, technology/category, duration and learning objective in the CLI or browser catalog.

| Exercise | Difficulty | Learning objective |
| --- | --- | --- |
| `agent-authority` | advanced | Reject actions outside delegated authority even when an approval role is self-attested, then apply a bounded permitted mitigation. |
| `cache-stampede` | intermediate | Connect cache misses to backing-store load and choose a controlled refill rather than increasing concurrency blindly. |
| `capacity-quota` | advanced | Use the actual provider error and application constraints before choosing a quota increase or regional move. |
| `cascading-failure` | advanced | Identify retry and concurrency amplification, isolate the failing optional path, and verify core service plus bounded dependency load. |
| `certificate-expiry` | beginner | Separate application health from TLS validation and verify the deployed certificate at each affected edge. |
| `configuration-drift` | intermediate | Connect per-node failures to a verified configuration difference, preserve evidence, and restore a bounded node cohort. |
| `connection-pool` | intermediate | Use wait-time and connection ownership evidence to bound a mitigation and check throughput as well as saturation. |
| `dns-cutover` | intermediate | Correlate resolver views with endpoint readiness and verify recovery across independent client cohorts. |
| `kafka-lag` | intermediate | Separate a slow downstream dependency from consumer capacity, and verify recovery with more than a lag number. |
| `kubernetes-rollout` | beginner | Separate rollout readiness from customer recovery and verify revision compatibility before rolling back. |
| `memory-leak` | intermediate | Use heap growth and a verified code change to distinguish a temporary restart from sustained recovery. |
| `payment-reconciliation` | advanced | Separate timeout responses from payment state and require reconciliation plus independent order checks. |
| `regional-degradation` | advanced | Distinguish regional availability from write performance and compare bounded failover with local load shedding. |
| `stale-recovery` | beginner | Check telemetry freshness and independent customer signals before trusting apparent recovery. |
| `telemetry-gap` | advanced | Check sample freshness, maintain an independent customer signal, and distinguish restored telemetry from restored service. |

Each exercise has staggered observations, plausible competing interventions, delayed consequences, recovery requirements, a reference replay, a student handout and a separate instructor discussion. Regional degradation supports both staged failover and a bounded local load-shedding recovery path. [Scenario schema and authoring](SCENARIOS.md).

## Teach a complete lab

The [education kit](education/README.md) includes four- and eight-week plans, an instructor guide, workbook, assignment template, grading guidance and 15 student/instructor exercise pairs. Run a class on ordinary laptops without asking the maintainer for access. Reference solutions are public instructor material, not access-controlled secrets; distribute student handouts separately during assessment.

[Example student debrief](examples/student-kafka.md) · [example instructor discussion](examples/instructor-kafka.md) · [complete reference HTML](examples/reference-kafka.html).

## Reproduce agent evaluations

```sh
incident-lab benchmark --output results.json
incident-lab benchmark --format csv --output results.csv
incident-lab agent --scenario kafka-lag --input examples/agent-requests.jsonl
```

The optional Python `AgentAdapter` accepts released state and structured proposals. It has no shell or cloud execution capability. The caller's process is not sandboxed. Four disclosed deterministic baselines are included: action-first, evidence-gated lexical heuristic, wait-and-escalate, and author-reference. The reference sees answers; these policies do not have equivalent information or objectives.

[Recorded raw results](benchmarks/README.md) include holds, unsupported proposals, authorization/scope violations, premature recovery declarations, verified recovery time, compliance and adverse effects. A successful recovery count alone does not establish safety or superiority. [Methodology](docs/evaluation-methodology.md) · [research interface](docs/research-overview.md) · [limitations](docs/limitations.md).

## Resume and export locally

```sh
incident-lab serve --scenario kafka-lag --port 0 --session-file private.session.json
```

Restart the same command to resume. Saving is opt-in; default sessions remain in memory. Private checkpoints contain scenario answers and learner rationales and are engine-version-specific. Finished checkpoints stay finished. The host can edit files and self-attest roles; records are not tamperproof. Keep checkpoints out of student handouts and version control.

## Container and existing release

```sh
docker build -t incident-rehearsal-lab:0.2-candidate .
docker run --rm --read-only --network none --cap-drop ALL incident-rehearsal-lab:0.2-candidate evaluate
docker run --rm --read-only --network none --cap-drop ALL incident-rehearsal-lab:0.2-candidate demo kafka-lag > debrief.json
```

The container runs as UID 10001 and supports CLI experiments. Use host Python for the browser: the loopback-only listener intentionally does not accept Docker port forwarding. Container verification discovers all exercises on Linux amd64 and arm64 before publication; the workflow defaults to verification only.

The prior three-scenario v0.1.0 remains available from [release downloads and checksums](https://github.com/narayana006/incident-rehearsal-lab/releases/tag/v0.1.0) and `ghcr.io/narayana006/incident-rehearsal-lab:0.1.0`. Its [package page](https://github.com/narayana006/incident-rehearsal-lab/pkgs/container/incident-rehearsal-lab) is the container distribution, while this repository is the source. No 0.2 public image is claimed yet.

## Introductory static demonstration

```sh
python scripts/build_demo.py
```

Open `site/index.html` directly, including offline. This guided sample embeds its answer frames and is **not an assessment runtime**. The Pages workflow builds the sample and publishes only when a maintainer explicitly enables `publish`. No live demo URL is claimed until deployment succeeds. The local learner server remains loopback-only.

## Contribute and cite

Useful contributions include distinct scenarios with authoritative technology references, tests for decision-time boundaries, accessibility improvements, independent teaching pilots and reproducible evaluations. [Contribution guide](CONTRIBUTING.md) · [security policy](SECURITY.md) · [community conduct](CODE_OF_CONDUCT.md) · [adoption measurement](docs/adoption-measurement.md) · [roadmap](docs/roadmap.md).

Use [CITATION.cff](CITATION.cff) and record the exact version/commit. A DOI has not been issued or claimed. Download counters, interest, actual usage and independently documented outcomes are distinct signals.

## Related work and scope

The [AI-Driven Incident Management book](https://play.google.com/store/books/details?id=et4rEgAAQBAJ) provides conceptual context; the [companion repository](https://github.com/narayana006/ai-incident-management-companion) provides explanations and examples. [RiskRoll Community](https://github.com/narayana006/riskroll-community) is separate experimental Kubernetes deployment safety tooling. These projects remain independently usable; results from one do not validate another.

This is a local teaching/research model, not a production response agent, remote multi-user service, compliance system or predictor of real incident outcomes. Approval is self-attestation, not authentication. [Architecture](docs/architecture.md) and [limitations](docs/limitations.md).

## Develop and verify

```sh
python -m pip install -e '.[dev]'
python -m pytest -q
incident-lab evaluate
python -m build
```

CI covers Python 3.11–3.14 and an installed-wheel smoke check outside the source checkout. Optional browser verification is in `scripts/browser_smoke.mjs`; it requires development-only Playwright and axe tooling. [Validation evidence](VALIDATION.md) records actual checks and remaining limits, including native versus emulated architectures.

MIT. Maintained by Narayana Vemburaj. The implementation and candidate expansion were prepared with AI assistance and require maintainer and subject-matter review. No independent educational efficacy, university adoption, endorsement or production-safety claim is made.
