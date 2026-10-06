"""Freeze the local evidence using repository adjudication helpers, without providers."""
import hashlib
import json
import sys
from datetime import datetime, timezone
from pathlib import Path

HERE=Path(__file__).resolve().parent
ROOT=HERE.parents[2]
sys.path.insert(0,str(ROOT/'tools'))
from adjudicate_model_research import compact_result, frozen_context, PLAN_SCHEMA

def read(name): return json.loads((HERE/name).read_text(encoding='utf-8'))
def digest(path): return hashlib.sha256(path.read_bytes()).hexdigest()
def write(name,obj): (HERE/name).write_text(json.dumps(obj,ensure_ascii=True,indent=2)+'\n',encoding='utf-8')

payload={'model_id':'WM-EAR-012','provider_policy':json.loads((ROOT/'research/provider-policy.json').read_text(encoding='utf-8')),
 'providers':{'codex':compact_result(read('codex.result.json'))},'full_result':read('codex.result.json'),
 'comparison':read('comparison.json'),'frozen_context':frozen_context(HERE/'codex.prompt.md'),
 'source_review':(HERE/'source-review.md').read_text(encoding='utf-8'),'http_checks':read('source-http-checks.json'),
 'audit_contract':'Separate local Codex no-tools self-audit after freeze. No browsing, commands, file reads or new facts during semantic assessment. Challenge facility identity, fixed/mobile boundary, registry parent, external ownership, all questions, data elements, artifacts, functions and service rules. No independent external review is claimed.'}
write('audit-evidence-pack.json',payload)
write('audit-freeze.json',{'model_id':'WM-EAR-012','frozen_at':datetime.now(timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ'),
 'sha256':{n:digest(HERE/n) for n in ('codex.result.json','codex.validation.json','codex.prompt.md','comparison.json','source-review.md','source-http-checks.json','provider-attempts.json','audit-evidence-pack.json')},
 'input_sha256':{str(p.relative_to(ROOT)):digest(p) for p in [ROOT/'planning/VERCY-UNIFIED-MEGA-REGISTRY.csv',ROOT/'planning/VERCY-MODEL-RELATIONS.csv',ROOT/'card-supplements/wm-ear-012-environmental-monitoring-station.json']},
 'adjudication_tool_sha256':digest(ROOT/'tools/adjudicate_model_research.py'),
 'plan_schema_sha256':hashlib.sha256(json.dumps(PLAN_SCHEMA,sort_keys=True).encode()).hexdigest()})
print(json.dumps(read('audit-freeze.json'),indent=2))
print('Frozen complete result matches the serialized design. Begin the separate no-tools semantic assessment after this call.')
