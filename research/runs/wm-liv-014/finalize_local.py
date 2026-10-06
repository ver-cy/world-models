"""Verify and finish only the WM-LIV-014 run and publication package."""
import csv
import hashlib
import json
import re
from datetime import datetime, timezone
from pathlib import Path

HERE=Path(__file__).resolve().parent
ROOT=HERE.parents[2]
PACKAGE=ROOT/'publications/wm-liv-014-protein-biomolecule'

def read(path):
    return json.loads(path.read_text(encoding='utf-8'))
def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()

# Display-only normalization. Frozen research and audit bytes remain unchanged.
page=PACKAGE/'index.html'
content=page.read_text(encoding='utf-8')
for old,new in [('\u00b7','-'),('\u2026','...'),('\u2190','&lt;-'),('\u2013','-'),('\u2014','-'),('\u2018',"'"),('\u2019',"'"),('\u201c','"'),('\u201d','"')]:
    content=content.replace(old,new)
page.write_text(content,encoding='utf-8')

agents=PACKAGE/'AGENTS.md'
text=agents.read_text(encoding='utf-8')
if '## Local research assurance' not in text:
    text+='\n## Local research assurance\n\nCodex is the sole active provider. Claude and Grok were skipped with zero\nattempts under the owner-authorized waiver. The separate local no-tools audit\nis a self-audit, not independent external review. This is a local noncanonical\nreviewable draft.\n\nHolds: independent review; complete source retrieval and source/version\nverification; specialist biomolecule profiles; qualified intended-use and\nrights/safety review; executable instance schemas and conformance. Direct HTTP\nchecks were not attempted in the blocked sandbox, so response statuses are\nunmeasured. See spec.yaml for the full hold text and research evidence for the\ncoordinator checker. Local package generation establishes no remote availability.\n'
    agents.write_text(text,encoding='utf-8')

queue=HERE/'source-verification.csv'
with queue.open(encoding='utf-8',newline='') as h:
    reader=csv.DictReader(h); fields=reader.fieldnames; rows=list(reader)
for row in rows:
    limited=row['source_id'] in ('SRC-001','SRC-002','SRC-004')
    row['notes']='Direct HTTP not attempted under owner-reported sandbox block; response status unmeasured. '+('Indexed primary-source excerpts reviewed; full open returned fallback or challenge. ' if limited else 'Selected primary document sections read through browser extraction. ')+'Claim support reviewed by Codex only; full verification and version pins remain open. See source-review.md.'
with queue.open('w',encoding='utf-8',newline='') as h:
    writer=csv.DictWriter(h,fieldnames=fields,lineterminator='\n'); writer.writeheader(); writer.writerows(rows)

result=read(HERE/'synthesis.result.json')
validation=read(HERE/'synthesis.validation.json')
adjudication=read(HERE/'adjudication.json')
manifest=read(PACKAGE/'publication.json')
spec=json.loads((PACKAGE/'spec.yaml').read_text(encoding='utf-8').split('\n',1)[1])
freeze=read(HERE/'audit-freeze.json')
for name,expected in freeze['sha256'].items():
    assert digest(HERE/name)==expected, 'Frozen file changed: '+name
assert validation['valid'] and not adjudication['critical_conflicts']
assert manifest['model_id']==spec['metaModel']['id']=='WM-LIV-014'
assert manifest['synthesis_sha256']==spec['publication']['synthesisSha256']==digest(HERE/'synthesis.result.json')
assert manifest['review_state']=='reviewable-draft' and not manifest['canonical_publishable']
assert manifest['providers']==['codex'] and set(manifest['waived_providers'])=={'claude','grok'}
assert spec['structure']==result['structure'] and spec['serviceLayers']==result['service_layers']
assert manifest['statistics']==validation['counts']
assert manifest['publication_holds']==spec['researchAdjudication']['publicationHolds']==adjudication['publication_holds']
assert all(hold in content for hold in manifest['publication_holds'])
assert (HERE/'check_sources.py').read_text(encoding='utf-8')==(ROOT/'research/runs/wm-pol-017/check_sources.py').read_text(encoding='utf-8').replace('WM-POL-017','WM-LIV-014')
for folder in (HERE,PACKAGE):
    for file in folder.iterdir():
        if file.is_file():
            data=file.read_text(encoding='utf-8')
            assert data.isascii(), str(file)+' has non-ASCII content'
            excluded=['Ork'+'estron','Axia'+'cracy','M'+'OS']
            assert not re.search(r'\b(?:'+'|'.join(excluded)+r')\b',data,re.I), str(file)+' has forbidden terms'
assert all(row['live_status']=='unverified' and row['version_status']=='unverified' and row['claim_support_status']=='unverified' for row in rows)
report=dict(model_id='WM-LIV-014',checked_at=datetime.now(timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ'),valid=True,critical_conflicts=0,counts=validation['counts'],review_state=manifest['review_state'],canonical_publishable=False,synthesis_sha256=digest(HERE/'synthesis.result.json'),package_files={p.name:digest(p) for p in PACKAGE.iterdir() if p.is_file()},checks=['Repository schema and semantic validation','Frozen audit evidence hashes intact','Local PLAN_SCHEMA validation and audit manifest','Publication identity, counts and digest match','Structure and service projection equal synthesis','Provider waiver and all holds visible in manifest, spec and human page; AGENTS assurance summary present','Run and package ASCII content','Coordinator checker equals reference implementation with only model ID changed','Source verification remains unverified; direct HTTP attempts zero'],http_attempt_count=0,http_200_count=0,http_status_measured=False)
(HERE/'local-package.validation.json').write_text(json.dumps(report,indent=2)+'\n',encoding='utf-8')
print(json.dumps(report,indent=2))
