"""Freeze the complete evidence for a separate local no-tools assessment."""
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

def write(name, value):
    (HERE/name).write_text(json.dumps(value,ensure_ascii=True,indent=2)+'\n',encoding='utf-8')

assert read('codex.validation.json')['valid']
result=read('codex.result.json')
fields={d['id'] for b in result['structure']['bundles'] for l in b['layers'] for f in l['findings'] for d in f['data_elements']}
assert all(a in fields for b in result['structure']['bundles'] for l in b['layers'] for f in l['findings'] for q in f['questions'] for a in q['answer_data'])
payload=dict(model_id='WM-LIV-010',provider_policy=json.loads((ROOT/'research/provider-policy.json').read_text(encoding='utf-8')),providers={'codex':compact_result(result)},full_result=result,comparison=read('comparison.json'),frozen_context=frozen_context(HERE/'codex.prompt.md'),source_review=(HERE/'source-review.md').read_text(encoding='utf-8'),http_checks=read('source-http-checks.json'),audit_contract='Separate Codex local self-audit, not independent external review. No tools or new facts during semantic assessment. Challenge habitat occurrence versus type and representation; all 48 questions, functions, composition and service rules; evidence limits, continuity, access and retention. Return repository PLAN_SCHEMA without additions from waived providers.')
write('audit-evidence-pack.json',payload)
write('audit-freeze.json',dict(model_id='WM-LIV-010',frozen_at=datetime.now(timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ'),sha256={n:digest(HERE/n) for n in ['codex.result.json','codex.validation.json','comparison.json','codex.prompt.md','registry-context.json','source-review.md','source-http-checks.json','provider-attempts.json','audit-evidence-pack.json']},adjudication_tool_sha256=digest(ROOT/'tools/adjudicate_model_research.py'),plan_schema_sha256=hashlib.sha256(json.dumps(PLAN_SCHEMA,sort_keys=True).encode()).hexdigest()))
# Reuse the example's schema-and-freeze binding helper, without external CLI calls.
helper=(ROOT/'research/runs/wm-pol-017/record_adjudication.py').read_text(encoding='utf-8').replace('WM-POL-017','WM-LIV-010')
(HERE/'record_adjudication.py').write_text(helper,encoding='utf-8')
print(json.dumps(read('audit-freeze.json'),indent=2))
print('Freeze complete. Semantic no-tools audit begins after this tool call.')
