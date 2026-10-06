"""Freeze validated evidence using repository adjudication helpers; no provider call."""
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
payload=dict(model_id='WM-MAT-002',provider_policy=json.loads((ROOT/'research/provider-policy.json').read_text(encoding='utf-8')),providers={'codex':compact_result(result)},full_result=result,comparison=read('comparison.json'),frozen_context=frozen_context(HERE/'codex.prompt.md'),source_review=(HERE/'source-review.md').read_text(encoding='utf-8'),http_checks=read('source-http-checks.json'),input_provenance=read('input-provenance.json'),audit_contract='Separate Codex local self-audit. No tools, browsing, commands, new facts or external provider during the semantic assessment. Challenge all findings, questions, operations, evidence, grade root, ownership, candidate relations, value semantics, access and retention. Use PLAN_SCHEMA; no second-provider additions. Not independent review.')
write('audit-evidence-pack.json',payload)
names=['codex.result.json','codex.validation.json','codex.prompt.md','comparison.json','source-review.md','source-http-checks.json','input-provenance.json','provider-attempts.json','boundary-design.md','audit-evidence-pack.json']
freeze=dict(model_id='WM-MAT-002',frozen_at=datetime.now(timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ'),sha256={n:digest(HERE/n) for n in names},adjudication_tool_sha256=digest(ROOT/'tools/adjudicate_model_research.py'),plan_schema_sha256=hashlib.sha256(json.dumps(PLAN_SCHEMA,sort_keys=True).encode()).hexdigest())
write('audit-freeze.json',freeze)
print(json.dumps(freeze,indent=2))
print('Finding IDs and question counts:',[(f['id'],len(f['questions'])) for b in result['structure']['bundles'] for l in b['layers'] for f in l['findings']])
print('Frozen content matches the just-authored result and evidence reviewed in context. No-tools assessment begins after this call.')
