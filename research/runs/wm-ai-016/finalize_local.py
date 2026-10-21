"""Normalize and verify this local package; never writes shared bookkeeping."""
import csv
import hashlib
import html
import json
import re
import sys
from datetime import datetime, timezone
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
PACKAGE = ROOT/'publications/wm-ai-016-agent-handoff-message'
sys.path.insert(0,str(ROOT/'tools'))
from validate_model_research import validate

def read(path):
    return json.loads(path.read_text(encoding='utf-8'))
def write(path,value):
    path.write_text(json.dumps(value,ensure_ascii=True,indent=2)+'\n',encoding='utf-8')
def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()

assert PACKAGE.resolve().parent == (ROOT/'publications').resolve()
for path in PACKAGE.iterdir():
    if not path.is_file():
        continue
    value=path.read_text(encoding='utf-8')
    for old,new in [('\u00b7','-'),('\u2026','...'),('\u2190','&lt;-'),('\u2013','-'),('\u2014','-'),('\u2018',"'"),('\u2019',"'"),('\u201c','"'),('\u201d','"')]:
        value=value.replace(old,new)
    path.write_text(value,encoding='utf-8')

agents=PACKAGE/'AGENTS.md'
text=agents.read_text(encoding='utf-8')
text+='''
## Local package assurance

This package was generated locally as a noncanonical reviewable draft. Its
publication lifecycle label does not establish live site availability. Codex
was the sole research provider. Claude and Grok were skipped under the existing
owner-authorized waiver; the separate no-tools self-audit is not independent
external review.

Holds: independent review; direct source and version verification; adopting
profile decisions; executable schemas, mappings and conformance. Direct HTTP
checks were not attempted under the owner-reported sandbox restriction, so no
response status or body hash was measured. The coordinator checker is prepared.

The local retention rule qualifies generic history-preservation guidance:
policy-authorized payload erasure is permitted after hold checks, with only
permitted minimal continuity evidence retained. External masters remain under
their own custodians. No message or acceptance record grants execution authority.

## Instance bootstrap bindings

- Specification URL: https://ver.cy/models/wm-ai-016-agent-handoff-message/spec.yaml
- Storage type URL: must be supplied by the adopting Dimension before instance use
- Interface URL: must be supplied by the adopting Dimension before instance use
- Processes URL: must be supplied by the adopting Dimension before instance use

The URLs above do not attest that a remote deployment was performed or checked.
'''
agents.write_text(text,encoding='utf-8')
page=PACKAGE/'index.html'
text=page.read_text(encoding='utf-8')
text=text.replace('<strong>Published.</strong>','<strong>Local publication package.</strong> Remote availability was not checked.')
page.write_text(text,encoding='utf-8')

queue=HERE/'source-verification.csv'
with queue.open(encoding='utf-8',newline='') as handle:
    reader=csv.DictReader(handle)
    fields=reader.fieldnames
    rows=list(reader)
for row in rows:
    row.update(live_status='unverified',version_status='unverified',claim_support_status='selected-sections-reviewed-by-codex',notes='Selected primary web-service content reviewed, not independently. Direct HTTP not attempted under owner-reported sandbox restriction; statuses unmeasured. See source-review.md. Coordinator must check redirects, current versions, errata and claim support.')
with queue.open('w',encoding='utf-8',newline='') as handle:
    writer=csv.DictWriter(handle,fieldnames=fields,lineterminator='\n')
    writer.writeheader()
    writer.writerows(rows)

result=read(HERE/'synthesis.result.json')
report=validate(result,'WM-AI-016')
assert report['valid'],report
assert read(HERE/'synthesis.validation.json')==report
adjudication=read(HERE/'adjudication.json')
manifest=read(PACKAGE/'publication.json')
spec=json.loads((PACKAGE/'spec.yaml').read_text(encoding='utf-8').split('\n',1)[1])
assert not adjudication['critical_conflicts'] and adjudication['reviewable']
assert manifest['review_state']=='reviewable-draft' and not manifest['canonical_publishable']
assert manifest['statistics']==report['counts']==spec['statistics']
assert manifest['synthesis_sha256']==spec['publication']['synthesisSha256']==digest(HERE/'synthesis.result.json')
for r,s in [('model','model'),('structure','structure'),('sources','sources'),('functions','functions'),('composition','composition'),('coverage','coverage'),('service_layers','serviceLayers')]:
    assert result[r]==spec[s],r
assert manifest['providers']==['codex'] and set(manifest['waived_providers'])=={'claude','grok'}
assert manifest['publication_holds']==spec['researchAdjudication']['publicationHolds']==adjudication['publication_holds']
page_text=page.read_text(encoding='utf-8')
for hold in manifest['publication_holds']:
    assert html.escape(hold) in page_text
