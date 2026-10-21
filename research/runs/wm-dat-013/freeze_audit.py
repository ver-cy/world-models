"""Freeze local evidence using repository adjudication helpers; no provider call."""
import hashlib
import json
import sys
from datetime import datetime, timezone
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
sys.dont_write_bytecode = True
sys.path.insert(0, str(ROOT / 'tools'))
from adjudicate_model_research import compact_result, frozen_context, PLAN_SCHEMA

def read(name):
    return json.loads((HERE/name).read_text(encoding='utf-8'))

def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()

def write(name, value):
    (HERE/name).write_text(json.dumps(value,ensure_ascii=True,indent=2)+'\n',encoding='utf-8')

assert read('codex.validation.json')['valid']
payload = dict(model_id='WM-DAT-013', provider_policy=json.loads((ROOT/'research/provider-policy.json').read_text(encoding='utf-8')), providers={'codex':compact_result(read('codex.result.json'))}, full_result=read('codex.result.json'), comparison=read('comparison.json'), frozen_context=frozen_context(HERE/'codex.prompt.md'), source_review=(HERE/'source-review.md').read_text(encoding='utf-8'), acceptance_design=(HERE/'acceptance-design.md').read_text(encoding='utf-8'), http_checks=read('source-http-checks.json'), audit_contract='Separate local Codex no-tools self-audit. No browsing, commands, file reads or new facts during semantic assessment. Challenge boundary, parent, candidate references, all questions and functions, source scope, policy, retention and artifact identity. Not independent external review.')
write('audit-evidence-pack.json',payload)
names=['codex.result.json','codex.validation.json','codex.prompt.md','registry-context.json','provider-attempts.json','comparison.json','source-review.md','acceptance-design.md','source-http-checks.json','audit-evidence-pack.json']
freeze=dict(model_id='WM-DAT-013',frozen_at=datetime.now(timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ'),sha256={name:digest(HERE/name) for name in names},adjudication_tool_sha256=digest(ROOT/'tools/adjudicate_model_research.py'),plan_schema_sha256=hashlib.sha256(json.dumps(PLAN_SCHEMA,sort_keys=True).encode()).hexdigest())
write('audit-freeze.json',freeze)
print(json.dumps(freeze,indent=2))
print('Evidence frozen. Semantic no-tools assessment begins after this call.')
