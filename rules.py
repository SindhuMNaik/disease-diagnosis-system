"""
KNOWLEDGE BASE of the Disease Diagnosis Expert System (English).
Kannada translations are in kannada.py.

Contains:
  1. SYMPTOM_GROUPS  - questions shown to the user (grouped by body area)
  2. RULES           - IF-THEN rules used by the forward chaining engine
  3. DISEASES        - extra info for each disease (precautions, urgency ...)
  4. ALERTS          - emergency warnings
  5. QUOTES          - health quotes shown on the welcome screen

NOTE: This project suggests only PRECAUTIONS. It never suggests medicines.
"""

# ---------------------------------------------------------------------------
# 1. SYMPTOMS (grouped for the questionnaire)
#    A group with "only": "Female" is shown only to female users.
# ---------------------------------------------------------------------------
SYMPTOM_GROUPS = [
    {
        "id": "general",
        "title": "General Condition",
        "icon": "🌡️",
        "question": "How is your body feeling overall?",
        "symptoms": {
            "fever": "Fever / high body temperature",
            "chills": "Chills or shivering",
            "sweating": "Heavy sweating",
            "night_sweats": "Heavy sweating at night",
            "fatigue": "Tiredness / weakness",
            "body_ache": "Body ache / muscle pain",
            "loss_of_appetite": "Loss of appetite",
            "weight_loss": "Unexplained weight loss",
            "weight_gain": "Weight gain",
            "pale_skin": "Pale skin",
            "cold_intolerance": "Feeling cold more than other people",
            "hair_loss": "Hair fall",
            "yellow_eyes": "Yellow eyes or skin",
        },
    },
    {
        "id": "head",
        "title": "Head & Nerves",
        "icon": "🧠",
        "question": "Do you have any of these head-related problems?",
        "symptoms": {
            "headache": "Headache",
            "dizziness": "Dizziness",
            "sensitivity_to_light": "Sensitivity to light",
            "blurred_vision": "Blurred vision",
            "facial_pain": "Pain or pressure around forehead, cheeks or nose",
        },
    },
    {
        "id": "eyes_ears",
        "title": "Eyes & Ears",
        "icon": "👁️",
        "question": "Any problem with your eyes or ears?",
        "symptoms": {
            "red_eyes": "Red eyes",
            "eye_discharge": "Sticky discharge from the eyes",
            "itchy_eyes": "Itchy or watery eyes",
            "ear_pain": "Ear pain",
        },
    },
    {
        "id": "respiratory",
        "title": "Nose, Throat & Chest",
        "icon": "🫁",
        "question": "Are you facing any breathing or throat problems?",
        "symptoms": {
            "cough": "Cough",
            "phlegm": "Cough with phlegm / mucus",
            "sore_throat": "Sore throat",
            "runny_nose": "Runny / blocked nose",
            "sneezing": "Frequent sneezing",
            "loss_of_smell": "Loss of smell or taste",
            "swollen_glands": "Swollen glands in the neck",
            "shortness_of_breath": "Shortness of breath",
            "wheezing": "Wheezing (whistling sound while breathing)",
            "chest_pain": "Chest pain / tightness",
        },
    },
    {
        "id": "digestive",
        "title": "Stomach & Digestion",
        "icon": "🍽️",
        "question": "Any stomach or digestion problems?",
        "symptoms": {
            "nausea": "Nausea (feeling like vomiting)",
            "vomiting": "Vomiting",
            "diarrhea": "Loose motions / diarrhea",
            "constipation": "Constipation",
            "abdominal_pain": "Stomach pain",
            "right_lower_pain": "Severe pain in the lower right side of the abdomen",
            "bloating": "Bloating / swollen stomach",
            "heartburn": "Heartburn / sour belching",
        },
    },
    {
        "id": "skin_urine",
        "title": "Skin, Joints & Urine",
        "icon": "🩺",
        "question": "Any skin, joint or urine related problems?",
        "symptoms": {
            "rash": "Skin rash",
            "blisters": "Itchy fluid-filled blisters",
            "joint_pain": "Joint pain",
            "back_pain": "Severe pain in the back or side",
            "frequent_urination": "Frequent urination",
            "excessive_thirst": "Excessive thirst",
            "burning_urination": "Burning feeling while urinating",
            "blood_in_urine": "Blood in urine",
            "dark_urine": "Dark yellow or brown urine",
        },
    },
    {
        "id": "women",
        "title": "Women's Health",
        "icon": "🌸",
        "only": "Female",
        "question": "Do you have any problems related to periods or women's health?",
        "symptoms": {
            "irregular_periods": "Irregular periods",
            "missed_period": "Missed or late period",
            "heavy_periods": "Very heavy bleeding during periods",
            "painful_periods": "Painful periods / severe cramps",
            "pelvic_pain": "Pain in the lower abdomen / pelvis",
            "acne_hair_growth": "Acne or extra facial / body hair",
            "breast_tenderness": "Breast tenderness",
            "mood_swings": "Mood swings / irritability",
        },
    },
]

