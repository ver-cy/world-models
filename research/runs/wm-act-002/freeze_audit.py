"""Freeze complete evidence using the repository's local adjudication helpers."""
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
    (HERE / name).write_text(json.dumps(value, ensure_ascii=True, indent=2) + '\n', encoding='utf-8')

assert read('codex.validation.json')['valid']
payload = {'model_id': 'WM-ACT-002', 'provider_policy': json.loads((ROOT / 'research/provider-policy.json').read_text(encoding='utf-8')), 'providers': {'codex': compact_result(read('codex.result.json'))}, 'full_result': read('codex.result.json'), 'comparison': read('comparison.json'), 'frozen_context': frozen_context(HERE / 'codex.prompt.md'), 'input_context': read('input-context.json'), 'source_review': (HERE / 'source-review.md').read_text(encoding='utf-8'), 'http_checks': read('source-http-checks.json'), 'acceptance_design': (HERE / 'acceptance-design.md').read_text(encoding='utf-8'), 'audit_contract': 'Separate local Codex self-audit, not independent review. After this freeze assess already available evidence without tools or new facts. Challenge root, inherited ownership, every question/function, agency, authority, causality, privacy, retention and identity. Serialize a PLAN_SCHEMA plan only after the semantic assessment.'}
write('audit-evidence-pack.json', payload)
names = ['codex.result.json', 'codex.validation.json', 'codex.prompt.md', 'comparison.json', 'input-context.json', 'source-review.md', 'source-http-checks.json', 'acceptance-design.md', 'audit-evidence-pack.json']
write('audit-freeze.json', {'model_id': 'WM-ACT-002', 'frozen_at': datetime.now(timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ'), 'sha256': {name: digest(HERE / name) for name in names}, 'adjudication_tool_sha256': digest(ROOT / 'tools/adjudicate_model_research.py'), 'plan_schema_sha256': hashlib.sha256(json.dumps(PLAN_SCHEMA, sort_keys=True).encode()).hexdigest()})
record = (ROOT / 'research/runs/wm-pol-017/record_adjudication.py').read_text(encoding='utf-8').replace('WM-POL-017', 'WM-ACT-002')
(HERE / 'record_adjudication.py').write_text(record, encoding='utf-8')
print(json.dumps(read('audit-freeze.json'), indent=2))
print('Evidence frozen. No-tools semantic assessment begins after this call.')
