"""Freeze the complete local evidence pack using repository adjudication helpers."""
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
def write(name,value):
    (HERE/name).write_text(json.dumps(value,ensure_ascii=True,indent=2)+'\n',encoding='utf-8')

result=read('codex.result.json')
assert read('codex.validation.json')['valid']
write('audit-evidence-pack.json',dict(model_id='WM-EAR-008',provider_policy=json.loads((ROOT/'research/provider-policy.json').read_text(encoding='utf-8')),providers={'codex':compact_result(result)},full_result=result,comparison=read('comparison.json'),frozen_context=frozen_context(HERE/'codex.prompt.md'),source_review=(HERE/'source-review.md').read_text(encoding='utf-8'),boundary_design=(HERE/'boundary-design.md').read_text(encoding='utf-8'),acceptance_design=(HERE/'acceptance-design.md').read_text(encoding='utf-8'),http_checks=read('source-http-checks.json'),audit_contract='Separate local Codex self-audit. No tools or new facts during semantic assessment. Not independent external review. Challenge event root, identity, all questions and functions, source/profile differences, absence inference, quantities, disclosure, retention and artifacts.'))
names=['codex.result.json','codex.validation.json','codex.prompt.md','comparison.json','source-review.md','boundary-design.md','acceptance-design.md','source-http-checks.json','provider-attempts.json','frozen-context.json','audit-evidence-pack.json']
write('audit-freeze.json',dict(model_id='WM-EAR-008',frozen_at=datetime.now(timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ'),sha256={n:digest(HERE/n) for n in names},adjudication_tool_sha256=digest(ROOT/'tools/adjudicate_model_research.py'),plan_schema_sha256=hashlib.sha256(json.dumps(PLAN_SCHEMA,sort_keys=True).encode()).hexdigest()))
print(json.dumps(read('audit-freeze.json'),indent=2))
print('Full authored result and evidence are frozen. Semantic no-tools assessment starts after this call.')
