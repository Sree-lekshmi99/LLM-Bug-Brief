# Bug Brief 🐞📝

Bug Brief is a command-line tool that uses an LLM (OpenAI) to convert raw bug reports into useful developer artifacts.

It helps you:
- summarize bug reports
- extract structured data (steps, expected vs actual, environment)
- rewrite issues into clean GitHub issue templates
- suggest triage labels and priority

This project is designed as a **learning project** for:
- LLM application development
- prompt engineering
- structured output extraction
- CLI-based AI tools

---

## Features

- 📄 Read bug reports from plain text files
- 🧠 Multiple modes:
  - `summarize`
  - `extract` (JSON)
  - `rewrite`
  - `labels` (JSON)
- 🧾 Strict JSON output for machine-readable modes
- 🔐 API key handled securely via environment variables

---

## Project Structure

bug-brief/
├── bug-brief.py # CLI application
├── prompts.py # Prompt templates (core logic)
├── data/
│ └── issues/ # Sample bug reports
├── runs/ # (optional) saved outputs
├── .gitignore
├── .env.example
└── README.md

yaml
Copy code

---

## Setup (Windows PowerShell)

### 1. Create virtual environment
```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
2. Install dependencies
powershell
Copy code
pip install typer python-dotenv openai
3. Set API key
Create a .env file in the project root:

ini
Copy code
OPENAI_API_KEY=your_api_key_here
⚠️ Do NOT commit .env to GitHub.

Usage
Summarize a bug report
powershell
Copy code
python bug-brief.py summarize data\issues\sample1.txt
Extract structured JSON
powershell
Copy code
python bug-brief.py extract data\issues\sample1.txt
Rewrite as GitHub issue
powershell
Copy code
python bug-brief.py rewrite data\issues\sample1.txt
Suggest labels and priority
powershell
Copy code
python bug-brief.py labels data\issues\sample1.txt
Sample Inputs
The data/issues/ folder contains different types of bug reports:

clear reports

vague reports

logs-heavy reports

UI issues

feature requests

These are used to test prompt robustness and extraction accuracy.

Learning Goals
This project demonstrates:

prompt design for different tasks

system vs user prompts

handling hallucinations

structured JSON extraction

CLI-based AI workflows

Future Improvements
Auto-repair invalid JSON outputs

Save outputs to runs/ for evaluation

Add basic validation (e.g., environment consistency)

Add RAG with historical issues or documentation
