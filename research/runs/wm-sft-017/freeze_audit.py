"""Freeze evidence for a separate local no-tools semantic audit."""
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

def write(name,value):
    (HERE/name).write_text(json.dumps(value,ensure_ascii=True,indent=2)+'\n',encoding='utf-8')

payload = {'model_id':'WM-SFT-017','full_result':read('codex.result.json'),
 'providers':{'codex':compact_result(read('codex.result.json'))},
 'provider_policy':json.loads((ROOT/'research/provider-policy.json').read_text(encoding='utf-8')),
 'provider_attempts':read('provider-attempts.json'),
 'frozen_context':frozen_context(HERE/'codex.prompt.md'),
 'comparison':read('comparison.json'),
 'source_review':(HERE/'source-review.md').read_text(encoding='utf-8'),
 'http_checks':read('source-http-checks.json'),
 'audit_contract':'Local Codex self-audit only, not independent external review. No tools or new facts during semantic assessment. Challenge each finding, question, function, composition, record boundary, source limit and service rule. Return repository PLAN_SCHEMA.'}
write('audit-evidence-pack.json',payload)
write('audit-freeze.json',{'model_id':'WM-SFT-017','frozen_at':datetime.now(timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ'),
 'sha256':{n:digest(HERE/n) for n in ('codex.result.json','codex.validation.json','codex.prompt.md','registry-context.json','comparison.json','source-review.md','source-http-checks.json','provider-attempts.json','audit-evidence-pack.json')},
 'adjudication_tool_sha256':digest(ROOT/'tools/adjudicate_model_research.py'),
 'plan_schema_sha256':hashlib.sha256(json.dumps(PLAN_SCHEMA,sort_keys=True).encode()).hexdigest()})
print(json.dumps(read('audit-freeze.json'),indent=2))
print('Evidence frozen. Separate no-tools semantic assessment starts after this call.')
