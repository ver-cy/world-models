"""Freeze complete evidence with the repository no-tools audit helpers."""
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
assert read('codex.validation.json')['valid']
pack={'model_id':'WM-EAR-007','provider_policy':json.loads((ROOT/'research/provider-policy.json').read_text(encoding='utf-8')),'providers':{'codex':compact_result(read('codex.result.json'))},'full_result':read('codex.result.json'),'comparison':read('comparison.json'),'frozen_context':frozen_context(HERE/'codex.prompt.md'),'registry_context':read('frozen-context.json'),'source_review':(HERE/'source-review.md').read_text(encoding='utf-8'),'http_checks':read('source-http-checks.json'),'audit_contract':'Separate local Codex self-audit after freeze. No tools or new facts during semantic assessment. Review every finding, question, function, composition and service layer against frozen evidence. Not independent external review.'}
write('audit-evidence-pack.json',pack)
files=['codex.result.json','codex.validation.json','comparison.json','codex.prompt.md','frozen-context.json','source-review.md','source-http-checks.json','audit-evidence-pack.json']
write('audit-freeze.json',{'model_id':'WM-EAR-007','frozen_at':datetime.now(timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ'),'sha256':{n:digest(HERE/n) for n in files},'adjudication_tool_sha256':digest(ROOT/'tools/adjudicate_model_research.py'),'plan_schema_sha256':hashlib.sha256(json.dumps(PLAN_SCHEMA,sort_keys=True).encode()).hexdigest()})
print(json.dumps(read('audit-freeze.json'),indent=2))
print('Freeze complete. No-tools semantic assessment begins after this call.')
