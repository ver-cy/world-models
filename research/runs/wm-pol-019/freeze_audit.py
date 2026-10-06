"""Freeze only this model's evidence for a separate local no-tools audit."""
import hashlib
import json
import sys
from datetime import datetime, timezone
from pathlib import Path

HERE=Path(__file__).resolve().parent
ROOT=HERE.parents[2]
sys.path.insert(0,str(ROOT/'tools'))
from adjudicate_model_research import PLAN_SCHEMA, compact_result, frozen_context

def read(name):
    return json.loads((HERE/name).read_text(encoding='utf-8'))
def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()
def write(name,value):
    (HERE/name).write_text(json.dumps(value,ensure_ascii=True,indent=2)+'\n',encoding='utf-8')

result=read('codex.result.json')
assert read('codex.validation.json')['valid']
pack=dict(model_id='WM-POL-019',provider_policy=json.loads((ROOT/'research/provider-policy.json').read_text(encoding='utf-8')),providers={'codex':compact_result(result)},full_result=result,comparison=read('comparison.json'),frozen_context=frozen_context(HERE/'codex.prompt.md'),source_review=(HERE/'source-review.md').read_text(encoding='utf-8'),http_checks=read('source-http-checks.json'),audit_contract='Separate Codex local self-audit after freeze. No tools, new facts or external provider attribution during semantic assessment. Challenge document-versus-transaction boundary, case containment, all questions and functions, authority, legal effects, access, retention and source limits. Return PLAN_SCHEMA plan; no additions or high confidence.')
write('audit-evidence-pack.json',pack)
names=['codex.result.json','codex.validation.json','comparison.json','codex.prompt.md','provider-attempts.json','source-review.md','source-http-checks.json','audit-evidence-pack.json']
freeze=dict(model_id='WM-POL-019',frozen_at=datetime.now(timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ'),sha256={n:digest(HERE/n) for n in names},adjudication_tool_sha256=digest(ROOT/'tools/adjudicate_model_research.py'),plan_schema_sha256=hashlib.sha256(json.dumps(PLAN_SCHEMA,sort_keys=True).encode()).hexdigest())
write('audit-freeze.json',freeze)
print(json.dumps(freeze,indent=2))
print('Evidence frozen. Audit assessment begins after this tool call with no tools or new facts.')
