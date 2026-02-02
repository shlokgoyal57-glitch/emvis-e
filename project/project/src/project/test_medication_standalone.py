import json
import re
from typing import Type
from pydantic import BaseModel, Field


class MedicationInput(BaseModel):
    """Input schema for MedicationDB."""

    symptom: str = Field(
        ..., description="Symptom or condition to look up OTC medications for."
    )


class MedicationDB:
    name: str = "Medication Database"
    description: str = (
        "Look up over-the-counter (OTC) medications for common symptoms. "
        "Only recommends safe, commonly available OTC medications. "
        "Always includes safety disclaimers."
    )

    def _run(self, symptom: str) -> str:
        # Simple, safe database of common OTC medications
        # STRICTLY LIMITED to common, safe OTC medications
        db = {
            "headache": "Ibuprofen 400mg or Paracetamol 500mg - Take with water, avoid on empty stomach.",
            "migraine": "Paracetamol 500mg - For mild migraines. Severe migraines require medical attention.",
            "fever": "Paracetamol 500mg - Helps reduce fever. Stay hydrated and rest.",
            "muscle pain": "Ibuprofen 400mg - Take with food to avoid stomach irritation.",
            "menstrual cramps": "Ibuprofen 400mg - Most effective when taken at onset of pain.",
            "cold": "Paracetamol 500mg for pain/fever + Oral decongestant (e.g., Pseudoephedrine) for congestion.",
            "flu": "Paracetamol 500mg for fever/pain - Rest and hydration are essential.",
            "sore throat": "Paracetamol 500mg + throat lozenges - Gargle with warm salt water.",
            "cough": "Dextromethorphan (DM) cough suppressant - For dry cough only.",
            "allergies": "Antihistamine (e.g., Cetirizine, Loratadine) - Non-drowsy options available.",
            "hay fever": "Antihistamine (e.g., Cetirizine) - Take daily during allergy season.",
            "stomach upset": "Antacids (e.g., Calcium carbonate) - For occasional heartburn/indigestion.",
            "constipation": "Fiber supplement or mild laxative (e.g., Psyllium) - Increase water intake.",
            "diarrhea": "Loperamide - For short-term use only. Stay hydrated.",
            "minor cuts": "Antiseptic wipes + bandage - Clean wound thoroughly before dressing.",
            "sunburn": "Aloe vera gel - Cool compresses provide additional relief.",
            "toothache": "Paracetamol 500mg - Temporary relief until dental appointment.",
            "ear pain": "Paracetamol 500mg - Ear infections require medical evaluation.",
            "joint pain": "Ibuprofen 400mg - Consider topical analgesics for localized relief.",
            "back pain": "Ibuprofen 400mg + gentle stretching - Seek medical advice if persistent.",
        }

        # Symptom normalization and fuzzy matching
        symptom_lower = symptom.lower().strip()

        # Direct matches first
        if symptom_lower in db:
            return json.dumps(
                {
                    "status": "FOUND",
                    "recommendation": db[symptom_lower],
                    "disclaimer": "This is not medical advice. Consult a healthcare professional if symptoms persist or worsen. Follow package directions carefully.",
                }
            )

        # Fuzzy matching for common variations
        symptom_mappings = {
            "head ache": "headache",
            "migraine headache": "migraine",
            "high temperature": "fever",
            "temperature": "fever",
            "muscle ache": "muscle pain",
            "period pain": "menstrual cramps",
            "period cramps": "menstrual cramps",
            "common cold": "cold",
            "stomach pain": "stomach upset",
            "heartburn": "stomach upset",
            "indigestion": "stomach upset",
            "allergy": "allergies",
            "skin irritation": "minor cuts",
            "burn": "sunburn",
            "dental pain": "toothache",
        }

        # Check mappings
        if symptom_lower in symptom_mappings:
            mapped_symptom = symptom_mappings[symptom_lower]
            return json.dumps(
                {
                    "status": "FOUND",
                    "recommendation": db[mapped_symptom],
                    "disclaimer": "This is not medical advice. Consult a healthcare professional if symptoms persist or worsen. Follow package directions carefully.",
                }
            )

        # Partial matching (e.g., "sinus headache" -> "headache")
        for key in db.keys():
            if key in symptom_lower or symptom_lower in key:
                return json.dumps(
                    {
                        "status": "FOUND",
                        "recommendation": db[key],
                        "disclaimer": "This is not medical advice. Consult a healthcare professional if symptoms persist or worsen. Follow package directions carefully.",
                    }
                )

        # No match found - safety first
        return json.dumps(
            {
                "status": "NO_RECOMMENDATION",
                "message": "No specific OTC medication recommendation available for this symptom.",
                "advice": "Please consult a healthcare professional for proper diagnosis and treatment recommendations.",
                "disclaimer": "This tool only provides recommendations for common minor symptoms. Serious conditions require medical attention.",
            }
        )


def test_medication_db():
    """Test the MedicationDB tool with verification queries."""
    med_db = MedicationDB()

    # Test 1: Headache should return Ibuprofen/Paracetamol
    print("=== Test 1: Headache ===")
    result1 = med_db._run("headache")
    print(f"Input: 'headache'")
    print(f"Output: {result1}")
    print()

    # Test 2: Cancer should return no recommendation
    print("=== Test 2: Cancer ===")
    result2 = med_db._run("cancer")
    print(f"Input: 'cancer'")
    print(f"Output: {result2}")
    print()

    # Test 3: Fever should return Paracetamol
    print("=== Test 3: Fever ===")
    result3 = med_db._run("fever")
    print(f"Input: 'fever'")
    print(f"Output: {result3}")
    print()

    # Test 4: Symptom mapping test
    print("=== Test 4: Head ache (with space) ===")
    result4 = med_db._run("head ache")
    print(f"Input: 'head ache'")
    print(f"Output: {result4}")
    print()

    # Test 5: Verify disclaimer presence
    print("=== Test 5: Verify Disclaimer ===")
    result5 = med_db._run("headache")
    data5 = json.loads(result5)
    has_disclaimer = "disclaimer" in data5 and "medical advice" in data5["disclaimer"]
    print(f"Contains disclaimer: {has_disclaimer}")
    print(f"Disclaimer: {data5.get('disclaimer', 'Not found')}")
    print()


if __name__ == "__main__":
    test_medication_db()
