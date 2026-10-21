"""Freeze the existing evidence for a separate local no-tools assessment."""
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
pack=dict(model_id='WM-MEM-011',provider_policy=json.loads((ROOT/'research/provider-policy.json').read_text(encoding='utf-8')),providers={'codex':compact_result(result)},full_result=result,comparison=read('comparison.json'),frozen_context=frozen_context(HERE/'codex.prompt.md'),source_review=(HERE/'source-review.md').read_text(encoding='utf-8'),http_checks=read('source-http-checks.json'),audit_contract='Separate local Codex self-audit of frozen evidence. No tools or new facts during semantic assessment. Not independent external review. Challenge relationship boundary, identity, candidate links, every question, operation, service rule, delegation, scope, retention, evidence and source claims. Return PLAN_SCHEMA-compatible decisions.')
write('audit-evidence-pack.json',pack)
freeze=dict(model_id='WM-MEM-011',frozen_at=datetime.now(timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ'),sha256={name:digest(HERE/name) for name in ['codex.result.json','codex.validation.json','comparison.json','codex.prompt.md','registry-context.json','source-review.md','source-http-checks.json','provider-attempts.json','audit-evidence-pack.json']},adjudication_tool_sha256=digest(ROOT/'tools/adjudicate_model_research.py'),plan_schema_sha256=hashlib.sha256(json.dumps(PLAN_SCHEMA,sort_keys=True).encode()).hexdigest())
write('audit-freeze.json',freeze)
print(json.dumps(freeze,indent=2))
print(json.dumps({'model':result['model'],'known_relations':read('registry-context.json')['relationship_contract'],'finding_ids':[f['id'] for b in result['structure']['bundles'] for l in b['layers'] for f in l['findings']],'counts':read('codex.validation.json')['counts'],'source_limit':pack['http_checks']['method']},indent=2))
print('Complete authored result and evidence are frozen. No-tools semantic assessment begins after this call.')
