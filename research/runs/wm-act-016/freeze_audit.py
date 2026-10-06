"""Freeze full research and the repository's compact adjudication view."""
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

pack={'model_id':'WM-ACT-016','full_result':read('codex.result.json'),'providers':{'codex':compact_result(read('codex.result.json'))},'comparison':read('comparison.json'),'frozen_context':frozen_context(HERE/'codex.prompt.md'),'boundary_inputs':read('boundary-inputs.json'),'source_review':(HERE/'source-review.md').read_text(encoding='utf-8'),'http_checks':read('source-http-checks.json'),'provider_attempts':read('provider-attempts.json'),'audit_contract':'Separate Codex self-audit of this frozen pack, without tools or new facts during assessment. Not independent external review. Challenge root kind, every finding and question, proposed functions, legacy cardinalities, references, evidence, uncertainty and all eight service sections.'}
write('audit-evidence-pack.json',pack)
names=['codex.result.json','codex.validation.json','comparison.json','codex.prompt.md','boundary-inputs.json','source-review.md','source-http-checks.json','provider-attempts.json','audit-evidence-pack.json']
write('audit-freeze.json',{'model_id':'WM-ACT-016','frozen_at':datetime.now(timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ'),'sha256':{name:digest(HERE/name) for name in names},'adjudication_tool_sha256':digest(ROOT/'tools/adjudicate_model_research.py'),'plan_schema_sha256':hashlib.sha256(json.dumps(PLAN_SCHEMA,sort_keys=True).encode()).hexdigest()})
print(json.dumps(read('audit-freeze.json'),indent=2))
print('Separate no-tools semantic assessment begins after this call; all frozen content was authored or read in this session.')
