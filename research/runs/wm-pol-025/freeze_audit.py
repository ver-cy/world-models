"""Freeze the complete local evidence pack using repository adjudication helpers."""
import hashlib
import json
import sys
from datetime import datetime, timezone
from pathlib import Path

HERE=Path(__file__).resolve().parent
ROOT=HERE.parents[2]
sys.path.insert(0,str(ROOT/'tools'))
from adjudicate_model_research import compact_result, frozen_context, PLAN_SCHEMA

def read(path):
    return json.loads(path.read_text(encoding='utf-8'))

def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()

def write(name,value):
    (HERE/name).write_text(json.dumps(value,ensure_ascii=True,indent=2)+'\n',encoding='utf-8')

result=read(HERE/'codex.result.json')
payload=dict(model_id='WM-POL-025',provider_policy=read(ROOT/'research/provider-policy.json'),providers={'codex':compact_result(result)},full_result=result,comparison=read(HERE/'comparison.json'),frozen_context=frozen_context(HERE/'codex.prompt.md'),registry_context=read(HERE/'registry-context.json'),boundary_design=(HERE/'boundary-design.md').read_text(encoding='utf-8'),source_review=(HERE/'source-review.md').read_text(encoding='utf-8'),http_checks=read(HERE/'source-http-checks.json'),audit_contract='Separate local Codex self-audit of frozen evidence. No tools or new facts during semantic assessment. Not independent external review. Challenge all nodes, fields and functions against the parent boundary, legal effect, privacy, identity, source limits and conformance claims.')
write('audit-evidence-pack.json',payload)
names=['codex.result.json','codex.validation.json','codex.prompt.md','registry-context.json','boundary-design.md','comparison.json','source-review.md','source-http-checks.json','audit-evidence-pack.json']
write('audit-freeze.json',dict(model_id='WM-POL-025',frozen_at=datetime.now(timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ'),sha256={n:digest(HERE/n) for n in names},adjudication_tool_sha256=digest(ROOT/'tools/adjudicate_model_research.py'),plan_schema_sha256=hashlib.sha256(json.dumps(PLAN_SCHEMA,sort_keys=True).encode()).hexdigest()))
print(json.dumps(read(HERE/'audit-freeze.json'),indent=2))
print('Complete evidence frozen. Semantic no-tools audit begins after this tool call.')
