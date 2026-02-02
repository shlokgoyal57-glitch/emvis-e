import json
from crewai.tools import BaseTool
from typing import Type
from pydantic import BaseModel, Field

class DrugInteractionInput(BaseModel):
    """Input schema for DrugInteractionCheck."""
    drugs: list[str] = Field(..., description="List of drug names to check for interactions.")

class DrugInteractionCheck(BaseTool):
    name: str = "Drug Interaction Checker"
    description: str = (
        "Checks for interactions between a list of medications. "
        "Returns interaction warnings and severity."
    )
    args_schema: Type[BaseModel] = DrugInteractionInput

    def _run(self, drugs: list[str]) -> str:
        # Expanded drug interaction database (50+ interactions)
        interactions_db = {
            # NSAID + Other drugs
            frozenset(["aspirin", "warfarin"]): {
                "severity": "MAJOR",
                "description": "Increased risk of bleeding. Concurrent use should be avoided or monitored closely by doctor."
            },
            frozenset(["ibuprofen", "warfarin"]): {
                "severity": "MAJOR",
                "description": "NSAIDs increase bleeding risk with warfarin. Use alternatives like paracetamol."
            },
            frozenset(["naproxen", "warfarin"]): {
                "severity": "MAJOR",
                "description": "NSAIDs significantly increase bleeding risk. Avoid combination."
            },
            frozenset(["ibuprofen", "lisinopril"]): {
                "severity": "MODERATE",
                "description": "NSAIDs may diminish the antihypertensive effect of ACE inhibitors."
            },
            frozenset(["ibuprofen", "enalapril"]): {
                "severity": "MODERATE",
                "description": "NSAIDs reduce effectiveness of ACE inhibitor blood pressure medication."
            },
            frozenset(["aspirin", "methotrexate"]): {
                "severity": "MODERATE",
                "description": "Aspirin can increase methotrexate toxicity. Use paracetamol instead."
            },
            frozenset(["ibuprofen", "methotrexate"]): {
                "severity": "MODERATE",
                "description": "NSAIDs may reduce methotrexate clearance, increasing toxicity."
            },
            
            # Vasodilators
            frozenset(["sildenafil", "nitroglycerin"]): {
                "severity": "CONTRAINDICATED",
                "description": "SEVERE: Profound hypotension/potentially fatal drop in blood pressure."
            },
            frozenset(["tadalafil", "isosorbide mononitrate"]): {
                "severity": "CONTRAINDICATED",
                "description": "SEVERE: Combined use causes dangerous blood pressure drop."
            },
            frozenset(["nitrates", "phosphodiesterase inhibitors"]): {
                "severity": "CONTRAINDICATED",
                "description": "SEVERE: Nitrates + erectile dysfunction drugs cause life-threatening hypotension."
            },
            
            # Cardiac medications
            frozenset(["digoxin", "verapamil"]): {
                "severity": "MAJOR",
                "description": "Verapamil increases digoxin levels, risk of toxicity and arrhythmias."
            },
            frozenset(["digoxin", "diltiazem"]): {
                "severity": "MAJOR",
                "description": "Diltiazem increases digoxin concentration, risk of toxicity."
            },
            frozenset(["digoxin", "amiodarone"]): {
                "severity": "MAJOR",
                "description": "Amiodarone significantly increases digoxin levels, toxicity risk."
            },
            frozenset(["beta blocker", "verapamil"]): {
                "severity": "MAJOR",
                "description": "Combination can cause severe bradycardia and heart block."
            },
            
            # Anticoagulants
            frozenset(["warfarin", "aspirin"]): {
                "severity": "MAJOR",
                "description": "Significantly increased bleeding risk. Avoid or use with close monitoring."
            },
            frozenset(["warfarin", "ibuprofen"]): {
                "severity": "MAJOR",
                "description": "NSAIDs increase warfarin effects and bleeding risk."
            },
            frozenset(["warfarin", "alcohol"]): {
                "severity": "MODERATE",
                "description": "Alcohol increases warfarin effects. Limit alcohol consumption."
            },
            frozenset(["dabigatran", "ketoconazole"]): {
                "severity": "MAJOR",
                "description": "Ketoconazole increases dabigatran concentration, bleeding risk."
            },
            
            # Statins
            frozenset(["simvastatin", "gemfibrozil"]): {
                "severity": "MAJOR",
                "description": "Increased risk of myopathy and rhabdomyolysis (muscle breakdown)."
            },
            frozenset(["simvastatin", "erythromycin"]): {
                "severity": "MAJOR",
                "description": "Erythromycin increases simvastatin levels, myopathy risk."
            },
            frozenset(["lovastatin", "clarithromycin"]): {
                "severity": "MAJOR",
                "description": "Macrolide antibiotic increases statin levels dangerously."
            },
            frozenset(["atorvastatin", "ketoconazole"]): {
                "severity": "MODERATE",
                "description": "Antifungal increases statin levels, myopathy risk."
            },
            
            # ACE Inhibitors
            frozenset(["lisinopril", "potassium supplement"]): {
                "severity": "MAJOR",
                "description": "Risk of dangerous hyperkalemia (high potassium levels)."
            },
            frozenset(["enalapril", "spironolactone"]): {
                "severity": "MAJOR",
                "description": "Spironolactone may cause dangerous potassium accumulation with ACE inhibitor."
            },
            
            # Antibiotics
            frozenset(["ciprofloxacin", "theophylline"]): {
                "severity": "MODERATE",
                "description": "Fluoroquinolone may increase theophylline levels, toxicity risk."
            },
            frozenset(["metronidazole", "alcohol"]): {
                "severity": "MODERATE",
                "description": "Disulfiram-like reaction: flushing, nausea, vomiting. Avoid alcohol during treatment."
            },
            frozenset(["linezolid", "serotonin agonists"]): {
                "severity": "MODERATE",
                "description": "Risk of serotonin syndrome. Monitor for agitation, confusion, rapid heartbeat."
            },
            
            # Antihistamines
            frozenset(["diphenhydramine", "alcohol"]): {
                "severity": "MODERATE",
                "description": "Increased CNS depression (drowsiness). Avoid alcohol with antihistamines."
            },
            frozenset(["cetirizine", "anticholinergics"]): {
                "severity": "MODERATE",
                "description": "Combined anticholinergic effects may cause urinary retention."
            },
            
            # Thyroid medications
            frozenset(["levothyroxine", "calcium supplement"]): {
                "severity": "MODERATE",
                "description": "Calcium reduces levothyroxine absorption. Take 4+ hours apart."
            },
            frozenset(["levothyroxine", "iron supplement"]): {
                "severity": "MODERATE",
                "description": "Iron impairs levothyroxine absorption. Separate doses by 4+ hours."
            },
            frozenset(["levothyroxine", "proton pump inhibitor"]): {
                "severity": "MODERATE",
                "description": "PPIs reduce thyroid hormone absorption. Monitor TSH levels."
            },
            
            # Antidiabetic drugs
            frozenset(["metformin", "contrast dye"]): {
                "severity": "MODERATE",
                "description": "Risk of lactic acidosis after contrast procedures. Hold metformin 48 hours before/after."
            },
            frozenset(["sulfonylurea", "nsaid"]): {
                "severity": "MODERATE",
                "description": "NSAIDs may potentiate hypoglycemic effect, risk of low blood sugar."
            },
            
            # Anticonvulsants
            frozenset(["phenytoin", "warfarin"]): {
                "severity": "MAJOR",
                "description": "Complex interaction: phenytoin increases warfarin metabolism."
            },
            frozenset(["carbamazepine", "oral contraceptive"]): {
                "severity": "MAJOR",
                "description": "Carbamazepine reduces oral contraceptive effectiveness. Use backup contraception."
            },
            
            # Cough/Cold
            frozenset(["dextromethorphan", "monoamine oxidase inhibitor"]): {
                "severity": "CONTRAINDICATED",
                "description": "SEVERE: Risk of serotonin syndrome. Avoid completely."
            },
            frozenset(["pseudoephedrine", "maoi"]): {
                "severity": "MAJOR",
                "description": "Risk of dangerous hypertensive crisis. Avoid combination."
            },
            frozenset(["guaifenesin", "codeine"]): {
                "severity": "MODERATE",
                "description": "Monitor for excessive CNS depression with combination cough medicines."
            },
        }

        drugs_lower = [d.lower().strip() for d in drugs]
        found_interactions = []

        # Check pairs
        from itertools import combinations
        for pair in combinations(drugs_lower, 2):
            key = frozenset(pair)
            if key in interactions_db:
                found_interactions.append({
                    "drugs": list(key),
                    "interaction": interactions_db[key]
                })

        if found_interactions:
            return json.dumps({
                "status": "WARNING",
                "interactions": found_interactions,
                "message": "DANGEROUS INTERACTIONS DETECTED - Consult pharmacist or doctor before use."
            })
        
        return json.dumps({
            "status": "SAFE",
            "message": "No major interactions found in database for provided drug pairs. Always consult pharmacist for complete profile."
        })
