"""Verify and document only WM-OBJ-013 local publication."""
import csv
import hashlib
import json
import re
from datetime import datetime, timezone
from pathlib import Path
HERE=Path(__file__).resolve().parent
ROOT=HERE.parents[2]
PACKAGE=ROOT/'publications/wm-obj-013-controlled-item'
def read(path):
    return json.loads(path.read_text(encoding='utf-8'))
def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()
def write(name,value):
    (HERE/name).write_text(json.dumps(value,ensure_ascii=True,indent=2)+'\n',encoding='utf-8')

page=PACKAGE/'index.html'
content=page.read_text(encoding='utf-8')
for old,new in [('\u00b7','-'),('\u2026','...'),('\u2190','&lt;-'),('\u2013','-'),('\u2014','-'),('\u2018',"'"),('\u2019',"'"),('\u201c','"'),('\u201d','"')]:
    content=content.replace(old,new)
page.write_text(content,encoding='utf-8')
agents=PACKAGE/'AGENTS.md'
content=agents.read_text(encoding='utf-8')
if '## Local package assurance' not in content:
    content+='\n## Local package assurance\n\nThis is a locally generated, noncanonical reviewable draft. Codex is the sole\nactive provider; Claude and Grok were skipped under the owner waiver. The\nseparate no-tools self-audit is not independent external review.\n\nIndependent review, source/version verification, qualified legal profiles and\nexecutable conformance remain holds. No direct HTTP request was attempted under\nthe owner-reported sandbox restriction; no HTTP response status was measured.\nSee spec.yaml for full holds. Local package generation does not establish\nremote availability.\n\nControlled items remain at policy level. Local record functions never authorize\nor arrange acquisition, transfer, use or physical disposition. Keep holder and\nprecise location data restricted. No operational or evasion guidance is allowed.\n'
    agents.write_text(content,encoding='utf-8')

queue=HERE/'source-verification.csv'
with queue.open(encoding='utf-8',newline='') as f:
    reader=csv.DictReader(f); fields=reader.fieldnames; rows=list(reader)
for row in rows:
    row['live_status']='unverified'
    row['version_status']='unverified'
    row['claim_support_status']='selected-support-reviewed-by-codex'
    row['notes']='Direct HTTP not attempted; statuses unmeasured. See source-review.md for selected browser support and limitations. Qualified and independent review pending. '
    if row['source_id']=='SRC-001':
        row['notes']+='Official indexed excerpts only; full retrieval timed out.'
    elif row['source_id']=='SRC-004':
        row['notes']+='Official overview only; full guidance not read.'
    else:
        row['notes']+='Selected sections of browser-retrieved text reviewed; current version/applicability gate remains open.'
with queue.open('w',encoding='utf-8',newline='') as f:
    writer=csv.DictWriter(f,fieldnames=fields,lineterminator='\n'); writer.writeheader(); writer.writerows(rows)

result=read(HERE/'synthesis.result.json')
validation=read(HERE/'synthesis.validation.json')
adjudication=read(HERE/'adjudication.json')
publication=read(PACKAGE/'publication.json')
spec=json.loads((PACKAGE/'spec.yaml').read_text(encoding='utf-8').split('\n',1)[1])
assert validation['valid'] and not adjudication['critical_conflicts']
assert publication['model_id']=='WM-OBJ-013'
assert publication['review_state']=='reviewable-draft' and not publication['canonical_publishable']
assert publication['synthesis_sha256']==spec['publication']['synthesisSha256']==digest(HERE/'synthesis.result.json')
assert publication['statistics']==validation['counts']==spec['statistics']
assert spec['structure']==result['structure'] and spec['serviceLayers']==result['service_layers']
assert publication['publication_holds']==spec['researchAdjudication']['publicationHolds']==adjudication['publication_holds']
assert publication['providers']==['codex'] and set(publication['waived_providers'])=={'claude','grok'}
for name,expected in read(HERE/'audit-freeze.json')['sha256'].items():
    assert digest(HERE/name)==expected,name
expected=(ROOT/'research/runs/wm-pol-017/check_sources.py').read_text(encoding='utf-8').replace('WM-POL-017','WM-OBJ-013')
assert (HERE/'check_sources.py').read_text(encoding='utf-8')==expected
for file in PACKAGE.iterdir():
    text=file.read_text(encoding='utf-8')
    assert text.isascii(),file
    assert not re.search('[\u2010-\u2015\u2018-\u201f\u00ab\u00bb]',text),file

