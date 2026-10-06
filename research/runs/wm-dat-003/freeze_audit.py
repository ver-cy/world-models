"""Freeze only this model using repository adjudication helpers, without providers."""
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
pack={
 'model_id':'WM-DAT-003',
 'provider_policy':json.loads((ROOT/'research/provider-policy.json').read_text(encoding='utf-8')),
 'providers':{'codex':compact_result(read('codex.result.json'))},
 'full_result':read('codex.result.json'),
 'comparison':read('comparison.json'),
 'frozen_context':frozen_context(HERE/'codex.prompt.md'),
 'source_review':(HERE/'source-review.md').read_text(encoding='utf-8'),
 'http_checks':read('source-http-checks.json'),
 'boundary_review':(HERE/'boundary-design.md').read_text(encoding='utf-8'),
 'acceptance_design':(HERE/'acceptance-design.md').read_text(encoding='utf-8'),
 'audit_contract':'Separate local Codex self-audit after freeze. No tools, external facts or provider attribution during semantic assessment. Challenge product/edition/service boundary, every finding and question, source limits, proposed functions, spatial applicability, authority, privacy, retention and conformance. Use repository PLAN_SCHEMA; do not invoke its external-provider CLI.'
}
write('audit-evidence-pack.json',pack)
names=['codex.result.json','codex.validation.json','codex.manifest.json','comparison.json','codex.prompt.md','boundary-context.json','boundary-design.md','acceptance-design.md','source-review.md','source-http-checks.json','provider-attempts.json','audit-evidence-pack.json']
freeze=dict(model_id='WM-DAT-003',frozen_at=datetime.now(timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ'),sha256={name:digest(HERE/name) for name in names},adjudication_tool_sha256=digest(ROOT/'tools/adjudicate_model_research.py'),plan_schema_sha256=hashlib.sha256(json.dumps(PLAN_SCHEMA,sort_keys=True).encode()).hexdigest())
write('audit-freeze.json',freeze)
recorder=(ROOT/'research/runs/wm-pol-017/record_adjudication.py').read_text(encoding='utf-8').replace('WM-POL-017','WM-DAT-003')
(HERE/'record_adjudication.py').write_text(recorder,encoding='utf-8')
print(json.dumps(freeze,indent=2))
print('Frozen content equals the complete authored result and reviewed evidence already in context. Separate no-tools semantic assessment begins after this call.')
