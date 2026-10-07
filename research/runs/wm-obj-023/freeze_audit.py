"""Freeze evidence using repository adjudication helpers; no external calls."""
import hashlib
import json
import sys
from datetime import datetime, timezone
from pathlib import Path

HERE=Path(__file__).resolve().parent
ROOT=HERE.parents[2]
sys.path.insert(0,str(ROOT/'tools'))
from adjudicate_model_research import PLAN_SCHEMA, compact_result, frozen_context

def read(name): return json.loads((HERE/name).read_text(encoding='utf-8'))
def digest(path): return hashlib.sha256(path.read_bytes()).hexdigest()
def write(name,data): (HERE/name).write_text(json.dumps(data,ensure_ascii=True,indent=2)+'\n',encoding='utf-8')

assert read('codex.validation.json')['valid']
result=read('codex.result.json')
payload={'model_id':'WM-OBJ-023','provider_policy':json.loads((ROOT/'research/provider-policy.json').read_text(encoding='utf-8')),'providers':{'codex':compact_result(result)},'full_result':result,'comparison':read('comparison.json'),'frozen_context':frozen_context(HERE/'codex.prompt.md'),'registry_context':read('registry-context.json'),'source_review':(HERE/'source-review.md').read_text(encoding='utf-8'),'http_checks':read('source-http-checks.json'),'boundary_design':(HERE/'boundary-design.md').read_text(encoding='utf-8'),'audit_contract':'Separate local Codex self-audit. No tools or new facts during semantic assessment. Not independent external review. Challenge all findings, questions, functions, boundaries, source limits and governance; use PLAN_SCHEMA.'}
write('audit-evidence-pack.json',payload)
freeze={'model_id':'WM-OBJ-023','frozen_at':datetime.now(timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ'),'sha256':{name:digest(HERE/name) for name in ('codex.result.json','codex.validation.json','codex.manifest.json','codex.prompt.md','registry-context.json','comparison.json','provider-attempts.json','source-review.md','source-http-checks.json','boundary-design.md','audit-evidence-pack.json')},'adjudication_tool_sha256':digest(ROOT/'tools/adjudicate_model_research.py'),'plan_schema_sha256':hashlib.sha256(json.dumps(PLAN_SCHEMA,sort_keys=True).encode()).hexdigest()}
write('audit-freeze.json',freeze)
print(json.dumps(freeze,indent=2))
print('Frozen. Semantic audit begins after this tool call using the authored result and evidence already in context. No further tools during assessment.')
