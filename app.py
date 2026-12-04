"""
FLASK BACKEND
Run:  python app.py   ->  open http://127.0.0.1:5000
"""
from flask import Flask, render_template, request, jsonify

from engine import diagnose
from rules import SYMPTOM_GROUPS, QUOTES
from kannada import SYMPTOMS_KN, GROUPS_KN, QUOTES_KN

app = Flask(__name__)


@app.route("/")
def home():
    # Send both English and Kannada text to the frontend so the language
    # can be switched instantly without reloading the page.
    groups = []
    for g in SYMPTOM_GROUPS:
        title_kn, question_kn = GROUPS_KN[g["id"]]
        groups.append({
            "id": g["id"],
            "icon": g["icon"],
            "only": g.get("only"),            # e.g. "Female" -> shown only to women
            "title": {"en": g["title"], "kn": title_kn},
            "question": {"en": g["question"], "kn": question_kn},
            "symptoms": [
                {"key": k, "label": {"en": v, "kn": SYMPTOMS_KN[k]}}
                for k, v in g["symptoms"].items()
            ],
        })
    quotes = {"en": QUOTES, "kn": QUOTES_KN}
    return render_template("index.html", groups=groups, quotes=quotes)


@app.route("/api/diagnose", methods=["POST"])
def api_diagnose():
    data = request.get_json(silent=True) or {}
    symptoms = data.get("symptoms", [])
    profile = data.get("profile", {})
    lang = data.get("lang", "en")

    if not isinstance(symptoms, list) or not symptoms:
        msg = "ದಯವಿಟ್ಟು ಕನಿಷ್ಠ ಒಂದು ಲಕ್ಷಣವನ್ನು ಆಯ್ಕೆ ಮಾಡಿ." if lang == "kn" else "Please select at least one symptom."
        return jsonify({"error": msg}), 400
    if not isinstance(profile, dict):
        profile = {}

    return jsonify(diagnose(symptoms, profile, lang))


if __name__ == "__main__":
    app.run(debug=True)
