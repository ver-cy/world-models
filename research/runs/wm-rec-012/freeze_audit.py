"""Freeze evidence using repository adjudication helpers; no external pass."""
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
payload=dict(model_id='WM-REC-012',provider_policy=json.loads((ROOT/'research/provider-policy.json').read_text()),providers={'codex':compact_result(result)},full_result=result,comparison=read('comparison.json'),frozen_context=frozen_context(HERE/'codex.prompt.md'),source_review=(HERE/'source-review.md').read_text(encoding='utf-8'),boundary_design=(HERE/'boundary-design.md').read_text(encoding='utf-8'),http_checks=read('source-http-checks.json'),audit_contract='Separate local Codex self-audit after freeze. No tools, browsing or new facts during semantic assessment. Not an independent provider. Challenge every finding, question, function and service rule against frozen evidence and all seven relation boundaries. Return repository PLAN_SCHEMA with no provider additions.')
write('audit-evidence-pack.json',payload)
names=['codex.result.json','codex.validation.json','codex.prompt.md','comparison.json','provider-attempts.json','source-review.md','boundary-design.md','acceptance-design.md','source-http-checks.json','audit-evidence-pack.json']
write('audit-freeze.json',dict(model_id='WM-REC-012',frozen_at=datetime.now(timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ'),sha256={n:digest(HERE/n) for n in names},adjudication_tool_sha256=digest(ROOT/'tools/adjudicate_model_research.py'),plan_schema_sha256=hashlib.sha256(json.dumps(PLAN_SCHEMA,sort_keys=True).encode()).hexdigest()))
print(json.dumps(read('audit-freeze.json'),indent=2))
print('Frozen evidence intact. No-tools semantic assessment begins after this call.')
