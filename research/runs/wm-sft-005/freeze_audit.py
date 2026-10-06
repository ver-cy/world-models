"""Freeze local evidence using repository adjudication helpers; no provider calls."""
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
payload={'model_id':'WM-SFT-005','provider_policy':read(ROOT/'research/provider-policy.json'),
         'providers':{'codex':compact_result(result)},'full_result':result,
         'comparison':read(HERE/'comparison.json'),
         'frozen_context':frozen_context(HERE/'codex.prompt.md'),
         'source_review':(HERE/'source-review.md').read_text(encoding='utf-8'),
         'http_checks':read(HERE/'source-http-checks.json'),
         'audit_contract':'Separate local Codex self-audit of this frozen evidence only. No browsing, commands, file reads or other tools during semantic assessment; no new facts. Not independent external review. Challenge the entity boundary, all 48 questions, six functions, optional child relation, identity, incomplete copies, trust, rights, preservation, access and source limitations.'}
write('audit-evidence-pack.json',payload)
names=('codex.result.json','codex.validation.json','comparison.json','codex.prompt.md','registry-context.json','source-review.md','source-http-checks.json','provider-attempts.json','audit-evidence-pack.json')
freeze={'model_id':'WM-SFT-005','frozen_at':datetime.now(timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ'),
        'sha256':{n:digest(HERE/n) for n in names},
        'adjudication_tool_sha256':digest(ROOT/'tools/adjudicate_model_research.py'),
        'plan_schema_sha256':hashlib.sha256(json.dumps(PLAN_SCHEMA,sort_keys=True).encode()).hexdigest()}
write('audit-freeze.json',freeze)
print(json.dumps(freeze,indent=2))
print('Evidence frozen. Local no-tools semantic assessment begins after this call.')
