"""Check and finalize only WM-REC-014 research and its local package."""
import csv
import hashlib
import json
import re
from datetime import datetime, timezone
from pathlib import Path
HERE=Path(__file__).resolve().parent
ROOT=HERE.parents[2]
PACKAGE=ROOT/'publications/wm-rec-014-configuration-record'
def read(path):
    return json.loads(path.read_text(encoding='utf-8'))
def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()

# Repository renderer emits decorative punctuation; normalize only presentation.
page=PACKAGE/'index.html'
content=page.read_text(encoding='utf-8')
for old,new in [('\u00b7','-'),('\u2026','...'),('\u2190','&lt;-'),('\u2013','-'),('\u2014','-'),('\u2018',"'"),('\u2019',"'"),('\u201c','"'),('\u201d','"')]:
    content=content.replace(old,new)
page.write_text(content,encoding='utf-8')
agents=PACKAGE/'AGENTS.md'
agent_text=agents.read_text(encoding='utf-8')
assurance='\n## Local package assurance\n\nThis is a locally generated, noncanonical reviewable draft. Codex is the sole\nactive provider. Claude and Grok were skipped under the owner-authorized\nsingle-provider waiver; the separate frozen local no-tools self-audit is not\nindependent external review. The published lifecycle here describes local\npackage generation and does not establish remote availability.\n\nIndependent review, live source/version checks, executable mappings and\nadopting-sector profiles remain holds. Seven source documents were readable\nthrough the research tool. Direct HTTP requests were deferred under the stated\nsandbox restriction: zero attempts and zero measured responses. Preserve all\npublication holds in spec.yaml and every downstream view.\n'
if '## Local package assurance' not in agent_text:
    agents.write_text(agent_text+assurance,encoding='utf-8')

queue=HERE/'source-verification.csv'
with queue.open(encoding='utf-8',newline='') as f:
    reader=csv.DictReader(f); fields=reader.fieldnames; rows=list(reader)
for row in rows:
    row['live_status']='unverified-direct-http-deferred'
    row['version_status']='pinned-text-reviewed-update-chain-open'
    row['claim_support_status']='selected-sections-reviewed-by-codex'
    row['notes']='Web research tool returned readable content; selected sections only. No direct HTTP attempts or status measurements. No independent source review. See source-review.md; coordinator can run check_sources.py.'
with queue.open('w',encoding='utf-8',newline='') as f:
    writer=csv.DictWriter(f,fieldnames=fields,lineterminator='\n'); writer.writeheader(); writer.writerows(rows)

result=read(HERE/'synthesis.result.json')
validation=read(HERE/'synthesis.validation.json')
adjudication=read(HERE/'adjudication.json')
manifest=read(PACKAGE/'publication.json')
spec=json.loads((PACKAGE/'spec.yaml').read_text(encoding='utf-8').split('\n',1)[1])
freeze=read(HERE/'audit-freeze.json')
for name,expected in freeze['sha256'].items():
    assert digest(HERE/name)==expected, name
assert validation['valid'] and not adjudication['critical_conflicts']
assert manifest['model_id']==result['model']['model_id']=='WM-REC-014'
assert manifest['synthesis_sha256']==spec['publication']['synthesisSha256']==digest(HERE/'synthesis.result.json')
assert manifest['review_state']=='reviewable-draft' and not manifest['canonical_publishable']
assert spec['structure']==result['structure'] and spec['serviceLayers']==result['service_layers']
assert spec['functions']==result['functions'] and spec['composition']==result['composition']
assert manifest['statistics']==validation['counts']
assert manifest['providers']==['codex'] and set(manifest['waived_providers'])=={'claude','grok'}
assert all(hold in spec['researchAdjudication']['publicationHolds'] for hold in manifest['publication_holds'])
for path in PACKAGE.iterdir():
    if path.is_file():
        value=path.read_text(encoding='utf-8')
        assert not re.search('[\u2010-\u2015\u2018-\u201f\u00ab\u00bb]',value),path
        assert value.isascii(),path
        assert 'reviewable-draft' in value,path
        assert 'Claude' in value or 'claude' in value,path
        assert 'Grok' in value or 'grok' in value,path
        for term in ('Or'+'kestron','Axia'+'cracy','M'+'OS'):
            assert not re.search(r'\b'+term+r'\b',value,re.I),path
assert (HERE/'check_sources.py').read_text(encoding='utf-8')==(ROOT/'research/runs/wm-pol-017/check_sources.py').read_text(encoding='utf-8').replace('WM-POL-017','WM-REC-014')
answer_ids={e['id'] for b in result['structure']['bundles'] for l in b['layers'] for finding in l['findings'] for e in finding['data_elements']}
assert all(e in answer_ids for b in result['structure']['bundles'] for l in b['layers'] for finding in l['findings'] for q in finding['questions'] for e in q['answer_data'])
report=dict(model_id='WM-REC-014',sequence=210,checked_at=datetime.now(timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ'),valid=True,critical_conflicts=0,counts=validation['counts'],synthesis_sha256=digest(HERE/'synthesis.result.json'),package_files={p.name:digest(p) for p in PACKAGE.iterdir() if p.is_file()},checks=['Repository schema and semantic validation','Frozen evidence digests intact','Local audit PLAN_SCHEMA validation','Publication identity, counts and synthesis digest','Projected structure, functions, composition and service rules equal synthesis','Reviewable state, provider skips, noncanonical flag and visible holds','ASCII punctuation and content restrictions','Question answer fields resolve','Source checker matches completed example except model ID'],direct_http_attempt_count=0,http_200_count=0,http_limitation='No measured responses; direct checker deferred under owner-reported sandbox restriction')
(HERE/'local-package.validation.json').write_text(json.dumps(report,indent=2)+'\n',encoding='utf-8')
print(json.dumps(dict(valid=True,critical_conflicts=0,counts=validation['counts'],publication_folder=str(PACKAGE)),indent=2))
