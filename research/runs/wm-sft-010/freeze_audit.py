"""Freeze this run using repository no-tools adjudication helpers."""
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

pack={"model_id":"WM-SFT-010","sequence":211,"provider_policy":json.loads((ROOT/"research/provider-policy.json").read_text(encoding="utf-8")),"providers":{"codex":compact_result(read("codex.result.json"))},"full_result":read("codex.result.json"),"comparison":read("comparison.json"),"frozen_context":frozen_context(HERE/"codex.prompt.md"),"source_review":(HERE/"source-review.md").read_text(encoding="utf-8"),"boundary_review":(HERE/"boundary-design.md").read_text(encoding="utf-8"),"http_checks":read("source-http-checks.json"),"audit_contract":"Separate local Codex self-audit after freeze. No tools, browsing, file reads or new facts during semantic assessment. Not independent external review. Challenge every finding, question, candidate element, function and service layer against identity, ownership, lifecycle, authority, source and conformance limits. Return repository PLAN_SCHEMA."}
write("audit-evidence-pack.json",pack)
names=["codex.result.json","codex.validation.json","codex.prompt.md","comparison.json","source-review.md","boundary-design.md","source-http-checks.json","provider-attempts.json","audit-evidence-pack.json"]
freeze={"model_id":"WM-SFT-010","frozen_at":datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),"sha256":{name:digest(HERE/name) for name in names},"adjudication_tool_sha256":digest(ROOT/"tools/adjudicate_model_research.py"),"plan_schema_sha256":hashlib.sha256(json.dumps(PLAN_SCHEMA,sort_keys=True).encode()).hexdigest()}
write("audit-freeze.json",freeze)
print(json.dumps(freeze,indent=2))
print("Separate no-tools semantic assessment begins after this tool call. Full authored evidence and boundaries are frozen.")