# Flat dictionary  key -> readable label
SYMPTOM_LABELS = {}
for _g in SYMPTOM_GROUPS:
    SYMPTOM_LABELS.update(_g["symptoms"])
SYMPTOM_SET = set(SYMPTOM_LABELS)


# ---------------------------------------------------------------------------
# 2. RULES  (IF all conditions are known  THEN add the conclusion as a fact)
#    A conclusion can be used as a condition in another rule -> "chaining".
# ---------------------------------------------------------------------------
RULES = [
    # ---- Stage 1: symptoms -> intermediate facts ---------------------------
    {"id": "R1",  "if": {"fever", "cough"}, "then": "respiratory_infection"},
    {"id": "R2",  "if": {"fever", "body_ache", "headache"}, "then": "viral_infection"},
    {"id": "R3",  "if": {"fever", "chills"}, "then": "fever_with_chills"},
    {"id": "R4",  "if": {"runny_nose", "sore_throat"}, "then": "upper_respiratory_issue"},
    {"id": "R5",  "if": {"sneezing", "runny_nose"}, "then": "nasal_allergy_pattern"},
    {"id": "R6",  "if": {"shortness_of_breath", "wheezing"}, "then": "airway_problem"},
    {"id": "R7",  "if": {"vomiting", "diarrhea"}, "then": "stomach_infection"},
    {"id": "R8",  "if": {"excessive_thirst", "frequent_urination"}, "then": "high_sugar_pattern"},
    {"id": "R9",  "if": {"cold_intolerance", "weight_gain"}, "then": "slow_metabolism_pattern"},
    {"id": "R10", "if": {"irregular_periods", "acne_hair_growth"}, "then": "pcos_pattern"},

    # ---- Stage 2: intermediate facts / symptoms -> disease -----------------
    {"id": "R11", "if": {"upper_respiratory_issue", "cough"}, "then": "Common Cold"},
    {"id": "R12", "if": {"viral_infection", "cough"}, "then": "Influenza (Flu)"},
    {"id": "R13", "if": {"viral_infection", "cough", "loss_of_smell"}, "then": "COVID-19"},
    {"id": "R14", "if": {"respiratory_infection", "shortness_of_breath", "chest_pain"}, "then": "Pneumonia"},
    {"id": "R15", "if": {"fever", "sore_throat", "swollen_glands"}, "then": "Tonsillitis"},
    {"id": "R16", "if": {"nasal_allergy_pattern", "itchy_eyes"}, "then": "Allergic Rhinitis"},
    {"id": "R17", "if": {"airway_problem", "cough"}, "then": "Asthma"},
    {"id": "R18", "if": {"headache", "nausea", "sensitivity_to_light"}, "then": "Migraine"},
    {"id": "R19", "if": {"viral_infection", "rash", "joint_pain"}, "then": "Dengue Fever"},
    {"id": "R20", "if": {"fever_with_chills", "sweating", "headache"}, "then": "Malaria"},
    {"id": "R21", "if": {"fever", "abdominal_pain", "loss_of_appetite"}, "then": "Typhoid Fever"},
    {"id": "R22", "if": {"stomach_infection", "abdominal_pain"}, "then": "Gastroenteritis"},
    {"id": "R23", "if": {"high_sugar_pattern", "fatigue"}, "then": "Diabetes"},
    {"id": "R24", "if": {"burning_urination", "frequent_urination"}, "then": "Urinary Tract Infection (UTI)"},
    {"id": "R25", "if": {"facial_pain", "runny_nose", "headache"}, "then": "Sinusitis"},
    {"id": "R26", "if": {"pale_skin", "fatigue", "dizziness"}, "then": "Anemia"},
    {"id": "R27", "if": {"yellow_eyes", "dark_urine"}, "then": "Jaundice / Hepatitis"},
    {"id": "R28", "if": {"blisters", "fever"}, "then": "Chickenpox"},
    {"id": "R29", "if": {"red_eyes", "eye_discharge"}, "then": "Conjunctivitis"},
    {"id": "R30", "if": {"back_pain", "blood_in_urine"}, "then": "Kidney Stones"},
    {"id": "R31", "if": {"slow_metabolism_pattern", "fatigue"}, "then": "Hypothyroidism"},
    {"id": "R32", "if": {"heartburn", "bloating"}, "then": "Acid Reflux (GERD)"},
    {"id": "R33", "if": {"ear_pain", "fever"}, "then": "Ear Infection"},
    {"id": "R34", "if": {"cough", "phlegm", "fatigue"}, "then": "Bronchitis"},
    {"id": "R35", "if": {"cough", "weight_loss", "night_sweats"}, "then": "Tuberculosis (TB)"},
    {"id": "R36", "if": {"right_lower_pain", "fever", "nausea"}, "then": "Appendicitis"},
    {"id": "R37", "if": {"pcos_pattern", "weight_gain"}, "then": "PCOS / PCOD"},
    {"id": "R38", "if": {"painful_periods", "pelvic_pain"}, "then": "Menstrual Cramps"},
    {"id": "R39", "if": {"heavy_periods", "fatigue"}, "then": "Heavy Menstrual Bleeding"},
    {"id": "R40", "if": {"mood_swings", "breast_tenderness", "bloating"}, "then": "Premenstrual Syndrome (PMS)"},
    {"id": "R41", "if": {"missed_period", "nausea", "breast_tenderness"}, "then": "Possible Pregnancy"},

    # ---- Stage 3: emergency warning rules ---------------------------------
    {"id": "R42", "if": {"chest_pain", "shortness_of_breath"}, "then": "alert_heart_lung"},
    {"id": "R43", "if": {"vomiting", "diarrhea", "dizziness"}, "then": "alert_dehydration"},
    {"id": "R44", "if": {"fever", "headache", "sensitivity_to_light", "vomiting"}, "then": "alert_neuro"},
    {"id": "R45", "if": {"fever", "rash", "abdominal_pain", "vomiting"}, "then": "alert_severe_viral"},
    {"id": "R46", "if": {"chest_pain", "sweating"}, "then": "alert_heart"},
    {"id": "R47", "if": {"pelvic_pain", "missed_period", "dizziness"}, "then": "alert_pelvic"},
]

