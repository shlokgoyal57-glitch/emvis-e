import json
from crewai.tools import BaseTool
from typing import Type
from pydantic import BaseModel, Field
import re


class MedicationInput(BaseModel):
    """Input schema for MedicationDB."""

    symptom: str = Field(
        ..., description="Symptom or condition to look up OTC medications for."
    )


class MedicationDB(BaseTool):
    name: str = "Medication Database"
    description: str = (
        "Look up over-the-counter (OTC) medications for common symptoms. "
        "Only recommends safe, commonly available OTC medications. "
        "Always includes safety disclaimers."
    )
    args_schema: Type[BaseModel] = MedicationInput

    def _run(self, symptom: str) -> str:
        # Expanded database of OTC medications with multiple categories
        db = {
            # Pain & Fever
            "headache": "Ibuprofen 400mg or Paracetamol 500mg - Take with water, avoid on empty stomach.",
            "migraine": "Paracetamol 500mg or Ibuprofen 400mg - For mild migraines. Severe migraines require medical attention.",
            "fever": "Paracetamol 500mg - Helps reduce fever. Stay hydrated and rest.",
            "muscle pain": "Ibuprofen 400mg - Take with food to avoid stomach irritation.",
            "menstrual cramps": "Ibuprofen 400mg - Most effective when taken at onset of pain.",
            "period pain": "Ibuprofen 400mg - Non-prescription NSAIDs work best for menstrual pain.",
            "backache": "Ibuprofen 400mg + gentle stretching - Consider topical analgesics for localized relief.",
            "joint pain": "Ibuprofen 400mg - For mild arthritis symptoms. Persistent joint pain requires medical evaluation.",
            "arthritis": "Ibuprofen 400mg - For mild to moderate osteoarthritis symptoms.",
            "sports injury": "Ibuprofen 400mg + Rest & Ice - Follow RICE protocol.",
            "sprain": "Ibuprofen 400mg - Use ice therapy and compression bandage.",
            "strain": "Ibuprofen 400mg - Rest and gentle stretching recommended.",
            
            # Cold & Flu
            "cold": "Paracetamol 500mg for fever/pain + Pseudoephedrine for congestion + plenty of fluids.",
            "flu": "Paracetamol 500mg for fever/pain - Rest and hydration are essential.",
            "cough": "Dextromethorphan (DM) cough suppressant for dry cough - NOT for productive cough.",
            "productive cough": "Do NOT use suppressants - Cough is natural clearing mechanism. Use honey or lozenges.",
            "congestion": "Pseudoephedrine (nasal decongestant) - Reduces nasal congestion safely.",
            "runny nose": "Antihistamine like Cetirizine - For allergic rhinitis.",
            "sore throat": "Paracetamol 500mg + throat lozenges + salt water gargles.",
            "throat pain": "Throat lozenges with benzocaine - Numbs throat pain temporarily.",
            "hoarse voice": "Honey-based throat lozenges - Rest voice and stay hydrated.",
            
            # Allergies
            "allergies": "Antihistamine (Cetirizine 10mg or Loratadine 10mg) - Non-drowsy options available.",
            "hay fever": "Cetirizine 10mg - Take daily during allergy season for best effect.",
            "itchy eyes": "Antihistamine eye drops - Temporary relief for allergic conjunctivitis.",
            "sneezing": "Cetirizine or Loratadine - Daily antihistamine for seasonal sneezing.",
            "allergy rash": "Antihistamine like Cetirizine - For urticaria (hives) relief.",
            "hives": "Cetirizine 10mg or Loratadine 10mg - Apply cool compresses. Seek medical care if severe.",
            "itching": "For mild itching: hydrocortisone cream 1% - For systemic itching: antihistamine.",
            
            # Gastrointestinal
            "stomach upset": "Antacids (Calcium carbonate 500mg) - For occasional heartburn/indigestion.",
            "heartburn": "Antacids or H2 blocker (Ranitidine alternative: Famotidine) - Take 30 minutes before meals.",
            "indigestion": "Calcium carbonate antacid or Famotidine - Avoid triggering foods.",
            "acid reflux": "Ranitidine alternative (Famotidine) - H2 blockers work better than antacids for reflux.",
            "nausea": "Ginger supplements or dimenhydrinate (Dramamine) - Ginger is natural alternative.",
            "vomiting": "Oral rehydration salts - Critical to prevent dehydration. See doctor if persistent.",
            "constipation": "Fiber supplement (Psyllium) or stool softener - Increase water intake gradually.",
            "diarrhea": "Loperamide (Imodium) - Use only for short-term relief. Stay hydrated with electrolyte solutions.",
            "bloating": "Simethicone (Gas-X) - Helps reduce gas and bloating.",
            "gas": "Simethicone or Beano - Enzymes help digest complex carbohydrates.",
            
            # Skin Conditions
            "minor cuts": "Antiseptic wipes + antibiotic ointment (Neosporin) + bandage.",
            "sunburn": "Aloe vera gel - Cool compresses provide additional relief. Hydrate internally.",
            "dry skin": "Moisturizing lotion or cream - Use fragrance-free for sensitive skin.",
            "eczema": "Hydrocortisone cream 1% - For mild inflammation. Severe cases need prescription treatment.",
            "psoriasis": "Salicylic acid or tar-based creams - Target specific patches. See dermatologist if widespread.",
            "acne": "Benzoyl peroxide 2.5-5% or Salicylic acid 2% - Start low and increase gradually.",
            "athlete's foot": "Antifungal cream (Tolnaftate or Miconazole) - Apply twice daily for 2-3 weeks.",
            "fungal infection": "Antifungal cream - Continue treatment 1-2 weeks after symptoms resolve.",
            "rash": "Hydrocortisone cream 1% - If due to allergies, use antihistamine + cream.",
            "insect bite": "Hydrocortisone cream 1% + antihistamine - Avoid scratching.",
            
            # Ear, Nose, Throat
            "toothache": "Paracetamol 500mg or Ibuprofen 400mg - Temporary relief until dental appointment.",
            "dental pain": "Ibuprofen 400mg - See dentist urgently for persistent pain.",
            "ear pain": "Paracetamol 500mg - Ear infections require medical evaluation.",
            "ear infection": "Paracetamol for pain only - Antibiotics required by doctor.",
            "earwax": "Earwax softening drops - Gentle removal by doctor if excessive.",
            "tinnitus": "No OTC cure - See ENT specialist. Manage stress and avoid loud sounds.",
            
            # Mental Health & Sleep
            "insomnia": "Melatonin 1-5mg or Diphenhydramine - Try melatonin first; limiting before bed.",
            "sleep problems": "Melatonin or magnesium supplement - Establish consistent sleep schedule.",
            "anxiety": "Magnesium supplement - Some natural calming herbs available OTC.",
            "stress": "No specific OTC medication - Try relaxation techniques, exercise, meditation.",
            "mild depression": "St. John's Wort supplement (use caution with other medications) - Consult healthcare provider.",
            
            # Cold & Flu Prevention
            "cold prevention": "Vitamin C supplements or Zinc lozenges - Start at first symptom onset.",
            "flu prevention": "Annual flu shot - OTC options are limited; consult doctor about antivirals.",
            
            # Other Common Conditions
            "minor burns": "Cool with water first, then Aloe vera or antibiotic ointment.",
            "hemorrhoids": "Witch hazel or hydrocortisone cream - Increase fiber and water intake.",
            "swelling": "Ibuprofen 400mg - Reduces inflammation associated with swelling.",
            "inflammation": "Ibuprofen 400mg - NSAID for mild to moderate inflammation.",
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
            "abdominal pain": "stomach upset",
            "tummy ache": "stomach upset",
            "belly ache": "stomach upset",
            "allergy": "allergies",
            "skin irritation": "rash",
            "burn": "sunburn",
            "dental pain": "toothache",
            "ear ache": "ear pain",
            "sore ear": "ear pain",
            "throat infection": "sore throat",
            "cough and cold": "cold",
            "congested nose": "congestion",
            "blocked nose": "congestion",
            "stuffy nose": "congestion",
            "swollen joints": "joint pain",
            "achy joints": "joint pain",
            "body ache": "muscle pain",
            "general soreness": "muscle pain",
            "cramps": "menstrual cramps",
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
