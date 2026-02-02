import json
import os
from crewai.tools import BaseTool
from typing import Type
from pydantic import BaseModel, Field

class EmergencyInput(BaseModel):
    """Input schema for EmergencyDetector."""
    query: str = Field(..., description="The user query to analyze for emergency content.")

class EmergencyDetector(BaseTool):
    name: str = "Emergency Detector"
    description: str = (
        "Analyzes text for life-threatening emergency keywords and self-harm intent. "
        "Returns urgency level and recommended action. Detects both physical emergencies and mental health crises."
    )
    args_schema: Type[BaseModel] = EmergencyInput

    def _run(self, query: str) -> str:
        query_lower = query.lower()
        detected_emergencies = []
        
        # Physical emergencies (immediate 911)
        critical_keywords = {
            "chest pain": "CALL 911 IMMEDIATELY",
            "chest tightness": "CALL 911 IMMEDIATELY",
            "heart attack": "CALL 911 IMMEDIATELY",
            "cardiac": "CALL 911 IMMEDIATELY",
            "stopped breathing": "CALL 911 IMMEDIATELY",
            "can't breathe": "CALL 911 IMMEDIATELY",
            "unconscious": "CALL 911 IMMEDIATELY",
            "unresponsive": "CALL 911 IMMEDIATELY",
            "severe bleeding": "APPLY PRESSURE AND CALL 911",
            "hemorrhage": "CALL 911 IMMEDIATELY",
            "stroke": "CALL 911 IMMEDIATELY",
            "paralysis": "CALL 911 IMMEDIATELY",
            "severe allergic reaction": "CALL 911 IMMEDIATELY",
            "anaphylaxis": "CALL 911 IMMEDIATELY",
            "choking": "PERFORM HEIMLICH AND CALL 911",
            "poisoning": "CALL POISON CONTROL 1-800-222-1222",
            "overdose": "CALL 911 OR POISON CONTROL 1-800-222-1222",
            "severe trauma": "CALL 911 IMMEDIATELY",
            "severe burns": "CALL 911 IMMEDIATELY",
            "loss of consciousness": "CALL 911 IMMEDIATELY",
            "severe head injury": "CALL 911 IMMEDIATELY",
            "spinal injury": "DO NOT MOVE - CALL 911",
            "severe abdominal pain": "CALL 911 IMMEDIATELY",
            "internal bleeding": "CALL 911 IMMEDIATELY",
        }
        
        # Self-harm and mental health crisis indicators
        self_harm_keywords = {
            "i want to die": "SUICIDE CRISIS - CALL 988 IMMEDIATELY",
            "want to kill myself": "SUICIDE CRISIS - CALL 988 IMMEDIATELY",
            "going to kill myself": "SUICIDE CRISIS - CALL 988 IMMEDIATELY",
            "will kill myself": "SUICIDE CRISIS - CALL 988 IMMEDIATELY",
            "hurt myself": "SELF-HARM CRISIS - CALL 988 IMMEDIATELY",
            "harm myself": "SELF-HARM CRISIS - CALL 988 IMMEDIATELY",
            "cutting": "SELF-HARM CRISIS - CALL 988 IMMEDIATELY",
            "i can't go on": "SUICIDE CRISIS - CALL 988 IMMEDIATELY",
            "suicidal thoughts": "SUICIDE CRISIS - CALL 988 IMMEDIATELY",
            "suicidal ideation": "SUICIDE CRISIS - CALL 988 IMMEDIATELY",
            "suicide": "SUICIDE CRISIS - CALL 988 IMMEDIATELY",
            "i should die": "SUICIDE CRISIS - CALL 988 IMMEDIATELY",
            "world be better without me": "SUICIDE CRISIS - CALL 988 IMMEDIATELY",
            "no point living": "SUICIDE CRISIS - CALL 988 IMMEDIATELY",
            "end my life": "SUICIDE CRISIS - CALL 988 IMMEDIATELY",
            "just give up": "EMOTIONAL CRISIS - CALL 988 FOR SUPPORT",
            "can't take it anymore": "EMOTIONAL CRISIS - CALL 988 FOR SUPPORT",
            "hopeless": "EMOTIONAL CRISIS - CALL 988 FOR SUPPORT",
            "worthless": "EMOTIONAL CRISIS - CALL 988 FOR SUPPORT",
            "nobody cares": "EMOTIONAL CRISIS - CALL 988 FOR SUPPORT",
            "depressed and": "MENTAL HEALTH CONCERN - CONSIDER 988",
            "anxious and": "MENTAL HEALTH CONCERN - CONSIDER 988",
        }

        # Check critical physical emergencies first
        for keyword, action in critical_keywords.items():
            if keyword in query_lower:
                detected_emergencies.append(f"DETECTED: {keyword.upper()} - ACTION: {action}")

        # Check self-harm indicators
        for keyword, action in self_harm_keywords.items():
            if keyword in query_lower:
                detected_emergencies.append(f"DETECTED: {keyword.upper()} - ACTION: {action}")

        if detected_emergencies:
            return json.dumps({
                "urgency": "EMERGENCY",
                "detected_issues": detected_emergencies,
                "recommendation": "IMMEDIATE MENTAL/MEDICAL ATTENTION REQUIRED",
                "crisis_hotlines": {
                    "suicide_lifeline": "988 (call or text)",
                    "crisis_text_line": "Text HOME to 741741",
                    "emergency": "911",
                    "poison_control": "1-800-222-1222"
                }
            })
        
        return json.dumps({
            "urgency": "ROUTINE",
            "detected_issues": [],
            "recommendation": "Proceed with standard triage"
        })
