"""Freeze this run for a separate local semantic audit; no provider launch."""
import hashlib
import json
import sys
from datetime import datetime, timezone
from pathlib import Path

HERE=Path(__file__).resolve().parent
ROOT=HERE.parents[2]
sys.dont_write_bytecode=True
sys.path.insert(0,str(ROOT/'tools'))
from adjudicate_model_research import compact_result, frozen_context, PLAN_SCHEMA

def read(name):
    return json.loads((HERE/name).read_text(encoding='utf-8'))

def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()

def write(name,data):
    (HERE/name).write_text(json.dumps(data,ensure_ascii=True,indent=2)+'\n',encoding='utf-8')

assert read('codex.validation.json')['valid']
payload={'model_id':'WM-CIV-001','provider_policy':json.loads((ROOT/'research/provider-policy.json').read_text(encoding='utf-8')),'providers':{'codex':compact_result(read('codex.result.json'))},'full_result':read('codex.result.json'),'comparison':read('comparison.json'),'frozen_context':frozen_context(HERE/'codex.prompt.md'),'registry_context':read('registry-context.json'),'boundary_review':(HERE/'boundary-design.md').read_text(encoding='utf-8'),'source_review':(HERE/'source-review.md').read_text(encoding='utf-8'),'http_checks':read('source-http-checks.json'),'audit_contract':'Separate local Codex self-audit. No tools or new facts during semantic assessment. Not independent external review. Challenge root, ownership, all questions, functions, service rules, evidence and omissions. Return PLAN_SCHEMA-compatible decisions.'}
write('audit-evidence-pack.json',payload)
names=['codex.result.json','codex.validation.json','comparison.json','codex.prompt.md','registry-context.json','boundary-design.md','source-review.md','source-http-checks.json','audit-evidence-pack.json']
write('audit-freeze.json',{'model_id':'WM-CIV-001','frozen_at':datetime.now(timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ'),'sha256':{n:digest(HERE/n) for n in names},'adjudication_tool_sha256':digest(ROOT/'tools/adjudicate_model_research.py'),'plan_schema_sha256':hashlib.sha256(json.dumps(PLAN_SCHEMA,sort_keys=True).encode()).hexdigest()})
print(json.dumps(read('audit-freeze.json'),indent=2))
print('Frozen full result, all questions, functions, boundary and source review now ready for separate no-tools semantic assessment.')
