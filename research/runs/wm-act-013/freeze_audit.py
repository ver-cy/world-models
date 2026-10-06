"""Freeze this run for a separate local audit; never invoke a provider."""
import hashlib
import json
import sys
from datetime import datetime, timezone
from pathlib import Path
HERE=Path(__file__).resolve().parent
ROOT=HERE.parents[2]
sys.path.insert(0,str(ROOT/'tools'))
from adjudicate_model_research import compact_result, frozen_context, PLAN_SCHEMA
def read(name):
    return json.loads((HERE/name).read_text(encoding='utf-8'))
def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()
def write(name,value):
    (HERE/name).write_text(json.dumps(value,ensure_ascii=True,indent=2)+'\n',encoding='utf-8')
result=read('codex.result.json')
write('audit-evidence-pack.json',{
 'model_id':'WM-ACT-013',
 'provider_policy':json.loads((ROOT/'research/provider-policy.json').read_text(encoding='utf-8')),
 'providers':{'codex':compact_result(result)},'full_result':result,
 'comparison':read('comparison.json'),'frozen_context':frozen_context(HERE/'codex.prompt.md'),
 'source_review':(HERE/'source-review.md').read_text(encoding='utf-8'),
 'boundary_review':(HERE/'boundary-design.md').read_text(encoding='utf-8'),
 'http_checks':read('source-http-checks.json'),
 'audit_contract':'Separate local Codex no-tools self-audit. No tools, browsing or new facts during semantic assessment. Not independent external review. Challenge root, all questions and functions, authority, source limits, identity and retention. Use repository PLAN_SCHEMA.'})
names=['codex.result.json','codex.validation.json','comparison.json','codex.prompt.md','registry-context.json','source-review.md','boundary-design.md','source-http-checks.json','audit-evidence-pack.json']
freeze={'model_id':'WM-ACT-013','frozen_at':datetime.now(timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ'),'sha256':{n:digest(HERE/n) for n in names},'adjudication_tool_sha256':digest(ROOT/'tools/adjudicate_model_research.py'),'plan_schema_sha256':hashlib.sha256(json.dumps(PLAN_SCHEMA,sort_keys=True).encode()).hexdigest()}
write('audit-freeze.json',freeze)
print(json.dumps(freeze,indent=2))
print('Freeze complete. No-tools semantic assessment starts after this tool call.')
