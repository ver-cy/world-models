"""Freeze a local no-tools audit pack using repository adjudication helpers."""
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
result=read('codex.result.json')
pack=dict(model_id='WM-POL-002',provider_policy=json.loads((ROOT/'research/provider-policy.json').read_text(encoding='utf-8')),providers={'codex':compact_result(result)},full_result=result,comparison=read('comparison.json'),frozen_context=frozen_context(HERE/'codex.prompt.md'),original_context=read('input-context.json'),source_review=(HERE/'source-review.md').read_text(encoding='utf-8'),http_checks=read('source-http-checks.json'),audit_contract='Separate local Codex no-tools self-audit of frozen evidence. No new facts, browsing, commands or file reads during semantic assessment. Not independent external review. Challenge subject kind, pattern/execution boundary, legal effects, all questions and functions, legacy reconciliation, source limits, artifact identity, access and retention. Produce repository PLAN_SCHEMA plan.')
write('audit-evidence-pack.json',pack)
write('audit-freeze.json',dict(model_id='WM-POL-002',frozen_at=datetime.now(timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ'),sha256={n:digest(HERE/n) for n in ['codex.result.json','codex.validation.json','comparison.json','codex.prompt.md','input-context.json','source-review.md','source-http-checks.json','provider-attempts.json','audit-evidence-pack.json']},adjudication_tool_sha256=digest(ROOT/'tools/adjudicate_model_research.py'),plan_schema_sha256=hashlib.sha256(json.dumps(PLAN_SCHEMA,sort_keys=True).encode()).hexdigest()))
print(json.dumps(read('audit-freeze.json'),indent=2))
for b in result['structure']['bundles']:
    for layer in b['layers']:
        for f in layer['findings']:
            print(f['id'], f['name'], f['description'])
            for q in f['questions']:
                print(' ',q['kind'],q['text'])
print('Full result, function contracts, service rules and context frozen. No-tools semantic assessment begins after this tool call.')
