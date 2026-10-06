"""Freeze only this model's evidence for a separate local no-tools assessment."""
import hashlib
import json
import sys
from datetime import datetime, timezone
from pathlib import Path

HERE=Path(__file__).resolve().parent
ROOT=HERE.parents[2]
sys.path.insert(0,str(ROOT/"tools"))
from adjudicate_model_research import PLAN_SCHEMA, compact_result, frozen_context

def read(name):
    return json.loads((HERE/name).read_text(encoding="utf-8"))

def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()

def write(name,value):
    (HERE/name).write_text(json.dumps(value,ensure_ascii=True,indent=2)+"\n",encoding="utf-8")

assert read("codex.validation.json")["valid"]
payload=dict(model_id="WM-ORG-009",provider_policy=json.loads((ROOT/"research/provider-policy.json").read_text(encoding="utf-8")),providers={"codex":compact_result(read("codex.result.json"))},full_result=read("codex.result.json"),comparison=read("comparison.json"),frozen_context=frozen_context(HERE/"codex.prompt.md"),input_context=read("input-context.json"),source_review=(HERE/"source-review.md").read_text(encoding="utf-8"),reconciliation=(HERE/"boundary-reconciliation.md").read_text(encoding="utf-8"),acceptance_design=(HERE/"acceptance-design.md").read_text(encoding="utf-8"),http_checks=read("source-http-checks.json"),audit_contract="Separate local Codex self-audit without tools or new facts during semantic assessment. Not independent external review. Assess root, all findings/questions/functions, authority, composition, source limits, access, retention and artifact identities using repository PLAN_SCHEMA.")
write("audit-evidence-pack.json",payload)
names=("codex.result.json","codex.validation.json","codex.prompt.md","comparison.json","input-context.json","source-review.md","boundary-reconciliation.md","acceptance-design.md","source-http-checks.json","audit-evidence-pack.json")
write("audit-freeze.json",dict(model_id="WM-ORG-009",frozen_at=datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),sha256={n:digest(HERE/n) for n in names},adjudication_tool_sha256=digest(ROOT/"tools/adjudicate_model_research.py"),plan_schema_sha256=hashlib.sha256(json.dumps(PLAN_SCHEMA,sort_keys=True).encode()).hexdigest()))
print(json.dumps(read("audit-freeze.json"),indent=2))
print("Frozen pack complete. The separate no-tools semantic assessment starts after this call.")
