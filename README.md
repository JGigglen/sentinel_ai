# Sentinel-AI: Supply Chain Watchdog 🛡️

An autonomous AI-driven security engine built to detect, audit, and archive supply chain breaches in real-time.

## 🚀 The Mission
Sentinel-AI was developed to provide "Decision Hygiene" for enterprise supply chains. It bridges the gap between raw technical logs and actionable AI-driven security audits.

## 🛠️ Technical Architecture
* **Atomic Watchdog:** High-speed filesystem monitoring using `pathlib` and `snapshot` logic to prevent race conditions during file ingestion.
* **Deterministic Hygiene:** A heuristic scoring engine that filters noise and identifies high-risk keywords (Social Engineering, Kernel Bypass, etc.).
* **Neural Reframing:** Integration with **Gemini 2.5 Flash** to transform raw breach data into tactical executive summaries.
* **Real-Time Alerts:** Windows notification engine with audible "Breach Sirens" and automated vaulting logic.



## 🔒 Security & Proprietary Logic
To maintain **Operational Security (OpSec)**, this repository is configured for demonstration purposes:
* **Environment Isolation:** API keys and sensitive configurations are managed via local `.env` (excluded from VCS).
* **Model Masking:** The AI model ID is abstracted via environment variables to protect proprietary logic.
* **Local Execution:** The system is designed to run as a standalone `.exe` using PyInstaller.

## 📂 Project Structure
* `src/core/hygiene.py`: The deterministic risk-scoring engine.
* `src/core/reframer.py`: The AI prompt engineering and Gemini integration.
* `src/core/replayer.py`: The archival reporting dashboard.
* `app.py`: The primary watchdog orchestrator.