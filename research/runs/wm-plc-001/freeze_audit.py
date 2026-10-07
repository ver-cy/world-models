"""Freeze local evidence with the repository adjudication helpers; no provider CLI."""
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

def write(name,value):
    (HERE/name).write_text(json.dumps(value,ensure_ascii=True,indent=2)+'\n',encoding='utf-8')

def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()

policy=json.loads((ROOT/'research/provider-policy.json').read_text(encoding='utf-8'))
write('provider-policy.json',policy)
result=read('codex.result.json')
assert read('codex.validation.json')['valid']
payload={'model_id':'WM-PLC-001','provider_policy':policy,'providers':{'codex':compact_result(result)},'full_result':result,'comparison':read('comparison.json'),'frozen_context':frozen_context(HERE/'codex.prompt.md'),'source_review':(HERE/'source-review.md').read_text(encoding='utf-8'),'boundary_design':(HERE/'boundary-design.md').read_text(encoding='utf-8'),'http_checks':read('source-http-checks.json'),'audit_contract':'Separate local Codex no-tools semantic self-audit, not independent external review. No tools or new facts during assessment. Assess every finding, question, function, boundary, source limitation and service rule against frozen evidence. Use PLAN_SCHEMA; no waived-provider additions.'}
write('audit-evidence-pack.json',payload)
names=('codex.result.json','codex.validation.json','codex.prompt.md','input-context.json','provider-attempts.json','comparison.json','source-review.md','boundary-design.md','source-http-checks.json','audit-evidence-pack.json')
write('audit-freeze.json',{'model_id':'WM-PLC-001','frozen_at':datetime.now(timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ'),'sha256':{n:digest(HERE/n) for n in names},'adjudication_tool_sha256':digest(ROOT/'tools/adjudicate_model_research.py'),'plan_schema_sha256':hashlib.sha256(json.dumps(PLAN_SCHEMA,sort_keys=True).encode()).hexdigest()})
print(json.dumps(read('audit-freeze.json'),indent=2))
print(json.dumps({'model':result['model'],'coverage':result['coverage'],'composition':result['composition'],'frozen_relations':payload['frozen_context'].get('relationship-contract')},indent=2))
print('Full authored result, sources and governance are frozen. No-tools semantic assessment begins after this call.')