# Readable names for intermediate / alert facts (used in the reasoning steps)
FACT_LABELS = {
    "respiratory_infection": "Respiratory infection",
    "viral_infection": "Viral infection",
    "fever_with_chills": "Fever with chills",
    "upper_respiratory_issue": "Upper respiratory issue",
    "nasal_allergy_pattern": "Nasal allergy pattern",
    "airway_problem": "Airway problem",
    "stomach_infection": "Stomach infection",
    "high_sugar_pattern": "High sugar pattern",
    "slow_metabolism_pattern": "Slow metabolism pattern",
    "pcos_pattern": "Hormonal imbalance pattern",
    "alert_heart_lung": "WARNING: chest pain with breathlessness",
    "alert_dehydration": "WARNING: risk of dehydration",
    "alert_neuro": "WARNING: possible serious infection",
    "alert_severe_viral": "WARNING: severe infection signs",
    "alert_heart": "WARNING: chest pain with sweating",
    "alert_pelvic": "WARNING: pelvic pain with missed period",
}

ALERTS = {
    "alert_heart_lung": "Chest pain together with shortness of breath can be a medical emergency.",
    "alert_dehydration": "Vomiting, loose motions and dizziness together can lead to serious dehydration.",
    "alert_neuro": "Fever with headache, light sensitivity and vomiting can be a sign of a serious infection.",
    "alert_severe_viral": "Fever with rash, stomach pain and vomiting can be warning signs of a severe infection.",
    "alert_heart": "Chest pain with heavy sweating can be a sign of a heart problem.",
    "alert_pelvic": "Severe lower abdominal pain with a missed period and dizziness needs an urgent medical check.",
}


