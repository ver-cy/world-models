"""Freeze local audit evidence with repository helpers, without provider calls."""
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

pack={'model_id':'WM-ACT-011','provider_policy':json.loads((ROOT/'research/provider-policy.json').read_text(encoding='utf-8')),
      'providers':{'codex':compact_result(read('codex.result.json'))},'full_result':read('codex.result.json'),
      'comparison':read('comparison.json'),'frozen_context':frozen_context(HERE/'codex.prompt.md'),
      'registry_snapshot':read('frozen-registry-context.json'),
      'boundary_review':(HERE/'boundary-design.md').read_text(encoding='utf-8'),
      'source_review':(HERE/'source-review.md').read_text(encoding='utf-8'),
      'http_checks':read('source-http-checks.json'),
      'audit_contract':'Separate local Codex self-audit after this freeze. No browsing, commands, reads or other tools during semantic assessment. No new facts. Challenge root boundary, shared legacy alias, target ownership, all questions/functions, policy-only dangerous subjects, access, retention and source limits. Not independent external review.'}
write('audit-evidence-pack.json',pack)
write('audit-freeze.json',{'model_id':'WM-ACT-011','frozen_at':datetime.now(timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ'),
 'sha256':{name:digest(HERE/name) for name in ('codex.result.json','codex.validation.json','comparison.json','codex.prompt.md','frozen-registry-context.json','boundary-design.md','source-review.md','source-http-checks.json','audit-evidence-pack.json')},
 'adjudication_tool_sha256':digest(ROOT/'tools/adjudicate_model_research.py'),
 'plan_schema_sha256':hashlib.sha256(json.dumps(PLAN_SCHEMA,sort_keys=True).encode()).hexdigest()})
print(json.dumps(read('audit-freeze.json'),indent=2))
print('Evidence frozen. Semantic no-tools assessment begins after this call.')