freeze=read(HERE/'audit-freeze.json')
for name,sha in freeze['sha256'].items():
    assert digest(HERE/name)==sha,name
audit=read(HERE/'adjudication-run.manifest.json')
assert audit['output_sha256']==digest(HERE/'synthesis-plan.json')
assert audit['audit_memo_sha256']==digest(HERE/'no-tools-audit.md')
expected=(ROOT/'research/runs/wm-pol-017/check_sources.py').read_text(encoding='utf-8').replace('WM-POL-017','WM-AI-016')
assert (HERE/'check_sources.py').read_text(encoding='utf-8')==expected
for path in PACKAGE.iterdir():
    if path.is_file():
        value=path.read_text(encoding='utf-8')
        assert value.isascii(),path
        assert not re.search('[\u2010-\u2015\u2018-\u201f\u00ab\u00bb]',value),path

validation=dict(model_id='WM-AI-016',sequence=159,checked_at=datetime.now(timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ'),valid=True,critical_conflicts=0,counts=report['counts'],review_state='reviewable-draft',canonical_publishable=False,synthesis_sha256=digest(HERE/'synthesis.result.json'),package_files={p.name:digest(p) for p in PACKAGE.iterdir() if p.is_file()},checks=['Repository schema and semantic validation','Frozen audit input hashes and plan/memo digests','Publication identity, counts and synthesis digest','All projected research structures match synthesis','Holds visible in manifest, spec and human page; summarized in bootstrap','ASCII punctuation in generated package','Coordinator checker matches example except model identifier'],http_attempt_count=0,http_200_count=0,http_status_measured=False,shared_bookkeeping='Reserved for coordinator; not modified by this run')
write(HERE/'local-package.validation.json',validation)
(HERE/'HANDOFF.md').write_text('''# WM-AI-016 local publication handoff

Exactly sequence 159, Agent Handoff Message, completed through local package
generation. Validation is valid with zero critical conflicts: 8 sources,
6 bundles, 12 layers, 12 findings, 48 questions, 12 artifacts and 6 proposed
local functions. See local-package.validation.json for package hashes and gates.

Package: publications/wm-ai-016-agent-handoff-message/.
Contains spec.yaml, publication.json, AGENTS.md and index.html.
Research assurance: reviewable-draft, noncanonical. The generated publication
lifecycle is a local package label, not evidence of remote availability.

Claude and Grok were skipped with zero attempts under the existing waiver.
Codex performed source-grounded research followed by a separate frozen no-tools
self-audit. The audit used no tools or new facts during semantic assessment;
serialization and repository schema checks followed it. This is not independent
external review. No legacy alias/specification, matching supplement or relation
ledger row was present. The registry run parent is reconciled as a reference.

Holds remain: independent external review; source/version/errata checks;
adopting profiles for acceptance, authority, privacy and retention; executable
instance schemas, mappings and adversarial conformance fixtures.

Selected content from eight primary documents was reviewed via the web service.
Direct HTTP checks were not attempted under the owner-reported sandbox block:
no measured status, response hash or HTTP 200. Run check_sources.py outside the
sandbox, then complete claim/version review. The checker is copied from
WM-POL-017 with only the model identifier changed. HTTP 200 alone is insufficient.

All writes were confined to this run and its publication folder. Shared state,
log, status, registry and supplements are reserved for the coordinator. No git
command, deployment, server access or external-provider pass was performed.
LOG-ROW.md contains the standalone coordinator row. Stop after this model.

Validation used the bundled Python interpreter with -B and the same read-only
jsonschema dependency copy as WM-POL-017 through PYTHONPATH:
R:/02_PROJECTS/02_Meta_Models_Platforms/Ver.cy/current/archives/codex-sessions/enterprise-vercy-apple-google-openai-2026-09-21/work/pydeps
No dependency was installed and no repository tool was modified.
''',encoding='utf-8')
(HERE/'LOG-ROW.md').write_text('| 2026-10-21 | WM-AI-016 local publication | complete | Sequence 159 Agent Handoff Message packaged in publications/wm-ai-016-agent-handoff-message/ as a noncanonical reviewable draft. Codex source-grounded research, separate frozen no-tools self-audit, adjudication and synthesis completed; validation valid, zero critical conflicts. 8 sources, 6 bundles, 12 layers, 12 findings, 48 questions, 12 artifacts and 6 proposed local functions. Claude and Grok skipped with zero attempts under the owner-authorized waiver. Message identity, recipient disposition and external run/mandate authority remain distinct. Selected web evidence reviewed; direct HTTP unattempted under owner-reported sandbox block, statuses unmeasured, coordinator checker supplied. Independent-review, source/version, adopting-profile and executable-conformance holds remain. Shared bookkeeping reserved for coordinator; stopped after this model. |\n',encoding='utf-8')
print(json.dumps(validation,indent=2))
