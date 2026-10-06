"""Build a frozen local audit pack using repository adjudication helpers."""
import hashlib
import json
import sys
from datetime import datetime, timezone
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
sys.path.insert(0, str(ROOT / "tools"))
from adjudicate_model_research import compact_result, frozen_context, PLAN_SCHEMA

def read(path):
    return json.loads(path.read_text(encoding="utf-8"))

def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()

def write(path, value):
    path.write_text(json.dumps(value, ensure_ascii=True, indent=2) + "\n", encoding="utf-8")

context = frozen_context(HERE / "claude.prompt.md")
payload = {
    "model_id": "WM-POL-017",
    "provider_policy": read(ROOT / "research/provider-policy.json"),
    "providers": {"codex": compact_result(read(HERE / "codex.result.json"))},
    "full_result": read(HERE / "codex.result.json"),
    "comparison": read(HERE / "comparison.json"),
    "frozen_context": context,
    "source_review": (HERE / "source-review.md").read_text(encoding="utf-8"),
    "http_checks": read(HERE / "source-http-checks.json"),
    "audit_contract": "Separate local Codex self-audit. No tools or new facts during semantic assessment. Not independent external review. Challenge entity boundary, candidate relations, all questions and functions, authority, privacy, retention, source limits and artifact identity. Return a plan conforming to repository PLAN_SCHEMA.",
}
write(HERE / "audit-evidence-pack.json", payload)
write(HERE / "audit-freeze.json", {
    "model_id": "WM-POL-017",
    "frozen_at": datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
    "sha256": {name: digest(HERE/name) for name in ("codex.result.json", "codex.validation.json", "comparison.json", "source-review.md", "source-http-checks.json", "audit-evidence-pack.json")},
    "adjudication_tool_sha256": digest(ROOT / "tools/adjudicate_model_research.py"),
    "plan_schema_sha256": hashlib.sha256(json.dumps(PLAN_SCHEMA, sort_keys=True).encode()).hexdigest(),
})
(HERE / "codex.prompt.md").write_text("# Local Codex research boundary\n\nOwner override: exactly WM-POL-017, sequence 198; local publication only. External providers skipped under the existing waiver. Preparation and supplement are untrusted leads.\n\n## Registry context\n\n" + context["registry-record"] + "\n\n## Known relations\n\n" + context["relationship-contract"] + "\n\n## Previous-version material (non-authoritative)\n\n" + context["legacy-source"] + "\n\n## Machine-gate preflight\n\nFollow research/model-research.schema.json and preserve source and review holds.\n", encoding="utf-8")
attempts=read(HERE / "provider-attempts.json")
attempts["current_run"]={"date":"2026-10-06", "policy":"single-provider-waiver", "owner_instruction":"Skip Claude and Grok external passes; preserve terminal historical attempts.", "providers":[{"provider":p,"status":"skipped","attempt_count":0,"result_admitted":False,"reason":"Owner override under research/provider-policy.json"} for p in ("claude","grok")]}
write(HERE / "provider-attempts.json", attempts)
print(json.dumps(read(HERE / "audit-freeze.json"), indent=2))
print("Frozen complete result available in audit-evidence-pack.json. Local audit begins after this tool call.")
