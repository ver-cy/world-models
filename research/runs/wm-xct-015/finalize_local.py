"""Finalize and verify only this model run and its local publication package."""
import csv
import hashlib
import json
import re
import sys
from datetime import datetime, timezone
from pathlib import Path

HERE=Path(__file__).resolve().parent
ROOT=HERE.parents[2]
PACKAGE=ROOT/'publications/wm-xct-015-event-register'
sys.path.insert(0,str(ROOT/'tools'))
from validate_model_research import validate

def read(path):
    return json.loads(path.read_text(encoding='utf-8'))
def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()
def write(path,value):
    path.write_text(json.dumps(value,ensure_ascii=True,indent=2)+'\n',encoding='utf-8')

assert PACKAGE.resolve().parent== (ROOT/'publications').resolve()
assert PACKAGE.name=='wm-xct-015-event-register'
result=read(HERE/'synthesis.result.json')
validation=validate(result,'WM-XCT-015')
adjudication=read(HERE/'adjudication.json')
assert validation['valid'] and not adjudication['critical_conflicts']
manifest=read(PACKAGE/'publication.json')
spec=json.loads((PACKAGE/'spec.yaml').read_text(encoding='utf-8').split('\n',1)[1])
assert manifest['synthesis_sha256']==spec['publication']['synthesisSha256']==digest(HERE/'synthesis.result.json')
assert manifest['review_state']=='reviewable-draft' and not manifest['canonical_publishable']
assert spec['model']['entry_kind']=='pattern'
for package_key,result_key in [('model','model'),('structure','structure'),('sources','sources'),('composition','composition'),('functions','functions'),('serviceLayers','service_layers'),('coverage','coverage')]:
    assert spec[package_key]==result[result_key],package_key
assert manifest['statistics']==spec['statistics']==validation['counts']
assert manifest['publication_holds']==spec['researchAdjudication']['publicationHolds']==adjudication['publication_holds']
assert manifest['providers']==['codex'] and manifest['waived_providers']==['claude','grok']

page=PACKAGE/'index.html'
content=page.read_text(encoding='utf-8')
for old,new in [('\u00b7','-'),('\u2026','...'),('\u2190','&lt;-'),('\u2013','-'),('\u2014','-'),('\u2018',"'"),('\u2019',"'"),('\u201c','"'),('\u201d','"')]:
    content=content.replace(old,new)
page.write_text(content,encoding='utf-8')
for hold in manifest['publication_holds']:
    import html
    assert html.escape(hold) in content

agents=PACKAGE/'AGENTS.md'
content=agents.read_text(encoding='utf-8')
content=content.replace('Preserve\n   immutable history and resolvable references.','Preserve\n   continuity evidence and resolvable references subject to lawful retention and\n   disposition; never silently rewrite retained history.')
if '## Local package assurance' not in content:
    content+='''
## Local package assurance

This is a locally generated reviewable draft. No remote availability is
established. Codex is the sole active provider; Claude and Grok were skipped
under the owner-authorized waiver. The separate local no-tools self-audit is
not independent external review.

Independent review, source/version verification, tested operational bindings
and qualified retention/privacy profiles remain holds. Direct HTTP checks were
not attempted under the stated sandbox restriction. No source HTTP status or
response hash was measured. See spec.yaml for all publication holds.

Candidate fields apply to their relevant record kinds. Conditional nested
schemas and handling of non-applicable proof records must be supplied by an
adopting profile. All six operations are proposed and unimplemented. Retention
and approved disposition qualify history-preservation requirements; neither
immutable personal data nor perpetual residual digests are required here.

## Adoption bootstrap fields

- Specification URL: https://ver.cy/models/wm-xct-015-event-register/spec.yaml
- Storage type URL: Unbound; the adopting Dimension must provide a tested binding URL.
- Interface URL: https://ver.cy/models/wm-xct-015-event-register/#template-builder
- Processes URL: https://ver.cy/processes/

The URLs above are package metadata and do not assert deployment. Name and Type
are declared at the start of this file. Operational storage and interface
availability remain adoption responsibilities.
'''
agents.write_text(content,encoding='utf-8')

queue=HERE/'source-verification.csv'
with queue.open(encoding='utf-8',newline='') as handle:
    reader=csv.DictReader(handle); fields=reader.fieldnames; rows=list(reader)
assert len(rows)==8
for row in rows:
    row['live_status']='unverified-direct-http'
    row['version_status']='unverified-current-version'
    row['claim_support_status']='selected-sections-reviewed-by-codex'
    row['notes']='Browser-mediated document available; selected sections reviewed, not independently. No direct HTTP attempt, status or body hash. Displayed version and scope limits are in source-review.md. Coordinator check_sources.py remains pending.'
with queue.open('w',encoding='utf-8',newline='') as handle:
    writer=csv.DictWriter(handle,fieldnames=fields,lineterminator='\n');writer.writeheader();writer.writerows(rows)

freeze=read(HERE/'audit-freeze.json')
for name,expected in freeze['sha256'].items():
    assert digest(HERE/name)==expected,name
