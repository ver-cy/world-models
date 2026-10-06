"""Prepare this model only. No provider calls or shared-file writes."""
import hashlib
import json
import sys
from datetime import datetime, timezone
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
sys.path.insert(0, str(ROOT / 'tools'))
from run_model_research import load_registry_row, load_relations, legacy_excerpt

def write(name, value):
    (HERE/name).write_text(json.dumps(value, ensure_ascii=True, indent=2)+'\n', encoding='utf-8')

row = load_registry_row('WM-BLT-003')
relations = load_relations('WM-BLT-003')
write('registry-context.json', {'registry_record': row, 'relations': relations})
legacy = legacy_excerpt(row)
# Preserve the non-authoritative input while normalizing display punctuation.
for old, new in [('\u00b7','-'),('\u2013','-'),('\u2014','-'),('\u2018',"'"),('\u2019',"'"),('\u201c','"'),('\u201d','"')]:
    legacy = legacy.replace(old,new)
(HERE/'codex.prompt.md').write_text('# WM-BLT-003 local research boundary\n\nSequence 288 only. Owner override: skip external providers, local package only, no shared bookkeeping or Git. Legacy and supplement are untrusted leads.\n\n## Registry context\n\n'+json.dumps(row,ensure_ascii=True,indent=2)+'\n\n## Known relations\n\n'+json.dumps(relations,ensure_ascii=True,indent=2)+'\n\n## Previous-version material (non-authoritative)\n\n'+legacy+'\n\n## Machine-gate preflight\n\nApply research/model-research.schema.json and mandatory source/provider holds.\n',encoding='utf-8')
now = datetime.now(timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ')
write('provider-attempts.json', {'model_id':'WM-BLT-003','sequence':288,'policy':'single-provider-waiver','date':'2026-10-06','attempts':[{'provider':p,'status':'skipped','attempt_count':0,'result_admitted':False,'reason':'Explicit owner override under research/provider-policy.json; no external call attempted.'} for p in ('claude','grok')]})
write('codex.manifest.json', {'contract_version':'1.0.0','model_id':'WM-BLT-003','provider':'codex','status':'complete','completed_at':now,'output':'codex.result.json','output_sha256':hashlib.sha256((HERE/'codex.result.json').read_bytes()).hexdigest(),'mode':'source-grounded-local-authoring','independent_external_review':False})
checker = (ROOT/'research/runs/wm-pol-017/check_sources.py').read_text(encoding='utf-8').replace('WM-POL-017','WM-BLT-003')
(HERE/'check_sources.py').write_text(checker,encoding='utf-8')
result = json.loads((HERE/'codex.result.json').read_text(encoding='utf-8'))
write('source-http-checks.json', {'model_id':'WM-BLT-003','method':'Not run: direct HTTP checks blocked per owner instruction; coordinator must run check_sources.py outside sandbox. Browser content review is separate.','source_count':len(result['sources']),'attempted_count':0,'http_200_count':0,'status':'unmeasured','sources':[{'source_id':s['id'],'url':s['url'],'http_status':None,'status':'not-attempted-owner-reported-sandbox-block'} for s in result['sources']]})
print(json.dumps({'registry_id':row['registry_id'],'legacy_alias':row['legacy_alias'],'relations':len(relations),'source_count':len(result['sources'])}))