# ---------------------------------------------------------------------------
# 3. DISEASE INFORMATION
#    support   : extra symptoms that make the diagnosis more likely (raise %)
#    urgency   : routine / soon / emergency
#    precautions : ONLY precautions - no medicines
# ---------------------------------------------------------------------------
DISEASES = {
    "Common Cold": {
        "about": "A mild viral infection of the nose and throat. It usually settles by itself in a few days.",
        "support": ["sneezing", "fatigue", "headache", "body_ache"],
        "urgency": "routine",
        "specialist": ["General Physician"],
        "precautions": [
            "Take plenty of rest and sleep well.",
            "Drink warm fluids such as warm water and soups.",
            "Gargle with warm salt water to ease the throat.",
            "Cover your mouth and nose when you cough or sneeze.",
            "Wash your hands often and avoid sharing towels.",
        ],
    },
    "Influenza (Flu)": {
        "about": "A viral infection that spreads easily and causes fever, body ache and cough.",
        "support": ["sore_throat", "fatigue", "chills", "runny_nose"],
        "urgency": "routine",
        "specialist": ["General Physician"],
        "precautions": [
            "Rest at home and avoid going to work or school.",
            "Drink plenty of water and other clean fluids.",
            "Eat light, freshly cooked food.",
            "Wear a mask around others and keep a distance.",
            "Keep track of your temperature and note any change.",
        ],
    },
    "COVID-19": {
        "about": "A viral infection of the respiratory system. Loss of smell or taste is a typical sign.",
        "support": ["shortness_of_breath", "fatigue", "sore_throat", "chills"],
        "urgency": "soon",
        "specialist": ["General Physician", "Pulmonologist"],
        "precautions": [
            "Isolate yourself from family and others until you get tested.",
            "Wear a well-fitting mask and keep rooms ventilated.",
            "Rest and drink plenty of fluids.",
            "Watch your breathing; get urgent help if it becomes difficult.",
            "Wash hands often and do not share personal items.",
        ],
    },
    "Pneumonia": {
        "about": "An infection of the lungs that can become serious if not treated on time.",
        "support": ["chills", "fatigue", "sweating", "loss_of_appetite"],
        "urgency": "soon",
        "specialist": ["Pulmonologist", "General Physician"],
        "precautions": [
            "Get medical examination soon; a chest check is usually needed.",
            "Take complete rest and avoid physical effort.",
            "Drink plenty of warm fluids.",
            "Avoid smoke, dust and polluted air.",
            "Sit upright if breathing feels difficult.",
        ],
    },
    "Tonsillitis": {
        "about": "Swelling of the tonsils, usually causing a painful throat and fever.",
        "support": ["headache", "body_ache", "loss_of_appetite", "fatigue"],
        "urgency": "soon",
        "specialist": ["ENT Specialist"],
        "precautions": [
            "Gargle with warm salt water several times a day.",
            "Drink warm fluids and avoid very cold food and drinks.",
            "Eat soft foods that are easy to swallow.",
            "Rest your voice and avoid smoking and dust.",
            "Use a fresh toothbrush after recovery.",
        ],
    },
    "Allergic Rhinitis": {
        "about": "An allergic reaction of the nose, often caused by dust, pollen or smoke.",
        "support": ["cough", "headache", "sore_throat", "fatigue"],
        "urgency": "routine",
        "specialist": ["ENT Specialist", "Allergist"],
        "precautions": [
            "Find and avoid your triggers: dust, pollen, smoke, strong smells.",
            "Keep bedding clean and wash it in hot water regularly.",
            "Wear a mask while cleaning or in dusty places.",
            "Keep windows closed during high-pollen times.",
            "Wash your face and rinse your nose with clean water after being outdoors.",
        ],
    },
    "Asthma": {
        "about": "A long-term condition where the airways narrow, causing wheezing and breathlessness.",
        "support": ["chest_pain", "fatigue", "sneezing", "runny_nose"],
        "urgency": "soon",
        "specialist": ["Pulmonologist"],
        "precautions": [
            "Stay away from dust, smoke, strong perfumes and cold air.",
            "Sit upright and stay calm and relaxed during breathing trouble.",
            "Keep your home clean and well ventilated.",
            "Do not smoke and avoid people who smoke.",
            "Get checked by a doctor to confirm the cause of wheezing.",
        ],
    },
    "Migraine": {
        "about": "A severe, throbbing headache, often with nausea and sensitivity to light.",
        "support": ["dizziness", "vomiting", "blurred_vision", "fatigue"],
        "urgency": "routine",
        "specialist": ["Neurologist"],
        "precautions": [
            "Rest in a quiet, dark and cool room.",
            "Drink enough water; do not skip meals.",
            "Keep a regular sleep schedule.",
            "Reduce screen time and bright light.",
            "Note your triggers such as stress, certain foods or lack of sleep.",
        ],
    },
    "Dengue Fever": {
        "about": "A mosquito-borne viral fever with high temperature, body pain, joint pain and rash.",
        "support": ["nausea", "vomiting", "fatigue", "abdominal_pain", "loss_of_appetite"],
        "urgency": "soon",
        "specialist": ["General Physician"],
        "precautions": [
            "Get a doctor's check-up and blood test as soon as possible.",
            "Rest completely and drink plenty of fluids.",
            "Use mosquito nets and repellents; do not let water stand around your home.",
            "Do not take any medicine on your own, especially pain relievers.",
            "Watch for bleeding, severe stomach pain or persistent vomiting; go to hospital if they appear.",
        ],
    },
    "Malaria": {
        "about": "A mosquito-borne infection causing fever with chills and heavy sweating in cycles.",
        "support": ["nausea", "vomiting", "body_ache", "fatigue"],
        "urgency": "soon",
        "specialist": ["General Physician"],
        "precautions": [
            "Get a blood test done soon to confirm the cause.",
            "Sleep under a mosquito net and use repellents.",
            "Avoid stagnant water near your home.",
            "Rest and drink plenty of clean fluids.",
            "Do not delay seeing a doctor; do not self-medicate.",
        ],
    },
    "Typhoid Fever": {
        "about": "A bacterial infection spread by contaminated food or water, causing prolonged fever.",
        "support": ["headache", "fatigue", "diarrhea", "nausea", "body_ache"],
        "urgency": "soon",
        "specialist": ["General Physician"],
        "precautions": [
            "Drink only boiled or properly filtered water.",
            "Eat freshly cooked, hygienic food; avoid street food.",
            "Wash hands with soap before eating and after using the toilet.",
            "Rest and keep drinking fluids.",
            "Get a blood test done to confirm.",
        ],
    },
    "Gastroenteritis": {
        "about": "An infection of the stomach and intestines, causing vomiting and loose motions.",
        "support": ["nausea", "fever", "fatigue", "dizziness"],
        "urgency": "routine",
        "specialist": ["General Physician", "Gastroenterologist"],
        "precautions": [
            "Take small, frequent sips of clean water to prevent dehydration.",
            "Eat light food such as rice, banana and curd once vomiting settles.",
            "Avoid oily, spicy and outside food.",
            "Wash hands properly with soap.",
            "Seek help if you cannot keep any fluids down.",
        ],
    },
    "Diabetes": {
        "about": "A condition in which blood sugar stays high. Needs a blood test to confirm.",
        "support": ["blurred_vision", "weight_loss", "loss_of_appetite", "dizziness"],
        "urgency": "soon",
        "specialist": ["Diabetologist", "General Physician"],
        "precautions": [
            "Get a blood sugar test (fasting and after meals) done.",
            "Reduce sugary drinks, sweets and refined foods.",
            "Walk or exercise for about 30 minutes daily.",
            "Maintain a healthy weight and sleep well.",
            "Follow up with a doctor for proper diagnosis.",
        ],
    },
    "Urinary Tract Infection (UTI)": {
        "about": "An infection of the urinary system causing burning and frequent urination.",
        "support": ["abdominal_pain", "fever", "chills", "fatigue"],
        "urgency": "soon",
        "specialist": ["General Physician", "Urologist"],
        "precautions": [
            "Drink plenty of water to flush the urinary system.",
            "Do not hold urine for long periods.",
            "Maintain good personal hygiene.",
            "Wear clean, breathable cotton clothing.",
            "Get a urine test done by a doctor.",
        ],
    },
    "Sinusitis": {
        "about": "Swelling of the sinuses (air spaces around the nose), causing facial pressure, a blocked nose and headache.",
        "support": ["fever", "cough", "sore_throat", "loss_of_smell", "fatigue"],
        "urgency": "routine",
        "specialist": ["ENT Specialist", "General Physician"],
        "precautions": [
            "Rest and drink plenty of warm fluids.",
            "Inhale warm steam carefully, keeping a safe distance from hot water.",
            "Keep your face and head warm and avoid cold air and dust.",
            "Sleep with your head slightly raised.",
            "See a doctor if the pain or fever lasts more than 3 to 4 days.",
        ],
    },
    "Anemia": {
        "about": "A low haemoglobin (blood) level that causes weakness, pale skin and dizziness.",
        "support": ["heavy_periods", "hair_loss", "shortness_of_breath", "headache", "loss_of_appetite"],
        "urgency": "soon",
        "specialist": ["General Physician"],
        "precautions": [
            "Get a blood test (haemoglobin) done.",
            "Eat iron-rich foods such as green leafy vegetables, dates, jaggery, beans and eggs.",
            "Include vitamin C foods like lemon and orange to help the body absorb iron.",
            "Avoid tea or coffee right after meals.",
            "Rest well and do not stand up suddenly if you feel dizzy.",
        ],
    },
    "Jaundice / Hepatitis": {
        "about": "A liver-related condition that turns the eyes and skin yellow. It needs blood tests and a doctor's check.",
        "support": ["fatigue", "nausea", "abdominal_pain", "fever", "loss_of_appetite", "vomiting"],
        "urgency": "soon",
        "specialist": ["General Physician", "Gastroenterologist"],
        "precautions": [
            "Visit a doctor soon for liver function and blood tests.",
            "Drink only boiled or filtered water and eat fresh home-cooked food.",
            "Avoid alcohol completely and avoid oily, fried food.",
            "Take plenty of rest.",
            "Do not take any herbal or traditional remedies without a doctor's advice.",
        ],
    },
    "Chickenpox": {
        "about": "A contagious viral infection that causes itchy, fluid-filled blisters and fever.",
        "support": ["fatigue", "body_ache", "headache", "loss_of_appetite", "rash"],
        "urgency": "soon",
        "specialist": ["General Physician"],
        "precautions": [
            "Stay at home and keep away from others, especially babies, pregnant women and people with weak immunity.",
            "Do not scratch the blisters; keep nails short and clean.",
            "Wear loose, soft cotton clothes.",
            "Take lukewarm baths and pat the skin dry gently.",
            "Drink plenty of fluids and rest; see a doctor for a proper check.",
        ],
    },
    "Conjunctivitis": {
        "about": "An infection or irritation of the eye covering, causing red, watery or sticky eyes.",
        "support": ["itchy_eyes", "sensitivity_to_light", "blurred_vision", "headache", "fever"],
        "urgency": "routine",
        "specialist": ["Ophthalmologist"],
        "precautions": [
            "Do not touch or rub your eyes.",
            "Wash your hands often and do not share towels or pillows.",
            "Clean the eyes gently with clean, boiled and cooled water.",
            "Avoid contact lenses and eye makeup until you recover.",
            "See an eye doctor if there is pain, vision problem or no improvement in 2 days.",
        ],
    },
    "Kidney Stones": {
        "about": "Hard stones in the kidney or urinary tract that cause severe pain in the back or side.",
        "support": ["nausea", "vomiting", "burning_urination", "frequent_urination", "abdominal_pain", "fever"],
        "urgency": "soon",
        "specialist": ["Urologist", "General Physician"],
        "precautions": [
            "Get a urine test and an ultrasound scan done by a doctor.",
            "Drink plenty of water throughout the day.",
            "Eat less salt and avoid processed food.",
            "Go to hospital quickly if the pain is unbearable, or if there is fever or repeated vomiting.",
            "Do not ignore blood in urine.",
        ],
    },
    "Hypothyroidism": {
        "about": "A condition where the thyroid gland is underactive, causing tiredness, weight gain and feeling cold.",
        "support": ["hair_loss", "constipation", "joint_pain", "pale_skin", "irregular_periods"],
        "urgency": "routine",
        "specialist": ["Endocrinologist", "General Physician"],
        "precautions": [
            "Get a thyroid blood test (TSH) done.",
            "Eat a balanced diet and use iodised salt.",
            "Exercise regularly, such as daily walking.",
            "Follow regular sleep and meal timings.",
            "Consult a doctor; thyroid problems need proper medical follow-up.",
        ],
    },
    "Acid Reflux (GERD)": {
        "about": "Stomach acid flowing back into the food pipe, causing burning in the chest and a sour taste.",
        "support": ["nausea", "abdominal_pain", "cough", "sore_throat", "chest_pain"],
        "urgency": "routine",
        "specialist": ["General Physician", "Gastroenterologist"],
        "precautions": [
            "Eat small meals and do not lie down for 2 to 3 hours after eating.",
            "Avoid spicy, oily and very sour food, as well as tea, coffee and fizzy drinks.",
            "Raise the head side of your bed slightly while sleeping.",
            "Maintain a healthy weight and avoid tight clothes.",
            "Chest burning with sweating, breathlessness or pain spreading to the arm needs urgent hospital care, as it can be heart-related.",
        ],
    },
    "Ear Infection": {
        "about": "An infection of the ear causing pain, fever and sometimes difficulty in hearing.",
        "support": ["headache", "sore_throat", "dizziness", "runny_nose", "fatigue"],
        "urgency": "soon",
        "specialist": ["ENT Specialist"],
        "precautions": [
            "Keep the ear dry; do not let water enter while bathing.",
            "Do not put oil or any object (like ear buds or pins) in the ear.",
            "Avoid loud noise and do not blow your nose forcefully.",
            "Rest and drink fluids.",
            "See an ENT doctor soon; ear pain with fever should be examined.",
        ],
    },
    "Bronchitis": {
        "about": "Swelling of the airways of the lungs, causing a cough with phlegm.",
        "support": ["wheezing", "sore_throat", "fever", "chest_pain", "shortness_of_breath"],
        "urgency": "routine",
        "specialist": ["General Physician", "Pulmonologist"],
        "precautions": [
            "Rest and drink plenty of warm fluids.",
            "Avoid smoke, dust and cold air; do not smoke.",
            "Wear a mask in dusty or polluted places.",
            "Gargle with warm salt water to ease the throat.",
            "See a doctor if the cough lasts more than 2 weeks or you get fever and breathlessness.",
        ],
    },
    "Tuberculosis (TB)": {
        "about": "A serious bacterial infection that mainly affects the lungs. A long-lasting cough with weight loss and night sweats needs testing.",
        "support": ["fever", "fatigue", "loss_of_appetite", "chest_pain", "phlegm"],
        "urgency": "soon",
        "specialist": ["Pulmonologist", "General Physician"],
        "precautions": [
            "Get a phlegm test and chest X-ray done at a hospital as soon as possible.",
            "Cover your mouth when you cough and wear a mask near others.",
            "Keep your room well ventilated and sunlit.",
            "Eat nutritious, protein-rich food and rest well.",
            "TB is curable with full treatment under a doctor. Government hospitals offer free TB testing and treatment.",
        ],
    },
    "Appendicitis": {
        "about": "Swelling of the appendix, causing sharp pain in the lower right abdomen. It can become an emergency.",
        "support": ["vomiting", "loss_of_appetite", "abdominal_pain", "constipation", "bloating"],
        "urgency": "emergency",
        "specialist": ["General Surgeon"],
        "precautions": [
            "Go to a hospital immediately; this may need urgent examination or surgery.",
            "Do not eat or drink anything until a doctor examines you.",
            "Do not use hot water bags or press the painful area.",
            "Do not take laxatives or any medicine on your own.",
            "Stay calm and ask someone to take you to the hospital.",
        ],
    },
    "PCOS / PCOD": {
        "about": "A hormonal condition in women causing irregular periods, acne, extra hair growth and weight gain.",
        "support": ["hair_loss", "fatigue", "mood_swings", "missed_period", "heavy_periods"],
        "urgency": "routine",
        "specialist": ["Gynecologist", "Endocrinologist"],
        "precautions": [
            "Consult a gynaecologist for a scan and hormone blood tests.",
            "Eat a balanced diet with less sugar, sweets and fried food.",
            "Exercise for at least 30 minutes daily; walking, yoga or swimming help.",
            "Maintain a healthy weight and sleep on time.",
            "Keep a record of your period dates to show the doctor.",
        ],
    },
    "Menstrual Cramps": {
        "about": "Painful cramps in the lower abdomen during periods. Usually not serious, but severe pain should be checked.",
        "support": ["nausea", "fatigue", "mood_swings", "bloating", "back_pain", "heavy_periods"],
        "urgency": "routine",
        "specialist": ["Gynecologist"],
        "precautions": [
            "Apply a warm (not hot) cloth or hot-water bag to the lower abdomen.",
            "Do light exercise, walking or gentle yoga.",
            "Drink warm fluids and avoid too much tea, coffee and salty food.",
            "Take enough rest and sleep during periods.",
            "See a doctor if the pain is severe, getting worse each month, or stops you from daily work.",
        ],
    },
    "Heavy Menstrual Bleeding": {
        "about": "Unusually heavy or long periods that can cause weakness and a low blood level.",
        "support": ["dizziness", "pale_skin", "pelvic_pain", "painful_periods", "shortness_of_breath"],
        "urgency": "soon",
        "specialist": ["Gynecologist"],
        "precautions": [
            "See a gynaecologist soon for examination and blood tests.",
            "Note how many pads you use per day and how many days the bleeding lasts.",
            "Eat iron-rich foods such as green leafy vegetables, dates, jaggery and beans.",
            "Rest and drink plenty of fluids.",
            "Go to hospital at once if you soak a pad every hour, feel faint or have severe pain.",
        ],
    },
    "Premenstrual Syndrome (PMS)": {
        "about": "A group of physical and emotional changes that occur a few days before periods.",
        "support": ["fatigue", "headache", "painful_periods", "pelvic_pain"],
        "urgency": "routine",
        "specialist": ["Gynecologist", "General Physician"],
        "precautions": [
            "Eat regular, light meals; reduce salt, sugar, tea and coffee.",
            "Exercise or walk daily.",
            "Sleep well and try relaxation such as deep breathing or meditation.",
            "Keep a diary of your symptoms and period dates.",
            "See a doctor if the symptoms badly affect daily life or mood.",
        ],
    },
    "Possible Pregnancy": {
        "about": "A missed period with nausea and breast tenderness may be early signs of pregnancy. Please confirm with a test.",
        "support": ["fatigue", "vomiting", "frequent_urination", "dizziness"],
        "urgency": "soon",
        "specialist": ["Gynecologist"],
        "precautions": [
            "Do a home urine pregnancy test, or get a test at a clinic.",
            "If it is positive, consult a gynaecologist for check-ups and advice.",
            "Do not smoke or drink alcohol, and do not take any medicine without the doctor's advice.",
            "Eat healthy, home-cooked food and drink enough water.",
            "If the test is negative and the period is still missed, see a doctor.",
        ],
    },
}

