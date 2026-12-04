# HealthCheck - Disease Diagnosis Expert System (Forward Chaining)

A Python + Flask web project. The user answers symptom questions, the system
applies **forward chaining** on a rule base, shows the **most likely disease with a
possibility percentage**, advises **when to go to the hospital**, and gives
**precautions only (no medicines)**.

## Features
- Welcome screen with rotating health quotes
- **English / Kannada (ಕನ್ನಡ)** language switch on every screen
- Patient details (name, age, gender, duration)
- Step-by-step symptom questions (57 symptoms in 6 groups, plus a **Women's Health** group
  with period-related symptoms that appears only when Gender = Female)
- 31 diseases and 47 chained rules
- **Find nearby hospitals** button (opens Google Maps at the user's location)
- **Emergency ambulance numbers** (112, 108, 102, 104) with tap-to-call, plus a floating Emergency button on every screen
- Summary screen to review answers before analysis
- Forward chaining inference with a visible reasoning trace
- Possibility % and level (Low / Moderate / High) for each disease
- Emergency warning rules and hospital advice (Emergency / Within 24 hours / If symptoms continue)
- Precautions only, no medicine suggestions
- Printable report

## Project structure
```
disease_diagnosis/
├── app.py              Flask backend (routes)
├── engine.py           Inference engine (forward chaining + percentage)
├── rules.py            Knowledge base (symptoms, rules, diseases, precautions) - English
├── kannada.py          Kannada translations of the knowledge base
├── requirements.txt
└── templates/
    └── index.html      Frontend (HTML + CSS + JavaScript)
```

## How to run
```bash
python -m venv venv
venv\Scripts\activate          # Windows   (Mac/Linux: source venv/bin/activate)
pip install -r requirements.txt
python app.py
```
Open **http://127.0.0.1:5000** in your browser.

## How forward chaining works here
1. Selected symptoms become the starting **facts**.
2. Every rule `IF conditions THEN conclusion` whose conditions are all in the facts is **fired**, and its conclusion is added as a new fact.
3. Steps 2 repeats until no new fact is added.
4. Example: `fever + cough` -> *respiratory infection*; then `respiratory infection + shortness of breath + chest pain` -> **Pneumonia**.

## How the possibility % is calculated
```
percent = 70 x (required symptoms matched / required symptoms)
        + 30 x (supporting symptoms matched / supporting symptoms)
```
- Rule fully matched: shown as "Rule matched" (maximum 95%).
- Rule partly matched (at least half of required symptoms): shown as "Partial match" (maximum 60%).
- Levels: High >= 75, Moderate 50 to 74, Low below 50.

## How to add a new disease
1. Add the rule(s) in `RULES` in `rules.py`.
2. Add an entry in `DISEASES` (about, support symptoms, urgency, specialist list, precautions).
3. If you need a new symptom, add it to `SYMPTOM_GROUPS` in `rules.py` and its Kannada text in `SYMPTOMS_KN` in `kannada.py`.
4. Add the Kannada name, description and precautions in `DISEASES_KN` in `kannada.py`.

No change is needed in `engine.py` or the frontend.

## Notes
- Hospital search needs internet and location permission in the browser; without location it opens a general "hospitals near me" search.
- Ambulance numbers are for India: 112 national emergency, 108 ambulance, 102 pregnant women and babies, 104 health helpline (Karnataka).
- Kannada text should be proofread by a Kannada speaker before final submission.

## Viva points
- Expert system = Knowledge base + Inference engine + User interface.
- Forward chaining is **data-driven** (symptoms -> disease). Backward chaining is **goal-driven** (disease -> check symptoms).
- Conflict resolution: all matching rules fire; results are ranked by confirmation and percentage.
- Limitation: rule-based and educational only; not a replacement for a doctor.

> Educational project. Not a medical diagnosis.
