"""Freeze this run using repository adjudication helpers without launching a provider."""
import hashlib
import json
import sys
from datetime import datetime, timezone
from pathlib import Path

HERE=Path(__file__).resolve().parent
ROOT=HERE.parents[2]
sys.path.insert(0,str(ROOT/'tools'))
from adjudicate_model_research import compact_result, frozen_context, PLAN_SCHEMA
def read(p): return json.loads(p.read_text(encoding='utf-8'))
def digest(p): return hashlib.sha256(p.read_bytes()).hexdigest()
def write(n,v): (HERE/n).write_text(json.dumps(v,ensure_ascii=True,indent=2)+'\n',encoding='utf-8')
assert read(HERE/'codex.validation.json')['valid']
payload=dict(model_id='WM-POL-003',provider_policy=read(ROOT/'research/provider-policy.json'),providers={'codex':compact_result(read(HERE/'codex.result.json'))},full_result=read(HERE/'codex.result.json'),comparison=read(HERE/'comparison.json'),frozen_context=frozen_context(HERE/'codex.prompt.md'),source_review=(HERE/'source-review.md').read_text(encoding='utf-8'),boundary_review=(HERE/'boundary-design.md').read_text(encoding='utf-8'),http_checks=read(HERE/'source-http-checks.json'),audit_contract='Separate local Codex self-audit of frozen evidence. No tools or new facts during semantic assessment. Not independent external review. Assess boundary, all findings/questions/functions, composition, service rules, source scope and omissions. Return repository PLAN_SCHEMA.')
write('audit-evidence-pack.json',payload)
write('audit-freeze.json',dict(model_id='WM-POL-003',frozen_at=datetime.now(timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ'),sha256={n:digest(HERE/n) for n in ['codex.result.json','codex.validation.json','codex.prompt.md','comparison.json','source-review.md','boundary-design.md','source-http-checks.json','provider-attempts.json','audit-evidence-pack.json']},adjudication_tool_sha256=digest(ROOT/'tools/adjudicate_model_research.py'),plan_schema_sha256=hashlib.sha256(json.dumps(PLAN_SCHEMA,sort_keys=True).encode()).hexdigest()))
print(json.dumps(read(HERE/'audit-freeze.json'),indent=2))
print('Frozen. The separate no-tools semantic assessment begins after this call.')
