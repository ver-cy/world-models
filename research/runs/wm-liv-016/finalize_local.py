"""Verify the local package and write this model's handoff only."""
import csv
import hashlib
import json
import re
from datetime import datetime, timezone
from pathlib import Path

HERE=Path(__file__).resolve().parent
ROOT=HERE.parents[2]
PACKAGE=ROOT/'publications/wm-liv-016-biological-pathway-process'
def read(path):
    return json.loads(path.read_text(encoding='utf-8'))
def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()

page=PACKAGE/'index.html'
content=page.read_text(encoding='utf-8')
for old,new in [('\u00b7','-'),('\u2026','...'),('\u2190','&lt;-'),('\u2013','-'),('\u2014','-'),('\u2018',"'"),('\u2019',"'"),('\u201c','"'),('\u201d','"')]:
    content=content.replace(old,new)
page.write_text(content,encoding='utf-8')
agents=PACKAGE/'AGENTS.md'
text=agents.read_text(encoding='utf-8')
if '## Local package assurance' not in text:
    text+='\n## Local package assurance\n\nThis is a locally generated, noncanonical reviewable draft. Codex is the sole\nactive provider. Claude and Grok were skipped with zero attempts under the owner\nwaiver. The separate no-tools self-audit is not independent external review.\n\nHolds remain for independent review, live source/version verification, qualified\nscientific and governance profiles, and executable schemas and interoperability.\nDirect HTTP checks were not attempted under the owner-reported sandbox block;\nno response status or source-body hash was measured. Selected browser document\nreview is recorded in the research run. The coordinator checker is prepared.\nLocal package generation does not establish remote availability.\n'
    agents.write_text(text,encoding='utf-8')

queue=HERE/'source-verification.csv'
with queue.open(encoding='utf-8',newline='') as handle:
    reader=csv.DictReader(handle); fields=reader.fieldnames; rows=list(reader)
for row in rows:
    row['live_status']='unverified'
    row['version_status']='unverified'
    row['claim_support_status']='selected-sections-reviewed-by-codex'
    row['notes']='Browser content available; selected support only, not independent review. Direct HTTP not attempted under owner-reported sandbox block; no status measured. See source-review.md. '
    if row['source_id']=='SRC-008':
        row['notes']+='Version landing page only; full normative text not reviewed.'
    elif row['source_id'] in ('SRC-006','SRC-007'):
        row['notes']+='Generated Level 3 HTML only; ontology serialization unread and build unpinned.'
    else:
        row['notes']+='Exact current release or applicable source-version pin remains unverified.'
with queue.open('w',encoding='utf-8',newline='') as handle:
    writer=csv.DictWriter(handle,fieldnames=fields,lineterminator='\n'); writer.writeheader(); writer.writerows(rows)

result=read(HERE/'synthesis.result.json')
validation=read(HERE/'synthesis.validation.json')
adjudication=read(HERE/'adjudication.json')
manifest=read(PACKAGE/'publication.json')
spec=json.loads((PACKAGE/'spec.yaml').read_text(encoding='utf-8').split('\n',1)[1])
assert validation['valid'] and not adjudication['critical_conflicts']
assert manifest['model_id']=='WM-LIV-016' and manifest['slug']==PACKAGE.name
assert manifest['synthesis_sha256']==spec['publication']['synthesisSha256']==digest(HERE/'synthesis.result.json')
assert manifest['review_state']=='reviewable-draft' and not manifest['canonical_publishable']
assert manifest['providers']==['codex'] and set(manifest['waived_providers'])=={'claude','grok'}
assert spec['structure']==result['structure'] and spec['serviceLayers']==result['service_layers']
assert manifest['statistics']==validation['counts']
assert spec['researchAdjudication']['publicationHolds']==manifest['publication_holds']
assert all(hold in page.read_text(encoding='utf-8') for hold in manifest['publication_holds'])
freeze=read(HERE/'audit-freeze.json')
for name,expected in freeze['sha256'].items():
    assert digest(HERE/name)==expected, name
audit=read(HERE/'adjudication-run.manifest.json')
assert audit['output_sha256']==digest(HERE/'synthesis-plan.json')
assert audit['audit_memo_sha256']==digest(HERE/'no-tools-audit.md')
original=(ROOT/'research/runs/wm-pol-017/check_sources.py').read_text(encoding='utf-8')
assert (HERE/'check_sources.py').read_text(encoding='utf-8')==original.replace('WM-POL-017','WM-LIV-016')
for file in PACKAGE.iterdir():
    if file.is_file():
        text=file.read_text(encoding='utf-8')
        assert not re.search('[\u2010-\u2015\u2018-\u201f\u00ab\u00bb]',text),file
        assert text.isascii(),file
report=dict(model_id='WM-LIV-016',sequence=395,checked_at=datetime.now(timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ'),valid=True,critical_conflicts=0,counts=validation['counts'],synthesis_sha256=digest(HERE/'synthesis.result.json'),package_files={file.name:digest(file) for file in PACKAGE.iterdir() if file.is_file()},checks=['Repository schema and semantic validation','Frozen evidence and local audit output hashes','Model identity, count and synthesis digest equality','Projected structure, service rules and publication holds','Visible noncanonical reviewable-draft state and provider waiver','Package plain ASCII punctuation','Coordinator checker matches example except model ID'],http_attempt_count=0,http_200_count=0,http_limitation='No status measured; direct HTTP unattempted under owner-reported sandbox restriction.')
(HERE/'local-package.validation.json').write_text(json.dumps(report,indent=2)+'\n',encoding='utf-8')
print(json.dumps(report,indent=2))
