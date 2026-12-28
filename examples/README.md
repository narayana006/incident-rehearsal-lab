# Synthetic example reports

`student-kafka.*` is a deliberately unfinished verification path: an early held recovery proposal, approved rollback, then finish before delayed customer verification. It illustrates why pending effects are not proof of recovery. `instructor-kafka.md` contains a separately labeled human discussion and the reproducible reference command. `reference-kafka.html` is the complete authored reference debrief. These are generated synthetic examples, not records of a real student or independent evaluation.

`agent-requests.jsonl` shows the bounded process/file interface. Run `incident-lab agent --scenario kafka-lag --input examples/agent-requests.jsonl`. The unsupported proposal is recorded as held. No command execution or external API is involved.
