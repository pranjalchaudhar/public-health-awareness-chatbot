import json
import os

DATA = {
  "dengue": {
    "symptoms": "High fever, severe headache, joint and muscle pain, vomiting, rash.",
    "precautions": "Avoid mosquito bites, remove stagnant water, use mosquito nets.",
    "treatment": "Drink oral rehydration solutions, take paracetamol for fever (avoid aspirin), seek medical care."
  },
  "malaria": {
    "symptoms": "Fever, chills, sweating, headache, vomiting.",
    "precautions": "Use mosquito repellent, insecticide-treated nets, eliminate mosquito habitats.",
    "treatment": "Antimalarial drugs prescribed by a doctor."
  },
  "tuberculosis": {
    "symptoms": "Persistent cough, chest pain, weight loss, night sweats.",
    "precautions": "Ensure good ventilation, early diagnosis, avoid close contact with infected individuals.",
    "treatment": "6-month antibiotic regimen (DOTS therapy)."
  },
  "cholera": {
    "symptoms": "Severe watery diarrhea, dehydration, vomiting.",
    "precautions": "Drink clean water, practice hygiene, use ORS for dehydration.",
    "treatment": "ORS solution, intravenous fluids, antibiotics if severe."
  },
  "covid-19": {
    "symptoms": "Fever, dry cough, tiredness, difficulty breathing.",
    "precautions": "Wear masks, sanitize hands, maintain physical distance.",
    "treatment": "Rest, hydration, fever reducers, seek medical help if symptoms worsen."
  },
  "typhoid": {
    "symptoms": "High fever, weakness, stomach pain, headache.",
    "precautions": "Eat hygienic food, drink boiled water, wash hands frequently.",
    "treatment": "Antibiotics and hydration as prescribed by a doctor."
  },
  "hepatitis a": {
    "symptoms": "Fatigue, stomach pain, nausea, jaundice.",
    "precautions": "Vaccination, clean drinking water, avoid contaminated food.",
    "treatment": "Rest, hydration, avoid alcohol."
  },
  "hepatitis b": {
    "symptoms": "Fatigue, nausea, jaundice, dark urine.",
    "precautions": "Vaccination, avoid sharing needles, safe sex practices.",
    "treatment": "Antiviral medicines under doctor supervision."
  },
  "influenza": {
    "symptoms": "Fever, sore throat, runny nose, fatigue.",
    "precautions": "Wear masks, avoid close contact, get vaccinated yearly.",
    "treatment": "Rest, fluids, antiviral drugs if needed."
  },
  "pneumonia": {
    "symptoms": "Chest pain, cough, fever, difficulty breathing.",
    "precautions": "Avoid smoking, get vaccines, maintain hygiene.",
    "treatment": "Antibiotics or antiviral treatment depending on type."
  },
  "measles": {
    "symptoms": "High fever, rash, cough, red eyes.",
    "precautions": "MMR vaccination, avoid exposure to infected people.",
    "treatment": "Rest, fluids, vitamin A supplements."
  },
  "chickenpox": {
    "symptoms": "Fever, itchy rash with blisters.",
    "precautions": "Varicella vaccination, isolate infected people.",
    "treatment": "Calamine lotion, antihistamines, rest."
  },
  "rabies": {
    "symptoms": "Fever, headache, anxiety, hydrophobia, paralysis.",
    "precautions": "Avoid stray animals, vaccinate pets.",
    "treatment": "Immediately get post-exposure rabies vaccination."
  },
  "leptospirosis": {
    "symptoms": "Fever, chills, muscle pain, red eyes.",
    "precautions": "Avoid contaminated water, wear protective footwear.",
    "treatment": "Antibiotics such as doxycycline or penicillin."
  },
  "japanese encephalitis": {
    "symptoms": "Fever, headache, seizures, confusion.",
    "precautions": "Vaccination and mosquito prevention.",
    "treatment": "Supportive hospital care."
  },
  "whooping cough": {
    "symptoms": "Severe coughing fits, runny nose, mild fever.",
    "precautions": "DTaP vaccination and avoiding close contact.",
    "treatment": "Antibiotics and respiratory support."
  },
  "polio": {
    "symptoms": "Fever, sore throat, muscle weakness, paralysis.",
    "precautions": "Polio vaccination (OPV/IPV).",
    "treatment": "Supportive therapy and physiotherapy."
  },
  "anemia": {
    "symptoms": "Fatigue, pale skin, dizziness, weakness.",
    "precautions": "Eat iron-rich foods like spinach, lentils, jaggery.",
    "treatment": "Iron supplements and balanced diet."
  },
  "diabetes": {
    "symptoms": "Frequent urination, thirst, weight loss, fatigue.",
    "precautions": "Avoid sugary food, exercise regularly, monitor blood sugar.",
    "treatment": "Insulin or oral medicines prescribed by a doctor."
  },
  "hypertension": {
    "symptoms": "Headache, dizziness, nosebleeds (often silent).",
    "precautions": "Reduce salt intake, exercise daily, avoid stress.",
    "treatment": "Blood pressure medications as prescribed."
  }
}


# ✅ But instead of manual entries, load your **full 20 disease JSON** here.
# So change:
# DATA = your full dictionary
# or paste the 20 diseases JSON directly here.

OUTPUT_FILE = os.path.join("data", "disease_knowledge.json")

def save_data():
    os.makedirs("data", exist_ok=True)
    with open(OUTPUT_FILE, "w") as file:
        json.dump(DATA, file, indent=4)
    print(f"✅ Knowledge Base saved to {OUTPUT_FILE}")

if __name__ == "__main__":
    save_data()
