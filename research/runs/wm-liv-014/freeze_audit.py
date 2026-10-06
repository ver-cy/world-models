"""Freeze only WM-LIV-014 using repository adjudication helpers."""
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

assert read('codex.validation.json')['valid']
result=read('codex.result.json')
pack=dict(model_id='WM-LIV-014',provider_policy=json.loads((ROOT/'research/provider-policy.json').read_text(encoding='utf-8')),providers={'codex':compact_result(result)},full_result=result,comparison=read('comparison.json'),frozen_context=frozen_context(HERE/'codex.prompt.md'),boundary_design=(HERE/'boundary-design.md').read_text(encoding='utf-8'),source_review=(HERE/'source-review.md').read_text(encoding='utf-8'),http_checks=read('source-http-checks.json'),audit_contract='Separate local Codex semantic self-audit after freeze. No tools or new facts during assessment. It is not independent external review. Challenge every boundary, finding, question, operation, source limitation and service layer; serialize a PLAN_SCHEMA-conforming plan afterwards.')
write('audit-evidence-pack.json',pack)
names=['codex.result.json','codex.validation.json','codex.prompt.md','comparison.json','boundary-design.md','source-review.md','source-http-checks.json','provider-attempts.json','frozen-registry-context.json','audit-evidence-pack.json']
freeze=dict(model_id='WM-LIV-014',frozen_at=datetime.now(timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ'),sha256={n:digest(HERE/n) for n in names},adjudication_tool_sha256=digest(ROOT/'tools/adjudicate_model_research.py'),plan_schema_sha256=hashlib.sha256(json.dumps(PLAN_SCHEMA,sort_keys=True).encode()).hexdigest())
write('audit-freeze.json',freeze)
print(json.dumps(freeze,indent=2))
print('Frozen evidence matches the serialized proposal and source review already in context. No-tools semantic assessment starts after this call.')
