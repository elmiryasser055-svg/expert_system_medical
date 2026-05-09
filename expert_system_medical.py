"""
Medical Expert System - Disease Diagnosis
==========================================
An AI-inspired rule-based expert system that diagnoses
diseases based on patient symptoms.
"""

DISEASES = {
    "Influenza (Flu)": {
        "symptoms": {"fever", "cough", "headache", "muscle pain", "fatigue", "chills", "sweating"},
        "required": {"fever", "cough"},
        "description": "A viral infection that attacks the respiratory system.",
        "treatment": "Rest, drink fluids, take pain relievers (e.g. ibuprofen).",
        "urgency": "Moderate",
    },
    "Common Cold": {
        "symptoms": {"runny nose", "cough", "headache", "sore throat", "fatigue"},
        "required": {"runny nose"},
        "description": "A mild viral infection of the upper respiratory tract.",
        "treatment": "Rest, warm fluids, decongestants.",
        "urgency": "Normal",
    },
    "Strep Throat": {
        "symptoms": {"sore throat", "fever", "headache", "nausea"},
        "required": {"sore throat", "fever"},
        "description": "A bacterial infection causing throat and tonsil inflammation.",
        "treatment": "Antibiotics prescribed by a doctor, pain relievers.",
        "urgency": "Moderate",
    },
    "Gastroenteritis": {
        "symptoms": {"nausea", "vomiting", "diarrhea", "abdominal pain", "fever", "loss of appetite"},
        "required": {"nausea", "diarrhea"},
        "description": "Inflammation of the digestive tract, often caused by a virus or bacteria.",
        "treatment": "Stay hydrated, rest, avoid heavy food.",
        "urgency": "Moderate",
    },
    "Migraine": {
        "symptoms": {"headache", "nausea", "vomiting", "fatigue"},
        "required": {"headache"},
        "description": "A severe throbbing headache, usually on one side of the head.",
        "treatment": "Rest in a quiet dark room, pain relievers.",
        "urgency": "Normal",
    },
    "Cardiac Emergency": {
        "symptoms": {"chest pain", "shortness of breath", "sweating", "nausea", "muscle pain"},
        "required": {"chest pain", "shortness of breath"},
        "description": "Possible heart or cardiovascular problem.",
        "treatment": "CALL EMERGENCY SERVICES IMMEDIATELY - This is urgent!",
        "urgency": "URGENT",
    },
    "Respiratory Allergy": {
        "symptoms": {"runny nose", "cough", "shortness of breath", "skin rash", "fatigue"},
        "required": {"runny nose", "cough"},
        "description": "An immune reaction to allergens affecting the respiratory system.",
        "treatment": "Antihistamines, avoid allergen triggers.",
        "urgency": "Normal",
    },
    "Arthritis": {
        "symptoms": {"joint pain", "swelling", "fatigue", "fever"},
        "required": {"joint pain"},
        "description": "Inflammation of joints causing pain and stiffness.",
        "treatment": "Pain relievers, physical therapy, consult a doctor.",
        "urgency": "Moderate",
    },
    "COVID-19": {
        "symptoms": {"fever", "cough", "shortness of breath", "fatigue", "muscle pain",
                     "headache", "loss of appetite"},
        "required": {"fever", "cough"},
        "description": "A viral infection caused by the SARS-CoV-2 virus.",
        "treatment": "Isolation, rest, medical follow-up, doctor-prescribed medication.",
        "urgency": "Moderate",
    },
    "Pneumonia": {
        "symptoms": {"fever", "cough", "shortness of breath", "chest pain", "fatigue", "sweating", "chills"},
        "required": {"fever", "cough", "shortness of breath"},
        "description": "An infection that inflames the air sacs in one or both lungs.",
        "treatment": "Antibiotics (for bacterial), rest, hospitalization if severe.",
        "urgency": "URGENT",
    },
}

ALL_SYMPTOMS = sorted({s for d in DISEASES.values() for s in d["symptoms"]})

# ============================================================
# INFERENCE ENGINE
# ============================================================

def calculate_confidence(disease_data: dict, patient_symptoms: set) -> float:
    """Calculate confidence score for a disease given patient symptoms."""
    required = disease_data["required"]

    # If required symptoms are missing, confidence = 0
    if not required.issubset(patient_symptoms):
        return 0.0

    matched = patient_symptoms & disease_data["symptoms"]
    total = len(disease_data["symptoms"])
    score = len(matched) / total * 100
    return round(score, 1)


