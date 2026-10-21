"""Prepare local frozen evidence using repository adjudication helpers only."""
import hashlib
import json
import sys
from datetime import datetime, timezone
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
sys.path.insert(0, str(ROOT / 'tools'))
from adjudicate_model_research import compact_result, frozen_context, PLAN_SCHEMA

def read(name):
    return json.loads((HERE / name).read_text(encoding='utf-8'))
def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()
def write(name, data):
    (HERE / name).write_text(json.dumps(data, ensure_ascii=True, indent=2)+'\n', encoding='utf-8')

payload = dict(model_id='WM-MEM-009', provider_policy=json.loads((ROOT/'research/provider-policy.json').read_text(encoding='utf-8')),
    providers={'codex':compact_result(read('codex.result.json'))}, full_result=read('codex.result.json'),
    comparison=read('comparison.json'), frozen_context=frozen_context(HERE/'codex.prompt.md'),
    registry_context=read('registry-context.json'), provider_attempts=read('provider-attempts.json'),
    source_review=(HERE/'source-review.md').read_text(encoding='utf-8'), http_checks=read('source-http-checks.json'),
    boundary_design=(HERE/'boundary-design.md').read_text(encoding='utf-8'), acceptance_design=(HERE/'acceptance-design.md').read_text(encoding='utf-8'),
    audit_contract='Separate local Codex self-audit, not independent external review. No tools or new facts during semantic assessment. Challenge the entity boundary, all questions and functions, candidate parent, scope, authority, time, partial ordering, privacy, retention and source limits. Serialize the completed assessment afterward using PLAN_SCHEMA.')
write('audit-evidence-pack.json',payload)
names=['codex.result.json','codex.validation.json','codex.prompt.md','registry-context.json','comparison.json','provider-attempts.json','source-review.md','source-http-checks.json','boundary-design.md','acceptance-design.md','audit-evidence-pack.json']
write('audit-freeze.json',dict(model_id='WM-MEM-009',frozen_at=datetime.now(timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ'),sha256={n:digest(HERE/n) for n in names},adjudication_tool_sha256=digest(ROOT/'tools/adjudicate_model_research.py'),plan_schema_sha256=hashlib.sha256(json.dumps(PLAN_SCHEMA,sort_keys=True).encode()).hexdigest()))
print(json.dumps(read('audit-freeze.json'),indent=2))
print('Frozen evidence prepared. No-tools semantic assessment begins after this call.')
