"""Freeze local evidence with repository adjudication helpers; no provider call."""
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

def write(name,value):
    (HERE/name).write_text(json.dumps(value,ensure_ascii=True,indent=2)+'\n',encoding='utf-8')

def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()

checker=(ROOT/'research/runs/wm-pol-017/check_sources.py').read_text(encoding='utf-8')
(HERE/'check_sources.py').write_text(checker.replace('WM-POL-017','WM-PER-015'),encoding='utf-8')
payload=dict(model_id='WM-PER-015',provider_policy=json.loads((ROOT/'research/provider-policy.json').read_text(encoding='utf-8')),providers={'codex':compact_result(read('codex.result.json'))},full_result=read('codex.result.json'),comparison=read('comparison.json'),frozen_context=frozen_context(HERE/'codex.prompt.md'),source_review=(HERE/'source-review.md').read_text(encoding='utf-8'),boundary_design=(HERE/'boundary-design.md').read_text(encoding='utf-8'),http_checks=read('source-http-checks.json'),audit_contract='Separate local Codex self-audit, not independent external review. Assess frozen evidence without tools or new facts. Challenge boundary, subject stewardship, source scope, every question and function, interpretation, authority, privacy, correction, retention and conformance. Return repository PLAN_SCHEMA.')
write('audit-evidence-pack.json',payload)
write('audit-freeze.json',dict(model_id='WM-PER-015',frozen_at=datetime.now(timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ'),sha256={n:digest(HERE/n) for n in ['codex.result.json','codex.validation.json','comparison.json','source-review.md','boundary-design.md','registry-context.json','codex.prompt.md','provider-attempts.json','source-http-checks.json','audit-evidence-pack.json']},adjudication_tool_sha256=digest(ROOT/'tools/adjudicate_model_research.py'),plan_schema_sha256=hashlib.sha256(json.dumps(PLAN_SCHEMA,sort_keys=True).encode()).hexdigest()))
print(json.dumps(read('audit-freeze.json'),indent=2))
print('Freeze complete. Semantic audit begins after this call; serialization follows the no-tools phase.')
