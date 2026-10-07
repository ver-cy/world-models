"""Freeze local evidence using the repository adjudication helpers; no provider call."""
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
pack=dict(model_id='WM-PLC-007', provider_policy=json.loads((ROOT/'research/provider-policy.json').read_text(encoding='utf-8')),
    providers={'codex':compact_result(read('codex.result.json'))}, full_result=read('codex.result.json'),
    comparison=read('comparison.json'), frozen_context=frozen_context(HERE/'codex.prompt.md'),
    source_review=(HERE/'source-review.md').read_text(encoding='utf-8'),
    boundary_design=(HERE/'boundary-design.md').read_text(encoding='utf-8'),
    acceptance_design=(HERE/'acceptance-design.md').read_text(encoding='utf-8'),
    http_checks=read('source-http-checks.json'),
    audit_contract='Separate local Codex self-audit. No tools, browsing, file reads or new facts during semantic assessment. Not independent external review. Challenge every finding, question, function and service rule against boundary, legal/geometry separation, claim neutrality, temporal precision, sources and reference ownership. Return repository PLAN_SCHEMA.')
write('audit-evidence-pack.json',pack)
write('audit-freeze.json',dict(model_id='WM-PLC-007',frozen_at=datetime.now(timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ'),
    sha256={name:digest(HERE/name) for name in ['codex.result.json','codex.validation.json','codex.prompt.md','comparison.json','source-review.md','source-http-checks.json','boundary-design.md','acceptance-design.md','provider-attempts.json','audit-evidence-pack.json']},
    adjudication_tool_sha256=digest(ROOT/'tools/adjudicate_model_research.py'),
    plan_schema_sha256=hashlib.sha256(json.dumps(PLAN_SCHEMA,sort_keys=True).encode()).hexdigest()))
# Reuse the completed example's pure serialization/schema gate with only the model ID changed.
script=(ROOT/'research/runs/wm-pol-017/record_adjudication.py').read_text(encoding='utf-8').replace('WM-POL-017','WM-PLC-007')
(HERE/'record_adjudication.py').write_text(script,encoding='utf-8')
print(json.dumps(read('audit-freeze.json'),indent=2))
print('Freeze complete. Begin the separate semantic no-tools assessment now.')
