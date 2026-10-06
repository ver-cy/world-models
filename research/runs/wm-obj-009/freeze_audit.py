"""Freeze a complete pack using repository no-tools adjudication helpers."""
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
payload={'model_id':'WM-OBJ-009','provider_policy':read(ROOT/'research/provider-policy.json'),
 'providers':{'codex':compact_result(result)},'full_result':result,
 'comparison':read(HERE/'comparison.json'),'frozen_context':frozen_context(HERE/'codex.prompt.md'),
 'source_review':(HERE/'source-review.md').read_text(encoding='utf-8'),
 'boundary_design':(HERE/'boundary-design.md').read_text(encoding='utf-8'),
 'acceptance_design':(HERE/'acceptance-design.md').read_text(encoding='utf-8'),
 'http_checks':read(HERE/'source-http-checks.json'),
 'audit_contract':'Separate local Codex self-audit after freeze. No tools, browsing or new facts during semantic assessment. Not independent external review. Inspect both entity profiles, all questions and functions, neighbor ownership, physical measurement, authority, access, retention, evidence identity and source limitations.'}
write('audit-evidence-pack.json',payload)
write('audit-freeze.json',{'model_id':'WM-OBJ-009','frozen_at':datetime.now(timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ'),
 'sha256':{name:digest(HERE/name) for name in ('codex.result.json','codex.validation.json','codex.prompt.md','comparison.json','provider-attempts.json','source-review.md','boundary-design.md','acceptance-design.md','source-http-checks.json','audit-evidence-pack.json')},
 'adjudication_tool_sha256':digest(ROOT/'tools/adjudicate_model_research.py'),
 'plan_schema_sha256':hashlib.sha256(json.dumps(PLAN_SCHEMA,sort_keys=True).encode()).hexdigest()})
print(json.dumps(read(HERE/'audit-freeze.json'),indent=2))
print('Evidence frozen. Semantic no-tools assessment begins after this call.')
