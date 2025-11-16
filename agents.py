# agents.py
import random
from datetime import datetime

class DataCollectorAgent:
    def collect(self, user_input):
        return {
            "location": user_input.get("location", "Unknown"),
            "description": user_input.get("desc", ""),
            "photo": user_input.get("photo", False),
            "timestamp": datetime.now().isoformat()
        }

class AnalysisAgent:
    def analyze(self, data):
        threats = ["plastic pollution", "illegal dumping", "deforestation", "water contamination"]
        severity = random.choice(["Low", "Medium", "High"])
        threat_type = random.choice(threats)
        return {
            "threat": threat_type,
            "severity": severity,
            "risk_score": random.randint(30, 95),
            "recommendation": f"Alert local NGO and organize cleanup within 48 hours." if severity == "High" else "Monitor and report."
        }

class ResponseAgent:
    def respond(self, analysis):
        actions = [
            "SMS sent to local NGO",
            "Report filed with forest department",
            "Community cleanup event scheduled",
            "Alert broadcasted on village WhatsApp group"
        ]
        return random.sample(actions, k=2)