audit=read(HERE/'adjudication-run.manifest.json')
assert audit['output_sha256']==digest(HERE/'synthesis-plan.json')
assert audit['audit_memo_sha256']==digest(HERE/'no-tools-audit.md')
assert (HERE/'check_sources.py').read_bytes()==(ROOT/'research/runs/wm-pol-017/check_sources.py').read_bytes().replace(b'WM-POL-017',b'WM-XCT-015')
for folder in (HERE,PACKAGE):
    for path in folder.iterdir():
        if path.is_file():
            text=path.read_text(encoding='utf-8')
            assert text.isascii(),f'Non-ASCII content: {path.name}'
            assert not re.search('[\u2010-\u2015\u2018-\u201f\u00ab\u00bb]',text),path.name

write(HERE/'local-package.validation.json',dict(model_id='WM-XCT-015',sequence=224,checked_at=datetime.now(timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ'),valid=True,critical_conflicts=0,counts=validation['counts'],review_state=manifest['review_state'],canonical_publishable=False,synthesis_sha256=digest(HERE/'synthesis.result.json'),package_files={p.name:digest(p) for p in PACKAGE.iterdir() if p.is_file()},checks=['Repository schema and semantic validation','Frozen evidence and local no-tools plan digests','Model identity, pattern boundary and package projections','Statistics and synthesis digest','Noncanonical review state, provider waiver and visible holds','ASCII punctuation in run and package','Example source checker equivalence except model ID'],source_http=dict(attempted_count=0,http_200_count=0,status='unmeasured; coordinator execution pending')))

handoff='''# WM-XCT-015 local publication handoff

Sequence 224 only is complete through local package generation on 2026-10-06.
Validation is valid with zero critical conflicts: 8 sources, 6 bundles,
12 layers, 18 findings, 54 questions, 18 artifacts and 6 proposed functions.

Package: publications/wm-xct-015-event-register/
Version: 1.0.0-reviewable. Research assurance: reviewable-draft, noncanonical.
The package contains spec.yaml, publication.json, AGENTS.md and index.html.
See local-package.validation.json for package hashes and gate evidence.

Claude and Grok were skipped with zero attempts under the owner override and
single-provider waiver. Codex completed source-grounded research and a separate
frozen-evidence no-tools self-audit. This is not independent external review.
The repository adjudication helpers and PLAN_SCHEMA were used locally; its
external-provider CLI was not invoked. The deterministic comparison, synthesis,
validation and publication tools completed successfully.

Legacy R3 and its unreviewed supplement were reconciled as leads. Pattern kind
is retained. Event identity, admission identity and positions are distinct;
order, completeness, proof assurance, replay and residual retention are bounded.

Holds remain: independent review; source/version and claim verification;
tested runtime, schema, neighbor and cryptographic bindings; and qualified
retention/privacy/legal and licensing profiles. The generated fifth hold
repeats the mandatory provider waiver. No current-law or conformance claim is
made.

Eight primary documents were accessible through browser-mediated retrieval and
selected sections were reviewed. Direct HTTP checks were not attempted because
the owner states that they are blocked in this sandbox. There are zero measured
HTTP 200 responses, not eight observed HTTP failures. check_sources.py is the
WM-POL-017 implementation with only the model ID changed. The coordinator can
run it outside the sandbox and resume source-verification.csv. HTTP success
alone cannot close substantive source or version review.

All writes were confined to this run and this publication folder. Shared state,
queue status, stream log, registry and supplements were not edited. LOG-ROW.md
contains the row for coordinator integration. No repository commands, external
provider passes, server operations or deployment were performed. The package
manifest lifecycle label describes a local distribution, not a live release.

Validation used the bundled Python interpreter with PYTHONDONTWRITEBYTECODE=1
and the existing read-only dependency copy via PYTHONPATH:
R:/02_PROJECTS/02_Meta_Models_Platforms/Ver.cy/current/archives/codex-sessions/enterprise-vercy-apple-google-openai-2026-09-21/work/pydeps
No dependency was installed and no repository tool was modified.

Stop here. Shared integration and any later review belong to the coordinator.
'''
(HERE/'HANDOFF.md').write_text(handoff,encoding='utf-8')
row='| 2026-10-06 | WM-XCT-015 local publication | complete | Sequence 224 Event Register written to publications/wm-xct-015-event-register as a noncanonical reviewable draft. Codex source-grounded research and separate frozen no-tools self-audit completed; validation valid, zero critical conflicts. 8 sources, 6 bundles, 12 layers, 18 findings, 54 questions, 18 artifacts and 6 proposed functions. Claude and Grok skipped under the owner-authorized waiver. Legacy R3 reconciled; scoped order, distinct event/admission identity, qualified proof assurance and controlled retention retained. Browser-mediated selected source sections reviewed; direct HTTP checks not attempted under sandbox restriction, coordinator checker prepared. Independent-review, source/version, operational-conformance and retention/privacy-profile holds remain. Shared integration left to coordinator. |\n'
(HERE/'LOG-ROW.md').write_text(row,encoding='utf-8')
assert handoff.isascii() and row.isascii()
print(json.dumps(dict(valid=True,critical_conflicts=0,counts=validation['counts'],publication=str(PACKAGE),holds=len(manifest['publication_holds']))))
