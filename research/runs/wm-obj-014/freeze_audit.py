"""Freeze the local no-tools audit input with repository adjudication helpers."""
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
payload=dict(model_id='WM-OBJ-014', provider_policy=json.loads((ROOT/'research/provider-policy.json').read_text(encoding='utf-8')), providers={'codex':compact_result(result)}, full_result=result, comparison=read('comparison.json'), frozen_context=frozen_context(HERE/'codex.prompt.md'), source_review=(HERE/'source-review.md').read_text(encoding='utf-8'), boundary_design=(HERE/'boundary-design.md').read_text(encoding='utf-8'), http_checks=read('source-http-checks.json'), audit_contract='Separate local Codex self-audit after freeze. During semantic assessment use no tools and add no facts. Challenge all findings, 48 questions, six operations, eight service layers, boundary/type choice, source support, attachment, ownership, safety and omission honesty. Not independent external review.')
write('audit-evidence-pack.json',payload)
write('audit-freeze.json',dict(model_id='WM-OBJ-014',frozen_at=datetime.now(timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ'),sha256={name:digest(HERE/name) for name in ['codex.result.json','codex.validation.json','codex.prompt.md','comparison.json','source-review.md','boundary-design.md','source-http-checks.json','audit-evidence-pack.json']},adjudication_tool_sha256=digest(ROOT/'tools/adjudicate_model_research.py'),plan_schema_sha256=hashlib.sha256(json.dumps(PLAN_SCHEMA,sort_keys=True).encode()).hexdigest()))
print(json.dumps(read('audit-freeze.json'),indent=2))
print('Research frozen. Semantic no-tools assessment begins after this call using the result and evidence already in context.')
