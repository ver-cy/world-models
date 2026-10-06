"""Verify and normalize only the WM-POL-020 local publication package."""
import csv
import hashlib
import json
import re
from datetime import datetime, timezone
from pathlib import Path

HERE=Path(__file__).resolve().parent
ROOT=HERE.parents[2]
PACKAGE=ROOT/'publications/wm-pol-020-evidence-item-exhibit'

def read(path):
    return json.loads(path.read_text(encoding='utf-8'))

def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()

# Normalize generated presentation punctuation only; frozen research is untouched.
page=PACKAGE/'index.html'
content=page.read_text(encoding='utf-8')
for old,new in [('\u00b7','-'),('\u2026','...'),('\u2190','&lt;-'),('\u2013','-'),('\u2014','-'),('\u2018',"'"),('\u2019',"'"),('\u201c','"'),('\u201d','"')]:
    content=content.replace(old,new)
page.write_text(content,encoding='utf-8')
agents=PACKAGE/'AGENTS.md'
content=agents.read_text(encoding='utf-8')
if '## Local package assurance' not in content:
    content+='\n## Local package assurance\n\nThis is a local reviewable draft, not a canonical release or evidence of remote\navailability. Codex is the only active provider; Claude and Grok were skipped\nunder the owner-authorized waiver. The separate no-tools Codex self-audit is\nnot independent external review.\n\nIndependent review, source HTTP/body/version verification, qualified legal and\nlicensing profiles, and executable schema/mapping conformance remain holds.\nSeven official URLs were read through selected browser content. No direct HTTP\nrequest was attempted in the sandbox; status codes and body hashes are\nunmeasured. The coordinator can run the source checker in the research folder.\n'
    agents.write_text(content,encoding='utf-8')

queue=HERE/'source-verification.csv'
with queue.open(encoding='utf-8',newline='') as h:
    reader=csv.DictReader(h); fields=reader.fieldnames; rows=list(reader)
for row in rows:
    row['live_status']='unverified'
    row['version_status']='unverified'
    row['claim_support_status']='selected-sections-reviewed-by-codex'
    row['notes']='Selected official browser text reviewed; see source-review.md. Direct HTTP not attempted due to stated sandbox restriction; coordinator checker pending. Current version, legal applicability and independent review remain open.'
with queue.open('w',encoding='utf-8',newline='') as h:
    writer=csv.DictWriter(h,fieldnames=fields,lineterminator='\n'); writer.writeheader(); writer.writerows(rows)

result=read(HERE/'synthesis.result.json')
validation=read(HERE/'synthesis.validation.json')
adjudication=read(HERE/'adjudication.json')
publication=read(PACKAGE/'publication.json')
spec=json.loads((PACKAGE/'spec.yaml').read_text(encoding='utf-8').split('\n',1)[1])
sha=digest(HERE/'synthesis.result.json')
assert validation['valid'] and not adjudication['critical_conflicts']
assert publication['model_id']==spec['metaModel']['id']=='WM-POL-020'
assert publication['synthesis_sha256']==spec['publication']['synthesisSha256']==sha
assert publication['review_state']=='reviewable-draft' and not publication['canonical_publishable']
assert publication['providers']==['codex'] and set(publication['waived_providers'])=={'claude','grok'}
assert publication['statistics']==validation['counts']
assert spec['structure']==result['structure'] and spec['serviceLayers']==result['service_layers']
assert spec['functions']==result['functions'] and spec['composition']==result['composition']
assert publication['publication_holds']==spec['researchAdjudication']['publicationHolds']==adjudication['publication_holds']
assert all(hold in content or hold in page.read_text(encoding='utf-8') for hold in publication['publication_holds'])
freeze=read(HERE/'audit-freeze.json')
for name,expected in freeze['sha256'].items():
    assert digest(HERE/name)==expected, name
assert (HERE/'check_sources.py').read_text(encoding='utf-8')==(ROOT/'research/runs/wm-pol-017/check_sources.py').read_text(encoding='utf-8').replace('WM-POL-017','WM-POL-020')
for file in list(PACKAGE.iterdir())+list(HERE.iterdir()):
    if file.is_file():
        text=file.read_text(encoding='utf-8')
        assert not re.search('[\u2010-\u2015\u2018-\u201f\u00ab\u00bb]',text),file
        assert text.isascii(),file
report=dict(model_id='WM-POL-020',checked_at=datetime.now(timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ'),valid=True,critical_conflicts=0,counts=validation['counts'],synthesis_sha256=sha,package_files={f.name:digest(f) for f in PACKAGE.iterdir() if f.is_file()},checks=['Repository schema and semantic validation','Frozen evidence and no-tools plan bindings','Package identity, counts and synthesis digest','Exact structure, functions, composition and service projection','Reviewable state, noncanonical flag and visible holds','English ASCII punctuation','Source checker equivalent to WM-POL-017 except model ID'],direct_http_attempt_count=0,http_200_count=0,http_limitation='No direct requests attempted; coordinator verification pending')
(HERE/'local-package.validation.json').write_text(json.dumps(report,ensure_ascii=True,indent=2)+'\n',encoding='utf-8')
print(json.dumps(report,indent=2))
