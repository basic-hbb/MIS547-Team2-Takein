"""Proposed fictional Takein prioritization rule, demo-v1.

This is a transparent demonstration score, not a trained business model,
ROI estimate, probability or employee assessment. All inputs are fictional.
Exposure uses a linear 0-3 normalization solely for this demonstration.
"""

SCORING_VERSION = "demo-v1"
WEIGHTS = {"value": 0.30, "workload": 0.25, "readiness": 0.20,
           "exposure": 0.15, "risk_safety": 0.10}
DISCLOSURE = (
    "Fictional business inputs and demonstration weights are used for prioritization. "
    "The public model estimates general task exposure, not ROI or actual ticket routes. "
    "Human review is required; no operational action is authorized."
)


def _integer(name, value, minimum, maximum):
    if type(value) is not int or not minimum <= value <= maximum:
        raise ValueError(f"{name} must be an integer from {minimum} to {maximum}.")
    return value


def score_candidate(exposure_level, workload, value, readiness, risk):
    e = _integer("exposure_level", exposure_level, 0, 3)
    w = _integer("workload", workload, 1, 5)
    v = _integer("value", value, 1, 5)
    d = _integer("readiness", readiness, 1, 5)
    r = _integer("risk", risk, 1, 5)
    score = 100 * (
        WEIGHTS["value"] * (v - 1) / 4
        + WEIGHTS["workload"] * (w - 1) / 4
        + WEIGHTS["readiness"] * (d - 1) / 4
        + WEIGHTS["exposure"] * e / 3
        + WEIGHTS["risk_safety"] * (5 - r) / 4
    )
    return round(score, 2)


def priority_status(exposure_level, readiness, risk):
    _integer("exposure_level", exposure_level, 0, 3)
    _integer("readiness", readiness, 1, 5)
    _integer("risk", risk, 1, 5)
    if exposure_level == 0:
        return "not_supported_by_exposure_signal"
    if risk >= 4:
        return "defer_high_risk"
    if readiness <= 2:
        return "prepare_first"
    return "candidate_for_human_review"


def rank_candidates(candidates, top_n=3):
    _integer("top_n", top_n, 1, 3)
    if not isinstance(candidates, list) or not 1 <= len(candidates) <= 20:
        raise ValueError("Provide between 1 and 20 candidates.")
    records = []
    messages = {
        "not_supported_by_exposure_signal": "Do not shortlist: the general exposure signal does not support this opportunity.",
        "defer_high_risk": "Defer this opportunity because its fictional risk rating is high.",
        "prepare_first": "Improve fictional readiness before shortlisting this opportunity.",
        "candidate_for_human_review": "Consider this fictional opportunity for a first-90-day pilot after human review.",
    }
    for index, candidate in enumerate(candidates):
        row = dict(candidate)
        for name in ("name", "task_text"):
            if not isinstance(row.get(name), str) or not row[name].strip():
                raise ValueError(f"{name} must contain non-whitespace text.")
            row[name] = row[name].strip()
        row["priority_score"] = score_candidate(
            row["exposure_level"], row["workload"], row["value"],
            row["readiness"], row["risk"],
        )
        row["priority_status"] = priority_status(
            row["exposure_level"], row["readiness"], row["risk"],
        )
        row["human_review_required"] = True
        row["recommendation"] = messages[row["priority_status"]] + " " + DISCLOSURE
        row["scoring_version"] = SCORING_VERSION
        records.append((index, row))
    records.sort(key=lambda pair: (
        pair[1]["priority_status"] != "candidate_for_human_review",
        -pair[1]["priority_score"], pair[0],
    ))
    ranked = []
    for rank, (_, row) in enumerate(records, 1):
        row["priority_rank"] = rank
        ranked.append(row)
    shortlist = [r for r in ranked if r["priority_status"] == "candidate_for_human_review"][:top_n]
    return {"ranked_assessments": ranked, "top_opportunities": shortlist,
            "scoring_version": SCORING_VERSION, "disclosure": DISCLOSURE}
