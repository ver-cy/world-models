"""Verify this model package only; shared coordinator files are never written."""
import csv
import hashlib
import json
import re
from datetime import datetime, timezone
from pathlib import Path
HERE=Path(__file__).resolve().parent
ROOT=HERE.parents[2]
PACKAGE=ROOT/'publications/wm-civ-005-social-norm'
def read(path):
    return json.loads(path.read_text(encoding='utf-8'))
def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()
def write(path,value):
    path.write_text(json.dumps(value,ensure_ascii=True,indent=2)+'\n',encoding='utf-8')

# Generated display punctuation is normalized without changing frozen synthesis.
page=PACKAGE/'index.html'
body=page.read_text(encoding='utf-8')
for old,new in [('\u00b7','-'),('\u2026','...'),('\u2190','&lt;-'),('\u2013','-'),('\u2014','-'),('\u2018',"'"),('\u2019',"'"),('\u201c','"'),('\u201d','"')]:
    body=body.replace(old,new)
page.write_text(body,encoding='utf-8')
agents=PACKAGE/'AGENTS.md'
text=agents.read_text(encoding='utf-8')
if '## Local research assurance' not in text:
    text+='\n## Local research assurance\n\nThis is a locally generated, noncanonical reviewable draft for WM-CIV-005.\nCodex is the sole active provider. Claude and Grok were skipped with zero\nattempts under the owner-authorized waiver. The separate frozen no-tools\nself-audit is not independent external review.\n\nIndependent review, source/version verification, adopting-community and\njurisdiction profiles, and executable conformance remain open holds. Six\nsource documents were readable and one was reviewed through indexed text\nonly. Direct HTTP checks were not attempted under the owner-reported sandbox\nrestriction; no statuses were measured. See spec.yaml for the complete holds.\nLocal generation does not establish remote availability.\n'
    agents.write_text(text,encoding='utf-8')

queue=HERE/'source-verification.csv'
with queue.open(encoding='utf-8',newline='') as handle:
    reader=csv.DictReader(handle); fields=reader.fieldnames; rows=list(reader)
for row in rows:
    row['live_status']='unverified'
    row['version_status']='unverified'
    row['claim_support_status']='local-indexed-review' if row['source_id']=='SRC-004' else 'local-selected-passage-review'
    row['notes']='Direct HTTP not attempted under owner-reported sandbox restriction; no response status measured. See source-review.md. '+('Indexed evidence only; page open returned a challenge.' if row['source_id']=='SRC-004' else 'Readable web-tool document; selected passages reviewed, not independent source or exact-version verification.')
with queue.open('w',encoding='utf-8',newline='') as handle:
    writer=csv.DictWriter(handle,fieldnames=fields,lineterminator='\n');writer.writeheader();writer.writerows(rows)

result=read(HERE/'synthesis.result.json')
validation=read(HERE/'synthesis.validation.json')
adj=read(HERE/'adjudication.json')
manifest=read(PACKAGE/'publication.json')
spec=json.loads((PACKAGE/'spec.yaml').read_text(encoding='utf-8').split('\n',1)[1])
assert validation['valid'] and not adj['critical_conflicts']
assert manifest['model_id']==spec['metaModel']['id']=='WM-CIV-005'
assert manifest['synthesis_sha256']==spec['publication']['synthesisSha256']==digest(HERE/'synthesis.result.json')
assert manifest['review_state']=='reviewable-draft' and not manifest['canonical_publishable']
assert spec['structure']==result['structure'] and spec['serviceLayers']==result['service_layers']
assert spec['functions']==result['functions'] and spec['composition']==result['composition']
assert manifest['statistics']==validation['counts']
assert all(hold in spec['researchAdjudication']['publicationHolds'] for hold in manifest['publication_holds'])
assert spec['researchAdjudication']['activeProviders']==['codex']
assert set(spec['researchAdjudication']['waivedProviders'])=={'claude','grok'}
for name,expected in read(HERE/'audit-freeze.json')['sha256'].items():
    assert digest(HERE/name)==expected,name
assert (HERE/'check_sources.py').read_text(encoding='utf-8')==(ROOT/'research/runs/wm-pol-017/check_sources.py').read_text(encoding='utf-8').replace('WM-POL-017','WM-CIV-005')
data_ids={e['id'] for b in result['structure']['bundles'] for l in b['layers'] for f in l['findings'] for e in f['data_elements']}
assert all(a in data_ids for b in result['structure']['bundles'] for l in b['layers'] for f in l['findings'] for q in f['questions'] for a in q['answer_data'])
for file in list(PACKAGE.iterdir())+list(HERE.iterdir()):
    if file.is_file():
        content=file.read_text(encoding='utf-8')
        assert not re.search('[\u2010-\u2015\u2018-\u201f\u00ab\u00bb]',content),file
        assert content.isascii(),file
report={'model_id':'WM-CIV-005','checked_at':datetime.now(timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ'),'valid':True,'critical_conflicts':0,'counts':validation['counts'],'review_state':'reviewable-draft','synthesis_sha256':digest(HERE/'synthesis.result.json'),'package_files':{file.name:digest(file) for file in PACKAGE.iterdir() if file.is_file()},'checks':['Repository schema and semantic validation','Frozen audit hashes and adjudication plan','Publication identity, structure, functions, services and digest','Question answer references resolve','Provider waiver and publication holds visible','ASCII punctuation in all model files','Coordinator source checker equals precedent except model ID'],'direct_http_attempts':0,'http_statuses_measured':False}
write(HERE/'local-package.validation.json',report)
print(json.dumps(report,indent=2))
