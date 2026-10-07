"""Freeze local evidence using repository adjudication helpers; no provider call."""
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
pack={'model_id':'WM-SPC-002','full_result':read('codex.result.json'),
 'providers':{'codex':compact_result(read('codex.result.json'))},
 'comparison':read('comparison.json'),
 'frozen_context':frozen_context(HERE/'codex.prompt.md'),
 'provider_policy':json.loads((ROOT/'research/provider-policy.json').read_text(encoding='utf-8')),
 'provider_attempts':read('provider-attempts.json'),
 'source_review':(HERE/'source-review.md').read_text(encoding='utf-8'),
 'http_checks':read('source-http-checks.json'),
 'audit_contract':'Separate local Codex self-audit, not independent external review. Assess the frozen content without tools or new facts. Challenge every finding, question, function, composition link, service rule, boundary, source limitation and coverage gap. Serialize a PLAN_SCHEMA plan only after semantic assessment.'}
write('audit-evidence-pack.json',pack)
write('audit-freeze.json',{'model_id':'WM-SPC-002','frozen_at':datetime.now(timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ'),
 'sha256':{n:digest(HERE/n) for n in ['codex.result.json','codex.validation.json','codex.prompt.md','comparison.json','provider-attempts.json','frozen-registry.json','frozen-relations.json','source-review.md','source-http-checks.json','audit-evidence-pack.json']},
 'adjudication_tool_sha256':digest(ROOT/'tools/adjudicate_model_research.py'),
 'plan_schema_sha256':hashlib.sha256(json.dumps(PLAN_SCHEMA,sort_keys=True).encode()).hexdigest()})
print(json.dumps(read('audit-freeze.json'),indent=2))
print('Evidence frozen. No-tools semantic assessment begins after this tool call.')
