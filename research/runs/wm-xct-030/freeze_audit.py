"""Freeze this run for a separate local no-tools semantic assessment."""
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

def write(name,data):
    (HERE/name).write_text(json.dumps(data,ensure_ascii=True,indent=2)+'\n',encoding='utf-8')

payload=dict(model_id='WM-XCT-030',provider_policy=json.loads((ROOT/'research/provider-policy.json').read_text(encoding='utf-8')),
    providers={'codex':compact_result(read('codex.result.json'))},full_result=read('codex.result.json'),
    frozen_context=frozen_context(HERE/'codex.prompt.md'),comparison=read('comparison.json'),
    source_review=(HERE/'source-review.md').read_text(encoding='utf-8'),http_checks=read('source-http-checks.json'),
    boundary_design=(HERE/'boundary-design.md').read_text(encoding='utf-8'),
    acceptance_design=(HERE/'acceptance-design.md').read_text(encoding='utf-8'),
    audit_contract='Separate local Codex self-audit after freezing. No browsing, commands, file reads or tools during semantic assessment; no new facts. Review all findings, questions, functions and service rules against boundary, source limits, identity, authority, privacy, lifecycle races and protocol assumptions. Not independent external review.')
write('audit-evidence-pack.json',payload)
names=['codex.result.json','codex.validation.json','codex.prompt.md','comparison.json','source-review.md','source-http-checks.json','boundary-design.md','acceptance-design.md','provider-attempts.json','audit-evidence-pack.json']
freeze=dict(model_id='WM-XCT-030',frozen_at=datetime.now(timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ'),sha256={name:digest(HERE/name) for name in names},adjudication_tool_sha256=digest(ROOT/'tools/adjudicate_model_research.py'),plan_schema_sha256=hashlib.sha256(json.dumps(PLAN_SCHEMA,sort_keys=True).encode()).hexdigest())
write('audit-freeze.json',freeze)
print(json.dumps(freeze,indent=2))
print(json.dumps(payload['providers']['codex'],indent=2))
print('Frozen context: '+json.dumps(payload['frozen_context']))
print('No-tools semantic assessment begins after this tool result.')
