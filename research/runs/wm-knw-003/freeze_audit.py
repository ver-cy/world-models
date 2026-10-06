"""Freeze one model's complete evidence using repository audit helpers."""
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

result=read("codex.result.json")
pack={"model_id":"WM-KNW-003","provider_policy":json.loads((ROOT/"research/provider-policy.json").read_text(encoding="utf-8")),"providers":{"codex":compact_result(result)},"full_result":result,"comparison":read("comparison.json"),"frozen_context":frozen_context(HERE/"codex.prompt.md"),"boundary_reconciliation":(HERE/"boundary-design.md").read_text(encoding="utf-8"),"source_review":(HERE/"source-review.md").read_text(encoding="utf-8"),"http_checks":read("source-http-checks.json"),"audit_contract":"Separate local Codex semantic self-audit after this freeze. No tools or new facts during assessment. Not independent external review. Challenge every finding, question, function, relation and service rule; preserve legal-profile, source and implementation limits."}
write("audit-evidence-pack.json",pack)
names=["codex.result.json","codex.validation.json","comparison.json","codex.prompt.md","boundary-inputs.json","boundary-design.md","provider-attempts.json","source-review.md","source-http-checks.json","audit-evidence-pack.json"]
write("audit-freeze.json",{"model_id":"WM-KNW-003","frozen_at":datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),"sha256":{name:digest(HERE/name) for name in names},"adjudication_tool_sha256":digest(ROOT/"tools/adjudicate_model_research.py"),"plan_schema_sha256":hashlib.sha256(json.dumps(PLAN_SCHEMA,sort_keys=True).encode()).hexdigest()})
print(json.dumps(read("audit-freeze.json"),indent=2))
print("Frozen full evidence and all 48 questions are now the sole audit input. No-tools semantic phase starts after this call.")
