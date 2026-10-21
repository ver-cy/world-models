"""Freeze research evidence using the repository adjudication helpers."""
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
pack=dict(model_id='WM-MEM-012',provider_policy=json.loads((ROOT/'research/provider-policy.json').read_text(encoding='utf-8')),providers={'codex':compact_result(read('codex.result.json'))},full_result=read('codex.result.json'),comparison=read('comparison.json'),frozen_context=frozen_context(HERE/'codex.prompt.md'),boundary_context=read('boundary-context.json'),source_review=(HERE/'source-review.md').read_text(encoding='utf-8'),http_checks=read('source-http-checks.json'),audit_contract='Separate local Codex semantic self-audit of this frozen evidence. No tools and no new facts during assessment. This is not independent external review. Challenge all 12 findings, 48 questions, 6 functions, candidate links and 8 service layers. Assess integrity versus authority, semantic loss, immutable revision, replay, partial import and remote deletion boundaries.')
write('audit-evidence-pack.json',pack)
freeze=dict(model_id='WM-MEM-012',frozen_at=datetime.now(timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ'),sha256={name:digest(HERE/name) for name in ['codex.result.json','codex.validation.json','codex.prompt.md','boundary-context.json','comparison.json','source-review.md','source-http-checks.json','audit-evidence-pack.json']},adjudication_tool_sha256=digest(ROOT/'tools/adjudicate_model_research.py'),plan_schema_sha256=hashlib.sha256(json.dumps(PLAN_SCHEMA,sort_keys=True).encode()).hexdigest())
write('audit-freeze.json',freeze)
recorder=(ROOT/'research/runs/wm-pol-017/record_adjudication.py').read_text(encoding='utf-8').replace('WM-POL-017','WM-MEM-012')
(HERE/'record_adjudication.py').write_text(recorder,encoding='utf-8')
print(json.dumps(freeze,indent=2))
print('Evidence frozen. Begin separate no-tools assessment using the authored result already in context; serialization follows assessment.')
