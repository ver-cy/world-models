"""Freeze this model's evidence using repository adjudication helpers."""
import hashlib
import json
import sys
from datetime import datetime, timezone
from pathlib import Path

HERE=Path(__file__).resolve().parent
ROOT=HERE.parents[2]
sys.path.insert(0,str(ROOT/'tools'))
from adjudicate_model_research import PLAN_SCHEMA, compact_result, frozen_context

def read(path):
    return json.loads(path.read_text(encoding='utf-8'))

def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()

def write(name,value):
    (HERE/name).write_text(json.dumps(value,ensure_ascii=True,indent=2)+'\n',encoding='utf-8')

assert read(HERE/'codex.validation.json')['valid']
payload=dict(model_id='WM-MED-005',provider_policy=read(ROOT/'research/provider-policy.json'),providers={'codex':compact_result(read(HERE/'codex.result.json'))},full_result=read(HERE/'codex.result.json'),comparison=read(HERE/'comparison.json'),frozen_context=frozen_context(HERE/'codex.prompt.md'),source_review=(HERE/'source-review.md').read_text(encoding='utf-8'),boundary_design=(HERE/'boundary-design.md').read_text(encoding='utf-8'),http_checks=read(HERE/'source-http-checks.json'),audit_contract='Separate local Codex self-audit, not independent external review. No tools, browsing, commands or new facts during semantic assessment. Review all findings, questions, functions, composition and service rules against the frozen boundary; use repository PLAN_SCHEMA.')
write('audit-evidence-pack.json',payload)
write('audit-freeze.json',dict(model_id='WM-MED-005',frozen_at=datetime.now(timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ'),sha256={n:digest(HERE/n) for n in ['codex.result.json','codex.validation.json','comparison.json','codex.prompt.md','frozen-registry-context.json','boundary-design.md','source-review.md','source-http-checks.json','provider-attempts.json','audit-evidence-pack.json']},adjudication_tool_sha256=digest(ROOT/'tools/adjudicate_model_research.py'),plan_schema_sha256=hashlib.sha256(json.dumps(PLAN_SCHEMA,sort_keys=True).encode()).hexdigest()))
print(json.dumps(read(HERE/'audit-freeze.json'),indent=2))
print('Frozen evidence ready. Separate semantic assessment starts after this tool call.')
