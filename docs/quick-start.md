# Quick start: 0.2 candidate

```sh
python3 -m venv .venv
. .venv/bin/activate
python -m pip install .
incident-lab list --difficulty beginner
incident-lab serve --scenario stale-recovery --port 0
```

Open the printed loopback URL. Read source and observation times, select supporting evidence, record a rationale and simulated role, propose, advance the clock, independently verify, then finish. Export before stopping.

```sh
incident-lab list --technology database --max-minutes 45 --objective saturation
incident-lab demo kafka-lag --format html --output kafka.html
incident-lab demo payment-reconciliation --format md --output payment.md
incident-lab benchmark --format csv --output baseline-results.csv
incident-lab evaluate
```

Output files use exclusive creation and are not overwritten. To opt in to local resume, use `incident-lab serve --scenario kafka-lag --port 0 --session-file private.session.json`. Restart with the same arguments. The checkpoint includes private answers and rationales and is not an assessment export or tamperproof audit log; keep it private. Finished checkpoints stay finished. Start a new file for a fresh exercise.

The non-root container is for CLI work. The loopback browser listener deliberately does not support Docker port forwarding. Use `docker run --rm --read-only --network none --cap-drop ALL incident-rehearsal-lab:0.2-candidate evaluate` after building the candidate locally.
