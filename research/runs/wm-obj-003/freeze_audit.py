"""Freeze the complete admitted evidence using repository adjudication helpers."""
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
pack=dict(model_id='WM-OBJ-003',provider_policy=json.loads((ROOT/'research/provider-policy.json').read_text()),providers={'codex':compact_result(read('codex.result.json'))},full_result=read('codex.result.json'),comparison=read('comparison.json'),frozen_context=frozen_context(HERE/'codex.prompt.md'),input_context=read('input-context.json'),source_review=(HERE/'source-review.md').read_text(),boundary_design=(HERE/'boundary-design.md').read_text(),http_checks=read('source-http-checks.json'),audit_contract='Separate local Codex no-tools self-audit after freeze. No new facts, commands, browsing or file reads during semantic assessment. Challenge pattern root, every finding and question, conditional subject references, incoming parent candidate, legacy reconciliation, functions, authority, evidence, access, retention and omissions. This is not independent external review.')
write('audit-evidence-pack.json',pack)
write('audit-freeze.json',dict(model_id='WM-OBJ-003',frozen_at=datetime.now(timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ'),sha256={n:digest(HERE/n) for n in ['codex.result.json','codex.validation.json','comparison.json','input-context.json','codex.prompt.md','boundary-design.md','source-review.md','source-http-checks.json','audit-evidence-pack.json']},adjudication_tool_sha256=digest(ROOT/'tools/adjudicate_model_research.py'),plan_schema_sha256=hashlib.sha256(json.dumps(PLAN_SCHEMA,sort_keys=True).encode()).hexdigest()))
print(json.dumps(read('audit-freeze.json'),indent=2))
print('Freeze complete. All semantic input content is already in the active research context. No-tools assessment starts after this call.')
