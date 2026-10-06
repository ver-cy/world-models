"""Freeze evidence for a separate local semantic assessment; no provider call."""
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
payload=dict(model_id='WM-POL-006',provider_policy=read('provider-policy.json'),providers={'codex':compact_result(read('codex.result.json'))},full_result=read('codex.result.json'),comparison=read('comparison.json'),frozen_context=frozen_context(HERE/'codex.prompt.md'),source_review=(HERE/'source-review.md').read_text(encoding='utf-8'),boundary_review=(HERE/'boundary-design.md').read_text(encoding='utf-8'),http_checks=read('source-http-checks.json'),audit_contract='Separate local Codex self-audit. No tools or new facts during semantic assessment. Not independent external review. Challenge the pattern boundary, legacy reconciliation, candidate incoming relations, all questions, functions, ownership, access, retention, source limits and artifact identity. Use repository PLAN_SCHEMA.')
write('audit-evidence-pack.json',payload)
names=['codex.result.json','codex.validation.json','codex.prompt.md','comparison.json','provider-policy.json','provider-attempts.json','source-review.md','boundary-design.md','source-http-checks.json','audit-evidence-pack.json']
freeze=dict(model_id='WM-POL-006',frozen_at=datetime.now(timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ'),sha256={n:digest(HERE/n) for n in names},adjudication_tool_sha256=digest(ROOT/'tools/adjudicate_model_research.py'),plan_schema_sha256=hashlib.sha256(json.dumps(PLAN_SCHEMA,sort_keys=True).encode()).hexdigest())
write('audit-freeze.json',freeze)
print(json.dumps(freeze,indent=2))
print('Separate semantic audit starts after this tool result. All candidate content was authored and inspected before freeze.')
