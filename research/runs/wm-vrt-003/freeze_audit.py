"""Freeze the complete local result using repository adjudication helpers."""
import hashlib
import json
import sys
from datetime import datetime, timezone
from pathlib import Path
HERE=Path(__file__).resolve().parent
ROOT=HERE.parents[2]
sys.path.insert(0,str(ROOT/'tools'))
from adjudicate_model_research import compact_result, frozen_context, PLAN_SCHEMA
def read(p): return json.loads(p.read_text(encoding='utf-8'))
def digest(p): return hashlib.sha256(p.read_bytes()).hexdigest()
def write(p,v): p.write_text(json.dumps(v,ensure_ascii=True,indent=2)+'\n',encoding='utf-8')
result=read(HERE/'codex.result.json')
assert read(HERE/'codex.validation.json')['valid']
pack=dict(model_id='WM-VRT-003',provider_policy=read(ROOT/'research/provider-policy.json'),providers={'codex':compact_result(result)},full_result=result,comparison=read(HERE/'comparison.json'),frozen_context=frozen_context(HERE/'codex.prompt.md'),source_review=(HERE/'source-review.md').read_text(encoding='utf-8'),http_checks=read(HERE/'source-http-checks.json'),audit_contract='Separate local Codex self-audit of frozen evidence. No tools or new facts during semantic assessment. Not independent external review. Challenge boundary, every question and function, evidence support, retention, access, identity and source limits.')
write(HERE/'audit-evidence-pack.json',pack)
names=['codex.result.json','codex.validation.json','comparison.json','source-review.md','source-http-checks.json','codex.prompt.md','registry-context.json','provider-attempts.json','audit-evidence-pack.json']
freeze=dict(model_id='WM-VRT-003',frozen_at=datetime.now(timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ'),sha256={n:digest(HERE/n) for n in names},adjudication_tool_sha256=digest(ROOT/'tools/adjudicate_model_research.py'),plan_schema_sha256=hashlib.sha256(json.dumps(PLAN_SCHEMA,sort_keys=True).encode()).hexdigest())
write(HERE/'audit-freeze.json',freeze)
print(json.dumps(freeze,indent=2))
print('Audit evidence frozen. All authored result contents and source review are already available in the current conversation. Semantic no-tools assessment begins after this tool call.')
