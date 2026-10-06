"""Verify and finish only the authorized model run and local publication."""
import csv
import hashlib
import html
import json
import re
from datetime import datetime, timezone
from pathlib import Path

HERE=Path(__file__).resolve().parent
ROOT=HERE.parents[2]
PACKAGE=ROOT/'publications/wm-xct-030-notification-subscription'
NOW=datetime.now(timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ')

def read(path):
    return json.loads(path.read_text(encoding='utf-8'))

def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()

# The common publisher emits decorative punctuation; normalize this package only.
page=PACKAGE/'index.html'
text=page.read_text(encoding='utf-8')
for old,new in [('\u00b7','-'),('\u2026','...'),('\u2190','&lt;-'),('\u2013','-'),('\u2014','-'),('\u2018',"'"),('\u2019',"'"),('\u201c','"'),('\u201d','"')]:
    text=text.replace(old,new)
page.write_text(text,encoding='utf-8')
agents=PACKAGE/'AGENTS.md'
text=agents.read_text(encoding='utf-8')
text=text.replace('Preserve\n   immutable history and resolvable references.', 'Preserve\n   policy-permitted revision evidence and resolvable references, subject to\n   minimization, retention limits and authorized disposal.')
if '## Local package assurance' not in text:
    text+='\n## Local package assurance\n\nThis is a locally generated, noncanonical reviewable draft. Codex is the sole\nactive provider; Claude and Grok were skipped under the owner-authorized waiver.\nThe separate local no-tools self-audit is not independent external review.\n\nIndependent review, direct source/version verification, qualified adoption\nreview and executable profile conformance remain holds. No direct HTTP request\nwas attempted in this run because the owner reports sandbox blocking. Browser\nsource retrieval is documented in the research run; zero HTTP 200 responses\nwere measured. Local package generation does not establish remote availability.\n\nThe mixin records host-attached interests and evidence. It does not execute\nsubscriptions, delivery, replay, retries, matching or scheduling. History and\nprovenance preservation remain subject to the specification retention rules.\n'
    agents.write_text(text,encoding='utf-8')

result=read(HERE/'synthesis.result.json')
validation=read(HERE/'synthesis.validation.json')
adjudication=read(HERE/'adjudication.json')
manifest=read(PACKAGE/'publication.json')
spec=json.loads((PACKAGE/'spec.yaml').read_text(encoding='utf-8').split('\n',1)[1])
assert validation['valid'] and not adjudication['critical_conflicts']
assert manifest['model_id']==spec['metaModel']['id']=='WM-XCT-030'
assert manifest['synthesis_sha256']==spec['publication']['synthesisSha256']==digest(HERE/'synthesis.result.json')
assert manifest['review_state']=='reviewable-draft' and not manifest['canonical_publishable']
assert not spec['publication']['publishableCanonical']
assert manifest['providers']==['codex'] and set(manifest['waived_providers'])=={'claude','grok'}
for key in ('model','sources','structure','functions','composition','coverage'):
    assert spec[key]==result[key],key
assert spec['serviceLayers']==result['service_layers']
assert manifest['statistics']==spec['statistics']==validation['counts']
assert manifest['publication_holds']==spec['researchAdjudication']['publicationHolds']==adjudication['publication_holds']
for hold in manifest['publication_holds']:
    assert html.escape(hold) in page.read_text(encoding='utf-8')
freeze=read(HERE/'audit-freeze.json')
for name,expected in freeze['sha256'].items():
    assert digest(HERE/name)==expected,name
audit=read(HERE/'adjudication-run.manifest.json')
assert audit['tools_enabled']==[] and not audit['independent_external_review']
assert audit['output_sha256']==digest(HERE/audit['output'])
assert audit['audit_memo_sha256']==digest(HERE/'no-tools-audit.md')
example=(ROOT/'research/runs/wm-pol-017/check_sources.py').read_text(encoding='utf-8').replace('WM-POL-017','WM-XCT-030')
assert (HERE/'check_sources.py').read_text(encoding='utf-8')==example

queue=HERE/'source-verification.csv'
with queue.open(encoding='utf-8',newline='') as handle:
    reader=csv.DictReader(handle); fields=reader.fieldnames; rows=list(reader)
for row in rows:
    row['live_status']='unverified-direct-http'
    row['version_status']='pinned-browser-edition-errata-review-open'
    row['claim_support_status']='selected-sections-reviewed-by-codex'
    row['notes']='Browser primary text reviewed; see source-review.md. Direct HTTP not attempted under owner-reported sandbox restriction. No measured HTTP status or body hash. Independent review and operational applicability remain open.'
with queue.open('w',encoding='utf-8',newline='') as handle:
    writer=csv.DictWriter(handle,fieldnames=fields,lineterminator='\n');writer.writeheader();writer.writerows(rows)

for path in list(HERE.iterdir())+list(PACKAGE.iterdir()):
    if path.is_file():
        text=path.read_text(encoding='utf-8')
        assert not re.search('[\u2010-\u2015\u2018-\u201f\u00ab\u00bb]',text),path
        assert text.isascii(),path

report=dict(model_id='WM-XCT-030',sequence=217,checked_at=NOW,valid=True,critical_conflicts=0,counts=validation['counts'],synthesis_sha256=digest(HERE/'synthesis.result.json'),package_files={p.name:digest(p) for p in PACKAGE.iterdir() if p.is_file()},checks=['Repository research schema and semantic validation','Frozen evidence and no-tools audit plan digests','Publisher package identity, content, statistics and synthesis digest','Reviewable noncanonical state and all holds visible in spec, manifest and human page','Provider attribution and local assurance in AGENTS.md','ASCII punctuation in all run and publication artifacts','HTTP checker equals the example except model identifier'],http_attempted_count=0,http_200_count=0,http_limitation='Not attempted locally under owner-reported sandbox restriction; coordinator checker prepared.',write_scope=['research/runs/wm-xct-030/','publications/wm-xct-030-notification-subscription/'])
(HERE/'local-package.validation.json').write_text(json.dumps(report,indent=2)+'\n',encoding='utf-8')
print(json.dumps(dict(valid=True,critical_conflicts=0,counts=validation['counts'],package=str(PACKAGE)),indent=2))
