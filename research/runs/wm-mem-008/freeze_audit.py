"""Freeze evidence for a separate local semantic audit, without provider calls."""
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

result=read('codex.result.json')
pack=dict(model_id='WM-MEM-008',providers={'codex':compact_result(result)},full_result=result,
          provider_policy=json.loads((ROOT/'research/provider-policy.json').read_text(encoding='utf-8')),
          comparison=read('comparison.json'),frozen_context=frozen_context(HERE/'codex.prompt.md'),
          source_review=(HERE/'source-review.md').read_text(encoding='utf-8'),http_checks=read('source-http-checks.json'),
          audit_contract='Separate local Codex self-audit after this freeze. No browsing, commands, file reads or other tools during semantic assessment. No new facts. Challenge all findings, questions, operations, boundary, rights, retirement, evidence and omissions. Not independent external review.')
(HERE/'audit-evidence-pack.json').write_text(json.dumps(pack,ensure_ascii=True,indent=2)+'\n',encoding='utf-8')
names=['codex.result.json','codex.validation.json','comparison.json','codex.prompt.md','provider-attempts.json','source-review.md','source-http-checks.json','audit-evidence-pack.json']
freeze=dict(model_id='WM-MEM-008',frozen_at=datetime.now(timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ'),
            sha256={n:digest(HERE/n) for n in names},
            adjudication_tool_sha256=digest(ROOT/'tools/adjudicate_model_research.py'),
            plan_schema_sha256=hashlib.sha256(json.dumps(PLAN_SCHEMA,sort_keys=True).encode()).hexdigest())
(HERE/'audit-freeze.json').write_text(json.dumps(freeze,indent=2)+'\n',encoding='utf-8')
print(json.dumps(freeze,indent=2))
print('Evidence frozen. Semantic no-tools assessment starts after this call.')