# Precautions shown for every patient
GENERAL_PRECAUTIONS = [
    "Do not self-medicate. Take any treatment only on a doctor's advice.",
    "Take enough rest and sleep.",
    "Drink plenty of clean water and eat light, healthy food.",
    "Maintain hand hygiene and avoid close contact with others if you have fever or cough.",
    "Watch your symptoms; if they get worse, see a doctor immediately.",
]

# Hospital advice for each urgency level
ADVICE = {
    "emergency": {
        "title": "Go to the hospital immediately",
        "text": "Your symptoms may need urgent medical attention. Please go to the nearest hospital "
                "or emergency department right away, or call an ambulance. Do not wait.",
    },
    "soon": {
        "title": "Visit a hospital / doctor within 24 hours",
        "text": "Your symptoms should be examined by a doctor soon. Please visit a hospital or clinic "
                "today or tomorrow for proper tests and treatment.",
    },
    "routine": {
        "title": "Consult a doctor if symptoms continue",
        "text": "Your symptoms look mild. Follow the precautions below and take rest. "
                "If they do not improve in 2 to 3 days or get worse, please visit a doctor.",
    },
}

ADVICE_REASONS = {
    "age": "Children under 5 and adults above 60 should get checked early.",
    "duration": "Symptoms lasting more than a week should be examined by a doctor.",
}

# ---------------------------------------------------------------------------
# 5. QUOTES for the welcome screen
# ---------------------------------------------------------------------------
QUOTES = [
    "Health is the quiet wealth you carry everywhere.",
    "Listen to your body early; it whispers before it shouts.",
    "Small healthy habits, repeated daily, build a strong life.",
    "Rest is not laziness. It is how the body rebuilds itself.",
    "A calm mind and a healthy body make every day brighter.",
    "Prevention today saves suffering tomorrow.",
    "Take care of your body; it is the only place you have to live.",
]
