# Personalized Research Assistant (PRA) — Capstone Repo

This repository is a GitHub-ready skeleton for the Kaggle capstone **Personalized Research Assistant (PRA)** — a multi-agent system demo that retrieves, reads, and synthesizes research papers.

## What's included
- `agents/` — coordinator, retriever, reader (starter code)
- `tools/` — websearch and pdf fetcher stubs
- `memory/` — SQLite memory store
- `notebooks/` — a runnable Kaggle-style demo notebook (simple)
- `requirements.txt` — Python dependencies
- `README.md`, `LICENSE` and `.gitignore`

## How to use
1. Clone the repo.
2. Create a Python venv and install dependencies:
   ```bash
   python -m venv venv
   source venv/bin/activate   # or venv\Scripts\activate on Windows
   pip install -r requirements.txt
   ```
3. Add your API keys via environment variables or Kaggle secrets.
4. Open `notebooks/notebook_demo.ipynb` and run cells.

## To publish to GitHub
```bash
git init
git add .
git commit -m "Initial PRA capstone skeleton"
gh repo create your-username/pra-capstone --public --source=. --remote=origin
git push -u origin main
```
(If you don't use `gh` CLI, create repo on github.com and follow instructions to push.)

"# pra-capstone" 
