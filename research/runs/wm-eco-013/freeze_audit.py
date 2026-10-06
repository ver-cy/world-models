"""Freeze evidence for a separate local no-tools semantic audit."""
import hashlib
import json
import sys
from datetime import datetime, timezone
from pathlib import Path

HERE=Path(__file__).resolve().parent
ROOT=HERE.parents[2]
sys.path.insert(0,str(ROOT/'tools'))
from adjudicate_model_research import PLAN_SCHEMA, compact_result, frozen_context

def read(name):
    return json.loads((HERE/name).read_text(encoding='utf-8'))
def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()
def write(name,value):
    (HERE/name).write_text(json.dumps(value,ensure_ascii=True,indent=2)+'\n',encoding='utf-8')

assert read('codex.validation.json')['valid']
result=read('codex.result.json')
payload={'model_id':'WM-ECO-013','provider_policy':json.loads((ROOT/'research/provider-policy.json').read_text(encoding='utf-8')),'providers':{'codex':compact_result(result)},'full_result':result,'comparison':read('comparison.json'),'frozen_context':frozen_context(HERE/'codex.prompt.md'),'source_review':(HERE/'source-review.md').read_text(encoding='utf-8'),'boundary_review':(HERE/'boundary-design.md').read_text(encoding='utf-8'),'http_checks':read('source-http-checks.json'),'audit_contract':'Separate Codex local self-audit; no browsing, commands, file reads or other tools during semantic assessment. No facts added. Challenge granularity, identity, reference ownership, all questions, operations, source scope, privacy and disposition. Use repository PLAN_SCHEMA. Not independent external review.'}
write('audit-evidence-pack.json',payload)
write('audit-freeze.json',{'model_id':'WM-ECO-013','frozen_at':datetime.now(timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ'),'sha256':{name:digest(HERE/name) for name in ('codex.result.json','codex.validation.json','comparison.json','codex.prompt.md','source-review.md','boundary-design.md','source-http-checks.json','audit-evidence-pack.json')},'adjudication_tool_sha256':digest(ROOT/'tools/adjudicate_model_research.py'),'plan_schema_sha256':hashlib.sha256(json.dumps(PLAN_SCHEMA,sort_keys=True).encode()).hexdigest()})
print(json.dumps(read('audit-freeze.json'),indent=2))
print('Evidence freeze complete. The separate local no-tools semantic assessment begins after this call.')
