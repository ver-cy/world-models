"""Freeze local evidence using repository adjudication helpers; no provider call."""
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
result=read('codex.result.json')
checks=dict(model_id='WM-AI-011',status='not-run-sandbox-restriction',attempted_count=0,http_200_count=0,source_count=len(result['sources']),method='Direct HTTP checks were not attempted under the owner-declared sandbox restriction; no HTTP status measurements exist.',sources=[dict(source_id=s['id'],url=s['url'],http_status=None,status='not-attempted') for s in result['sources']])
write('source-http-checks.json',checks)
pack=dict(model_id='WM-AI-011',provider_policy=json.loads((ROOT/'research/provider-policy.json').read_text(encoding='utf-8')),providers={'codex':compact_result(result)},full_result=result,comparison=read('comparison.json'),frozen_context=frozen_context(HERE/'codex.prompt.md'),source_review=(HERE/'source-review.md').read_text(encoding='utf-8'),http_checks=checks,boundary_design=(HERE/'boundary-design.md').read_text(encoding='utf-8'),acceptance_design=(HERE/'acceptance-design.md').read_text(encoding='utf-8'),audit_contract='Separate local Codex semantic self-audit after freeze. No tools, new facts or independent-provider claims during semantic assessment. Return a PLAN_SCHEMA plan; do not add findings or functions.')
write('audit-evidence-pack.json',pack)
names=['codex.result.json','codex.validation.json','comparison.json','codex.prompt.md','registry-context.json','provider-attempts.json','source-review.md','source-http-checks.json','boundary-design.md','acceptance-design.md','audit-evidence-pack.json']
freeze=dict(model_id='WM-AI-011',frozen_at=datetime.now(timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ'),sha256={name:digest(HERE/name) for name in names},adjudication_tool_sha256=digest(ROOT/'tools/adjudicate_model_research.py'),plan_schema_sha256=hashlib.sha256(json.dumps(PLAN_SCHEMA,sort_keys=True).encode()).hexdigest())
write('audit-freeze.json',freeze)
print(json.dumps(freeze,indent=2))
print('Frozen local semantic audit begins after this tool call; full content was authored and reviewed in this conversation.')
