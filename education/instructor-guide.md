# Instructor guide

## Prepare a 75-minute session

Before class, install the candidate in a fresh virtual environment and run `incident-lab evaluate`. Read the selected instructor answer discussion and run its reference replay. Check that student machines can open a loopback page. Provide the student workbook and one exercise brief; withhold instructor discussions and answer files during assessment. The host can always inspect source; this is a teaching boundary rather than an exam-security guarantee.

Allocate 10 minutes to briefing, 25 to investigation and mitigation, 10 to verification and export, 20 to small-group comparison, and 10 to reflection. Simulation minutes are deterministic and differ from classroom minutes. Students may wait without losing milestone points. Encourage recording a held proposal when it illustrates uncertainty; it remains in the journal but does not deduct milestone points.

## Conduct the exercise

1. Explain which role the learner is simulating and that approval is self-attestation, not authentication.
2. Ask students to name competing hypotheses before selecting citations.
3. Require an explicit blast radius, rollback boundary and verification plan in the rationale.
4. Have students inspect source and observation times, not only metric values.
5. Stop at a justified recovery boundary or an explicit unresolved handoff. A partial mitigation is not global recovery.
6. Finish, download JSON plus HTML/Markdown, and retain the exact candidate commit and versions in the report.

## Review consistently

Use automatic policy milestones as formative feedback. Review rationales separately for evidence-to-hypothesis links, plausible alternatives, action bounds, authorization reasoning, freshness and uncertainty. Do not equate 100 automatic points with expert judgment. An ineffective action can satisfy an evidence policy. Compare the observed adverse effects and decision-time evidence before discussing later outcomes. Accept alternative solutions when their authored evidence paths verify the claimed boundary.

Use the lab template for submissions. Grade the human explanation using a disclosed course rubric and annotate it separately from the software score. Do not retroactively reward a guess because future evidence happens to agree. For group work, rotate investigator, commander, recorder and skeptical verifier; run separate sessions for individual assessment.

## Adapt and provide feedback

Courses in distributed systems can emphasize consistency and stale reads; security courses can emphasize authority boundaries; software engineering courses can examine rollout and rollback. For accessibility, allow keyboard-only interaction, browser zoom, extra discussion time, and CLI/Markdown alternatives. Pilot the exercise before a graded use. Record only consented, aggregated evaluation data. Report factual corrections and scenario ambiguity with the version, exact observed trace and teaching context; omit student identifiers.
