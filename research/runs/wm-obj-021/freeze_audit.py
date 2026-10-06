"""Freeze local audit evidence using repository adjudication helpers only."""
import hashlib
import json
import sys
from datetime import datetime, timezone
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
sys.path.insert(0, str(ROOT/'tools'))
from adjudicate_model_research import compact_result, frozen_context, PLAN_SCHEMA

def read(name):
    return json.loads((HERE/name).read_text(encoding='utf-8'))

def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()

def write(name, value):
    (HERE/name).write_text(json.dumps(value,ensure_ascii=True,indent=2)+'\n',encoding='utf-8')

assert read('codex.validation.json')['valid']
payload=dict(model_id='WM-OBJ-021', provider_policy=json.loads((ROOT/'research/provider-policy.json').read_text(encoding='utf-8')), providers={'codex':compact_result(read('codex.result.json'))}, full_result=read('codex.result.json'), comparison=read('comparison.json'), frozen_context=frozen_context(HERE/'codex.prompt.md'), source_review=(HERE/'source-review.md').read_text(encoding='utf-8'), http_checks=read('source-http-checks.json'), provider_attempts=read('provider-attempts.json'), audit_contract='Separate local Codex self-audit; no tools, new facts or outside information during semantic assessment. Not independent external review. Challenge load and equipment identity, containment and shipment ownership, partial observations, custody, safety, local functions, access, retention and source limitations.')
write('audit-evidence-pack.json',payload)
names=['codex.result.json','codex.validation.json','comparison.json','codex.prompt.md','source-review.md','source-http-checks.json','provider-attempts.json','boundary-design.md','acceptance-design.md','audit-evidence-pack.json']
freeze=dict(model_id='WM-OBJ-021',frozen_at=datetime.now(timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ'),sha256={n:digest(HERE/n) for n in names},adjudication_tool_sha256=digest(ROOT/'tools/adjudicate_model_research.py'),plan_schema_sha256=hashlib.sha256(json.dumps(PLAN_SCHEMA,sort_keys=True).encode()).hexdigest())
write('audit-freeze.json',freeze)
print(json.dumps(freeze,indent=2))
print('Local no-tools semantic assessment begins after this tool call; all candidate content was serialized from the reviewed design.')
