"""Check and finish only the WM-OBJ-011 run and publication package."""
import csv
import hashlib
import json
import re
from datetime import datetime, timezone
from pathlib import Path

HERE=Path(__file__).resolve().parent
ROOT=HERE.parents[2]
PACKAGE=ROOT/'publications/wm-obj-011-spare-part'

def read(path):
    return json.loads(path.read_text(encoding='utf-8'))
def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()

# Repository page templates use display punctuation not permitted by this run.
page=PACKAGE/'index.html'
content=page.read_text(encoding='utf-8')
for old,new in [('\u00b7','-'),('\u2026','...'),('\u2190','&lt;-'),('\u2013','-'),('\u2014','-'),('\u2018',"'"),('\u2019',"'"),('\u201c','"'),('\u201d','"')]:
    content=content.replace(old,new)
page.write_text(content,encoding='utf-8')
agents=PACKAGE/'AGENTS.md'
content=agents.read_text(encoding='utf-8')
if '## Local package assurance' not in content:
    content+='\n## Local package assurance\n\nThis is a locally generated, noncanonical reviewable draft. Codex is the sole\nactive provider. Claude and Grok were skipped under the owner-authorized waiver;\nthe separate local no-tools self-audit is not independent external review.\n\nIndependent review, source/version verification, qualified sector profiles and\nexecutable conformance remain holds. Direct source HTTP checks were not attempted\nin the sandbox; zero HTTP 200 responses were measured. Browser review covered\nsix primary sources, with IEC abstract-only access and an unresolved EPCIS\nversion mismatch. See spec.yaml for the full holds and source limitations.\nLocal package generation establishes no remote availability.\n'
    agents.write_text(content,encoding='utf-8')

queue=HERE/'source-verification.csv'
with queue.open(encoding='utf-8',newline='') as f:
    reader=csv.DictReader(f)
    fields=reader.fieldnames
    rows=list(reader)
for row in rows:
    row['live_status']='unverified-direct-http-not-attempted'
    row['version_status']='unverified'
    row['claim_support_status']='selected-support-reviewed-by-codex'
    row['notes']='Browser content reviewed; independent verification pending. Direct HTTP not attempted under sandbox constraint. See source-review.md. '
    if row['source_id']=='SRC-002':
        row['notes']+='Requested EPCIS 2.0.1 URL returned Release 2.0 header; resolve version mismatch.'
    elif row['source_id']=='SRC-004':
        row['notes']+='Public abstract only; full normative text not accessed.'
    elif row['source_id'] in ('SRC-001','SRC-006'):
        row['notes']+='Selected scoped guidance/legal example; latest applicability and amendments not exhaustively checked.'
    else:
        row['notes']+='Conceptual alignment only; no implementation conformance claim.'
with queue.open('w',encoding='utf-8',newline='') as f:
    writer=csv.DictWriter(f,fieldnames=fields,lineterminator='\n')
    writer.writeheader()
    writer.writerows(rows)

result=read(HERE/'synthesis.result.json')
validation=read(HERE/'synthesis.validation.json')
adj=read(HERE/'adjudication.json')
manifest=read(PACKAGE/'publication.json')
spec=json.loads((PACKAGE/'spec.yaml').read_text(encoding='utf-8').split('\n',1)[1])
assert validation['valid'] and not adj['critical_conflicts']
assert manifest['model_id']==spec['metaModel']['id']=='WM-OBJ-011'
assert manifest['synthesis_sha256']==spec['publication']['synthesisSha256']==digest(HERE/'synthesis.result.json')
assert manifest['review_state']=='reviewable-draft' and not manifest['canonical_publishable']
assert manifest['providers']==['codex'] and set(manifest['waived_providers'])=={'claude','grok'}
assert manifest['statistics']==validation['counts']==spec['statistics']
assert result['structure']==spec['structure'] and result['service_layers']==spec['serviceLayers']
assert manifest['publication_holds']==spec['researchAdjudication']['publicationHolds']
for hold in manifest['publication_holds']:
    assert hold in (PACKAGE/'index.html').read_text(encoding='utf-8')
assert (HERE/'check_sources.py').read_text(encoding='utf-8')==(ROOT/'research/runs/wm-pol-017/check_sources.py').read_text(encoding='utf-8').replace('WM-POL-017','WM-OBJ-011')
freeze=read(HERE/'audit-freeze.json')
for name,expected in freeze['sha256'].items():
    assert digest(HERE/name)==expected, name
audit=read(HERE/'adjudication-run.manifest.json')
assert audit['output_sha256']==digest(HERE/'synthesis-plan.json')
assert audit['audit_memo_sha256']==digest(HERE/'no-tools-audit.md')
for file in PACKAGE.iterdir():
    body=file.read_text(encoding='utf-8')
    assert body.isascii(), file
    assert not re.search('[\u2010-\u2015\u2018-\u201f\u00ab\u00bb]',body),file
report=dict(model_id='WM-OBJ-011',sequence=334,checked_at=datetime.now(timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ'),valid=True,critical_conflicts=0,counts=validation['counts'],synthesis_sha256=digest(HERE/'synthesis.result.json'),package_files={f.name:digest(f) for f in PACKAGE.iterdir()},checks=['Research schema and semantic validator','Frozen audit input and plan/memo integrity','Package identity, counts and synthesis digest','Structure and service-layer projection equality','Visible source and provider holds in manifest, specification and page','ASCII publication punctuation','Source checker equals precedent except model ID'],http_attempted_count=0,http_200_count=0,http_limitation='Direct checks not attempted because of stated sandbox block; coordinator execution pending',independent_external_review=False)
(HERE/'local-package.validation.json').write_text(json.dumps(report,indent=2)+'\n',encoding='utf-8')
print(json.dumps({'valid':True,'critical_conflicts':0,'counts':validation['counts'],'package':str(PACKAGE)}))
