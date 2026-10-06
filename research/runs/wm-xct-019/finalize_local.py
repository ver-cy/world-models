"""Verify and finish only the WM-XCT-019 local run and publication package."""
import csv
import hashlib
import json
import re
from datetime import datetime, timezone
from pathlib import Path

HERE=Path(__file__).resolve().parent
ROOT=HERE.parents[2]
PACKAGE=ROOT/'publications/wm-xct-019-cyber-integrity'
NOW=datetime.now(timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ')
def read(path):
    return json.loads(path.read_text(encoding='utf-8'))
def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()
def write(path,value):
    path.write_text(json.dumps(value,ensure_ascii=True,indent=2)+'\n',encoding='utf-8')

# Repository page template uses display punctuation; normalize only this package.
page=PACKAGE/'index.html'
content=page.read_text(encoding='utf-8')
for old,new in [('\u00b7','-'),('\u2026','...'),('\u2190','&lt;-'),('\u2013','-'),('\u2014','-'),('\u2018',"'"),('\u2019',"'"),('\u201c','"'),('\u201d','"')]:
    content=content.replace(old,new)
page.write_text(content,encoding='utf-8')
agents=PACKAGE/'AGENTS.md'
content=agents.read_text(encoding='utf-8')
if '## Local package assurance' not in content:
    content+='\n## Local package assurance\n\nThis is a locally generated, noncanonical reviewable draft. Codex is the sole\nresearch provider. Claude and Grok were skipped under the owner-authorized\nwaiver; the separate local no-tools self-audit is not independent review.\n\nIndependent review, source/version verification, qualified adoption profiles\nand executable conformance remain holds. Direct HTTP was not attempted in the\nrestricted sandbox and no source response status was measured. Selected browser\nreadings are documented in the research run. Local package generation does not\nestablish remote availability. Read the full holds in spec.yaml before use.\n\nThe subject is a host-attached mixin. Do not create an attachment without a\nresolved host and scope. Resolve legacy aliases by modern model ID and actual\nhost kind. Local functions only record assertions and references or prepare\nrestricted views; operational security workflows remain external.\n'
    agents.write_text(content,encoding='utf-8')

queue=HERE/'source-verification.csv'
with queue.open(encoding='utf-8',newline='') as f:
    reader=csv.DictReader(f); fields=reader.fieldnames; rows=list(reader)
for row in rows:
    row['live_status']='direct-http-not-attempted'
    row['version_status']='selected-version-seen-full-verification-pending'
    row['claim_support_status']='selected-claims-reviewed-by-codex'
    row['notes']='Selected primary sections accessible through web research; see source-review.md. Direct HTTP unmeasured under owner-reported sandbox restriction; coordinator checker supplied. No independent review, latest-version or exhaustive errata verification.'
with queue.open('w',encoding='utf-8',newline='') as f:
    writer=csv.DictWriter(f,fieldnames=fields,lineterminator='\n');writer.writeheader();writer.writerows(rows)

result=read(HERE/'synthesis.result.json')
validation=read(HERE/'synthesis.validation.json')
adjudication=read(HERE/'adjudication.json')
manifest=read(PACKAGE/'publication.json')
spec=json.loads((PACKAGE/'spec.yaml').read_text(encoding='utf-8').split('\n',1)[1])
assert validation['valid'] and not adjudication['critical_conflicts']
assert manifest['model_id']==spec['metaModel']['id']=='WM-XCT-019'
assert manifest['synthesis_sha256']==spec['publication']['synthesisSha256']==digest(HERE/'synthesis.result.json')
assert manifest['statistics']==validation['counts']==spec['statistics']
assert manifest['review_state']=='reviewable-draft' and not manifest['canonical_publishable']
assert manifest['providers']==['codex'] and set(manifest['waived_providers'])=={'claude','grok'}
for target,key in [('structure','structure'),('functions','functions'),('composition','composition'),('serviceLayers','service_layers'),('sources','sources')]:
    assert spec[target]==result[key],target
assert manifest['publication_holds']==spec['researchAdjudication']['publicationHolds']==adjudication['publication_holds']
for hold in manifest['publication_holds']:
    import html
    assert html.escape(hold) in page.read_text(encoding='utf-8')
freeze=read(HERE/'audit-freeze.json')
for name,expected in freeze['sha256'].items():
    assert digest(HERE/name)==expected,name
assert (HERE/'check_sources.py').read_text(encoding='utf-8')==(ROOT/'research/runs/wm-pol-017/check_sources.py').read_text(encoding='utf-8').replace('WM-POL-017','WM-XCT-019')
for folder in (HERE,PACKAGE):
    for path in folder.iterdir():
        if path.is_file():
            text=path.read_text(encoding='utf-8')
            assert text.isascii(),path
            assert not re.search('[\u2010-\u2015\u2018-\u201f\u00ab\u00bb]',text),path
            for token in ('Orke'+'stron','Axia'+'cracy'):
                assert token.casefold() not in text.casefold(),path
            assert not re.search(r'\bM'+'OS'+r'\b',text),path
write(HERE/'local-package.validation.json',dict(model_id='WM-XCT-019',sequence=226,checked_at=NOW,valid=True,critical_conflicts=0,counts=validation['counts'],review_state='reviewable-draft',canonical_publishable=False,synthesis_sha256=digest(HERE/'synthesis.result.json'),package_files={p.name:digest(p) for p in PACKAGE.iterdir() if p.is_file()},checks=['Repository schema and semantic validation','Frozen evidence and adjudication plan binding','Publication identity, counts and synthesis digest','Source, structure, function, composition and service projection equality','Visible provider waiver and all holds','ASCII punctuation and content restrictions','Coordinator checker matches reference implementation except model ID'],direct_http_attempts=0,http_200_count=0,http_note='No HTTP status measured; coordinator execution required'))
print(json.dumps({'valid':True,'critical_conflicts':0,'counts':validation['counts'],'publication_folder':str(PACKAGE)},indent=2))
