"""Freeze validated local evidence with repository adjudication helpers."""
import hashlib
import json
import sys
from datetime import datetime, timezone
from pathlib import Path

HERE=Path(__file__).resolve().parent
ROOT=HERE.parents[2]
sys.path.insert(0,str(ROOT/'tools'))
from adjudicate_model_research import PLAN_SCHEMA, compact_result, frozen_context

def read(name): return json.loads((HERE/name).read_text(encoding='utf-8'))
def digest(path): return hashlib.sha256(path.read_bytes()).hexdigest()
def write(name,value): (HERE/name).write_text(json.dumps(value,ensure_ascii=True,indent=2)+'\n',encoding='utf-8')

assert read('codex.validation.json')['valid']
payload=dict(model_id='WM-DAT-011',provider_policy=json.loads((ROOT/'research/provider-policy.json').read_text(encoding='utf-8')),providers={'codex':compact_result(read('codex.result.json'))},full_result=read('codex.result.json'),comparison=read('comparison.json'),frozen_context=frozen_context(HERE/'codex.prompt.md'),source_review=(HERE/'source-review.md').read_text(encoding='utf-8'),http_checks=read('source-http-checks.json'),audit_contract='Separate local Codex self-audit of frozen evidence only. No browsing, commands, file reads or new facts during semantic assessment. Not independent external review. Challenge all questions, functions, ownership, graph identity, source limits, access and retention. Use repository PLAN_SCHEMA.')
write('audit-evidence-pack.json',payload)
write('audit-freeze.json',dict(model_id='WM-DAT-011',frozen_at=datetime.now(timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ'),sha256={name:digest(HERE/name) for name in ('codex.result.json','codex.validation.json','comparison.json','codex.prompt.md','registry-context.json','source-review.md','source-http-checks.json','provider-attempts.json','audit-evidence-pack.json')},adjudication_tool_sha256=digest(ROOT/'tools/adjudicate_model_research.py'),plan_schema_sha256=hashlib.sha256(json.dumps(PLAN_SCHEMA,sort_keys=True).encode()).hexdigest()))
print(json.dumps(read('audit-freeze.json'),indent=2))
print('Freeze complete. No-tools semantic assessment begins after this call.')
