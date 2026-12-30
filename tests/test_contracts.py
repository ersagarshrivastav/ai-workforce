import json
from pathlib import Path

import yaml
from jsonschema import Draft202012Validator

ROOT = Path(__file__).resolve().parents[1]


def test_all_contracts_are_valid_json_schemas() -> None:
    for path in (ROOT / "orchestration/contracts").glob("*.schema.json"):
        schema = json.loads(path.read_text(encoding="utf-8"))
        Draft202012Validator.check_schema(schema)


def test_approval_actions_match_autonomy_policy() -> None:
    schema = json.loads((ROOT / "orchestration/contracts/approval.schema.json").read_text())
    policy = yaml.safe_load((ROOT / "orchestration/policies/autonomy-policy.yaml").read_text())
    actions = set(schema["properties"]["action_type"]["enum"]) - {"other"}
    assert actions == set(policy["approval_required"])


def test_task_schema_requires_multi_business_and_idempotency_fields() -> None:
    schema = json.loads((ROOT / "orchestration/contracts/task.schema.json").read_text())
    required = set(schema["required"])
    assert {"business_id", "updated_at", "idempotency_key", "requested_by"} <= required
    assert "needs_revision" in schema["properties"]["status"]["enum"]
