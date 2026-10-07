"""Freeze the local evidence using repository adjudication helpers, without providers."""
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
result=read('codex.result.json')
payload=dict(model_id='WM-LIV-006',provider_policy=json.loads((ROOT/'research/provider-policy.json').read_text(encoding='utf-8')),providers={'codex':compact_result(result)},full_result=result,comparison=read('comparison.json'),frozen_context=frozen_context(HERE/'codex.prompt.md'),input_context=read('frozen-input-context.json'),source_review=(HERE/'source-review.md').read_text(encoding='utf-8'),boundary_review=(HERE/'boundary-design.md').read_text(encoding='utf-8'),http_checks=read('source-http-checks.json'),audit_contract='Separate local Codex self-audit. No tools or new facts during semantic assessment. Not independent external review. Challenge root and classifier identity, ecological change versus map correction, scope of risk and capacity, ownership, functions, questions, access, retention and source support. Use repository PLAN_SCHEMA.')
write('audit-evidence-pack.json',payload)
names=['codex.result.json','codex.validation.json','codex.prompt.md','frozen-input-context.json','comparison.json','provider-attempts.json','source-review.md','boundary-design.md','acceptance-design.md','source-http-checks.json','audit-evidence-pack.json']
write('audit-freeze.json',dict(model_id='WM-LIV-006',frozen_at=datetime.now(timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ'),sha256={n:digest(HERE/n) for n in names},adjudication_tool_sha256=digest(ROOT/'tools/adjudicate_model_research.py'),plan_schema_sha256=hashlib.sha256(json.dumps(PLAN_SCHEMA,sort_keys=True).encode()).hexdigest()))
print(json.dumps(read('audit-freeze.json'),indent=2))
print(json.dumps(dict(model=result['model'],findings=[dict(id=f['id'],description=f['description'],questions=f['questions']) for b in result['structure']['bundles'] for l in b['layers'] for f in l['findings']],functions=result['functions'],coverage=result['coverage']),indent=2))
print('Evidence frozen. Semantic no-tools assessment starts after this call.')
