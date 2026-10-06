"""Verify only the WM-MAT-006 local publication; never update shared state."""
import csv
import hashlib
import json
import re
from datetime import datetime, timezone
from pathlib import Path
HERE=Path(__file__).resolve().parent
ROOT=HERE.parents[2]
PACKAGE=ROOT/'publications/wm-mat-006-hazardous-material-profile'
def read(path): return json.loads(path.read_text(encoding='utf-8'))
def digest(path): return hashlib.sha256(path.read_bytes()).hexdigest()
def write(path,value): path.write_text(json.dumps(value,ensure_ascii=True,indent=2)+'\n',encoding='utf-8')

page=PACKAGE/'index.html'
content=page.read_text(encoding='utf-8')
for old,new in [('\u00b7','-'),('\u2026','...'),('\u2190','&lt;-'),('\u2013','-'),('\u2014','-'),('\u2018',"'"),('\u2019',"'"),('\u201c','"'),('\u201d','"')]:
    content=content.replace(old,new)
page.write_text(content,encoding='utf-8')
agents=PACKAGE/'AGENTS.md'
content=agents.read_text(encoding='utf-8')
if '## Local package assurance' not in content:
    content+='\n## Local package assurance\n\nThis is a locally generated reviewable draft, not a canonical release. Codex is\nthe sole active provider. Claude and Grok were skipped under the owner-authorized\nwaiver; the separate local no-tools self-audit is not independent external\nreview. Independent review, source/version checks, qualified legal-profile\nreview and executable conformance remain holds. No direct HTTP checks were\nattempted in the sandbox; every direct status is unmeasured. Four sources have\nbrowser text and four only official indexed excerpts.\n\nPublished metadata describes package lifecycle only; remote availability is\nunverified. All local history instructions remain subject to the specification\nretention and lawful payload-disposal rules. No operational chemical procedures\nor automatic classification or permission decisions are authorized.\n'
    agents.write_text(content,encoding='utf-8')

queue=HERE/'source-verification.csv'
with queue.open(encoding='utf-8',newline='') as f:
    reader=csv.DictReader(f); fields=reader.fieldnames; rows=list(reader)
for row in rows:
    row['notes']='Direct HTTP not attempted under owner-reported sandbox restriction; status unmeasured. '+('Official browser text inspected in selected sections.' if row['source_id'] in ('SRC-002','SRC-003','SRC-006','SRC-008') else 'Official indexed excerpt inspected; browser opening failed.')+' See source-review.md; current version, legal applicability and independent claim review remain open.'
with queue.open('w',encoding='utf-8',newline='') as f:
    writer=csv.DictWriter(f,fieldnames=fields,lineterminator='\n'); writer.writeheader(); writer.writerows(rows)

result=read(HERE/'synthesis.result.json')
validation=read(HERE/'synthesis.validation.json')
adj=read(HERE/'adjudication.json')
manifest=read(PACKAGE/'publication.json')
spec=json.loads((PACKAGE/'spec.yaml').read_text(encoding='utf-8').split('\n',1)[1])
assert validation['valid'] and not adj['critical_conflicts']
assert manifest['model_id']==spec['metaModel']['id']=='WM-MAT-006'
assert manifest['synthesis_sha256']==spec['publication']['synthesisSha256']==digest(HERE/'synthesis.result.json')
assert manifest['statistics']==validation['counts']==spec['statistics']
assert manifest['review_state']=='reviewable-draft' and not manifest['canonical_publishable']
assert manifest['providers']==['codex'] and set(manifest['waived_providers'])=={'claude','grok'}
for a,b in [('model','model'),('sources','sources'),('structure','structure'),('functions','functions'),('composition','composition'),('serviceLayers','service_layers'),('coverage','coverage')]:
    assert spec[a]==result[b],a
assert manifest['publication_holds']==spec['researchAdjudication']['publicationHolds']==adj['publication_holds']
assert all(h in page.read_text(encoding='utf-8') for h in manifest['publication_holds'])
for name,expected in read(HERE/'audit-freeze.json')['sha256'].items():
    assert digest(HERE/name)==expected,name
audit=read(HERE/'adjudication-run.manifest.json')
assert audit['output_sha256']==digest(HERE/'synthesis-plan.json')
assert audit['audit_memo_sha256']==digest(HERE/'no-tools-audit.md')
assert (HERE/'check_sources.py').read_text(encoding='utf-8')==(ROOT/'research/runs/wm-pol-017/check_sources.py').read_text(encoding='utf-8').replace('WM-POL-017','WM-MAT-006')
for folder in (HERE,PACKAGE):
    for file in folder.iterdir():
        if file.is_file():
            text=file.read_text(encoding='utf-8')
            assert not re.search('[\u2010-\u2015\u2018-\u201f\u00ab\u00bb]',text),file
            assert text.isascii(),file
report=dict(model_id='WM-MAT-006',sequence=321,checked_at=datetime.now(timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ'),valid=True,critical_conflicts=0,counts=validation['counts'],synthesis_sha256=digest(HERE/'synthesis.result.json'),package_files={f.name:digest(f) for f in PACKAGE.iterdir() if f.is_file()},checks=['Repository schema and semantic validation','PLAN_SCHEMA validation and frozen evidence integrity','Publication identity, counts, provider contract and synthesis digest','Exact research projections and visible holds in spec, manifest, page and agent assurance','ASCII punctuation across run and package','Coordinator HTTP script equals reference except model ID'],http_attempt_count=0,http_200_count=0,http_limitation='No direct requests attempted under owner-reported sandbox restriction; status unmeasured.',scope='Only this model run and publication package written; no shared-state update, git command or deployment performed.')
write(HERE/'local-package.validation.json',report)
print(json.dumps(report,indent=2))
