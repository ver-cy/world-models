"""Verify and finalize only this run and its local publication package."""
import csv
import hashlib
import json
import re
from datetime import datetime, timezone
from pathlib import Path

HERE=Path(__file__).resolve().parent
ROOT=HERE.parents[2]
PACKAGE=ROOT/'publications/wm-obj-008-device-sensor-compute-hw'
NOW=datetime.now(timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ')

def read(path):
    return json.loads(path.read_text(encoding='utf-8'))

def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()

validation=read(HERE/'synthesis.validation.json')
adjudication=read(HERE/'adjudication.json')
assert validation['valid'] and not adjudication['critical_conflicts']
for name,expected in read(HERE/'audit-freeze.json')['sha256'].items():
    assert digest(HERE/name)==expected, name
page=PACKAGE/'index.html'
content=page.read_text(encoding='utf-8')
for old,new in [('\u00b7','-'),('\u2026','...'),('\u2190','&lt;-'),('\u2013','-'),('\u2014','-'),('\u2018',"'"),('\u2019',"'"),('\u201c','"'),('\u201d','"')]:
    content=content.replace(old,new)
page.write_text(content,encoding='utf-8')
agents=PACKAGE/'AGENTS.md'
text=agents.read_text(encoding='utf-8')
text+='\n## Local package assurance\n\nThis package was generated locally as a noncanonical reviewable draft. Codex is\nthe sole active provider. Claude and Grok were skipped with zero attempts under\nthe owner-authorized waiver. The separate local no-tools self-audit is not\nindependent external review.\n\nIndependent review, live source/version verification, sector and jurisdiction\nprofiles, pinned neighbor releases and executable conformance remain holds.\nNine primary sources were reviewed through selected web content. Direct HTTP\nchecks were not attempted under the owner-reported sandbox block; no HTTP status\nwas measured. The coordinator checker is in the research run.\n\nCatalogue and evidence URLs are intended publication locations. Local package\ngeneration does not establish remote availability. See spec.yaml for all holds.\n'
agents.write_text(text,encoding='utf-8')
queue=HERE/'source-verification.csv'
with queue.open(encoding='utf-8',newline='') as f:
    reader=csv.DictReader(f); fields=reader.fieldnames; rows=list(reader)
for row in rows:
    row['live_status']='unverified-direct-http-not-attempted'
    row['version_status']='selected-edition-read-currency-unverified'
    row['claim_support_status']='selected-claims-reviewed-by-codex-not-independent'
    row['notes']='Selected web-tool content read; see source-review.md. No direct status measured under owner-reported sandbox block. Run check_sources.py outside sandbox; retain substantive verification hold.'
with queue.open('w',encoding='utf-8',newline='') as f:
    writer=csv.DictWriter(f,fieldnames=fields,lineterminator='\n'); writer.writeheader(); writer.writerows(rows)
result=read(HERE/'synthesis.result.json')
manifest=read(PACKAGE/'publication.json')
spec=json.loads((PACKAGE/'spec.yaml').read_text(encoding='utf-8').split('\n',1)[1])
synthesis_digest=digest(HERE/'synthesis.result.json')
assert manifest['model_id']=='WM-OBJ-008'
assert manifest['synthesis_sha256']==spec['publication']['synthesisSha256']==synthesis_digest
assert manifest['review_state']=='reviewable-draft' and not manifest['canonical_publishable']
assert manifest['providers']==['codex'] and set(manifest['waived_providers'])=={'claude','grok'}
assert manifest['statistics']==validation['counts']
assert spec['structure']==result['structure'] and spec['serviceLayers']==result['service_layers']
assert all(h in spec['researchAdjudication']['publicationHolds'] for h in manifest['publication_holds'])
assert all(h in page.read_text(encoding='utf-8') for h in manifest['publication_holds'])
for file in PACKAGE.iterdir():
    content=file.read_text(encoding='utf-8')
    assert not re.search('[\u2010-\u2015\u2018-\u201f\u00ab\u00bb]',content),file
    assert content.isascii(),file
assert (HERE/'check_sources.py').read_text(encoding='utf-8')==(ROOT/'research/runs/wm-pol-017/check_sources.py').read_text(encoding='utf-8').replace('WM-POL-017','WM-OBJ-008')
report=dict(model_id='WM-OBJ-008',sequence=331,checked_at=NOW,valid=True,critical_conflicts=0,counts=validation['counts'],synthesis_sha256=synthesis_digest,package_files={f.name:digest(f) for f in PACKAGE.iterdir()},checks=['Research schema and semantic validation','Frozen audit digests and repository plan schema','Publication identity, provider waiver and reviewable state','Projected structure and service layers match synthesis','All holds visible in manifest, specification and human page','ASCII publication punctuation','Coordinator checker equals reference implementation except model id'],http_statuses_measured=0,http_200_count=0,http_note='Not attempted under owner-reported sandbox block',write_scope=['research/runs/wm-obj-008/','publications/wm-obj-008-device-sensor-compute-hw/'])
(HERE/'local-package.validation.json').write_text(json.dumps(report,indent=2)+'\n',encoding='utf-8')
print(json.dumps(dict(valid=True,critical_conflicts=0,counts=validation['counts'],publication=str(PACKAGE))))
