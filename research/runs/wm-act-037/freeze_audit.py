"""Freeze the complete local evidence before a separate no-tools assessment."""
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
pack=dict(model_id='WM-ACT-037',providers={'codex':compact_result(read('codex.result.json'))},full_result=read('codex.result.json'),comparison=read('comparison.json'),frozen_context=frozen_context(HERE/'codex.prompt.md'),input_context=read('input-context.json'),source_review=(HERE/'source-review.md').read_text(encoding='utf-8'),http_checks=read('source-http-checks.json'),provider_attempts=read('provider-attempts.json'),audit_contract='Separate local Codex self-audit, not independent external review. No tools or new facts during semantic assessment. Challenge entity boundary, registry parent, every finding and question, function authority, denominator integrity, source limits and service layers.')
write('audit-evidence-pack.json',pack)
names=['codex.result.json','codex.validation.json','comparison.json','codex.prompt.md','input-context.json','source-review.md','source-http-checks.json','provider-attempts.json','audit-evidence-pack.json']
write('audit-freeze.json',dict(model_id='WM-ACT-037',frozen_at=datetime.now(timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ'),sha256={n:digest(HERE/n) for n in names},adjudication_tool_sha256=digest(ROOT/'tools/adjudicate_model_research.py'),plan_schema_sha256=hashlib.sha256(json.dumps(PLAN_SCHEMA,sort_keys=True).encode()).hexdigest()))
print(json.dumps(read('audit-freeze.json'),indent=2))
print('Complete frozen result is the authored result already in context. No-tools semantic assessment begins after this call.')
