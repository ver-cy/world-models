"""Freeze the local evidence using repository adjudication helpers; no provider call."""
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

checker=(ROOT/'research/runs/wm-pol-017/check_sources.py').read_text(encoding='utf-8').replace('WM-POL-017','WM-ACT-019')
(HERE/'check_sources.py').write_text(checker,encoding='utf-8')
result=read('codex.result.json')
assert read('codex.validation.json')['valid']
payload=dict(model_id='WM-ACT-019',provider_policy=json.loads((ROOT/'research/provider-policy.json').read_text(encoding='utf-8')),providers={'codex':compact_result(result)},full_result=result,comparison=read('comparison.json'),frozen_context=frozen_context(HERE/'codex.prompt.md'),boundary_context=read('boundary-context.json'),boundary_reconciliation=(HERE/'boundary-reconciliation.md').read_text(encoding='utf-8'),source_review=(HERE/'source-review.md').read_text(encoding='utf-8'),http_checks=read('source-http-checks.json'),audit_contract='Separate local Codex semantic self-audit after freeze. No tools, browsing or new facts during assessment. Not independent external review. Challenge every finding, question, function, relation and service section; emit a PLAN_SCHEMA plan. Serialization and deterministic checks occur after assessment.')
write('audit-evidence-pack.json',payload)
names=('codex.result.json','codex.validation.json','codex.prompt.md','comparison.json','source-review.md','source-http-checks.json','boundary-context.json','boundary-reconciliation.md','provider-attempts.json','audit-evidence-pack.json')
freeze=dict(model_id='WM-ACT-019',frozen_at=datetime.now(timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ'),sha256={n:digest(HERE/n) for n in names},adjudication_tool_sha256=digest(ROOT/'tools/adjudicate_model_research.py'),plan_schema_sha256=hashlib.sha256(json.dumps(PLAN_SCHEMA,sort_keys=True).encode()).hexdigest())
write('audit-freeze.json',freeze)
print(json.dumps(freeze,indent=2))
print('Frozen finding and question coverage:')
for b in result['structure']['bundles']:
    for l in b['layers']:
        for f in l['findings']:
            print(f['id']+': '+f['description'])
            for q in f['questions']:
                print('  '+q['text'])
print('No-tools semantic assessment starts after this tool result.')
