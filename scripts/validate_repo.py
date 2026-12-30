from __future__ import annotations

import json
import re
import sys
from pathlib import Path
from typing import Any

import yaml
from jsonschema import Draft202012Validator

ROOT = Path(__file__).resolve().parents[1]
ERRORS: list[str] = []
VALID_RULE_TRIGGERS = {"always_on", "model_decision", "glob", "manual"}
VALID_MODELS = {"inherit", "flash", "pro"}
VALID_AGENT_TOOLS = {
    "read_file", "write_file", "edit_file", "run_command", "send_message", "invoke_subagent",
    "search_web", "read_url_content"
}
VALID_ACTION_TYPES = {
    "publish",
    "send_external_message",
    "purchase",
    "payment",
    "production_deployment",
    "destructive_data_change",
    "account_or_security_change",
    "share_personal_or_confidential_data_with_new_service",
    "other",
}


def error(message: str) -> None:
    ERRORS.append(message)


def read_text(path: Path) -> str:
    return path.read_text(encoding="utf-8")


def frontmatter(path: Path) -> tuple[dict[str, Any], str]:
    text = read_text(path)
    match = re.match(r"^---\s*\n(.*?)\n---\s*\n", text, re.DOTALL)
    if not match:
        error(f"Missing YAML frontmatter: {path.relative_to(ROOT)}")
        return {}, text
    try:
        data = yaml.safe_load(match.group(1)) or {}
    except yaml.YAMLError as exc:
        error(f"Invalid YAML frontmatter {path.relative_to(ROOT)}: {exc}")
        return {}, text
    if not isinstance(data, dict):
        error(f"Frontmatter must be a mapping: {path.relative_to(ROOT)}")
        return {}, text
    return data, text[match.end() :]


def require_paths() -> None:
    required = [
        "AGENTS.md", "GEMINI.md", ".agents/agents", ".agents/skills", ".agents/rules",
        ".agents/mcp_config.json", ".agents/hooks.json", "workflows",
        "orchestration/contracts", "orchestration/policies/autonomy-policy.yaml",
        "orchestration/policies/tool-policy.yaml", "docs/SECURITY.md",
        "scripts/new_market_intelligence_run.py", "workflows/runbooks/weekly-market-intelligence-runbook.md",
    ]
    for item in required:
        if not (ROOT / item).exists():
            error(f"Missing required path: {item}")


def validate_json_and_schemas() -> dict[str, dict[str, Any]]:
    schemas: dict[str, dict[str, Any]] = {}
    for path in sorted((ROOT / "orchestration/contracts").glob("*.schema.json")):
        try:
            schema = json.loads(read_text(path))
            Draft202012Validator.check_schema(schema)
            schemas[path.name] = schema
        except Exception as exc:  # validation diagnostics should include parser/schema errors
            error(f"Invalid JSON Schema {path.relative_to(ROOT)}: {exc}")
    for path in sorted((ROOT / ".agents").rglob("*.json")):
        try:
            json.loads(read_text(path))
        except Exception as exc:
            error(f"Invalid JSON {path.relative_to(ROOT)}: {exc}")
    return schemas


