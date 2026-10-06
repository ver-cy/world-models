"""Freeze the entire local evidence pack before a separate no-tools audit."""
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
def write(name,value):
    (HERE/name).write_text(json.dumps(value,ensure_ascii=True,indent=2)+"\n",encoding="utf-8")

assert read("codex.validation.json")["valid"]
payload={
    "model_id":"WM-ACT-022",
    "provider_policy":read("provider-policy.json"),
    "providers":{"codex":compact_result(read("codex.result.json"))},
    "full_result":read("codex.result.json"),
    "comparison":read("comparison.json"),
    "frozen_context":frozen_context(HERE/"codex.prompt.md"),
    "registry_context":read("registry-context.json"),
    "source_review":(HERE/"source-review.md").read_text(encoding="utf-8"),
    "boundary_review":(HERE/"boundary-design.md").read_text(encoding="utf-8"),
    "http_checks":read("source-http-checks.json"),
    "audit_contract":"Separate local Codex self-audit of frozen evidence. No tools, browsing, commands, file reads or new facts during semantic assessment. Review all findings, questions, functions, service layers, boundaries, source limits, ownership and retention. No independent provider claim."
}
write("audit-evidence-pack.json",payload)
freeze={"model_id":"WM-ACT-022","frozen_at":datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),"sha256":{name:digest(HERE/name) for name in ("codex.result.json","codex.validation.json","codex.prompt.md","registry-context.json","provider-policy.json","provider-attempts.json","comparison.json","source-review.md","boundary-design.md","source-http-checks.json","audit-evidence-pack.json")},"adjudication_tool_sha256":digest(ROOT/"tools/adjudicate_model_research.py"),"plan_schema_sha256":hashlib.sha256(json.dumps(PLAN_SCHEMA,sort_keys=True).encode()).hexdigest(),"supplement_sha256":digest(ROOT/"card-supplements/wm-act-022-experiment-run.json")}
write("audit-freeze.json",freeze)
print(json.dumps(freeze,indent=2))
print("Complete authored result and reviewed evidence frozen. Begin separate no-tools semantic assessment after this call.")
