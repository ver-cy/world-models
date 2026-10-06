"""Freeze this model's evidence for a separate local no-tools assessment."""
import hashlib
import json
import sys
from datetime import datetime, timezone
from pathlib import Path
HERE=Path(__file__).resolve().parent
ROOT=HERE.parents[2]
sys.path.insert(0,str(ROOT/'tools'))
from adjudicate_model_research import PLAN_SCHEMA, compact_result, frozen_context
def read(name): return json.loads((HERE/name).read_text(encoding='utf-8'))
def digest(path): return hashlib.sha256(path.read_bytes()).hexdigest()
def write(name,data): (HERE/name).write_text(json.dumps(data,ensure_ascii=True,indent=2)+'\n',encoding='utf-8')
payload=dict(model_id='WM-FLW-006',provider_policy=read('provider-policy.json'),providers={'codex':compact_result(read('codex.result.json'))},full_result=read('codex.result.json'),comparison=read('comparison.json'),frozen_context=frozen_context(HERE/'codex.prompt.md'),source_review=(HERE/'source-review.md').read_text(encoding='utf-8'),boundary_design=(HERE/'boundary-design.md').read_text(encoding='utf-8'),http_checks=read('source-http-checks.json'),audit_contract='Separate local Codex self-audit of frozen evidence only. No tools or new facts during semantic assessment. Not independent external review. Challenge boundary, every finding and question, functions, composition, uncertainty, authority, retention, source limits and artifact identity. Use repository PLAN_SCHEMA.')
write('audit-evidence-pack.json',payload)
names=['codex.result.json','codex.validation.json','comparison.json','source-review.md','boundary-design.md','source-http-checks.json','registry-context.json','codex.prompt.md','audit-evidence-pack.json']
write('audit-freeze.json',dict(model_id='WM-FLW-006',frozen_at=datetime.now(timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ'),sha256={n:digest(HERE/n) for n in names},adjudication_tool_sha256=digest(ROOT/'tools/adjudicate_model_research.py'),plan_schema_sha256=hashlib.sha256(json.dumps(PLAN_SCHEMA,sort_keys=True).encode()).hexdigest()))
print(json.dumps(read('audit-freeze.json'),indent=2))
print('Frozen evidence ready. No-tools semantic assessment begins after this call.')
