"""Verify and finalize only WM-REC-008 research and its local package."""
import csv
import hashlib
import html
import json
import re
from datetime import datetime, timezone
from pathlib import Path
HERE=Path(__file__).resolve().parent
ROOT=HERE.parents[2]
PACKAGE=ROOT/'publications/wm-rec-008-certificate-credential-record'
def read(p):
    return json.loads(p.read_text(encoding='utf-8'))
def digest(p):
    return hashlib.sha256(p.read_bytes()).hexdigest()
def write(p,obj):
    p.write_text(json.dumps(obj,ensure_ascii=True,indent=2)+'\n',encoding='utf-8')

# Normalize generated display punctuation only, leaving frozen research intact.
page=PACKAGE/'index.html'
text=page.read_text(encoding='utf-8')
for old,new in [('\u00b7','-'),('\u2026','...'),('\u2190','&lt;-'),('\u2013','-'),('\u2014','-'),('\u2018',"'"),('\u2019',"'"),('\u201c','"'),('\u201d','"')]:
    text=text.replace(old,new)
page.write_text(text,encoding='utf-8')
agents=PACKAGE/'AGENTS.md'
text=agents.read_text(encoding='utf-8')
if '## Local package assurance' not in text:
    text+='\n## Local package assurance\n\nThis is a locally generated reviewable draft, not canonical research or proof\nof remote availability. Codex is the sole active provider. Claude and Grok were\nskipped under the owner-authorized waiver; the separate local no-tools\nself-audit is not independent external review.\n\nIndependent review, source and version verification, parent ownership\nagreement, jurisdiction and sector profiles, and executable conformance\nremain holds. Direct HTTP checks were not attempted under the sandbox\nrestriction: zero attempts and zero measured HTTP 200 responses. Eight official\npages yielded browser text, which does not close the source gate. See\n`spec.yaml` for the complete holds and candidate binding restrictions.\n'
    agents.write_text(text,encoding='utf-8')

queue=HERE/'source-verification.csv'
with queue.open(encoding='utf-8',newline='') as f:
    reader=csv.DictReader(f); fields=reader.fieldnames; rows=list(reader)
for row in rows:
    row.update(live_status='unverified',version_status='unverified',claim_support_status='codex-reviewed-selected-sections',notes='Browser-readable official text and selected sections reviewed by Codex; not independent verification. Direct HTTP not attempted due to stated sandbox restriction. Coordinator must run check_sources.py and check version, update chain and claim support separately. See source-review.md.')
with queue.open('w',encoding='utf-8',newline='') as f:
    writer=csv.DictWriter(f,fieldnames=fields,lineterminator='\n');writer.writeheader();writer.writerows(rows)

result=read(HERE/'synthesis.result.json')
validation=read(HERE/'synthesis.validation.json')
adjudication=read(HERE/'adjudication.json')
manifest=read(PACKAGE/'publication.json')
spec=json.loads((PACKAGE/'spec.yaml').read_text(encoding='utf-8').split('\n',1)[1])
freeze=read(HERE/'audit-freeze.json')
for name,expected in freeze['sha256'].items():
    assert digest(HERE/name)==expected, name
assert validation['valid'] and not adjudication['critical_conflicts']
assert manifest['synthesis_sha256']==spec['publication']['synthesisSha256']==digest(HERE/'synthesis.result.json')
assert manifest['model_id']==spec['metaModel']['id']=='WM-REC-008'
assert manifest['review_state']=='reviewable-draft' and not manifest['canonical_publishable']
assert manifest['statistics']==validation['counts']
for outkey,inkey in [('model','model'),('sources','sources'),('structure','structure'),('functions','functions'),('composition','composition'),('serviceLayers','service_layers'),('coverage','coverage')]:
    assert spec[outkey]==result[inkey], outkey
assert manifest['publication_holds']==spec['researchAdjudication']['publicationHolds']
assert all(hold in html.unescape(page.read_text(encoding='utf-8')) for hold in manifest['publication_holds'])
assert manifest['providers']==['codex'] and manifest['waived_providers']==['claude','grok']
assert not manifest['runtime_requires']
assert (HERE/'check_sources.py').read_text(encoding='utf-8')==(ROOT/'research/runs/wm-pol-017/check_sources.py').read_text(encoding='utf-8').replace('WM-POL-017','WM-REC-008')
for base in (HERE,PACKAGE):
    for file in base.iterdir():
        if file.is_file():
            content=file.read_text(encoding='utf-8')
            assert not re.search('[\u2010-\u2015\u2018-\u201f\u00ab\u00bb]',content),file
            assert content.isascii(),file
report=dict(model_id='WM-REC-008',checked_at=datetime.now(timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ'),valid=True,critical_conflicts=0,counts=validation['counts'],synthesis_sha256=digest(HERE/'synthesis.result.json'),package_files={f.name:digest(f) for f in PACKAGE.iterdir() if f.is_file()},checks=['Repository research schema and semantic validation','Frozen audit hashes and schema-valid local plan','Publication identity, counts and synthesis hash','Complete result projection equality','Noncanonical review state, provider waiver and visible holds in all package views','No mandatory runtime bindings','Checker equals WM-POL-017 implementation except model ID','ASCII content and punctuation in run and package'],source_http_attempts=0,http_200_count=0,source_gate='Open; coordinator direct HTTP and version checks pending')
write(HERE/'local-package.validation.json',report)
print(json.dumps(report,indent=2))
