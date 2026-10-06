"""Verify and hand off only this model's local publication package."""
import csv
import hashlib
import json
import re
from datetime import datetime, timezone
from pathlib import Path

HERE=Path(__file__).resolve().parent
ROOT=HERE.parents[2]
PACKAGE=ROOT/'publications/wm-flw-014-network-flow-telemetry-stream'
NOW=datetime.now(timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ')

def read(path):
    return json.loads(path.read_text(encoding='utf-8'))

def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()

def write(path,value):
    path.write_text(json.dumps(value,ensure_ascii=True,indent=2)+'\n',encoding='utf-8')

# Normalize punctuation emitted by the unchanged repository page generator.
page=PACKAGE/'index.html'
content=page.read_text(encoding='utf-8')
for old,new in [('\u00b7','-'),('\u2026','...'),('\u2190','&lt;-'),('\u2013','-'),('\u2014','-'),('\u2018',"'"),('\u2019',"'"),('\u201c','"'),('\u201d','"')]:
    content=content.replace(old,new)
page.write_text(content,encoding='utf-8')
agents=PACKAGE/'AGENTS.md'
text=agents.read_text(encoding='utf-8')
if '## Local package assurance' not in text:
    text+='\n## Local package assurance\n\nThis is a locally generated noncanonical reviewable draft. Codex is the sole\nactive provider. Claude and Grok were skipped with zero attempts under the\nowner-authorized waiver. A separate local no-tools self-audit is not independent\nexternal review.\n\nIndependent review, source/version verification, qualified adoption profiles\nand executable conformance remain holds. Eight primary documents were accessed\nthrough browser retrieval for selected-section review. Direct HTTP checks were\nnot attempted under the owner-reported sandbox block; no status was measured.\nThe coordinator checker and detailed source-review record are in the run folder.\n\nUse distinct physical and packet profiles. Never equate export loss with zero\nflow, timestamp equality with record identity, or a local continuity decision\nwith permission to rewrite external sensor or network identities. Proposed\nfunctions operate only on local records; intervention authority stays external.\n\nPublication status describes the generated distribution, not verified remote\navailability. See spec.yaml for every publication hold.\n'
    agents.write_text(text,encoding='utf-8')

queue=HERE/'source-verification.csv'
with queue.open(encoding='utf-8',newline='') as f:
    reader=csv.DictReader(f); fields=reader.fieldnames; rows=list(reader)
for row in rows:
    row['live_status']='unverified'
    row['version_status']='unverified'
    row['claim_support_status']='reviewed-partial'
    row['notes']='Selected official sections reviewed by Codex via browser retrieval; see source-review.md. Direct HTTP unattempted; status unmeasured. Latest applicable version, errata and independent verification remain open.'
with queue.open('w',encoding='utf-8',newline='') as f:
    writer=csv.DictWriter(f,fieldnames=fields,lineterminator='\n'); writer.writeheader(); writer.writerows(rows)

result=read(HERE/'synthesis.result.json')
validation=read(HERE/'synthesis.validation.json')
adjudication=read(HERE/'adjudication.json')
manifest=read(PACKAGE/'publication.json')
spec=json.loads((PACKAGE/'spec.yaml').read_text(encoding='utf-8').split('\n',1)[1])
freeze=read(HERE/'audit-freeze.json')
audit=read(HERE/'adjudication-run.manifest.json')
assert validation['valid'] and not adjudication['critical_conflicts']
assert manifest['model_id']==spec['metaModel']['id']=='WM-FLW-014'
assert manifest['synthesis_sha256']==spec['publication']['synthesisSha256']==digest(HERE/'synthesis.result.json')
assert manifest['review_state']=='reviewable-draft' and not manifest['canonical_publishable']
assert spec['structure']==result['structure'] and spec['serviceLayers']==result['service_layers']
assert spec['functions']==result['functions'] and spec['sources']==result['sources']
assert spec['composition']==result['composition']
assert manifest['statistics']==validation['counts']==spec['statistics']
assert manifest['providers']==['codex'] and manifest['waived_providers']==['claude','grok']
assert manifest['publication_holds']==spec['researchAdjudication']['publicationHolds']==adjudication['publication_holds']
assert audit['output_sha256']==digest(HERE/'synthesis-plan.json')
assert audit['audit_memo_sha256']==digest(HERE/'no-tools-audit.md')
for name,expected in freeze['sha256'].items():
    assert digest(HERE/name)==expected, name
assert (HERE/'check_sources.py').read_text(encoding='utf-8')==(ROOT/'research/runs/wm-pol-017/check_sources.py').read_text(encoding='utf-8').replace('WM-POL-017','WM-FLW-014')
assert len(rows)==8 and all(row['live_status']=='unverified' for row in rows)
assert read(HERE/'source-http-checks.json')['attempt_count']==0
assert not read(HERE/'source-http-checks.json')['http_status_measured']
for path in PACKAGE.iterdir():
    if path.is_file():
        value=path.read_text(encoding='utf-8')
        assert value.isascii(),path
        assert not re.search('[\u2010-\u2015\u2018-\u201f\u00ab\u00bb]',value),path

report=dict(model_id='WM-FLW-014',checked_at=NOW,valid=True,critical_conflicts=0,counts=validation['counts'],synthesis_sha256=digest(HERE/'synthesis.result.json'),package_files={path.name:digest(path) for path in PACKAGE.iterdir() if path.is_file()},checks=['Repository research schema and semantic validation','Frozen evidence and local audit output digests','Publication identity, counts and synthesis digest','Projected structure, functions, sources, composition and service rules equal synthesis','Reviewable state, waiver, noncanonical flag and visible holds','Generated package ASCII punctuation','Coordinator checker matches reference except model ID','Source queue retains unverified HTTP and version gates'],http_attempt_count=0,http_status_measured=False,scope='Only this run and its publication package are written by local scripts')
write(HERE/'local-package.validation.json',report)

(HERE/'HANDOFF.md').write_text('''# WM-FLW-014 local publication handoff

Sequence 306 is complete through local package generation. Validation is valid
with zero critical conflicts: 8 sources, 6 bundles, 12 layers, 12 findings,
36 questions, 12 artifacts and 6 proposed local functions.

Package: `publications/wm-flw-014-network-flow-telemetry-stream/`.
Review state: `reviewable-draft`, noncanonical. Required spec.yaml,
publication.json and AGENTS.md plus index.html are present. See
local-package.validation.json for digest and projection checks.

The persistent telemetry entity has distinct physical-measurement and
packet-flow profiles. Network topology, sensors, physical balance, consumption
and actuation remain externally mastered. Repeated timestamps, template scope,
counter discontinuities, irregular acquisition and derived corrections remain
explicit. The registry has no legacy_alias. The supplement is reconciled as
an untrusted lead in source-review.md and was not modified.

Claude and Grok were skipped with zero attempts under the existing waiver.
Codex source-grounded research, a separate frozen no-tools self-audit, schema-
checked local adjudication and repository synthesis are recorded. Four
substantive hold categories remain: independent external review, source/version
verification, qualified adoption profiles and executable conformance. The
synthesis tool adds a second explicit waiver reminder to the hold list.

Eight primary documents were available through browser retrieval for selected
section review. Direct HTTP requests were not attempted under the owner-reported
sandbox restriction: no statuses measured, no failed-request claim. Run
`check_sources.py` outside the sandbox; it is identical to the wm-pol-017 checker
except for the model ID. Its results alone do not close version or claim review.
The source-verification.csv queue preserves these pending gates.

Only this run and its publication folder were written. Shared bookkeeping and
batch integration are left to the coordinator. LOG-ROW.md contains the requested
single Markdown row. No Git command, deployment, server, Bitrix or SSH action
was performed. No other model was processed.

Validation used the bundled Python interpreter with the existing read-only
jsonschema directory via PYTHONPATH:
`R:/02_PROJECTS/02_Meta_Models_Platforms/Ver.cy/current/archives/codex-sessions/enterprise-vercy-apple-google-openai-2026-09-21/work/pydeps`.
Repository tools were not modified and no dependency was installed.
''',encoding='utf-8')
(HERE/'LOG-ROW.md').write_text('| 2026-10-06 | WM-FLW-014 local publication | complete | Sequence 306 Network Flow / Telemetry Stream written to publications/wm-flw-014-network-flow-telemetry-stream as a noncanonical reviewable draft. Codex source-grounded research, separate frozen no-tools self-audit, local adjudication and synthesis completed; validation valid, zero critical conflicts. 8 primary sources, 6 bundles, 12 layers, 12 findings, 36 questions, 12 artifacts and 6 proposed local functions. Claude and Grok skipped with zero attempts under the single-provider waiver. Persistent telemetry identity with distinct physical and packet profiles preserves network, sensor, observation and consumption masters; timing, selection, counter discontinuity, template scope and derivation qualifiers remain explicit. Independent-review, source/version, adoption-profile and executable-conformance holds remain. Direct HTTP unattempted under the owner-reported sandbox restriction; no status measured, coordinator checker prepared. Shared bookkeeping deferred to the coordinator. |\n',encoding='utf-8')
for path in HERE.iterdir():
    if path.is_file():
        assert path.read_text(encoding='utf-8').isascii(),path
print(json.dumps(dict(valid=True,critical_conflicts=0,counts=validation['counts'],folder=str(PACKAGE),review_state=manifest['review_state']),indent=2))
