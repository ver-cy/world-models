"""Freeze this model's evidence using the repository adjudication helpers."""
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

payload=dict(model_id='WM-OBJ-016',provider_policy=json.loads((ROOT/'research/provider-policy.json').read_text(encoding='utf-8')),
    providers={'codex':compact_result(read('codex.result.json'))},full_result=read('codex.result.json'),comparison=read('comparison.json'),
    frozen_context=frozen_context(HERE/'codex.prompt.md'),boundary_inputs=read('boundary-inputs.json'),
    source_review=(HERE/'source-review.md').read_text(encoding='utf-8'),http_checks=read('source-http-checks.json'),
    boundary_review=(HERE/'boundary-design.md').read_text(encoding='utf-8'),acceptance_design=(HERE/'acceptance-design.md').read_text(encoding='utf-8'),
    audit_contract='Separate local Codex self-audit of frozen evidence. No tools, browsing or new facts during semantic assessment. Not independent external review. Challenge object identity, functional sets, title/custody, all questions and functions, community authority, privacy, retention, source limits and legacy mappings. Serialize only afterward using repository PLAN_SCHEMA.')
write('audit-evidence-pack.json',payload)
names=('codex.result.json','codex.validation.json','comparison.json','source-review.md','source-http-checks.json','boundary-inputs.json','boundary-design.md','acceptance-design.md','codex.prompt.md','provider-attempts.json','audit-evidence-pack.json')
write('audit-freeze.json',dict(model_id='WM-OBJ-016',frozen_at=datetime.now(timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ'),sha256={n:digest(HERE/n) for n in names},adjudication_tool_sha256=digest(ROOT/'tools/adjudicate_model_research.py'),plan_schema_sha256=hashlib.sha256(json.dumps(PLAN_SCHEMA,sort_keys=True).encode()).hexdigest()))
print(json.dumps(read('audit-freeze.json'),indent=2))
print('Evidence frozen. The separate no-tools semantic assessment begins after this call.')
