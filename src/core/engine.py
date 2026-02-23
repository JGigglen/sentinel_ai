import os
import winsound
from plyer import notification

class SentinelUI:
    def __init__(self):
        self.version = "1.0.3"

    def banner(self):
        print("\n" + "="*50)
        print("   SENTINEL-AI : DECISION HYGIENE WATCHDOG")
        print(f"   Status: ACTIVE | Mode: VIGILANT | v{self.version}")
        print("="*50 + "\n")

    def play_alert(self):
        """Triggers a physical siren sound for high-risk breaches."""
        # Frequency (Hz), Duration (ms)
        winsound.Beep(1000, 200)
        winsound.Beep(1500, 200)
        winsound.Beep(2000, 400)

    def notify(self, title, message, high_risk=False):
        """Safe-guarded notification with optional sound alert."""
        if high_risk:
            self.play_alert()
            
        try:
            limit = 240
            safe_message = (message[:limit] + '...') if len(message) > limit else message
            
            notification.notify(
                title=f"🚨 {title}",
                message=safe_message,
                app_name="Sentinel-AI",
                timeout=10
            )
        except Exception:
            pass