"""Freeze the complete local research input using repository audit helpers."""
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
pack=dict(model_id='WM-OBJ-004',provider_policy=json.loads((ROOT/'research/provider-policy.json').read_text(encoding='utf-8')),providers={'codex':compact_result(result)},full_result=result,comparison=read('comparison.json'),frozen_context=frozen_context(HERE/'codex.prompt.md'),input_context=read('input-context.json'),source_review=(HERE/'source-review.md').read_text(encoding='utf-8'),boundary_review=(HERE/'boundary-design.md').read_text(encoding='utf-8'),acceptance_design=(HERE/'acceptance-design.md').read_text(encoding='utf-8'),http_checks=read('source-http-checks.json'),audit_contract='Separate local Codex self-audit with no tools or new facts during semantic assessment. Not an independent provider review. Challenge all nodes, questions, functions, service sections, legacy reconciliation and source limits. Return repository PLAN_SCHEMA.')
write('audit-evidence-pack.json',pack)
files=['codex.result.json','codex.validation.json','comparison.json','codex.prompt.md','input-context.json','source-review.md','boundary-design.md','acceptance-design.md','source-http-checks.json','provider-attempts.json','audit-evidence-pack.json']
freeze=dict(model_id='WM-OBJ-004',frozen_at=datetime.now(timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ'),sha256={name:digest(HERE/name) for name in files},adjudication_tool_sha256=digest(ROOT/'tools/adjudicate_model_research.py'),plan_schema_sha256=hashlib.sha256(json.dumps(PLAN_SCHEMA,sort_keys=True).encode()).hexdigest())
write('audit-freeze.json',freeze)
helper=(ROOT/'research/runs/wm-pol-017/record_adjudication.py').read_text(encoding='utf-8').replace('WM-POL-017','WM-OBJ-004')
(HERE/'record_adjudication.py').write_text(helper,encoding='utf-8')
print(json.dumps(freeze,indent=2))
print('Frozen audit inputs complete. Semantic no-tools assessment begins after this call.')
