"""Verify and document this local package; never write shared bookkeeping."""
import csv
import hashlib
import json
import re
from datetime import datetime, timezone
from pathlib import Path

HERE=Path(__file__).resolve().parent
ROOT=HERE.parents[2]
PACKAGE=ROOT/'publications/wm-med-006-3d-asset-scene'
def read(path): return json.loads(path.read_text(encoding='utf-8'))
def digest(path): return hashlib.sha256(path.read_bytes()).hexdigest()
def write(path,data): path.write_text(json.dumps(data,ensure_ascii=True,indent=2)+'\n',encoding='utf-8')

# Repository publisher uses decorative punctuation; normalize generated display text.
page=PACKAGE/'index.html'
text=page.read_text(encoding='utf-8')
for old,new in [('\u00b7','-'),('\u2026','...'),('\u2190','&lt;-'),('\u2013','-'),('\u2014','-'),('\u2018',"'"),('\u2019',"'"),('\u201c','"'),('\u201d','"')]:
    text=text.replace(old,new)
page.write_text(text,encoding='utf-8')
agents=PACKAGE/'AGENTS.md'
text=agents.read_text(encoding='utf-8')
adjudication=read(HERE/'adjudication.json')
if '## Local package assurance' not in text:
    text+='\n## Local package assurance\n\nLocal package generation only. This is a noncanonical reviewable draft.\nCodex is the sole active provider. Claude and Grok were skipped with zero\nattempts under the owner-authorized waiver. The separate no-tools audit was\na local Codex self-audit, not independent external review.\n\n'
    text+='\n'.join('- '+hold for hold in adjudication['publication_holds'])+'\n'
    text+='\nUse the asset custodian, descriptor steward and clearance reviewer roles.\nA source organization is not the adopting owner. Authored behavior and policy\nreferences do not authorize rendering, execution, external loading or release.\n'
    agents.write_text(text,encoding='utf-8')

queue=HERE/'source-verification.csv'
with queue.open(encoding='utf-8',newline='') as handle:
    reader=csv.DictReader(handle); fields=reader.fieldnames; rows=list(reader)
for row in rows:
    row['live_status']='unverified'
    row['version_status']='unverified'
    row['claim_support_status']='selected-claims-reviewed-by-codex'
    row['notes']='Selected first-party browser content read; see source-review.md. Direct HTTP not attempted under owner-reported sandbox restriction; no status or body hash measured. Exact source snapshot and full version assurance remain open.'
with queue.open('w',encoding='utf-8',newline='') as handle:
    writer=csv.DictWriter(handle,fieldnames=fields,lineterminator='\n'); writer.writeheader(); writer.writerows(rows)

result=read(HERE/'synthesis.result.json')
validation=read(HERE/'synthesis.validation.json')
publication=read(PACKAGE/'publication.json')
spec=json.loads((PACKAGE/'spec.yaml').read_text(encoding='utf-8').split('\n',1)[1])
manifest=read(HERE/'adjudication-run.manifest.json')
freeze=read(HERE/'audit-freeze.json')
assert validation['valid'] and not adjudication['critical_conflicts']
assert publication['model_id']==spec['metaModel']['id']=='WM-MED-006'
assert publication['review_state']=='reviewable-draft' and not publication['canonical_publishable']
assert publication['synthesis_sha256']==spec['publication']['synthesisSha256']==digest(HERE/'synthesis.result.json')
assert publication['statistics']==spec['statistics']==validation['counts']
for a,b in [('structure','structure'),('functions','functions'),('composition','composition'),('serviceLayers','service_layers'),('sources','sources')]:
    assert spec[a]==result[b],a
assert publication['publication_holds']==spec['researchAdjudication']['publicationHolds']
assert publication['providers']==['codex'] and set(publication['waived_providers'])=={'claude','grok'}
for name,expected in freeze['sha256'].items(): assert digest(HERE/name)==expected,name
assert manifest['output_sha256']==digest(HERE/'synthesis-plan.json')
assert manifest['audit_memo_sha256']==digest(HERE/'no-tools-audit.md')
assert not manifest['independent_external_review']
expected_checker=(ROOT/'research/runs/wm-pol-017/check_sources.py').read_text(encoding='utf-8').replace('WM-POL-017','WM-MED-006')
assert (HERE/'check_sources.py').read_text(encoding='utf-8')==expected_checker
for file in PACKAGE.iterdir():
    content=file.read_text(encoding='utf-8')
    assert content.isascii(),file
    assert not re.search('[\u2010-\u2015\u2018-\u201f\u00ab\u00bb]',content),file

