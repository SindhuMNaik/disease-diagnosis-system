"""
INFERENCE ENGINE - Forward Chaining + possibility (percentage) calculation.
Supports English ("en") and Kannada ("kn") output.
"""
from rules import (
    RULES, DISEASES, ALERTS, SYMPTOM_SET, SYMPTOM_LABELS, FACT_LABELS,
    GENERAL_PRECAUTIONS, ADVICE, ADVICE_REASONS,
)
from kannada import (
    SYMPTOMS_KN, FACTS_KN, DISEASES_KN, ALERTS_KN, SPECIALIST_KN,
    ADVICE_KN, ADVICE_REASONS_KN, GENERAL_PRECAUTIONS_KN,
)

URGENCY_ORDER = {"routine": 0, "soon": 1, "emergency": 2}

# fact -> list of rules that produce it (used to expand a disease to base symptoms)
PRODUCERS = {}
for _r in RULES:
    PRODUCERS.setdefault(_r["then"], []).append(_r)


def pretty(fact, lang="en"):
    """Readable name of a symptom, intermediate fact or disease."""
    if lang == "kn":
        if fact in DISEASES_KN:
            return DISEASES_KN[fact]["name"]
        return SYMPTOMS_KN.get(fact) or FACTS_KN.get(fact) or fact
    if fact in DISEASES:
        return fact
    return SYMPTOM_LABELS.get(fact) or FACT_LABELS.get(fact) or fact.replace("_", " ").capitalize()


# ---------------------------------------------------------------------------
# FORWARD CHAINING
# ---------------------------------------------------------------------------
def forward_chain(initial_facts, lang="en"):
    """
    Start with the known facts (symptoms). Keep firing every rule whose
    conditions are all known, adding its conclusion as a new fact, until
    no new fact can be added.
    Returns (all_facts, trace)
    """
    facts = set(initial_facts)
    fired = set()
    trace = []
    changed = True

    while changed:                       # repeat until nothing new is inferred
        changed = False
        for rule in RULES:
            if rule["id"] in fired:
                continue
            if rule["if"] <= facts:      # are ALL conditions known?
                fired.add(rule["id"])
                if rule["then"] not in facts:
                    facts.add(rule["then"])
                    changed = True
                    trace.append({
                        "rule": rule["id"],
                        "if": [pretty(c, lang) for c in sorted(rule["if"])],
                        "then": pretty(rule["then"], lang),
                    })
    return facts, trace


def base_symptoms(fact):
    """Expand a fact down to the real symptoms it depends on."""
    if fact in SYMPTOM_SET:
        return {fact}
    out = set()
    for rule in PRODUCERS.get(fact, []):
        for cond in rule["if"]:
            out |= base_symptoms(cond)
    return out


def level_of(percent):
    if percent >= 75:
        return "High"
    if percent >= 50:
        return "Moderate"
    return "Low"


# ---------------------------------------------------------------------------
# MAIN DIAGNOSIS FUNCTION
# ---------------------------------------------------------------------------
def diagnose(symptoms, profile=None, lang="en"):
    lang = "kn" if lang == "kn" else "en"
    profile = profile or {}
    symptoms = sorted({s for s in symptoms if s in SYMPTOM_SET})

    facts, trace = forward_chain(symptoms, lang)
    chosen = set(symptoms)

    results = []
    for name, info in DISEASES.items():
        rule = PRODUCERS[name][0]
        required = set()
        for cond in rule["if"]:
            required |= base_symptoms(cond)

        matched_req = required & chosen
        support = set(info["support"])
        matched_sup = support & chosen

        req_ratio = len(matched_req) / len(required)
        sup_ratio = len(matched_sup) / len(support) if support else 0
        confirmed = name in facts            # did the forward chaining reach it?

        percent = round(70 * req_ratio + 30 * sup_ratio)
        if confirmed:
            percent = min(percent, 95)       # never claim 100% certainty
        else:
            # not fully matched -> only a partial possibility
            if req_ratio < 0.5 or len(matched_req) < 2:
                continue
            percent = min(percent, 60)
            if percent < 40:
                continue

        if lang == "kn":
            shown_name = DISEASES_KN[name]["name"]
            about = DISEASES_KN[name]["about"]
            specialist = " / ".join(SPECIALIST_KN[s] for s in info["specialist"])
        else:
            shown_name = name
            about = info["about"]
            specialist = " / ".join(info["specialist"])

        results.append({
            "key": name,
            "name": shown_name,
            "percent": percent,
            "level": level_of(percent),
            "confirmed": confirmed,
            "about": about,
            "urgency": info["urgency"],
            "specialist": specialist,
            "matched": [pretty(s, lang) for s in sorted(matched_req | matched_sup)],
        })

    # confirmed (rule fired) first, then by percentage
    results.sort(key=lambda r: (not r["confirmed"], -r["percent"]))
    results = results[:5]

    # ---- emergency alerts (produced by forward chaining too) --------------
    alert_texts = ALERTS_KN if lang == "kn" else ALERTS
    alerts = [msg for key, msg in alert_texts.items() if key in facts]

    # ---- hospital advice --------------------------------------------------
    urgency = "routine"
    reason_keys = []
    for r in results:
        if r["confirmed"] or r["percent"] >= 50:
            if URGENCY_ORDER[r["urgency"]] > URGENCY_ORDER[urgency]:
                urgency = r["urgency"]

    if alerts:
        urgency = "emergency"

    # extra safety rules from the patient profile
    age = None
    try:
        age = int(profile.get("age"))
    except (TypeError, ValueError):
        pass
    if age is not None and (age < 5 or age > 60) and URGENCY_ORDER[urgency] < 1:
        urgency = "soon"
        reason_keys.append("age")
    if profile.get("duration") == "week" and URGENCY_ORDER[urgency] < 1:
        urgency = "soon"
        reason_keys.append("duration")

    advice_src = ADVICE_KN if lang == "kn" else ADVICE
    reason_src = ADVICE_REASONS_KN if lang == "kn" else ADVICE_REASONS
    advice = dict(advice_src[urgency])
    advice["urgency"] = urgency
    advice["reasons"] = [reason_src[k] for k in reason_keys]
    if results:
        advice["specialist"] = results[0]["specialist"]
    else:
        advice["specialist"] = SPECIALIST_KN["General Physician"] if lang == "kn" else "General Physician"

    # ---- precautions (no medicines) ---------------------------------------
    top = results[0]["key"] if results else None
    if top:
        items = DISEASES_KN[top]["precautions"] if lang == "kn" else DISEASES[top]["precautions"]
        top_name = results[0]["name"]
    else:
        items, top_name = [], None
    precautions = {"disease": top_name, "items": items}

    return {
        "lang": lang,
        "selected": [pretty(s, lang) for s in symptoms],
        "results": results,
        "alerts": alerts,
        "advice": advice,
        "precautions": precautions,
        "general_precautions": GENERAL_PRECAUTIONS_KN if lang == "kn" else GENERAL_PRECAUTIONS,
        "trace": trace,
    }


if __name__ == "__main__":
    import json
    demo = diagnose(["fever", "cough", "shortness_of_breath", "chest_pain", "chills"])
    print(json.dumps(demo, indent=2, ensure_ascii=False))