def validate_agents_and_skills() -> tuple[set[str], set[str]]:
    agent_paths = sorted((ROOT / ".agents/agents").glob("*.md"))
    skill_paths = sorted((ROOT / ".agents/skills").glob("*/SKILL.md"))
    agent_names: set[str] = set()
    skill_names: set[str] = set()
    main_agents: list[str] = []
    referenced_skills: set[str] = set()

    for path in agent_paths:
        meta, _ = frontmatter(path)
        name = meta.get("name")
        if not isinstance(name, str) or not name:
            error(f"Agent name missing: {path.relative_to(ROOT)}")
            continue
        if name in agent_names:
            error(f"Duplicate agent name: {name}")
        agent_names.add(name)
        if path.stem != name:
            error(f"Agent filename/name mismatch: {path.name} vs {name}")
        if not isinstance(meta.get("description"), str) or len(meta["description"]) < 40:
            error(f"Agent description too short: {name}")
        if meta.get("subagent") is not True:
            error(f"Agent must set subagent: true: {name}")
        if not isinstance(meta.get("mainAgent"), bool):
            error(f"Agent mainAgent must be boolean: {name}")
        if meta.get("mainAgent") is True:
            main_agents.append(name)
        if meta.get("model") not in VALID_MODELS:
            error(f"Invalid model tier for {name}: {meta.get('model')}")
        tools = meta.get("tools")
        if not isinstance(tools, list) or not tools:
            error(f"Agent must have an explicit non-empty tools allowlist: {name}")
        else:
            unknown = set(tools) - VALID_AGENT_TOOLS
            if unknown:
                error(f"Unknown tool(s) for {name}: {sorted(unknown)}")
        skills = meta.get("skills", [])
        if not isinstance(skills, list):
            error(f"Agent skills must be a list: {name}")
        else:
            for skill_ref in skills:
                if not isinstance(skill_ref, str) or not skill_ref.startswith("//.agents/skills/"):
                    error(f"Skill ref must be repo-root-relative: {name}: {skill_ref}")
                    continue
                skill_dir = ROOT / skill_ref.removeprefix("//")
                if not (skill_dir / "SKILL.md").exists():
                    error(f"Broken skill reference in {name}: {skill_ref}")
                else:
                    referenced_skills.add(skill_dir.name)
        if name in {"market-researcher", "competitor-analyst", "fact-checker", "code-reviewer", "deliverable-reviewer", "security-reviewer", "qa-director"}:
            if set(tools or []) & {"write_file", "edit_file", "run_command"}:
                error(f"Read-only/reviewer agent has write or shell tools: {name}")
        if name in {"chief-of-staff", "research-director", "marketing-director", "content-director", "technology-director", "qa-director", "operations-director"} and "invoke_subagent" not in (tools or []):
            error(f"Director/coordinator missing invoke_subagent: {name}")

    if main_agents != ["chief-of-staff"]:
        error(f"Expected only chief-of-staff as mainAgent: true; found {main_agents}")

    for path in skill_paths:
        meta, body = frontmatter(path)
        name = meta.get("name")
        if not isinstance(name, str) or not name:
            error(f"Skill name missing: {path.relative_to(ROOT)}")
            continue
        if name in skill_names:
            error(f"Duplicate skill name: {name}")
        skill_names.add(name)
        if path.parent.name != name:
            error(f"Skill directory/name mismatch: {path.parent.name} vs {name}")
        if not isinstance(meta.get("description"), str) or len(meta["description"]) < 80:
            error(f"Skill description must explain purpose and activation context: {name}")
        if not body.strip():
            error(f"Skill body is empty: {name}")
    for orphan in sorted(skill_names - referenced_skills):
        error(f"Skill is not referenced by any agent: {orphan}")
    return agent_names, skill_names


def validate_rules() -> int:
    rule_paths = sorted((ROOT / ".agents/rules").iterdir())
    count = 0
    for path in rule_paths:
        if path.is_dir():
            continue
        if path.suffix != ".md" or path.name.endswith(".md.md"):
            error(f"Rule must have exactly one .md extension: {path.name}")
            continue
        meta, body = frontmatter(path)
        count += 1
        if meta.get("trigger") not in VALID_RULE_TRIGGERS:
            error(f"Invalid/missing rule trigger: {path.name}")
        if not isinstance(meta.get("description"), str) or len(meta["description"]) < 20:
            error(f"Rule description missing/too short: {path.name}")
        if meta.get("trigger") == "glob" and not meta.get("globs"):
            error(f"Glob rule must define globs: {path.name}")
        if not body.strip():
            error(f"Rule body is empty: {path.name}")
    return count


def validate_runtime_configs() -> None:
    env_example = read_text(ROOT / ".env.example")
    env_values = dict(line.split("=", 1) for line in env_example.splitlines() if line and not line.startswith("#") and "=" in line)
    password = env_values.get("POSTGRES_PASSWORD", "")
    database_url = env_values.get("DATABASE_URL", "")
    if not password or password not in database_url:
        error(".env.example must use the same non-empty URL-safe placeholder in POSTGRES_PASSWORD and DATABASE_URL")
    if env_values.get("API_HOST") != "127.0.0.1":
        error(".env.example API_HOST must bind to localhost by default")
    if env_values.get("ALLOW_EXTERNAL_SIDE_EFFECTS", "").lower() != "false":
        error(".env.example must keep external side effects disabled")
    hooks = json.loads(read_text(ROOT / ".agents/hooks.json"))
    if not isinstance(hooks, dict):
        error("hooks.json must be a top-level object keyed by hook name")
    else:
        valid_events = {"SessionStart", "PreToolUse", "PostToolUse", "PreInvocation", "PostInvocation", "Stop"}
        for hook_name, hook_config in hooks.items():
            if not isinstance(hook_config, dict):
                error(f"Hook config must be an object: {hook_name}")
            elif set(hook_config) - ({"enabled"} | valid_events):
                error(f"Unknown hook event/property for {hook_name}: {set(hook_config) - ({'enabled'} | valid_events)}")
    mcp = json.loads(read_text(ROOT / ".agents/mcp_config.json"))
    if not isinstance(mcp, dict) or not isinstance(mcp.get("mcpServers"), dict):
        error("mcp_config.json must contain an mcpServers object")
    elif any("REPLACE_WITH" in json.dumps(config) for config in mcp["mcpServers"].values()):
        error("Active MCP config contains a placeholder server command")