write('local-package.validation.json',dict(model_id='WM-OBJ-013',checked_at=datetime.now(timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ'),valid=True,critical_conflicts=0,counts=validation['counts'],synthesis_sha256=digest(HERE/'synthesis.result.json'),package_files={f.name:digest(f) for f in PACKAGE.iterdir()},checks=['Repository schema and semantic validation','Frozen evidence hashes intact','Adjudication plan schema valid','Publication identity, digest, counts, projected structure and service rules','Noncanonical reviewable state and visible holds','ASCII package punctuation','Coordinator checker equals example except model ID'],direct_http_attempted=False,measured_response_count=0,http_200_count=0))
(HERE/'HANDOFF.md').write_text('''# WM-OBJ-013 local publication handoff

Sequence 336 only is complete through local package generation on 2026-10-07
local time. Validation is valid with zero critical conflicts. Counts: 6 primary
sources from 4 organizations, 6 bundles, 12 layers, 12 findings, 36 questions,
12 artifacts and 6 proposed local functions.

Package: publications/wm-obj-013-controlled-item/ at version 0.1.0.
Files: spec.yaml, publication.json, AGENTS.md and index.html.
Research assurance: reviewable-draft, noncanonical. Local generation is not a
remote publication or deployment claim. See local-package.validation.json.

Claude and Grok were skipped with zero attempts under the owner override and
existing single-provider waiver. Codex researched selected official sources,
then froze the evidence for a separate no-tools local self-audit. Repository
adjudication helpers and plan schema were used without the provider-calling CLI.
Deterministic synthesis and validation passed. The supplement was an untrusted
lead and was not edited. There is no legacy alias to reconcile.

Holds: independent review; source body and current-version verification;
qualified jurisdiction/sector legal profiles; executable schemas, bindings and
conformance. Direct HTTP checks were not attempted because the owner reports
the sandbox block. There are zero measured responses, not six measured failures.
SRC-001 full-text retrieval timed out; official indexed excerpts were used.
SRC-004 is an official overview. Other selected browser text was reviewed.

Coordinator: run check_sources.py outside the sandbox, inspect content and
versions, and update source verification honestly. It matches the WM-POL-017
checker except for the model ID. HTTP 200 alone does not resolve claim support.
LOG-ROW.md contains the batch bookkeeping row. Shared queue, registry and
checkpoint integration remain the coordinator's responsibility.

Only this research folder and this publication folder were written. No Git
command, deployment, server operation or shared-file update was performed.
No next model was started. No blocking problem remains for local packaging.

Validation used the bundled Python interpreter and the existing read-only
jsonschema dependencies through PYTHONPATH:
R:/02_PROJECTS/02_Meta_Models_Platforms/Ver.cy/current/archives/codex-sessions/enterprise-vercy-apple-google-openai-2026-09-21/work/pydeps
PYTHONDONTWRITEBYTECODE=1 prevented dependency and shared-tool cache writes.
''',encoding='utf-8')
(HERE/'LOG-ROW.md').write_text('| 2026-10-07 | WM-OBJ-013 local publication | complete | Sequence 336 Controlled Item written to publications/wm-obj-013-controlled-item as a noncanonical reviewable draft. Codex source-grounded research, separate frozen no-tools self-audit, local adjudication and synthesis completed; validation valid, zero critical conflicts. 6 sources, 6 bundles, 12 layers, 12 findings, 36 questions, 12 artifacts and 6 proposed local functions. Claude and Grok skipped with zero attempts under the single-provider waiver. Physical item or bounded quantity identity, qualified control assertions, distinct owner/custodian/license-holder roles, custody gaps and continuing disposition obligations preserve external masters. Policy-level scope only. Independent-review, source/version, legal-profile and executable-conformance holds remain. Direct HTTP unattempted under owner-reported sandbox block; no response status measured; coordinator checker prepared. Shared bookkeeping deferred to the coordinator. |\n',encoding='utf-8')
for file in HERE.iterdir():
    if file.is_file():
        text=file.read_text(encoding='utf-8')
        assert text.isascii(),file
        assert not re.search('[\u2010-\u2015\u2018-\u201f\u00ab\u00bb]',text),file
print(json.dumps(dict(valid=True,critical_conflicts=0,counts=validation['counts'],package=str(PACKAGE))))
