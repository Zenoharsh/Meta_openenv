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
