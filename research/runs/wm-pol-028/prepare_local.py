"""Prepare this model's local evidence only; never run external providers."""
import hashlib
import json
import sys
from datetime import datetime, timezone
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
sys.path.insert(0, str(ROOT / 'tools'))
from run_model_research import load_registry_row, load_relations, legacy_excerpt
from validate_model_research import validate

def write(name, value):
    (HERE/name).write_text(json.dumps(value, ensure_ascii=True, indent=2)+'\n', encoding='utf-8')

now = datetime.now(timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ')
row = load_registry_row('WM-POL-028')
relations = load_relations('WM-POL-028')
result = json.loads((HERE/'codex.result.json').read_text(encoding='utf-8'))
for source in result['sources']:
    source['accessed_at'] = now
write('codex.result.json', result)
report = validate(result, 'WM-POL-028')
write('codex.validation.json', report)
assert report['valid'], report
write('codex.manifest.json', {'contract_version':'1.0.0','model_id':'WM-POL-028','provider':'codex','status':'complete','completed_at':now,'method':'Source-grounded local research with web retrieval and indexed excerpts; not independent external review','result_sha256':hashlib.sha256((HERE/'codex.result.json').read_bytes()).hexdigest(),'validation':report})
write('provider-attempts.json', {'model_id':'WM-POL-028','sequence':357,'recorded_at':now,'provider_policy':'research/provider-policy.json','mode':'single-provider-waiver','owner_override':'Skip Claude and Grok external passes for this model; do not retry.','providers':[{'provider':p,'status':'skipped','attempt_count':0,'result_admitted':False,'reason':'Owner instruction under existing single-provider waiver'} for p in ('claude','grok')]})
write('source-http-checks.json', {'model_id':'WM-POL-028','status':'not-attempted','reason':'Owner reports direct HTTP blocked in sandbox; coordinator must run check_sources.py outside it. No measured status or response-body hash is available.','source_count':len(result['sources']),'attempt_count':0,'http_200_count':0,'sources':[{'source_id':s['id'],'url':s['url'],'http_status':None,'status':'pending-coordinator-check'} for s in result['sources']]})
checker=(ROOT/'research/runs/wm-pol-017/check_sources.py').read_text(encoding='utf-8').replace('WM-POL-017','WM-POL-028')
(HERE/'check_sources.py').write_text(checker,encoding='utf-8')
context='# Local Codex research boundary\n\nExactly WM-POL-028, sequence 357. Only this run and publication folder may be written. External providers skipped; local reviewable package only.\n\n## Registry context\n\n'+json.dumps(row,ensure_ascii=True,indent=2)+'\n\n## Known relations\n\n'+json.dumps(relations,ensure_ascii=True,indent=2)+'\n\n## Previous-version material (non-authoritative)\n\n'+legacy_excerpt(row)+'\nParent WM-POL-006 legacy A16 was inspected for reconciliation only. Its crossing and travel-document-check context is relevant; customs assessment, visa and residence lifecycles are excluded. Its universal self-access and conformance claims are not admitted.\n\n## Machine-gate preflight\n\nFollow research/model-research.schema.json. Preserve event boundary and source/provider holds.\n'
(HERE/'codex.prompt.md').write_text(context,encoding='utf-8')
write('context-snapshot.json', {'registry':row,'relations':relations,'legacy_alias_present':bool(row.get('legacy_alias')),'supplement_sha256':hashlib.sha256((ROOT/'card-supplements/wm-pol-028-border-crossing-event.json').read_bytes()).hexdigest(),'parent_legacy_sha256':hashlib.sha256((ROOT/'models/polity/A16-border-customs-and-migration.md').read_bytes()).hexdigest()})
print(json.dumps(report,indent=2))
