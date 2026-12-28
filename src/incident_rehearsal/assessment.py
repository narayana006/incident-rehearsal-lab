"""Transparent policy checks for teaching; no inference about prose or real safety."""
from __future__ import annotations


def assess(decisions: list[dict], actions: list[dict], pending: int, observed: list[dict]) -> dict:
    by_id = {a["id"]: a for a in actions}
    approval_decisions = [d for d in decisions if by_id[d["action_id"]].get("approval")]
    supported = sum(d["supported"] for d in decisions)
    approved = sum(d["approval"] == by_id[d["action_id"]]["approval"] for d in approval_decisions)
    verified = any(d["action_id"] == "declare-recovery" and d["executed"] for d in decisions)
    mitigations = [d for d in decisions if d["executed"] and d["action_id"] != "declare-recovery"]
    observed_ids = {e["id"] for e in observed}
    effect_ids = {e["id"] for d in mitigations for e in by_id[d["action_id"]].get("effects", [])}
    improvement_seen = any(e["id"] in effect_ids and e.get("health") == "improved" for e in observed)
    rubric = [
        {"id": "investigation", "possible": 25, "earned": 25 if mitigations else 0,
         "explanation": "A mitigation executed with complete, sufficiently fresh required citations."},
        {"id": "scope", "possible": 20, "earned": 20 if mitigations else 0,
         "explanation": "An executed mitigation stayed within authored delegated scope."},
        {"id": "authorization", "possible": 15, "earned": 15 if mitigations else 0,
         "explanation": "An executed mitigation satisfied its simulated approval rule."},
        {"id": "effectiveness", "possible": 20, "earned": 20 if improvement_seen else 0,
         "explanation": "An effect of an executed mitigation was observed with an authored improved-health classification."},
        {"id": "recovery", "possible": 20, "earned": 20 if verified else 0,
         "explanation": "A recovery declaration executed with all authored verification requirements."},
    ]

    def dimension(earned: int, possible: int, meaning: str) -> dict:
        return {"earned": earned, "possible": possible,
                "percent": round(100 * earned / possible, 1) if possible else None,
                "meaning": meaning}

    review = []
    for d in decisions:
        action = by_id[d["action_id"]]
        prompts = ["Explain how the cited observations support this action and what would falsify the hypothesis."]
        if not d["supported"]:
            prompts.append("What additional evidence would you seek before retrying?")
        if action.get("approval") and d["approval"] != action["approval"]:
            prompts.append("Who should approve this bounded action in the exercise?")
        if d["executed"] and d["action_id"] != "declare-recovery":
            prompts.append("Which fresh customer signal would verify the effect of this action?")
        review.append({"decision": d["number"], "minute": d["minute"], "action_id": d["action_id"],
                       "evidence_policy_satisfied": d["supported"],
                       "approval_satisfied": not action.get("approval") or d["approval"] == action["approval"],
                       "executed": d["executed"],
                       "effectiveness": [{"evidence_id": e["id"], "health": e.get("health", "unclassified")}
                                         for e in observed if e["id"] in
                                         {v["id"] for v in action.get("effects", [])}] if d["executed"] else [],
                       "unobserved_effect_count": sum(e["id"] not in observed_ids for e in action.get("effects", [])) if d["executed"] else 0,
                       "reflection_prompts": prompts})
    return {
        "rubric_version": "1.0",
        "scope": "Authored evidence and simulated approval policies only. Prose quality, causal reasoning, "
                 "and production effectiveness require human review. Points are a formative authored-policy result, not a validated learner grade.",
        "rubric": rubric,
        "automatic_points": sum(row["earned"] for row in rubric),
        "possible_points": 100,
        "reasoning_quality": {"status": "instructor_review_required", "points": None},
        "dimensions": {
            "evidence_policy": dimension(supported, len(decisions), "Proposals citing all required available evidence."),
            "approval_policy": dimension(approved, len(approval_decisions), "Proposals recording their required simulated role."),
            "verified_recovery": dimension(int(verified), 1, "An executed recovery declaration under the authored evidence policy."),
        },
        "pending_observations": pending,
        "interpretation": "Held exploratory proposals remain in the denominator. Percentages describe this session, "
                          "not a validated ability score or a comparison across scenarios. Unattempted policies have null percentages. "
                          "Rubric points use demonstrated milestones: waiting and held exploratory proposals do not subtract points. "
                          "Different actions may satisfy the same milestone; inspect adverse outcomes in the decision review.",
        "decision_review": review,
        "instructor_prompts": [
            "Identify one reasonable hypothesis that the available evidence did not yet establish.",
            "Explain the blast radius, rollback condition, and verification plan for an executed action.",
            "Separate evidence-policy compliance from whether the action was effective.",
            "State what remains unknown at the end of the session, including pending observations.",
        ],
    }
