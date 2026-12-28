# 0.2.0 release review checklist

- [ ] Review the candidate diff and each of the 15 instructor discussions.
- [ ] Confirm recorded tests, wheel resources, browser evidence and offline container runs in VALIDATION.md.
- [ ] Confirm Python 3.11–3.14 and Linux amd64/arm64 results, distinguishing native from emulated checks.
- [ ] Reproduce `incident-lab evaluate` and all four baseline strategies; inspect raw JSON/CSV and adverse outcomes.
- [ ] Confirm no future observations appear in learner reports, and checkpoints remain private.
- [ ] Review formative rubric claims and independent-adoption evidence definitions.
- [ ] Approve the versioned package and source archive; prepare checksums from the final artifacts.
- [ ] Merge the reviewed PR, then rerun verification against the merged commit.
- [ ] Only after approval, publish v0.2.0 assets and run Container release with publish enabled.
- [ ] Keep v0.1.0 artifacts available; confirm the new public image digest and both platforms before documenting availability.
- [ ] For a public intro, enable GitHub Pages custom workflows and explicitly dispatch the demo workflow with publish enabled. Record the resulting URL only after it is live.
- [ ] Consider a real archival deposit and update citation metadata only after a DOI is issued.

Candidate preparation does not perform these publication steps. The Pages and container workflows default to verification/build-only behavior.
