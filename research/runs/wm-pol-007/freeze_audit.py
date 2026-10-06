"""Freeze one local audit with the repository adjudication schema and helpers."""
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
def write(name,obj):
    (HERE/name).write_text(json.dumps(obj,ensure_ascii=True,indent=2)+'\n',encoding='utf-8')
def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()
result=read('codex.result.json')
pack=dict(model_id='WM-POL-007',provider_policy=json.loads((ROOT/'research/provider-policy.json').read_text(encoding='utf-8')),providers={'codex':compact_result(result)},full_result=result,comparison=read('comparison.json'),frozen_context=frozen_context(HERE/'codex.prompt.md'),source_review=(HERE/'source-review.md').read_text(encoding='utf-8'),boundary_reconciliation=(HERE/'boundary-reconciliation.md').read_text(encoding='utf-8'),http_checks=read('source-http-checks.json'),audit_contract='Separate local Codex self-audit of frozen evidence. No browsing, commands, reads or other tools during semantic assessment. No new facts. Not independent external review. Challenge all questions, authority, safety boundary, legacy reconciliation, source claims, services and omissions. Use repository PLAN_SCHEMA.')
write('audit-evidence-pack.json',pack)
names=['codex.result.json','codex.validation.json','comparison.json','codex.prompt.md','source-review.md','boundary-reconciliation.md','source-http-checks.json','provider-attempts.json','audit-evidence-pack.json']
freeze=dict(model_id='WM-POL-007',frozen_at=datetime.now(timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ'),sha256={n:digest(HERE/n) for n in names},adjudication_tool_sha256=digest(ROOT/'tools/adjudicate_model_research.py'),plan_schema_sha256=hashlib.sha256(json.dumps(PLAN_SCHEMA,sort_keys=True).encode()).hexdigest())
write('audit-freeze.json',freeze)
print(json.dumps(freeze,indent=2))
print('Frozen. Separate no-tools semantic assessment begins after this call.')
