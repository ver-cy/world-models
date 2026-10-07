"""Freeze validated local evidence using repository adjudication helpers."""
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
def write(p,v): p.write_text(json.dumps(v,ensure_ascii=True,indent=2)+'\n',encoding='utf-8')
result=read(HERE/'codex.result.json')
assert read(HERE/'codex.validation.json')['valid']
payload=dict(model_id='WM-EAR-004',provider_policy=read(ROOT/'research/provider-policy.json'),providers={'codex':compact_result(result)},full_result=result,comparison=read(HERE/'comparison.json'),frozen_context=frozen_context(HERE/'codex.prompt.md'),input_context=read(HERE/'input-context.json'),source_review=(HERE/'source-review.md').read_text(encoding='utf-8'),http_checks=read(HERE/'source-http-checks.json'),audit_contract='Separate Codex local self-audit of frozen evidence; no tools or new facts during semantic assessment. Not independent external review. Challenge aggregate boundary, ownership, all questions and functions, source support, categories, identity, access and retention. Return repository PLAN_SCHEMA.')
write(HERE/'audit-evidence-pack.json',payload)
names=['codex.result.json','codex.validation.json','codex.prompt.md','comparison.json','input-context.json','source-review.md','source-http-checks.json','provider-attempts.json','audit-evidence-pack.json']
write(HERE/'audit-freeze.json',dict(model_id='WM-EAR-004',frozen_at=datetime.now(timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ'),sha256={n:digest(HERE/n) for n in names},adjudication_tool_sha256=digest(ROOT/'tools/adjudicate_model_research.py'),plan_schema_sha256=hashlib.sha256(json.dumps(PLAN_SCHEMA,sort_keys=True).encode()).hexdigest()))
print(json.dumps(read(HERE/'audit-freeze.json'),indent=2))
print('Evidence frozen. No-tools semantic assessment begins after this call.')
