"""Freeze inputs with the repository adjudication helpers; no provider launch."""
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
payload={'model_id':'WM-MED-004','provider_policy':json.loads((ROOT/'research/provider-policy.json').read_text(encoding='utf-8')),
 'providers':{'codex':compact_result(result)},'full_result':result,
 'comparison':read('comparison.json'),'frozen_context':frozen_context(HERE/'codex.prompt.md'),
 'source_review':(HERE/'source-review.md').read_text(encoding='utf-8'),
 'boundary_design':(HERE/'boundary-design.md').read_text(encoding='utf-8'),
 'acceptance_design':(HERE/'acceptance-design.md').read_text(encoding='utf-8'),
 'http_checks':read('source-http-checks.json'),
 'audit_contract':'Separate local Codex self-audit of frozen evidence. No tools, new facts or external provider during semantic assessment. Examine every question, proposed function, boundary, source limit and service rule. Serialization follows assessment.'}
write('audit-evidence-pack.json',payload)
names=['codex.result.json','codex.validation.json','codex.prompt.md','comparison.json','source-review.md','source-http-checks.json','boundary-design.md','acceptance-design.md','provider-attempts.json','audit-evidence-pack.json']
freeze={'model_id':'WM-MED-004','frozen_at':datetime.now(timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ'),
 'sha256':{name:digest(HERE/name) for name in names},
 'adjudication_tool_sha256':digest(ROOT/'tools/adjudicate_model_research.py'),
 'plan_schema_sha256':hashlib.sha256(json.dumps(PLAN_SCHEMA,sort_keys=True).encode()).hexdigest()}
write('audit-freeze.json',freeze)
print(json.dumps(freeze,indent=2))
print(json.dumps({'model':result['model'],'findings':[{'id':f['id'],'description':f['description'],'questions':f['questions']} for b in result['structure']['bundles'] for l in b['layers'] for f in l['findings']],'functions':result['functions'],'service_layers':result['service_layers'],'coverage':result['coverage']},indent=2))
print('Freeze complete. No-tools semantic assessment begins after this tool call.')
