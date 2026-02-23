class SentinelRadar:
    def __init__(self, threshold=1.0):
        self.threshold = threshold

    def score_risk(self, data):
        """Deterministic risk scoring (1.0 = Critical)."""
        score = 0.0
        
        # Rule 1: Breach status
        if data.get("compliance_status") == "breach":
            score += 1.0
            
        # Rule 2: High-risk vendor flag
        if "unauthorized" in str(data.get("vendor", "")).lower():
            score += 0.5
            
        return min(score, 1.0)