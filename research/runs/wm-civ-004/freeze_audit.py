"""Freeze one complete audit pack using repository adjudication helpers."""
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
def write(name,obj):
    (HERE/name).write_text(json.dumps(obj,ensure_ascii=True,indent=2)+'\n',encoding='utf-8')
result=read('codex.result.json')
assert read('codex.validation.json')['valid']
payload=dict(model_id='WM-CIV-004',provider_policy=json.loads((ROOT/'research/provider-policy.json').read_text(encoding='utf-8')),providers={'codex':compact_result(result)},full_result=result,comparison=read('comparison.json'),frozen_context=frozen_context(HERE/'codex.prompt.md'),input_context=read('input-context.json'),source_review=(HERE/'source-review.md').read_text(encoding='utf-8'),http_checks=read('source-http-checks.json'),audit_contract='Separate local Codex no-tools semantic self-audit after freeze; no browsing, commands, new facts or external reviewer. Challenge aggregate scope, optional facets, all questions, functions, composition, service rules, privacy, uncertainty, source support and stated gaps.')
write('audit-evidence-pack.json',payload)
names=['codex.result.json','codex.validation.json','comparison.json','codex.prompt.md','input-context.json','source-review.md','source-http-checks.json','audit-evidence-pack.json']
freeze=dict(model_id='WM-CIV-004',frozen_at=datetime.now(timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ'),sha256={n:digest(HERE/n) for n in names},adjudication_tool_sha256=digest(ROOT/'tools/adjudicate_model_research.py'),plan_schema_sha256=hashlib.sha256(json.dumps(PLAN_SCHEMA,sort_keys=True).encode()).hexdigest())
write('audit-freeze.json',freeze)
print(json.dumps(freeze,indent=2))
print('Evidence frozen. Semantic audit begins after this tool call; serialization follows that assessment.')
