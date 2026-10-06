"""Freeze validated evidence for a separate local no-tools semantic assessment."""
import hashlib
import json
import sys
from datetime import datetime, timezone
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
sys.path.insert(0, str(ROOT / 'tools'))
from adjudicate_model_research import compact_result, frozen_context, PLAN_SCHEMA

def read(name):
    return json.loads((HERE/name).read_text(encoding='utf-8'))
def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()
def write(name,value):
    (HERE/name).write_text(json.dumps(value,ensure_ascii=True,indent=2)+'\n',encoding='utf-8')

assert read('codex.validation.json')['valid']
result=read('codex.result.json')
payload=dict(model_id='WM-PER-004',provider_policy=json.loads((ROOT/'research/provider-policy.json').read_text(encoding='utf-8')),providers={'codex':compact_result(result)},full_result=result,comparison=read('comparison.json'),frozen_context=frozen_context(HERE/'codex.prompt.md'),context_snapshot=read('context-snapshot.json'),source_review=(HERE/'source-review.md').read_text(encoding='utf-8'),http_checks=read('source-http-checks.json'),audit_contract='Separate local Codex self-audit, not independent external review. During semantic assessment use no tools and add no facts. Challenge typed context aggregate, all 36 questions, six functions, legacy reconciliation, authority, privacy, retention, source support and mapping limitations. Return repository PLAN_SCHEMA plan.')
write('audit-evidence-pack.json',payload)
names=['codex.result.json','codex.validation.json','codex.prompt.md','context-snapshot.json','comparison.json','source-review.md','source-http-checks.json','provider-attempts.json','audit-evidence-pack.json']
write('audit-freeze.json',dict(model_id='WM-PER-004',frozen_at=datetime.now(timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ'),sha256={name:digest(HERE/name) for name in names},adjudication_tool_sha256=digest(ROOT/'tools/adjudicate_model_research.py'),plan_schema_sha256=hashlib.sha256(json.dumps(PLAN_SCHEMA,sort_keys=True).encode()).hexdigest()))
print(json.dumps(read('audit-freeze.json'),indent=2))
print('Assessment starts after this tool call. Frozen question surface:')
for b in result['structure']['bundles']:
    for l in b['layers']:
        for f in l['findings']:
            print(f['id']+': '+f['description'])
            for q in f['questions']: print('  '+q['text'])
print('Functions: '+', '.join(f['id'] for f in result['functions']))