report=dict(model_id='WM-MED-006',sequence=325,checked_at=datetime.now(timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ'),valid=True,critical_conflicts=0,counts=validation['counts'],synthesis_sha256=digest(HERE/'synthesis.result.json'),package_files={file.name:digest(file) for file in PACKAGE.iterdir()},checks=['Repository schema and semantic validation','Frozen evidence and audit-plan digests','Publication identity, synthesis digest, counts and projected content','Single-provider waiver, reviewable state and visible holds','Package ASCII punctuation','Coordinator HTTP checker matches reference implementation except model ID'],direct_http_attempts=0,direct_http_status='unmeasured',shared_bookkeeping='Deferred to coordinator under owner override')
write(HERE/'local-package.validation.json',report)

(HERE/'HANDOFF.md').write_text('''# WM-MED-006 local publication handoff

Sequence 325 is complete through local publication package generation only.
Validation: valid. Critical conflicts: 0. Counts: 8 sources, 6 bundles,
12 layers, 18 findings, 54 questions, 18 artifacts and 6 proposed local functions.

Package: `publications/wm-med-006-3d-asset-scene/`.
State: `reviewable-draft`, noncanonical. See `local-package.validation.json`.
The package contains `spec.yaml`, `publication.json`, `AGENTS.md` and `index.html`.

Claude and Grok were skipped with zero attempts under the explicit owner
override and existing single-provider waiver. Codex performed source-grounded
research followed by a separate frozen no-tools self-audit. The local plan was
validated using PLAN_SCHEMA from tools/adjudicate_model_research.py; its
Claude-launching CLI was not invoked. Repository comparison, validation,
synthesis, source-queue and publication tools completed successfully.

The registry has no legacy_alias or existing_spec_ref. The unreviewed supplement
was read and reconciled as a lead, not edited or treated as evidence. The parent
WM-MED-002 binding remains proposed and requires a version-pinned adoption
profile. Shared assets retain separate master identity and lifecycle.

Open holds: independent external review; direct source/version verification;
parent, consumer and legal/policy adoption profiles; nested schemas, fixtures,
security checks and executable conformance. The synthesis adds the repository's
standard waiver hold, so five hold strings cover these four categories.

Eight admitted source URLs returned readable browser content for selected
claims. Direct HTTP was not attempted under the owner-reported sandbox block.
No HTTP status, redirect chain or response-body hash was measured locally.
The coordinator can run `check_sources.py` outside the sandbox. Its implementation
matches WM-POL-017 with only the model ID substituted. Do not interpret zero
observed HTTP successes as source failure or verified availability. The frozen
audit captures the pre-check state; a later coordinator report is new evidence.

Validation used the bundled interpreter:
`C:/Users/archi/.cache/codex-runtimes/codex-primary-runtime/dependencies/python/python.exe`
with PYTHONDONTWRITEBYTECODE=1 and the same read-only dependency path used by
WM-POL-017 in PYTHONPATH:
`R:/02_PROJECTS/02_Meta_Models_Platforms/Ver.cy/current/archives/codex-sessions/enterprise-vercy-apple-google-openai-2026-09-21/work/pydeps`.
No dependency installation or repository tool modification was needed.

Only this run and publication folder were written. Shared state, log, status,
registry and supplement were not updated. No Git command, deployment, server,
SSH or external-provider operation was run. `LOG-ROW.md` is ready for coordinator
bookkeeping. No blocking problem remains for the local reviewable package.
''',encoding='utf-8')
(HERE/'LOG-ROW.md').write_text('| 2026-10-07 | WM-MED-006 local publication | complete | Sequence 325 3D Asset / Scene written to publications/wm-med-006-3d-asset-scene as a noncanonical reviewable draft. Codex source-grounded research, separate frozen no-tools self-audit, local adjudication and synthesis completed; validation valid, zero critical conflicts. 8 sources, 6 bundles, 12 layers, 18 findings, 54 questions, 18 artifacts and 6 proposed local functions. Claude and Grok skipped with zero attempts under the single-provider waiver. Asset, revision and scene occurrence identities remain distinct; authored content, component rights and scoped validation evidence preserve external media and runtime masters. Independent-review, source/version, adoption-profile and executable-conformance holds remain. Direct HTTP not attempted under owner-reported sandbox restriction; no status measured, coordinator checker prepared. Shared bookkeeping deferred to coordinator. |\n',encoding='utf-8')
print(json.dumps(dict(valid=True,critical_conflicts=0,counts=validation['counts'],publication=str(PACKAGE),holds=len(publication['publication_holds'])),indent=2))
