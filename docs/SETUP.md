# Setup Guide (Windows-first, cross-platform notes)

## Prerequisites
- Google Antigravity desktop app.
- Git.
- Python 3.12+.
- Docker Desktop (for local PostgreSQL/API phase).
- A GitHub account and a **private** repository.

## 1. Create the private GitHub repository
Create an empty private repository named `ai-workforce`. Do not initialise a second README or license if using this generated project.

## 2. Extract and initialise
Extract the supplied ZIP. Open PowerShell in the extracted `ai-workforce` directory:

```powershell
git init
git branch -M main
git add .
git commit -m "chore: initialise AI Workforce scaffold"
git remote add origin https://github.com/YOUR_USERNAME/ai-workforce.git
git push -u origin main
```

If you already cloned an empty repository, copy these files into that clone and run `git add`, `git commit`, and `git push` instead. Do not nest one Git repository inside another.

## 3. Open in Antigravity
Open the repository root as the workspace. Confirm the project root contains `.git`, `AGENTS.md`, `GEMINI.md` and `.agents/`.

In Antigravity, inspect Customizations:
- Custom Agents: confirm agents appear.
- Skills: confirm skills appear.
- Rules: confirm workspace rules appear.
- MCP Servers: leave disabled examples disabled until reviewed.

CLI users can inspect customizations with `/agents`, `/skills`, `/mcp` and `/agy-customizations` where supported by their installed version.

## 4. Local Python checks
Create a virtual environment and install dependencies:

```powershell
py -3.12 -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
pip install -e ".[dev]"
python scripts/validate_repo.py
pytest
```

macOS/Linux activation: `source .venv/bin/activate`.

## 5. Start local API and PostgreSQL
Copy `.env.example` to `.env`. Set a strong local-only hexadecimal `POSTGRES_PASSWORD` (for example, generate one with `python -c "import secrets; print(secrets.token_hex(24))"`) and use the same value in `DATABASE_URL`. Hex avoids URL-reserved characters in the local connection string. Then:

```powershell
docker compose -f infra/docker-compose.yml --env-file .env up --build
```

Check `http://127.0.0.1:8000/health`. The starter API is only a health-check scaffold; task persistence, auth, migrations, orchestration and approval endpoints are not implemented yet.

## 6. First controlled workflow: weekly market intelligence

1. Create a business folder from `businesses/_template/PROFILE.md` and review the profile before use.
2. Create a local run workspace:

```powershell
python scripts/new_market_intelligence_run.py --business-id YOUR_BUSINESS_ID --topic "Your research question" --geography "India" --time-horizon "Current quarter"
```

3. Open `workflows/runbooks/weekly-market-intelligence-runbook.md` and follow the manual agent sequence.
4. Keep the run folder local/private. It is git-ignored. The generator creates templates only; it does not execute research or call agents.
5. Complete the source register, report, independent fact-check and QA checklist before presenting findings to the owner.

## 7. First Antigravity task
Ask Antigravity to inspect the repository and produce a discovery report. It must not modify files in the first pass. Then ask it to validate the agent/skill discovery and propose corrections based on the installed Antigravity version and official documentation.

## 8. Git workflow
Use a feature branch for changes:
```bash
git switch -c feature/<short-description>
git add .
git commit -m "feat: <description>"
git push -u origin feature/<short-description>
```
Review a pull request before merging to `main`.

## Never do
- Never commit `.env`, credentials, tokens or private business data.
- Never enable a random MCP server without checking its publisher, source, permissions and data handling.
- Never give an agent unrestricted shell, browser or account access.
- Never enable live publishing or email sending during initial testing.
