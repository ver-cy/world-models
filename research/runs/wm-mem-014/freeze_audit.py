"""Freeze the local audit evidence using repository adjudication helpers."""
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
    return json.loads((HERE / name).read_text(encoding='utf-8'))

def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()

def write(name, value):
    (HERE / name).write_text(json.dumps(value, ensure_ascii=True, indent=2)+'\n', encoding='utf-8')

policy=json.loads((ROOT/'research/provider-policy.json').read_text(encoding='utf-8'))
# Keep waiver semantics while omitting historical commercial model labels.
for waived in policy['waived_providers']:
    waived['reason']='Repository owner authorized the waiver after unavailable, slow or invalid external passes. Historical details remain in research/provider-policy.json.'
pack={'model_id':'WM-MEM-014','provider_policy':policy,
      'providers':{'codex':compact_result(read('codex.result.json'))},'full_result':read('codex.result.json'),
      'comparison':read('comparison.json'),'frozen_context':frozen_context(HERE/'codex.prompt.md'),
      'source_review':(HERE/'source-review.md').read_text(encoding='utf-8'),'http_checks':read('source-http-checks.json'),
      'audit_contract':'Separate local Codex self-audit, not independent external review. No tools or new facts during semantic assessment. Challenge all questions, functions, boundary, profile assumptions, evidence and source limitations.'}
write('audit-evidence-pack.json',pack)
names=['codex.result.json','codex.validation.json','codex.prompt.md','registry-context.json','comparison.json','source-review.md','source-http-checks.json','provider-attempts.json','audit-evidence-pack.json']
write('audit-freeze.json',{'model_id':'WM-MEM-014','frozen_at':datetime.now(timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ'),
      'sha256':{name:digest(HERE/name) for name in names},'adjudication_tool_sha256':digest(ROOT/'tools/adjudicate_model_research.py'),
      'plan_schema_sha256':hashlib.sha256(json.dumps(PLAN_SCHEMA,sort_keys=True).encode()).hexdigest()})
print(json.dumps(read('audit-freeze.json'),indent=2))
print('Complete research and comparison are included in the frozen evidence pack.')
print('Frozen evidence ready. No-tools semantic assessment starts after this tool call.')
