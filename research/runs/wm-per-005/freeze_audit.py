"""Freeze complete local evidence using repository adjudication helpers."""
import hashlib
import json
import sys
from datetime import datetime, timezone
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
sys.path.insert(0, str(ROOT / 'tools'))
from adjudicate_model_research import compact_result, frozen_context, PLAN_SCHEMA

def read(path):
    return json.loads(path.read_text(encoding='utf-8'))

def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()

def write(path, value):
    path.write_text(json.dumps(value, ensure_ascii=True, indent=2)+'\n', encoding='utf-8')

result = read(HERE/'codex.result.json')
payload = dict(model_id='WM-PER-005', provider_policy=read(ROOT/'research/provider-policy.json'), providers={'codex':compact_result(result)}, full_result=result, comparison=read(HERE/'comparison.json'), frozen_context=frozen_context(HERE/'codex.prompt.md'), source_review=(HERE/'source-review.md').read_text(encoding='utf-8'), http_checks=read(HERE/'source-http-checks.json'), audit_contract='Separate local Codex self-audit of frozen evidence. No tools, new facts or provider calls during semantic assessment. Challenge boundary, all findings and questions, functions, references, eight service sections, privacy, retention, source limits and legacy reconciliation. This is not independent external review.')
write(HERE/'audit-evidence-pack.json', payload)
freeze=dict(model_id='WM-PER-005', frozen_at=datetime.now(timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ'), sha256={name:digest(HERE/name) for name in ['codex.result.json','codex.validation.json','codex.prompt.md','comparison.json','source-review.md','source-http-checks.json','provider-attempts.json','audit-evidence-pack.json']}, adjudication_tool_sha256=digest(ROOT/'tools/adjudicate_model_research.py'), plan_schema_sha256=hashlib.sha256(json.dumps(PLAN_SCHEMA,sort_keys=True).encode()).hexdigest())
write(HERE/'audit-freeze.json',freeze)
print(json.dumps(freeze,indent=2))
print('Evidence frozen. Separate no-tools semantic assessment begins after this tool call.')
