"""Freeze evidence using the repository adjudication helpers, without a provider."""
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
    return json.loads((HERE/name).read_text(encoding='utf-8'))

def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()

def write(name, value):
    (HERE/name).write_text(json.dumps(value,ensure_ascii=True,indent=2)+'\n',encoding='utf-8')

comparison = read('comparison.json')
comparison['provider_policy']['waived_providers'][0]['reason'] = 'Prior bounded attempts timed out. The repository owner prioritized completion under the single-provider waiver.'
write('comparison.json',comparison)
pack = dict(model_id='WM-MEM-013', provider_policy=json.loads((ROOT/'research/provider-policy.json').read_text(encoding='utf-8')),
    providers={'codex':compact_result(read('codex.result.json'))}, full_result=read('codex.result.json'),
    comparison=read('comparison.json'), frozen_context=frozen_context(HERE/'codex.prompt.md'),
    registry_context=read('registry-context.json'), source_review=(HERE/'source-review.md').read_text(encoding='utf-8'),
    http_checks=read('source-http-checks.json'), acceptance_design=(HERE/'acceptance-design.md').read_text(encoding='utf-8'),
    audit_contract='Separate local Codex no-tools self-audit of frozen evidence. No new facts or tools during semantic assessment. Not independent external review. Challenge all 48 questions, functions, relations, service layers and coverage limits; return PLAN_SCHEMA-compatible dispositions.')
pack['provider_policy']['waived_providers'][0]['reason'] = 'Prior bounded attempts timed out. The repository owner prioritized completion under the single-provider waiver.'
pack['policy_snapshot_note'] = 'Historical provider-model descriptors omitted from this local policy projection. Shared policy remains unchanged; its exact file hash is recorded in the freeze.'
write('audit-evidence-pack.json',pack)
names=['codex.result.json','codex.validation.json','comparison.json','registry-context.json','codex.prompt.md','source-review.md','source-http-checks.json','acceptance-design.md','boundary-design.md','provider-attempts.json','audit-evidence-pack.json']
write('audit-freeze.json',dict(model_id='WM-MEM-013',frozen_at=datetime.now(timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ'),sha256={n:digest(HERE/n) for n in names},provider_policy_sha256=digest(ROOT/'research/provider-policy.json'),adjudication_tool_sha256=digest(ROOT/'tools/adjudicate_model_research.py'),plan_schema_sha256=hashlib.sha256(json.dumps(PLAN_SCHEMA,sort_keys=True).encode()).hexdigest()))
print(json.dumps(read('audit-freeze.json'),indent=2))
print('Frozen evidence complete. Semantic no-tools assessment begins after this call.')
