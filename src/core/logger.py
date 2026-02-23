import datetime

class SentinelLogger:
    @staticmethod
    def log(status, message, category="SYSTEM"):
        """Formats logs with high scannability."""
        timestamp = datetime.datetime.now().strftime("%H:%M:%S")
        
        # Color-ish coding via prefixes
        prefixes = {
            "SYSTEM": "⚙️ [SYS]",
            "RADAR":  "📡 [RAD]",
            "HYGIENE":"🧼 [HYG]",
            "BREACH": "🚨 [!!!]"
        }
        
        prefix = prefixes.get(category, "🔹")
        print(f"[{timestamp}] {prefix} {status.ljust(8)} | {message}")

if __name__ == "__main__":
    # Test the logger
    logger = SentinelLogger()
    logger.log("STARTUP", "Initializing watch-loop...", "SYSTEM")
    logger.log("SCAN", "clearframe/tickets/incoming is empty", "RADAR")
    logger.log("ALERT", "High-risk dependency found in TCK-8822", "BREACH")