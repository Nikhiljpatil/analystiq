# AGENTS.md — Engineering Principles for AnalystIQ

All contributors and AI coding agents working on **AnalystIQ** must adhere to the following principles:

1. **Python performs calculations and transformations.**
   All data processing, statistical calculations, profiling, and transformations must be executed deterministically in Python.
2. **AI recommends and explains.**
   AI components are limited to suggesting next steps, surfacing insights, and explaining findings in plain language.
3. **User approves important operations.**
   Destructive, schema-changing, or significant data operations must require explicit user confirmation before execution.
4. **Original datasets must never be modified.**
   Raw input datasets are treated as immutable; transformations must operate on copies or derived outputs.
5. **All transformations must be validated.**
   Every data transformation must include validation checks to verify expected outcomes and catch anomalies.
6. **Keep UI and business logic separate.**
   Streamlit UI code (`app.py`, `pages/`) must remain decoupled from core domain logic inside `src/`.
7. **Use modular and reusable Python code.**
   Organize functionality cleanly across focused modules (`ingestion`, `profiling`, `cleaning`, `recommendations`, `validation`, `utils`).
8. **Write pytest tests for new functionality.**
   New core modules and behaviors must be accompanied by automated tests under `tests/`.
9. **Never execute arbitrary AI-generated Python code.**
   Do not use `eval`, `exec`, or dynamic execution of untrusted LLM-generated code.
10. **Never hardcode API keys.**
    Load credentials exclusively from environment variables or ignored secret configuration files.
11. **Never commit secrets or sensitive datasets.**
    Ensure `.env`, `.streamlit/secrets.toml`, credentials, and private data files remain excluded from version control.
12. **Do not introduce unrequested features.**
    Keep changes scoped strictly to the requested milestone and requirements.