def validate_workflows(agent_names: set[str]) -> int:
    paths = sorted((ROOT / "workflows").glob("*.md"))
    for path in paths:
        text = read_text(path)
        match = re.search(r"^## Agent roster\s*\n(.*?)(?=^## |\Z)", text, re.M | re.S)
        if not match:
            error(f"Workflow has no explicit Agent roster: {path.name}")
            continue
        roster = re.findall(r"`([a-z0-9-]+)`", match.group(1))
        if not roster:
            error(f"Workflow roster is empty: {path.name}")
        if len(roster) != len(set(roster)):
            error(f"Workflow roster contains duplicate agent identifiers: {path.name}")
        for agent in roster:
            if agent not in agent_names:
                error(f"Workflow references unknown agent '{agent}': {path.name}")
    referenced = set()
    for path in paths:
        match = re.search(r"^## Agent roster\s*\n(.*?)(?=^## |\Z)", read_text(path), re.M | re.S)
        if match:
            referenced.update(re.findall(r"`([a-z0-9-]+)`", match.group(1)))
    # Keep every initial agent attached to at least one documented workflow.
    all_agents = {p.stem for p in (ROOT / ".agents/agents").glob("*.md")}
    for orphan in sorted(all_agents - referenced):
        error(f"Agent is not referenced by any workflow: {orphan}")
    return len(paths)


def validate_policies_and_contracts(schemas: dict[str, dict[str, Any]]) -> None:
    try:
        autonomy = yaml.safe_load(read_text(ROOT / "orchestration/policies/autonomy-policy.yaml"))
        tool_policy = yaml.safe_load(read_text(ROOT / "orchestration/policies/tool-policy.yaml"))
    except yaml.YAMLError as exc:
        error(f"Invalid policy YAML: {exc}")
        return
    policy_actions = set(autonomy.get("approval_required", []))
    if policy_actions != VALID_ACTION_TYPES - {"other"}:
        error(f"Autonomy policy action types do not match canonical approval action types: {policy_actions}")
    approval = schemas.get("approval.schema.json", {})
    schema_actions = set(approval.get("properties", {}).get("action_type", {}).get("enum", []))
    if schema_actions != VALID_ACTION_TYPES:
        error(f"Approval schema action_type enum mismatch: {schema_actions}")
    task = schemas.get("task.schema.json", {})
    task_props = task.get("properties", {})
    for field in ["business_id", "updated_at", "idempotency_key", "requested_by", "assigned_agent"]:
        if field not in task_props or field not in task.get("required", []):
            error(f"Task schema must require {field}")
    statuses = set(task_props.get("status", {}).get("enum", []))
    result_statuses = set(schemas.get("task-result.schema.json", {}).get("properties", {}).get("status", {}).get("enum", []))
    if "needs_revision" not in statuses or not result_statuses <= statuses:
        error("Task and task-result status enums are inconsistent")
    if autonomy.get("external_side_effects_enabled") is not False:
        error("External side effects must remain disabled by default")
    if tool_policy.get("defaults", {}).get("allow_unknown_tools") is not False:
        error("Unknown tools must be denied by default")
    profile_tools = set()
    for profile in tool_policy.get("profiles", {}).values():
        profile_tools.update(profile.get("allowed_tools", []))
    for agent_path in (ROOT / ".agents/agents").glob("*.md"):
        meta, _ = frontmatter(agent_path)
        missing = set(meta.get("tools", [])) - profile_tools
        if missing:
            error(f"Agent tools missing from all tool-policy profiles ({meta.get('name')}): {sorted(missing)}")


def validate_catalogs(agent_count: int, skill_count: int, workflow_count: int) -> None:
    expected = {
        "docs/AGENT-CATALOG.md": agent_count,
        "docs/SKILL-CATALOG.md": skill_count,
        "docs/WORKFLOW-CATALOG.md": workflow_count,
    }
    for rel, count in expected.items():
        text = read_text(ROOT / rel)
        if "\\n" in text:
            error(f"Catalog contains literal escaped newlines: {rel}")
        table_rows = [line for line in text.splitlines() if line.startswith("| `") or (rel.endswith("WORKFLOW-CATALOG.md") and line.startswith("| ") and not line.startswith("| Workflow"))]
        if len(table_rows) != count:
            error(f"Catalog row count mismatch for {rel}: expected {count}, found {len(table_rows)}")


def main() -> int:
    require_paths()
    schemas = validate_json_and_schemas()
    agent_names, skill_names = validate_agents_and_skills()
    rule_count = validate_rules()
    validate_runtime_configs()
    workflow_count = validate_workflows(agent_names)
    validate_policies_and_contracts(schemas)
    validate_catalogs(len(agent_names), len(skill_names), workflow_count)

    if ERRORS:
        print("Repository validation failed:")
        for item in ERRORS:
            print(f"- {item}")
        return 1
    print("Repository structure, YAML/JSON, schemas, policies and cross-references passed.")
    print(f"Agents: {len(agent_names)} | Skills: {len(skill_names)} | Rules: {rule_count} | Workflows: {workflow_count}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
