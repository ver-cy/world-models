"""Freeze local evidence with repository adjudication helpers, without providers."""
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
payload=dict(model_id='WM-OBJ-015',full_result=read('codex.result.json'),providers={'codex':compact_result(read('codex.result.json'))},comparison=read('comparison.json'),frozen_context=frozen_context(HERE/'codex.prompt.md'),frozen_registry=read('frozen-registry.json'),source_review=(HERE/'source-review.md').read_text(encoding='utf-8'),http_checks=read('source-http-checks.json'),provider_attempts=read('provider-attempts.json'),provider_policy=json.loads((ROOT/'research/provider-policy.json').read_text(encoding='utf-8')),audit_contract='Separate local Codex no-tools semantic assessment after this freeze. No new facts, browsing, commands or file reads during assessment. Not independent review. Challenge every finding/question, functions, identity granularity, neighbor ownership, source limits, safety authority, retention and all service layers. Serialize decisions against PLAN_SCHEMA only after assessment.')
write('audit-evidence-pack.json',payload)
names=['codex.result.json','codex.validation.json','comparison.json','frozen-registry.json','codex.prompt.md','source-review.md','source-http-checks.json','provider-attempts.json','audit-evidence-pack.json']
write('audit-freeze.json',dict(model_id='WM-OBJ-015',frozen_at=datetime.now(timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ'),sha256={n:digest(HERE/n) for n in names},adjudication_tool_sha256=digest(ROOT/'tools/adjudicate_model_research.py'),plan_schema_sha256=hashlib.sha256(json.dumps(PLAN_SCHEMA,sort_keys=True).encode()).hexdigest()))
print(json.dumps(read('audit-freeze.json'),indent=2))
print('Frozen evidence complete. Begin no-tools semantic assessment after this call.')
