import json
import uuid
from datetime import datetime

class DecisionHygiene:
    def __init__(self):
        # We're adding "Social Engineering" triggers here
        self.red_flags = [
            "breach", "unauthorized", "malformed", "critical", 
            "decryption", "keys", "bypass", "admin", "kernel", "password"
        ]

    def clean_ticket(self, data):
        """Basic data cleaning."""
        return {
            "ticket_id": data.get("ticket_id", "000"),
            "vendor": data.get("vendor", "Unknown"),
            "notes": data.get("notes", "").lower(),
            "status": data.get("compliance_status", "unknown").lower()
        }

    def calculate_risk(self, clean_data):
        score = 0.0
        
        # 1. Check Status
        if clean_data["status"] == "breach":
            score += 0.5
        
        # 2. Check for Social Engineering & Technical Red Flags
        # If the notes contain "keys" or "decryption", we spike the score
        for flag in self.red_flags:
            if flag in clean_data["notes"]:
                score += 0.4 # Higher weight for these dangerous words
        
        # 3. Cap the score at 1.0
        return min(score, 1.0)