# reframer.py
import os
import json
from google import genai
from dotenv import load_dotenv

load_dotenv()

class SentinelReframer:
    def __init__(self):
        # The new SDK automatically looks for GEMINI_API_KEY in .env
        self.client = genai.Client(api_key=os.getenv("GOOGLE_API_KEY"))

    def get_hygiene_report(self, clean_data, score):
        prompt = f"""
        ACT AS: Decision Hygiene Engine. 
        INPUT: {json.dumps(clean_data)}
        SCORE: {score}
        TASK: Return ONLY a JSON object. No prose. No advice.
        SCHEMA: {{
            "risk_factor": "string",
            "counterfactual": "string",
            "hygiene_impact": "float"
        }}
        """
        try:
            # Updated call for gemini-2.5-flash
            response = self.client.models.generate_content(
                model='gemini-2.5-flash', 
                contents=prompt
            )
            return json.loads(response.text)
        except Exception as e:
            return {"error": f"Reframing failed: {str(e)}"}