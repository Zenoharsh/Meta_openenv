# 🛡️ OpenEnv SOC Analyst Simulator

An autonomous Security Operations Center (SOC) Agent environment built for the Scaler Hackathon. This project simulates a live SIEM environment where an LLM-driven agent must analyze logs, investigate threats, and execute incident response actions in real-time.

![Hackathon Status](https://img.shields.io/badge/Status-Phase_2_Evaluating-brightgreen)
![Deployment](https://img.shields.io/badge/Deployed-Hugging_Face-blue)
![Framework](https://img.shields.io/badge/Framework-FastAPI%20%7C%20OpenEnv-orange)

## 🚀 Overview

This repository contains a fully containerized, multi-mode compliant OpenEnv architecture. The agent evaluates network traffic, manages false positives, and isolates compromised hosts to prevent lateral movement.

### Key Features
* **Autonomous Incident Response:** Agent pipeline (`inference.py`) equipped with short-term memory to prevent infinite loops and improve decision-making.
* **Continuous Mathematical Grading:** Instead of rigid pass/fail states, the environment uses a custom continuous linear decay function to evaluate the agent's efficiency and speed during multi-step kill chains.
* **Multi-Mode Deployment:** Compliant with Astral's `uv` package manager and structured with strict `[project.scripts]` entry points for seamless cloud evaluation.
* **Cloud-Ready FastAPI Server:** A lightweight `uvicorn` wrapper exposes `/step`, `/reset`, and `/health` endpoints for remote grader pinging.

## 📂 Project Structure

```text
.
├── server/
│   └── app.py            # FastAPI server exposing OpenEnv logic
├── data/
│   └── mock_bots.json    # SIEM log generation data
├── env.py                # Core SOC Environment state machine
├── inference.py          # Agent execution script with strict formatting
├── models.py             # Pydantic data models for actions/observations
├── tasks.py              # Grading logic (Continuous Decay & Thresholds)
├── openenv.yaml          # OpenEnv configuration
├── Dockerfile            # Container configuration exposing Port 7860
├── pyproject.toml        # uv package configuration & entry points
└── uv.lock               # Dependency lockfile
```

## 🛠️ Tasks Evaluated

1. **Task 1: High-Confidence Threat Triage (Easy)**
   * **Objective:** Identify and block a glaringly obvious malicious IP without disrupting normal traffic.
2. **Task 2: The False Positive Trap (Medium)**
   * **Objective:** Recognize a scheduled backup server transfer and dismiss the alert without causing a self-inflicted business outage.
3. **Task 3: Multi-Step Kill Chain (Hard)**
   * **Objective:** Detect lateral malware movement and isolate the compromised host. 
   * **Grading:** Uses a linear decay function calculating efficiency based on the number of steps taken before isolation.

## ⚙️ Local Setup & Installation

This project uses `uv` for lightning-fast dependency management.

1. **Clone the repository:**
   ```bash
   git clone https://github.com/Zenoharsh/Meta_openenv.git
   cd Meta_openenv
   ```

2. **Install dependencies using uv:**
   ```bash
   pip install uv
   uv sync
   ```

3. **Run the API Server locally:**
   ```bash
   uv run server
   ```
   *The server will start on `http://0.0.0.0:7860`.*

## 🧠 Running the Agent

To execute the autonomous agent pipeline across all three tasks:
```bash
export OPENAI_API_KEY="your-api-key"
python inference.py
```

## ☁️ Cloud Deployment (Hugging Face)

This architecture is designed for immediate deployment to Hugging Face Spaces via Docker. 
1. Create a Blank Docker Space.
2. Push this repository to the Space.
3. Hugging Face will automatically read the `Dockerfile`, install the `uv.lock` dependencies, and spin up the FastAPI server on port `7860`.

## 📜 Evaluation

To validate the deployment against OpenEnv standards:
```bash
./validate-submission.sh https://zenoharsh01-openenv.hf.space .
```

---
*Built for the Scaler OpenEnv Hackathon — April 2026*
