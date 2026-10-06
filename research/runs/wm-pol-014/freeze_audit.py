"""Freeze evidence using local repository adjudication helpers only."""
import hashlib
import json
import sys
from datetime import datetime, timezone
from pathlib import Path

HERE=Path(__file__).resolve().parent
ROOT=HERE.parents[2]
sys.path.insert(0,str(ROOT/"tools"))
from adjudicate_model_research import compact_result, frozen_context, PLAN_SCHEMA

def read(name):
    return json.loads((HERE/name).read_text(encoding="utf-8"))
def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()
def write(name,data):
    (HERE/name).write_text(json.dumps(data,ensure_ascii=True,indent=2)+"\n",encoding="utf-8")

result=read("codex.result.json")
assert read("codex.validation.json")["valid"]
pack=dict(model_id="WM-POL-014",provider_policy=read("provider-policy.json"),
    providers={"codex":compact_result(result)},full_result=result,
    comparison=read("comparison.json"),frozen_context=frozen_context(HERE/"codex.prompt.md"),
    input_context=read("input-context.json"),
    source_review=(HERE/"source-review.md").read_text(encoding="utf-8"),
    legacy_reconciliation=(HERE/"legacy-reconciliation.md").read_text(encoding="utf-8"),
    acceptance_design=(HERE/"acceptance-design.md").read_text(encoding="utf-8"),
    http_checks=read("source-http-checks.json"),
    audit_contract="Separate local Codex semantic assessment after freeze, without browsing, commands, file reads or new facts. Not independent external review. Audit all 14 findings, 42 questions, six functions, composition and service rules against the relationship boundary, legacy claims and source limits.")
write("audit-evidence-pack.json",pack)
names=["codex.result.json","codex.validation.json","comparison.json","input-context.json","codex.prompt.md","source-review.md","legacy-reconciliation.md","acceptance-design.md","source-http-checks.json","provider-attempts.json","audit-evidence-pack.json"]
write("audit-freeze.json",dict(model_id="WM-POL-014",frozen_at=datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),sha256={name:digest(HERE/name) for name in names},adjudication_tool_sha256=digest(ROOT/"tools/adjudicate_model_research.py"),plan_schema_sha256=hashlib.sha256(json.dumps(PLAN_SCHEMA,sort_keys=True).encode()).hexdigest()))
print(json.dumps(read("audit-freeze.json"),indent=2))
print("Frozen evidence complete. Separate no-tools semantic assessment starts after this tool call.")
