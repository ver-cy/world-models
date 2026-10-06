"""Validate and bind a local no-tools plan; do not launch external providers."""
import hashlib
import json
import sys
from datetime import datetime, timezone
from pathlib import Path

HERE=Path(__file__).resolve().parent
ROOT=HERE.parents[2]
sys.path.insert(0,str(ROOT/"tools"))
from adjudicate_model_research import PLAN_SCHEMA
from jsonschema import Draft202012Validator

def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()

freeze=json.loads((HERE/"audit-freeze.json").read_text(encoding="utf-8"))
for name,expected in freeze["sha256"].items():
    assert digest(HERE/name)==expected, f"Frozen evidence changed: {name}"
assert digest(ROOT/"tools/adjudicate_model_research.py")==freeze["adjudication_tool_sha256"]
assert hashlib.sha256(json.dumps(PLAN_SCHEMA,sort_keys=True).encode()).hexdigest()==freeze["plan_schema_sha256"]
plan=json.loads((HERE/"synthesis-plan.json").read_text(encoding="utf-8"))
Draft202012Validator(PLAN_SCHEMA).validate(plan)
assert plan["base_provider"]=="codex" and plan["confidence"]!="high"
assert not plan["add_findings"] and not plan["add_functions"]
manifest={"contract_version":"1.0.0","model_id":"WM-FLW-003","provider":"codex","provider_model":"local Codex self-audit","provider_mode":"single-provider-waiver","active_providers":["codex"],"waived_providers":["claude","grok"],"started_at":freeze["frozen_at"],"completed_at":datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),"tools_enabled":[],"status":"complete","return_code":0,"input_sha256":digest(HERE/"audit-evidence-pack.json"),"output":"synthesis-plan.json","output_sha256":digest(HERE/"synthesis-plan.json"),"audit_memo":"no-tools-audit.md","audit_memo_sha256":digest(HERE/"no-tools-audit.md"),"independent_external_review":False,"method":"Separate local semantic self-audit followed by serialization and PLAN_SCHEMA validation using tools/adjudicate_model_research.py helpers; its default Claude-launching CLI was not invoked under the owner override."}
manifest_path=HERE/"adjudication-run.manifest.json"
if manifest_path.exists():
    previous=json.loads(manifest_path.read_text(encoding="utf-8"))
    manifest["completed_at"]=previous["completed_at"]
    manifest["initial_output_sha256"]=previous.get("initial_output_sha256",previous["output_sha256"])
    manifest["serialization_revalidated_at"]=datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
    manifest["serialization_note"]="Repository synthesis rewrites its input plan as normalized JSON even when using the canonical path. Revalidated PLAN_SCHEMA and frozen evidence, then rebound the output digest; semantic audit and memo unchanged."
manifest_path.write_text(json.dumps(manifest,indent=2)+"\n",encoding="utf-8")
print("Frozen evidence intact; plan valid against repository PLAN_SCHEMA; zero critical conflicts." if not plan["critical_conflicts"] else "Critical conflicts remain; do not publish.")
