import sys
import json
import os
from pathlib import Path

# --- S-TIER ROOT SEEKER ---
# This ensures the script can find 'src.core' no matter where it is run from.
BASE_DIR = Path(__file__).resolve().parent.parent.parent
if str(BASE_DIR) not in sys.path:
    sys.path.insert(0, str(BASE_DIR))
# --------------------------

from src.core.hygiene import DecisionHygiene

# Define the Vault location
VAULT_DIR = BASE_DIR / "clearframe" / "tickets" / "vault"

def show_vault_summary():
    """Reads all archived tickets and prints a professional summary table."""
    hygiene = DecisionHygiene()
    
    print("\n" + "═"*75)
    print("   SENTINEL-AI : ARCHIVAL VAULT REPORT")
    print(f"   Total Records Found in: {VAULT_DIR}")
    print("═"*75)
    print(f"{'TICKET ID':<15} | {'VENDOR':<15} | {'RISK':<8} | {'TIMESTAMP'}")
    print("─"*75)

    # 1. Check if the vault directory even exists
    if not VAULT_DIR.exists():
        print(" [!] Vault directory not found. Process some tickets first!")
        return

    # 2. Get all JSON files in the vault
    files = list(VAULT_DIR.glob("*.json"))
    
    if not files:
        print(" [!] The Vault is currently empty.")
        return

    # 3. Process each file
    for file_path in files:
        try:
            with open(file_path, 'r') as f:
                data = json.load(f)
                
                # Calculate risk
                risk = hygiene.calculate_risk(data)
                
                # Visual Risk Marker
                if risk >= 0.7:
                    risk_label = f"!! {risk}"
                else:
                    risk_label = f"   {risk}"
                
                # Clean up data for display
                tid = str(data.get('ticket_id', 'Unknown'))[:15]
                vnd = str(data.get('vendor', 'Unknown'))[:15]
                # Extract just the time (HH:MM:SS) from the ISO timestamp
                raw_ts = data.get('timestamp', '00:00:00')
                ts = raw_ts[11:19] if len(raw_ts) > 19 else "Manual"

                print(f"{tid:<15} | {vnd:<15} | {risk_label:<8} | {ts}")

        except Exception as e:
            print(f" [!] Error reading {file_path.name}: {e}")

    print("═"*75 + "\n")

if __name__ == "__main__":
    show_vault_summary()