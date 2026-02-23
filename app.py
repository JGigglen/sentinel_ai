import sys
import time
import json
from pathlib import Path

# --- S-TIER ROOT SEEKER ---
BASE_DIR = Path(__file__).resolve().parent
if str(BASE_DIR) not in sys.path:
    sys.path.insert(0, str(BASE_DIR))
# --------------------------

from src.core.config import ensure_config
from src.core.engine import SentinelUI
from src.core.logger import SentinelLogger
from src.core.hygiene import DecisionHygiene
from src.core.reframer import SentinelReframer

# Initialize Modules
ui = SentinelUI()
logger = SentinelLogger()
hygiene = DecisionHygiene()

# Folder Setup
INCOMING_DIR = BASE_DIR / "clearframe" / "tickets" / "incoming"
VAULT_DIR = BASE_DIR / "clearframe" / "tickets" / "vault"

def run_watchdog():
    ensure_config()
    ui.banner()
    
    logger.log("STARTUP", "Initializing Gemini 2.5 Flash Brain...", "SYSTEM")
    try:
        brain = SentinelReframer()
        logger.log("READY", "Neural handshake complete.", "SYSTEM")
    except Exception as e:
        logger.log("ERROR", f"Brain failure: {e}", "SYSTEM")
        return

    # Ensure directories exist before starting
    INCOMING_DIR.mkdir(parents=True, exist_ok=True)
    VAULT_DIR.mkdir(parents=True, exist_ok=True)

    logger.log("VIGILANT", "Monitoring filesystem...", "SYSTEM")

    try:
        while True:
            # S-TIER: Create a snapshot of the directory to avoid race conditions
            files = list(INCOMING_DIR.glob("*.json"))

            for file_path in files:
                # Basic checks
                if not file_path.exists() or file_path.stat().st_size == 0:
                    continue
                
                try:
                    # 1. READ into memory
                    with open(file_path, 'r') as f:
                        raw_data = json.load(f)
                    
                    # 2. ATOMIC MOVE: Relocate to vault immediately to clear the radar
                    ticket_id = raw_data.get('ticket_id', 'unknown')
                    target_path = VAULT_DIR / f"{ticket_id}_done.json"
                    file_path.replace(target_path)
                    
                    # 3. ANALYSIS phase (Using data now safely in memory)
                    logger.log("DETECT", f"Processing {target_path.name}", "RADAR")
                    clean_data = hygiene.clean_ticket(raw_data)
                    risk_score = hygiene.calculate_risk(clean_data)
                    
                    # 4. BRAIN phase
                    if risk_score >= 0.4:
                        logger.log("SCAN", f"High Risk ({risk_score}) detected.", "RADAR")
                        analysis = brain.analyze_threat(clean_data)
                        
                        # Display results
                        ui.notify("BREACH DETECTED", analysis, high_risk=True)
                        logger.log("ALERT", analysis, "BREACH")
                        
                        # Optional: Re-save the file with the AI audit attached
                        clean_data["ai_audit"] = analysis
                        with open(target_path, 'w') as f:
                            json.dump(clean_data, f, indent=4)
                    else:
                        logger.log("PASS", f"Ticket {ticket_id} verified safe.", "HYGIENE")

                except (json.JSONDecodeError, PermissionError):
                    # File might be locked by another process, skip for now
                    continue 
                except Exception as e:
                    logger.log("ERROR", f"Process failure: {e}", "SYSTEM")

            time.sleep(2) # Heartbeat
            
    except KeyboardInterrupt:
        logger.log("SHUTDOWN", "Watchdog offline.", "SYSTEM")

if __name__ == "__main__":
    run_watchdog()