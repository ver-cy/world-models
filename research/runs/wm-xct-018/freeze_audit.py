"""Freeze the complete local evidence before separate no-tools assessment."""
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

# Exact example implementation with only the model ID substituted; no HTTP call.
original=(ROOT/'research/runs/wm-pol-017/check_sources.py').read_bytes()
(HERE/'check_sources.py').write_bytes(original.replace(b'WM-POL-017',b'WM-XCT-018'))
payload={'model_id':'WM-XCT-018','provider_policy':json.loads((ROOT/'research/provider-policy.json').read_text(encoding='utf-8')),'providers':{'codex':compact_result(read('codex.result.json'))},'full_result':read('codex.result.json'),'comparison':read('comparison.json'),'frozen_context':frozen_context(HERE/'codex.prompt.md'),'source_review':(HERE/'source-review.md').read_text(encoding='utf-8'),'boundary_review':(HERE/'boundary-review.md').read_text(encoding='utf-8'),'legacy_input':(HERE/'legacy-input.md').read_text(encoding='utf-8'),'http_checks':read('source-http-checks.json'),'audit_contract':'Separate local Codex self-audit, not independent external review. Assess frozen evidence with no tools or new facts. Challenge all 48 questions, 12 findings, six functions, 13 composition links and eight service sections. Use repository PLAN_SCHEMA.'}
write('audit-evidence-pack.json',payload)
write('audit-freeze.json',{'model_id':'WM-XCT-018','frozen_at':datetime.now(timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ'),'sha256':{n:digest(HERE/n) for n in ['codex.result.json','codex.validation.json','codex.prompt.md','comparison.json','source-review.md','boundary-review.md','legacy-input.md','registry-context.json','source-http-checks.json','provider-attempts.json','audit-evidence-pack.json']},'adjudication_tool_sha256':digest(ROOT/'tools/adjudicate_model_research.py'),'plan_schema_sha256':hashlib.sha256(json.dumps(PLAN_SCHEMA,sort_keys=True).encode()).hexdigest()})
print(json.dumps(read('audit-freeze.json'),indent=2))
print('Evidence frozen. The separate no-tools semantic assessment starts after this call.')
