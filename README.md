# AnalystIQ

**Your AI Data Analyst Copilot**

> **Development Status:** Milestone 0 — Project Setup

## Overview

AnalystIQ is a modular, Python-based data analysis copilot built with Streamlit. It separates UI presentation from deterministic Python data logic while keeping the user in control of data transformations.

## Tech Stack

- Python 3.11+
- Streamlit
- Pandas
- NumPy
- Plotly
- Openpyxl
- Pytest

## Project Structure

```text
analystiq/
├── .streamlit/          # Streamlit configuration (secrets excluded from Git)
├── docs/                # Project documentation
├── pages/               # Multi-page Streamlit views
├── sample_data/         # Non-sensitive sample datasets
├── src/                 # Core application packages (decoupled from UI)
│   ├── ingestion/       # Data loading modules
│   ├── profiling/       # Dataset profiling modules
│   ├── cleaning/        # Data cleaning modules
│   ├── recommendations/ # Recommendation logic
│   ├── validation/      # Transformation validation logic
│   └── utils/           # Shared utilities
├── tests/               # Pytest test suite
├── AGENTS.md            # Engineering principles
├── app.py               # Streamlit application entry point
├── requirements.txt     # Core dependencies
└── requirements-lock.txt# Pinned environment dependencies
```

## Setup

1. Create and activate a virtual environment:

   ```powershell
   python -m venv .venv
   .\.venv\Scripts\Activate.ps1
   ```

2. Install dependencies:

   ```powershell
   pip install -r requirements.txt
   ```

3. Run the Streamlit application:

   ```powershell
   streamlit run app.py
   ```
