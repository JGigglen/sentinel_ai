import sys
from pathlib import Path

# --- S-TIER ROOT SEEKER ---
BASE_DIR = Path(__file__).resolve().parent.parent.parent
if str(BASE_DIR) not in sys.path:
    sys.path.insert(0, str(BASE_DIR))
# --------------------------

from google import genai
from src.core.config import ensure_config

class SentinelReframer:
    def __init__(self):
        """Initializes the Brain using 2026 standard models."""
        api_key = ensure_config()
        self.key = api_key if isinstance(api_key, str) else api_key.get("API_KEY")
        
        if not self.key:
            raise ValueError("API_KEY missing from .env")
            
        # Initialize client on the stable v1 production track
        self.client = genai.Client(api_key=self.key, http_options={'api_version': 'v1'})
        
        
        self.active_model = "REQUIRED_MODEL_NOT_SET"

    def analyze_threat(self, ticket_data):
        """Performs heuristic audit using Gemini 2.5 Flash."""
        prompt = (
            f"AUDIT LOG: {ticket_data}\n\n"
            f"As a Security Watchdog, analyze this for supply chain risk. "
            f"Format exactly: THREAT: [one sentence] | ACTION: [one sentence]"
        )
        
        try:
            response = self.client.models.generate_content(
                model=self.active_model, 
                contents=prompt
            )
            return response.text.strip()
        except Exception as e:
            # Fallback for new accounts that might have Gemini 2.0 instead
            if "404" in str(e):
                try:
                    return self.client.models.generate_content(
                        model="gemini-2.0-flash", 
                        contents=prompt
                    ).text.strip()
                except:
                    return f"2026 API Handshake Failed: {e}"
            return f"Brain Error: {e}"

if __name__ == "__main__":
    print(f"📡 WAKING UP SENTINEL BRAIN (Target: {SentinelReframer().active_model})...")
    try:
        reframer = SentinelReframer()
        sample = {"vendor": "Unknown", "notes": "Requesting admin access to core repo via SSH."}
        print(f"[SCANNING TEST TICKET]...")
        result = reframer.analyze_threat(sample)
        print(f"\nRESULT: {result}")
    except Exception as e:
        print(f"❌ STARTUP ERROR: {e}")