"""Freeze only this model's evidence using repository adjudication helpers."""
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

payload=dict(model_id='WM-MEM-015',provider_policy=json.loads((ROOT/'research/provider-policy.json').read_text(encoding='utf-8')),
 providers={'codex':compact_result(read('codex.result.json'))},full_result=read('codex.result.json'),comparison=read('comparison.json'),
 frozen_context=frozen_context(HERE/'codex.prompt.md'),source_review=(HERE/'source-review.md').read_text(encoding='utf-8'),http_checks=read('source-http-checks.json'),
 audit_contract='Separate local Codex self-audit. No tools or new facts during semantic assessment. Not independent external review. Challenge identity, source state, index boundary, every question and function, rights, retention, policy authority and source limits; return repository PLAN_SCHEMA.')
write('audit-evidence-pack.json',payload)
write('audit-freeze.json',dict(model_id='WM-MEM-015',frozen_at=datetime.now(timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ'),sha256={n:digest(HERE/n) for n in ['codex.result.json','codex.validation.json','comparison.json','codex.prompt.md','registry-input.json','source-review.md','source-http-checks.json','boundary-design.md','audit-evidence-pack.json']},adjudication_tool_sha256=digest(ROOT/'tools/adjudicate_model_research.py'),plan_schema_sha256=hashlib.sha256(json.dumps(PLAN_SCHEMA,sort_keys=True).encode()).hexdigest()))
# Serialization helper is copied without invoking its external-provider CLI.
helper=(ROOT/'research/runs/wm-pol-017/record_adjudication.py').read_text(encoding='utf-8').replace('WM-POL-017','WM-MEM-015')
(HERE/'record_adjudication.py').write_text(helper,encoding='utf-8')
print(json.dumps(read('audit-freeze.json'),indent=2))
print('Evidence frozen. Separate no-tools semantic assessment begins after this call.')
