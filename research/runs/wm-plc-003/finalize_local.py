"""Verify and finish only this run and its local publication package."""
import csv
import hashlib
import json
import re
from datetime import datetime, timezone
from pathlib import Path
HERE=Path(__file__).resolve().parent
ROOT=HERE.parents[2]
PACKAGE=ROOT/'publications/wm-plc-003-water-body'

def read(path):
    return json.loads(path.read_text(encoding='utf-8'))
def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()
def write(name,value):
    (HERE/name).write_text(json.dumps(value,ensure_ascii=True,indent=2)+'\n',encoding='utf-8')

# The publisher has fixed display punctuation; normalize only its human page.
page=PACKAGE/'index.html'
content=page.read_text(encoding='utf-8')
for old,new in [('\u00b7','-'),('\u2026','...'),('\u2190','&lt;-'),('\u2013','-'),('\u2014','-'),('\u2018',"'"),('\u2019',"'"),('\u201c','"'),('\u201d','"')]:
    content=content.replace(old,new)
page.write_text(content,encoding='utf-8')
agents=PACKAGE/'AGENTS.md'
content=agents.read_text(encoding='utf-8')
if '## Local package assurance' not in content:
    content+='\n## Local package assurance\n\nThis is a locally generated, noncanonical reviewable draft. Codex is the sole\nactive provider. Claude and Grok were skipped under the owner-authorized waiver;\nthe separate no-tools Codex self-audit is not independent external review.\n\nIndependent review, live source/version verification, specialist and jurisdiction\nprofiles, and executable conformance remain holds. Direct HTTP checks were not\nattempted because the owner reports sandbox blocking. Statuses are unmeasured,\nwith zero measured HTTP 200 responses. Selected browser evidence and an indexed\nabstract are documented in the research run. The package has not been deployed;\ngenerated public URLs do not establish remote availability.\n'
    agents.write_text(content,encoding='utf-8')

queue=HERE/'source-verification.csv'
with queue.open(encoding='utf-8',newline='') as h:
    reader=csv.DictReader(h); fields=reader.fieldnames; rows=list(reader)
for row in rows:
    row['live_status']='unverified'
    row['version_status']='unverified'
    row['claim_support_status']='codex-selected-evidence-reviewed-not-independent'
    row['notes']='No direct HTTP attempt: owner reports sandbox blocking; status and body hash unmeasured. See source-review.md. '
    row['notes']+= {'SRC-003':'Catalogue/overview only; full Part 1 not inspected.','SRC-006':'Official indexed abstract only; full chapter not accessed.','SRC-008':'Original-act selected text; full tables and current consolidation unresolved.'}.get(row['source_id'],'Selected browser sections inspected; not full normative or current-version verification.')
with queue.open('w',encoding='utf-8',newline='') as h:
    writer=csv.DictWriter(h,fieldnames=fields,lineterminator='\n');writer.writeheader();writer.writerows(rows)

result=read(HERE/'synthesis.result.json')
validation=read(HERE/'synthesis.validation.json')
adjudication=read(HERE/'adjudication.json')
publication=read(PACKAGE/'publication.json')
spec=json.loads((PACKAGE/'spec.yaml').read_text(encoding='utf-8').split('\n',1)[1])
freeze=read(HERE/'audit-freeze.json')
for name,expected in freeze['sha256'].items():
    assert digest(HERE/name)==expected, name
manifest=read(HERE/'adjudication-run.manifest.json')
assert manifest['output_sha256']==digest(HERE/'synthesis-plan.json')
assert manifest['audit_memo_sha256']==digest(HERE/'no-tools-audit.md')
assert validation['valid'] and not adjudication['critical_conflicts']
assert publication['synthesis_sha256']==spec['publication']['synthesisSha256']==digest(HERE/'synthesis.result.json')
assert publication['review_state']=='reviewable-draft' and not publication['canonical_publishable']
assert publication['providers']==['codex'] and set(publication['waived_providers'])=={'claude','grok'}
assert publication['statistics']==validation['counts']
assert spec['structure']==result['structure'] and spec['serviceLayers']==result['service_layers']
assert publication['publication_holds']==spec['researchAdjudication']['publicationHolds']
assert len(rows)==len(result['sources'])==10
expected_checker=(ROOT/'research/runs/wm-pol-017/check_sources.py').read_text(encoding='utf-8').replace('WM-POL-017','WM-PLC-003')
assert (HERE/'check_sources.py').read_text(encoding='utf-8')==expected_checker
for folder in (HERE,PACKAGE):
    for file in folder.iterdir():
        if file.is_file():
            text=file.read_text(encoding='utf-8')
            assert not re.search('[\u2010-\u2015\u2018-\u201f\u00ab\u00bb]',text),file
for file in PACKAGE.iterdir():
    assert file.read_text(encoding='utf-8').isascii(),file
write('local-package.validation.json',dict(model_id='WM-PLC-003',checked_at=datetime.now(timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ'),valid=True,critical_conflicts=0,counts=validation['counts'],synthesis_sha256=digest(HERE/'synthesis.result.json'),package_files={f.name:digest(f) for f in PACKAGE.iterdir() if f.is_file()},checks=['Repository schema and semantic validation','Frozen evidence and audit output hashes','Publication identity, counts, source digest and projected structure','Reviewable state, noncanonical flag, provider waiver and visible holds','Research and package punctuation; package ASCII','Source queue and coordinator HTTP checker parity'],source_http_attempts=0,http_200_count=0,http_limitation='No direct HTTP attempts; sandbox restriction reported by owner. Browser evidence separate.'))
print(json.dumps(dict(valid=True,critical_conflicts=0,counts=validation['counts'],publication=str(PACKAGE))))
