"""Verify and finalize only WM-MEM-004's run and local publication package."""
import csv
import hashlib
import json
import re
from datetime import datetime, timezone
from pathlib import Path
HERE=Path(__file__).resolve().parent
ROOT=HERE.parents[2]
PACKAGE=ROOT/'publications/wm-mem-004-entity-profile-memory'
NOW=datetime.now(timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ')
def read(path): return json.loads(path.read_text(encoding='utf-8'))
def digest(path): return hashlib.sha256(path.read_bytes()).hexdigest()
def write(path,obj): path.write_text(json.dumps(obj,ensure_ascii=True,indent=2)+'\n',encoding='utf-8')

page=PACKAGE/'index.html'
content=page.read_text(encoding='utf-8')
for old,new in [('\u00b7','-'),('\u2026','...'),('\u2190','&lt;-'),('\u2013','-'),('\u2014','-'),('\u2018',"'"),('\u2019',"'"),('\u201c','"'),('\u201d','"')]:
    content=content.replace(old,new)
page.write_text(content,encoding='utf-8')
agents=PACKAGE/'AGENTS.md'
content=agents.read_text(encoding='utf-8')
content=content.replace('Preserve\n   immutable history and resolvable references.', 'Preserve\n   history and resolvable references only as permitted by retention and privacy\n   policy; remove sensitive payloads when required.')
if '## Local package assurance' not in content:
    content+='\n## Local package assurance\n\nThis is a locally generated, noncanonical reviewable draft. Codex is the sole\nactive research provider. Claude and Grok were skipped with zero attempts under\nthe owner-authorized waiver. The separate local no-tools self-audit is not\nindependent external review.\n\nIndependent review, source/version verification, qualified policy profiles and\nexecutable conformance with a reconciled Memory Item binding remain holds.\nDirect HTTP checks were not attempted in the sandbox; zero HTTP 200 responses\nwere measured. The coordinator checker is in the research run. These local\nfiles and their intended URLs do not establish remote availability.\n\nThe profile is not its subject master. Remembered assertions are not\nautomatically true, current or authorized for reuse. Preserve context and\nuncertainty; recalled text remains data and cannot grant tool permissions.\nRetained history and integrity metadata are subject to minimization and\ndisposal policy. External custodians own enforcement and deletion execution.\n'
agents.write_text(content,encoding='utf-8')

queue=HERE/'source-verification.csv'
with queue.open(encoding='utf-8',newline='') as handle:
    reader=csv.DictReader(handle); fields=reader.fieldnames; rows=list(reader)
for row in rows:
    row['live_status']='unverified'
    row['version_status']='unverified'
    row['claim_support_status']='selected-passages-reviewed-by-codex'
    row['notes']='Readable selected web-service evidence; no direct HTTP attempt or measured status. Pinned baseline or living revision limits documented in source-review.md. Independent support and full version/applicability review pending.'
with queue.open('w',encoding='utf-8',newline='') as handle:
    writer=csv.DictWriter(handle,fieldnames=fields,lineterminator='\n'); writer.writeheader(); writer.writerows(rows)

result=read(HERE/'synthesis.result.json')
validation=read(HERE/'synthesis.validation.json')
adjudication=read(HERE/'adjudication.json')
manifest=read(PACKAGE/'publication.json')
spec=json.loads((PACKAGE/'spec.yaml').read_text(encoding='utf-8').split('\n',1)[1])
freeze=read(HERE/'audit-freeze.json')
for name,expected in freeze['sha256'].items(): assert digest(HERE/name)==expected,name
audit=read(HERE/'adjudication-run.manifest.json')
assert digest(HERE/'synthesis-plan.json')==audit['output_sha256']
assert digest(HERE/'no-tools-audit.md')==audit['audit_memo_sha256']
assert validation['valid'] and not adjudication['critical_conflicts']
assert manifest['synthesis_sha256']==spec['publication']['synthesisSha256']==digest(HERE/'synthesis.result.json')
assert manifest['review_state']=='reviewable-draft' and not manifest['canonical_publishable']
assert manifest['providers']==['codex'] and set(manifest['waived_providers'])=={'claude','grok'}
assert spec['structure']==result['structure'] and spec['serviceLayers']==result['service_layers']
assert spec['functions']==result['functions'] and spec['composition']==result['composition']
assert manifest['statistics']==validation['counts']
assert manifest['publication_holds']==spec['researchAdjudication']['publicationHolds']==adjudication['publication_holds']
assert manifest['runtime_requires']==[]
for file in PACKAGE.iterdir():
    text=file.read_text(encoding='utf-8')
    assert text.isascii(),file
    assert not re.search('[\u2010-\u2015\u2018-\u201f\u00ab\u00bb]',text),file
checker=(ROOT/'research/runs/wm-pol-017/check_sources.py').read_text(encoding='utf-8').replace('WM-POL-017','WM-MEM-004')
assert (HERE/'check_sources.py').read_text(encoding='utf-8')==checker
report=dict(model_id='WM-MEM-004',sequence=204,checked_at=NOW,valid=True,critical_conflicts=0,counts=validation['counts'],review_state='reviewable-draft',canonical=False,synthesis_sha256=digest(HERE/'synthesis.result.json'),package_files={f.name:digest(f) for f in PACKAGE.iterdir()},checks=['Repository schema and semantic validation','Frozen audit evidence and plan/memo hashes','Publication identity, counts and synthesis digest','Exact structure, functions, composition and service projection','Visible provider waiver and complete holds','ASCII publication punctuation','Coordinator checker equals example except model ID'],direct_http_attempts=0,measured_http_200_count=0,source_status='Selected web-service readings only; direct HTTP and complete version/applicability verification pending')
write(HERE/'local-package.validation.json',report)

handoff='''# WM-MEM-004 local publication handoff

Sequence 204 only is complete through local package generation on 2026-10-21.
Validation is valid with zero critical conflicts: 8 sources, 6 bundles,
12 layers, 12 findings, 48 questions, 12 artifacts and 6 proposed functions.

Package: `publications/wm-mem-004-entity-profile-memory/`.
Includes `spec.yaml`, `publication.json`, `AGENTS.md` and `index.html`.
Review state is `reviewable-draft`, noncanonical. The publication lifecycle
field is a local distribution label, not evidence of deployment or live URLs.
See `local-package.validation.json` for projection and digest checks.

Codex source-grounded research was validated, frozen and assessed in a separate
local no-tools adversarial self-audit. The audit plan passed the repository
adjudication PLAN_SCHEMA; its provider-launching CLI was not used. Repository
comparison, synthesis, validation, source-queue and publication tools ran.
Claude and Grok were skipped with zero attempts under the owner override.

The profile has a stable identity separate from the subject and its assertions.
WM-MEM-002 remains a candidate ALIGN because its atomic registry purpose does
not establish inheritance for this scoped profile. No legacy alias, existing
specification reference or matching card supplement was found. No external
provider attribution in registry metadata was admitted as review evidence.

Holds: independent external review; complete live source/version verification;
qualified purpose, privacy, jurisdiction and retention profiles; executable
schemas, mappings, fixtures, adapters and reconciled parent binding. There are
four substantive hold areas; the synthesizer adds a repeated waiver reminder.

Eight source URLs supplied selected readable web-service evidence. Direct HTTP
was not attempted due to the owner-reported sandbox restriction: zero measured
HTTP 200 responses, not eight failed requests. `check_sources.py` is the
wm-pol-017 checker with only the model ID changed. The coordinator can run it
outside the sandbox; inspect content and versions as well as status codes.
`source-verification.csv` keeps live and version status unverified.

Only this model run and publication folder were written. Shared state, log,
status, registry and supplements were left for the coordinator. `LOG-ROW.md`
contains the requested standalone row. No Git command, external provider pass,
deployment, server or remote application operation was run. The supplied branch
name was not independently checked because Git use was prohibited.

Validation used the bundled Python interpreter:
`C:/Users/archi/.cache/codex-runtimes/codex-primary-runtime/dependencies/python/python.exe`.
It lacked jsonschema, so the same existing read-only dependency directory as
the example was supplied through PYTHONPATH:
`R:/02_PROJECTS/02_Meta_Models_Platforms/Ver.cy/current/archives/codex-sessions/enterprise-vercy-apple-google-openai-2026-09-21/work/pydeps`.
Python bytecode writing was disabled. No dependency or repository tool was
installed or modified. No publication blocker remains; the stated holds remain.
'''
(HERE/'HANDOFF.md').write_text(handoff,encoding='utf-8')
row='| 2026-10-21 | WM-MEM-004 local publication | complete | Sequence 204 Entity Profile Memory packaged in publications/wm-mem-004-entity-profile-memory as a noncanonical reviewable draft. Codex source-grounded research and separate frozen no-tools self-audit completed; validation valid, zero critical conflicts. 8 sources, 6 bundles, 12 layers, 12 findings, 48 questions, 12 artifacts and 6 proposed local functions. Claude and Grok skipped with zero attempts under the owner-authorized single-provider waiver. Profile, subject and assertion identities remain distinct; WM-MEM-002 retained as candidate alignment pending reconciliation. Eight source URLs supplied selected readable web-service evidence; direct HTTP unattempted with zero measured responses, coordinator checker prepared. Independent-review, source/version, policy-profile and executable-conformance holds remain visible. Shared bookkeeping reserved for the coordinator; stopped after this model. |\n'
(HERE/'LOG-ROW.md').write_text(row,encoding='utf-8')
print(json.dumps(dict(valid=True,critical_conflicts=0,counts=validation['counts'],package=str(PACKAGE))))