def diagnose(patient_symptoms: set) -> list:
    """Run the inference engine and return ranked diagnoses."""
    results = []
    for disease_name, data in DISEASES.items():
        confidence = calculate_confidence(data, patient_symptoms)
        if confidence > 0:
            matched = patient_symptoms & data["symptoms"]
            results.append({
                "name": disease_name,
                "confidence": confidence,
                "matched": matched,
                "total_symptoms": len(data["symptoms"]),
                "description": data["description"],
                "treatment": data["treatment"],
                "urgency": data["urgency"],
            })

    # Sort by confidence descending
    results.sort(key=lambda x: x["confidence"], reverse=True)
    return results



def print_header():
    print("\n" + "=" * 60)
    print("        Medical Expert System - Disease Diagnosis")
    print("        For Educational Purposes Only")
    print("=" * 60)


def print_symptoms_menu():
    print("\n Available Symptoms:\n")
    for i, symptom in enumerate(ALL_SYMPTOMS, 1):
        print(f"  {i:2}. {symptom}")
    print("\n   0. Done - Run Diagnosis")


def get_patient_symptoms() -> set:
    """Collect symptoms from the user interactively."""
    print_symptoms_menu()
    selected = set()

    while True:
        try:
            raw = input("\nEnter symptom number (0 when done): ").strip()

            if raw == "0":
                if not selected:
                    print("  [!] Please select at least one symptom.")
                    continue
                break

            num = int(raw)
            if 1 <= num <= len(ALL_SYMPTOMS):
                symptom = ALL_SYMPTOMS[num - 1]
                if symptom in selected:
                    selected.remove(symptom)
                    print(f"  [-] Removed: {symptom}")
                else:
                    selected.add(symptom)
                    print(f"  [+] Added:   {symptom}")

                if selected:
                    print(f"  Selected: {', '.join(sorted(selected))}")
                else:
                    print("  Selected: (none)")
            else:
                print(f"  [!] Please enter a number between 1 and {len(ALL_SYMPTOMS)}.")

        except ValueError:
            print("  [!] Invalid input. Please enter a number.")

    return selected


def print_bar(confidence: float, width: int = 20) -> str:
    """Return a text progress bar for the confidence score."""
    filled = int(confidence / 100 * width)
    return "[" + "#" * filled + "-" * (width - filled) + "]"


def print_results(results: list, patient_symptoms: set):
    """Display the diagnosis results."""
    print("\n" + "=" * 60)
    print("  DIAGNOSIS RESULTS")
    print("=" * 60)
    print(f"\n  Symptoms entered: {', '.join(sorted(patient_symptoms))}\n")

    if not results:
        print("  No matching disease found for the given symptoms.")
        print("  Please consult a medical professional.\n")
        return

    urgency_icons = {"URGENT": "[!!!]", "Moderate": "[ ! ]", "Normal": "[ - ]"}
    top_results = results[:3]

    for i, r in enumerate(top_results, 1):
        icon = urgency_icons.get(r["urgency"], "[ ? ]")
        bar  = print_bar(r["confidence"])

        print(f"  {'─' * 55}")
        print(f"  {i}. {r['name']}   {icon} {r['urgency']}")
        print(f"     Confidence: {bar} {r['confidence']}%")
        print(f"     Matched {len(r['matched'])} of {r['total_symptoms']} known symptoms")
        print()
        print(f"     Description : {r['description']}")
        print(f"     Treatment   : {r['treatment']}")
        print(f"     Matched     : {', '.join(sorted(r['matched']))}")

        missing = r["matched"] - patient_symptoms
        if missing:
            print(f"     Missing     : {', '.join(sorted(missing))}")
        print()

    print("=" * 60)
    print("  DISCLAIMER: This system is for educational purposes only.")
    print("  It does NOT replace a licensed medical professional.")

    if any(r["urgency"] == "URGENT" for r in top_results):
        print("\n  [!!!] URGENT WARNING: Serious symptoms detected!")
        print("        Please call emergency services immediately.")

    print("=" * 60)


def ask_again() -> bool:
    """Ask the user if they want another diagnosis."""
    resp = input("\nRun another diagnosis? (yes / no): ").strip().lower()
    return resp in {"yes", "y"}


# ============================================================
# MAIN
# ============================================================

def main():
    print_header()
    print("\n  Welcome to the Medical Expert System.")
    print("  Select your symptoms and the system will suggest")
    print("  possible diagnoses ranked by confidence.\n")

    while True:
        patient_symptoms = get_patient_symptoms()
        results = diagnose(patient_symptoms)
        print_results(results, patient_symptoms)

        if not ask_again():
            print("\n  Thank you for using the Medical Expert System.")
            print("  Stay healthy!\n")
            break


if __name__ == "__main__":
    main()