import os
from pathlib import Path
from dotenv import load_dotenv, set_key

BASE_DIR = Path(__file__).parent.parent.parent
ENV_PATH = BASE_DIR / ".env"

def ensure_config():
    """Checks for API key; prompts user if missing."""
    load_dotenv(ENV_PATH)
    api_key = os.getenv("GOOGLE_API_KEY")

    if not api_key:
        print("\n" + "="*40)
        print("   SENTINEL-AI: FIRST-TIME SETUP")
        print("="*40)
        new_key = input("\nEnter your Google API Key: ").strip()
        
        if new_key:
            # Physically write it to the .env file
            set_key(str(ENV_PATH), "GOOGLE_API_KEY", new_key)
            print("✅ Key saved to secure vault.")
            return new_key
        else:
            print("❌ Error: Key cannot be empty.")
            exit()
    
    return api_key

if __name__ == "__main__":
    # Test the utility
    key = ensure_config()
    print(f"System Ready with Key: {key[:4]}****")