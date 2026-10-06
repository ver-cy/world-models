"""Verify and annotate only the authorized model run and publication package."""
import csv
import hashlib
import html
import json
import re
from datetime import datetime, timezone
from pathlib import Path

HERE=Path(__file__).resolve().parent
ROOT=HERE.parents[2]
PACKAGE=ROOT/'publications/wm-xct-018-registry-federation'
def read(path):
    return json.loads(path.read_text(encoding='utf-8-sig'))
def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()
def write(path,value):
    path.write_text(json.dumps(value,ensure_ascii=True,indent=2)+'\n',encoding='utf-8')

validation=read(HERE/'synthesis.validation.json')
adjudication=read(HERE/'adjudication.json')
assert validation['valid'] and not adjudication['critical_conflicts']
assert (PACKAGE/'spec.yaml').is_file()

# Repository templates contain display punctuation; normalize the generated page.
page=PACKAGE/'index.html'
text=page.read_text(encoding='utf-8')
for old,new in [('\u00b7','-'),('\u2026','...'),('\u2190','&lt;-'),('\u2013','-'),('\u2014','-'),('\u2018',"'"),('\u2019',"'"),('\u201c','"'),('\u201d','"')]:
    text=text.replace(old,new)
page.write_text(text,encoding='utf-8')
agents=PACKAGE/'AGENTS.md'
text=agents.read_text(encoding='utf-8')
if '## Local package assurance' not in text:
    text+='\n## Local package assurance\n\nThis is a locally generated, noncanonical reviewable draft. Codex is the sole\nactive provider. Claude and Grok were skipped under the owner-authorized waiver.\nThe separate local no-tools self-audit is not independent external review.\n\nIndependent review, source/version verification, qualified adoption review and\nexecutable conformance remain open holds. Nine official documents were accessed\nthrough browsing for selected claim review. Direct HTTP was not attempted under\nthe owner-reported sandbox block; no HTTP status was measured. This local package\ndoes not establish remote availability. Full holds are in spec.yaml.\n'
    agents.write_text(text,encoding='utf-8')

queue=HERE/'source-verification.csv'
with queue.open(encoding='utf-8',newline='') as f:
    reader=csv.DictReader(f); fields=reader.fieldnames; rows=list(reader)
for row in rows:
    row.update(live_status='unmeasured-direct-http',version_status='document-version-observed-errata-unverified',claim_support_status='selected-claims-reviewed-by-codex',notes='Official document content accessed through browsing; selected support and limits in source-review.md. Direct HTTP not attempted under owner-reported sandbox block. Independent review and profile applicability remain open.')
with queue.open('w',encoding='utf-8',newline='') as f:
    writer=csv.DictWriter(f,fieldnames=fields,lineterminator='\n');writer.writeheader();writer.writerows(rows)

result=read(HERE/'synthesis.result.json')
manifest=read(PACKAGE/'publication.json')
spec=json.loads((PACKAGE/'spec.yaml').read_text(encoding='utf-8').split('\n',1)[1])
assert manifest['model_id']==spec['metaModel']['id']=='WM-XCT-018'
assert manifest['synthesis_sha256']==spec['publication']['synthesisSha256']==digest(HERE/'synthesis.result.json')
assert manifest['review_state']=='reviewable-draft' and not manifest['canonical_publishable']
assert manifest['statistics']==validation['counts']
assert manifest['providers']==['codex'] and set(manifest['waived_providers'])=={'claude','grok'}
for projected,original in [('structure','structure'),('model','model'),('functions','functions'),('composition','composition'),('serviceLayers','service_layers'),('coverage','coverage'),('sources','sources')]:
    assert spec[projected]==result[original],projected
assert manifest['publication_holds']==spec['researchAdjudication']['publicationHolds']==adjudication['publication_holds']
for hold in manifest['publication_holds']:
    assert html.escape(hold) in page.read_text(encoding='utf-8')
freeze=read(HERE/'audit-freeze.json')
for name,expected in freeze['sha256'].items():
    assert digest(HERE/name)==expected,name
assert (HERE/'check_sources.py').read_bytes()==(ROOT/'research/runs/wm-pol-017/check_sources.py').read_bytes().replace(b'WM-POL-017',b'WM-XCT-018')
for path in [*PACKAGE.glob('*'),*HERE.glob('*')]:
    if path.is_file():
        text=path.read_text(encoding='utf-8-sig')
        assert not re.search('[\u2010-\u2015\u2018-\u201f\u00ab\u00bb]',text),path
for path in PACKAGE.glob('*'):
    assert path.read_text(encoding='utf-8').isascii(),path

report={'model_id':'WM-XCT-018','sequence':225,'checked_at':datetime.now(timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ'),'valid':True,'critical_conflicts':0,'counts':validation['counts'],'synthesis_sha256':digest(HERE/'synthesis.result.json'),'review_state':'reviewable-draft','canonical_publishable':False,'package_files':{p.name:digest(p) for p in PACKAGE.iterdir() if p.is_file()},'checks':['Repository schema and semantic validation passed','Local adjudication PLAN_SCHEMA passed and frozen inputs remain intact','Publication identity, counts, provider waiver and digest match','Full result projections match synthesis','Holds are visible in manifest, specification and human card','Generated AGENTS.md discloses local self-audit and holds','Required punctuation rules passed','Coordinator source checker matches example with model ID substitution'],'http_attempt_count':0,'http_200_count':0,'http_status':'unmeasured','writes_scoped_to':['research/runs/wm-xct-018/','publications/wm-xct-018-registry-federation/']}
write(HERE/'local-package.validation.json',report)
print(json.dumps({'valid':True,'critical_conflicts':0,'counts':validation['counts'],'package':str(PACKAGE)},indent=2))
