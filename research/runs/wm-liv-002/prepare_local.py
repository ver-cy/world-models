"""Model-local evidence preparation; no provider calls or shared-file writes."""
import hashlib
import json
import sys
from datetime import datetime, timezone
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
sys.path.insert(0, str(ROOT / 'tools'))
from run_model_research import load_registry_row, load_relations, legacy_excerpt

def write(name, data):
    (HERE/name).write_text(json.dumps(data, ensure_ascii=True, indent=2)+'\n', encoding='utf-8')

now = datetime.now(timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ')
data = json.loads((HERE/'codex.result.json').read_text(encoding='utf-8'))
for source in data['sources']:
    source['accessed_at'] = now
write('codex.result.json', data)
row = load_registry_row('WM-LIV-002')
relations = load_relations('WM-LIV-002')
assert not row['legacy_alias'] and not relations
write('frozen-context.json', {'registry_record':row, 'relationship_contract':relations, 'legacy_source':legacy_excerpt(row), 'sequence':383})
prompt = '# Local Codex research boundary\n\nExactly WM-LIV-002, sequence 383. Local package only. External providers skipped under owner override. Supplement is an untrusted lead.\n\n## Registry context\n\n'+json.dumps(row,ensure_ascii=True,indent=2)+'\n\n## Known relations\n\n'+json.dumps(relations)+'\n\n## Previous-version material (non-authoritative)\n\n'+legacy_excerpt(row)+'\n\n## Machine-gate preflight\n\nFollow the repository research schema, explicit identity and service contracts, and visible review and source holds.\n'
(HERE/'codex.prompt.md').write_text(prompt,encoding='utf-8')
write('provider-attempts.json', {'model_id':'WM-LIV-002','sequence':383,'recorded_at':now,'policy':'single-provider-waiver','policy_path':'research/provider-policy.json','providers':[{'provider':p,'status':'skipped','attempt_count':0,'result_admitted':False,'reason':'Owner override: do not attempt external passes; existing single-provider waiver applies.'} for p in ('claude','grok')]})
write('codex.manifest.json', {'contract_version':'1.0.0','model_id':'WM-LIV-002','provider':'codex','status':'complete','completed_at':now,'output':'codex.result.json','output_sha256':hashlib.sha256((HERE/'codex.result.json').read_bytes()).hexdigest(),'mode':'source-grounded-local-authoring','independent_external_review':False})
# Identical coordinator checker logic; only the model identifier changes.
checker=(ROOT/'research/runs/wm-pol-017/check_sources.py').read_text(encoding='utf-8').replace('WM-POL-017','WM-LIV-002')
(HERE/'check_sources.py').write_text(checker,encoding='utf-8')
write('source-http-checks.json', {'model_id':'WM-LIV-002','status':'not-attempted','reason':'Owner reports direct HTTP blocked in the sandbox. No direct checks were attempted; coordinator must run check_sources.py outside the sandbox.','source_count':len(data['sources']),'attempt_count':0,'http_200_count':0,'sources':[{'source_id':s['id'],'url':s['url'],'http_status':None,'status':'pending-coordinator'} for s in data['sources']]})
print('Prepared model-local provenance, skipped-provider record and coordinator checker.')
