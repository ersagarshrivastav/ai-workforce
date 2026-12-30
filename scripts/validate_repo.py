from pathlib import Path
import json
import sys

ROOT = Path(__file__).resolve().parents[1]
errors = []

def require(path: str) -> None:
    if not (ROOT / path).exists():
        errors.append(f"Missing required path: {path}")

for p in ["AGENTS.md", "GEMINI.md", ".agents/agents", ".agents/skills",
          ".agents/rules", ".agents/mcp_config.json", ".agents/hooks.json",
          "workflows", "orchestration/contracts", "docs/SECURITY.md"]:
    require(p)

for p in (ROOT / ".agents").rglob("*.json"):
    try:
        json.loads(p.read_text(encoding="utf-8"))
    except Exception as exc:
        errors.append(f"Invalid JSON {p.relative_to(ROOT)}: {exc}")

for p in (ROOT / ".agents/agents").glob("*.md"):
    text = p.read_text(encoding="utf-8")
    if not text.startswith("---\n") or "\nname:" not in text[:300] or "\nsubagent: true" not in text[:500]:
        errors.append(f"Agent frontmatter missing/invalid: {p.relative_to(ROOT)}")

for p in (ROOT / ".agents/skills").glob("*/SKILL.md"):
    text = p.read_text(encoding="utf-8")
    if not text.startswith("---\n") or "\nname:" not in text[:300]:
        errors.append(f"Skill frontmatter missing/invalid: {p.relative_to(ROOT)}")

if errors:
    print("\n".join(errors))
    sys.exit(1)
print("Repository structure and JSON/frontmatter checks passed.")
print(f"Agents: {len(list((ROOT/'.agents/agents').glob('*.md')))}")
print(f"Skills: {len(list((ROOT/'.agents/skills').glob('*/SKILL.md')))}")
print(f"Workflows: {len(list((ROOT/'workflows').glob('*.md')))}")
