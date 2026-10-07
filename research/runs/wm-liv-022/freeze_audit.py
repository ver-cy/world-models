"""Freeze this run for a separate local no-tools semantic audit."""
import hashlib
import json
import sys
from datetime import datetime, timezone
from pathlib import Path

HERE=Path(__file__).resolve().parent
ROOT=HERE.parents[2]
sys.path.insert(0,str(ROOT/'tools'))
from adjudicate_model_research import compact_result, frozen_context, PLAN_SCHEMA

def read(path):
    return json.loads(path.read_text(encoding='utf-8'))

def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()

def write(name,value):
    (HERE/name).write_text(json.dumps(value,ensure_ascii=True,indent=2)+'\n',encoding='utf-8')

result=read(HERE/'codex.result.json')
assert read(HERE/'codex.validation.json')['valid']
payload=dict(model_id='WM-LIV-022',provider_policy=read(ROOT/'research/provider-policy.json'),providers={'codex':compact_result(result)},full_result=result,comparison=read(HERE/'comparison.json'),frozen_context=frozen_context(HERE/'codex.prompt.md'),source_review=(HERE/'source-review.md').read_text(encoding='utf-8'),http_checks=read(HERE/'source-http-checks.json'),audit_contract='Separate local Codex self-audit; no tools or new facts during semantic assessment. Challenge every boundary, finding, question, candidate field, artifact, function, service rule and omission. This is not independent external review.')
write('audit-evidence-pack.json',payload)
write('audit-freeze.json',dict(model_id='WM-LIV-022',frozen_at=datetime.now(timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ'),sha256={name:digest(HERE/name) for name in ('codex.result.json','codex.validation.json','codex.prompt.md','registry-context.json','comparison.json','source-review.md','source-http-checks.json','provider-attempts.json','audit-evidence-pack.json')},adjudication_tool_sha256=digest(ROOT/'tools/adjudicate_model_research.py'),plan_schema_sha256=hashlib.sha256(json.dumps(PLAN_SCHEMA,sort_keys=True).encode()).hexdigest()))
record=(ROOT/'research/runs/wm-pol-017/record_adjudication.py').read_text(encoding='utf-8').replace('WM-POL-017','WM-LIV-022')
(HERE/'record_adjudication.py').write_text(record,encoding='utf-8')
print(json.dumps(read(HERE/'audit-freeze.json'),indent=2))
print('Evidence frozen. The separate no-tools semantic audit begins after this tool call.')
