"""Freeze this run using repository no-tools adjudication helpers."""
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
pack=dict(model_id='WM-XCT-015',provider_policy=json.loads((ROOT/'research/provider-policy.json').read_text(encoding='utf-8')),
    providers={'codex':compact_result(result)},full_result=result,comparison=read('comparison.json'),
    frozen_context=frozen_context(HERE/'codex.prompt.md'),
    source_review=(HERE/'source-review.md').read_text(encoding='utf-8'),
    boundary_reconciliation=(HERE/'boundary-design.md').read_text(encoding='utf-8'),
    acceptance_design=(HERE/'acceptance-design.md').read_text(encoding='utf-8'),
    http_checks=read('source-http-checks.json'),
    audit_contract='Separate local Codex self-audit, not independent review. After this freeze, perform semantic assessment without tools or new facts. Challenge the pattern boundary, inbound relation, every finding and question, operations, identity, source scope, retention, proof claims, services and omissions. Return PLAN_SCHEMA with no external-provider additions.')
write('audit-evidence-pack.json',pack)
names=['codex.result.json','codex.validation.json','comparison.json','codex.prompt.md','source-review.md','source-http-checks.json','boundary-design.md','acceptance-design.md','audit-evidence-pack.json']
freeze=dict(model_id='WM-XCT-015',frozen_at=datetime.now(timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ'),sha256={n:digest(HERE/n) for n in names},adjudication_tool_sha256=digest(ROOT/'tools/adjudicate_model_research.py'),plan_schema_sha256=hashlib.sha256(json.dumps(PLAN_SCHEMA,sort_keys=True).encode()).hexdigest())
write('audit-freeze.json',freeze)
print(json.dumps(freeze,indent=2))
print(json.dumps({'model':result['model'],'findings':[{'id':f['id'],'description':f['description'],'questions':[q['text'] for q in f['questions']]} for b in result['structure']['bundles'] for l in b['layers'] for f in l['findings']],'functions':result['functions'],'coverage':result['coverage']},indent=2))
print('Freeze complete. Local no-tools semantic assessment begins after this call; all full input content is also in the preceding authoring context.')
