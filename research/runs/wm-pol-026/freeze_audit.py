"""Freeze the evidence using the repository's adjudication helper."""
import hashlib
import json
import sys
from datetime import datetime, timezone
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
sys.path.insert(0, str(ROOT/'tools'))
from adjudicate_model_research import compact_result, PLAN_SCHEMA

def read(name):
    return json.loads((HERE/name).read_text(encoding='utf-8'))

def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()

def write(name,value):
    (HERE/name).write_text(json.dumps(value,ensure_ascii=True,indent=2)+'\n',encoding='utf-8')

assert read('codex.validation.json')['valid']
pack=dict(model_id='WM-POL-026',provider_policy=json.loads((ROOT/'research/provider-policy.json').read_text(encoding='utf-8')),providers={'codex':compact_result(read('codex.result.json'))},full_result=read('codex.result.json'),comparison=read('comparison.json'),frozen_context=read('boundary-context.json'),source_review=(HERE/'source-review.md').read_text(encoding='utf-8'),http_checks=read('source-http-checks.json'),audit_contract='Separate local Codex self-audit of frozen input, not independent external review. No tools or new facts during semantic assessment. Challenge all questions, functions, boundary, authority, release and finality, confidentiality, source limits and conformance. Serialize assessment afterward with PLAN_SCHEMA.')
write('audit-evidence-pack.json',pack)
write('audit-freeze.json',dict(model_id='WM-POL-026',frozen_at=datetime.now(timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ'),sha256={n:digest(HERE/n) for n in ['codex.result.json','codex.validation.json','comparison.json','boundary-context.json','source-review.md','source-http-checks.json','audit-evidence-pack.json']},adjudication_tool_sha256=digest(ROOT/'tools/adjudicate_model_research.py'),plan_schema_sha256=hashlib.sha256(json.dumps(PLAN_SCHEMA,sort_keys=True).encode()).hexdigest()))
print(json.dumps(read('audit-freeze.json'),indent=2))
print('Frozen. Semantic no-tools assessment begins after this tool call.')
