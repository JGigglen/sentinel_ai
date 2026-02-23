import json
from datetime import datetime

class DecisionHygiene:
    """The parent engine: Cleans and validates decision data."""
    
    @staticmethod
    def clean_ticket(raw_data):
        # Remove 'noise' - strip whitespace, normalize keys, add trace_id
        clean_data = {k.lower().strip(): v for k, v in raw_data.items()}
        clean_data["hygiene_timestamp"] = datetime.now().isoformat()
        
        # Ensure critical fields exist for the Radar
        if "compliance_status" not in clean_data:
            clean_data["compliance_status"] = "unknown"
            
        return clean_data