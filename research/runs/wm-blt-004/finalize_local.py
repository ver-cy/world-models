"""Verify this package and write a coordinator handoff; never edit shared files."""
import csv
import hashlib
import json
import re
from datetime import datetime, timezone
from pathlib import Path
HERE=Path(__file__).resolve().parent
ROOT=HERE.parents[2]
PACKAGE=ROOT/'publications/wm-blt-004-utility-service-point'
def read(path): return json.loads(path.read_text(encoding='utf-8'))
def digest(path): return hashlib.sha256(path.read_bytes()).hexdigest()
def write(name,value): (HERE/name).write_text(json.dumps(value,ensure_ascii=True,indent=2)+'\n',encoding='utf-8')
for name,expected in read(HERE/'audit-freeze.json')['sha256'].items():
    assert digest(HERE/name)==expected,name
page=PACKAGE/'index.html'
content=page.read_text(encoding='utf-8')
for old,new in [('\u00b7','-'),('\u2026','...'),('\u2190','&lt;-'),('\u2013','-'),('\u2014','-'),('\u2018',"'"),('\u2019',"'"),('\u201c','"'),('\u201d','"')]: content=content.replace(old,new)
page.write_text(content,encoding='utf-8')
agents=PACKAGE/'AGENTS.md'
agents.write_text(agents.read_text(encoding='utf-8')+'\n## Local package assurance\n\nThis package was generated locally as a noncanonical reviewable draft. Codex\nis the sole active provider. Claude and Grok were skipped with zero attempts\nunder the owner-authorized waiver; the separate local no-tools self-audit is\nnot independent external review. Independent review, source/version checks,\nutility profiles and executable conformance remain holds. Direct HTTP checks\nwere not attempted in the sandbox; statuses are unmeasured. See spec.yaml\nfor full holds and research evidence. Package lifecycle metadata does not\nestablish remote availability.\n',encoding='utf-8')
queue=HERE/'source-verification.csv'
with queue.open(encoding='utf-8',newline='') as h:
    reader=csv.DictReader(h); fields=reader.fieldnames; rows=list(reader)
for row in rows:
    row['live_status']='unverified'
    row['version_status']='unverified'
    row['claim_support_status']='selected-passages-reviewed-by-codex'
    row['notes']='Direct HTTP not attempted under owner-reported sandbox restriction; no status measured. Selected browser evidence reviewed, not independently; see source-review.md. '+('Linked procedure PDF timed out; admitted support is index-level only.' if row['source_id']=='SRC-001' else 'Edition currency, full applicability and profile mapping remain open.')
with queue.open('w',encoding='utf-8',newline='') as h:
    writer=csv.DictWriter(h,fieldnames=fields,lineterminator='\n'); writer.writeheader(); writer.writerows(rows)
result=read(HERE/'synthesis.result.json')
validation=read(HERE/'synthesis.validation.json')
adjudication=read(HERE/'adjudication.json')
publication=read(PACKAGE/'publication.json')
spec=json.loads((PACKAGE/'spec.yaml').read_text(encoding='utf-8').split('\n',1)[1])
assert validation['valid'] and not adjudication['critical_conflicts']
assert publication['model_id']=='WM-BLT-004'
assert publication['review_state']=='reviewable-draft' and not publication['canonical_publishable']
assert publication['providers']==['codex'] and set(publication['waived_providers'])=={'claude','grok'}
assert publication['synthesis_sha256']==spec['publication']['synthesisSha256']==digest(HERE/'synthesis.result.json')
assert publication['statistics']==validation['counts']
assert spec['structure']==result['structure'] and spec['serviceLayers']==result['service_layers']
assert spec['researchAdjudication']['publicationHolds']==publication['publication_holds']
assert all(hold in content for hold in publication['publication_holds'])
checker=(ROOT/'research/runs/wm-pol-017/check_sources.py').read_text(encoding='utf-8').replace('WM-POL-017','WM-BLT-004')
assert (HERE/'check_sources.py').read_text(encoding='utf-8')==checker
for folder in (HERE,PACKAGE):
    for file in folder.iterdir():
        if file.is_file():
            text=file.read_text(encoding='utf-8')
            assert not re.search('[\u2010-\u2015\u2018-\u201f\u00ab\u00bb]',text),file
            assert text.isascii(),file
report=dict(model_id='WM-BLT-004',sequence=289,checked_at=datetime.now(timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ'),valid=True,critical_conflicts=0,counts=validation['counts'],synthesis_sha256=digest(HERE/'synthesis.result.json'),package_files={f.name:digest(f) for f in PACKAGE.iterdir() if f.is_file()},checks=['Repository schema and semantic validation','Repository PLAN_SCHEMA and frozen audit digests','Publication identity, counts and synthesis digest','Exact structure and service projection','Visible holds in specification, manifest and human page','ASCII punctuation across run and package','Coordinator HTTP checker matches example except model ID'],direct_http_attempts=0,http_200_count=0,http_status='unmeasured',independent_external_review=False)
write('local-package.validation.json',report)
(HERE/'HANDOFF.md').write_text('''# WM-BLT-004 local publication handoff

Exactly sequence 289, Utility Service Point, is complete through local package generation.
Validation is valid with zero critical conflicts: 8 sources, 6 bundles, 12 layers,
12 findings, 36 questions, 12 artifacts and 6 proposed local functions.
Package: publications/wm-blt-004-utility-service-point/.
Review state: reviewable-draft, noncanonical. See local-package.validation.json.

Claude and Grok were skipped with zero attempts under the owner override and
existing single-provider waiver. The separate frozen Codex no-tools self-audit
was local, not independent external review. Repository adjudication helpers and
PLAN_SCHEMA validated the local plan; the external-provider CLI was not invoked.

Legacy U5 was reconciled as an input, not accepted as truth. Meter, account,
network, building and virtual aggregate identities remain distinct from the
service-point root. No matching card supplement or relationship-ledger row was
present. Candidate neighbor bindings were not written to the shared registry.

Holds remain for independent review, source/version verification, utility and
jurisdiction profiles, and executable conformance. Selected browser evidence
was reviewed for all eight admitted URLs. Direct HTTP checks were not attempted
under the owner-reported sandbox block: no status was measured. The linked AEMO
procedure PDF timed out in browser retrieval, so its index alone supports the
admitted source claim. Run check_sources.py outside the sandbox, then review
substantive support and applicability; HTTP success alone cannot close the hold.
The checker matches wm-pol-017 except for the model ID.

Only this run directory and this publication directory were written. No Git
commands, deployment, server operations or shared bookkeeping were performed.
LOG-ROW.md supplies the coordinator row. Publication status metadata describes
the generated distribution, not a claim of live availability. Stop at this model.

Validation used C:/Users/archi/.cache/codex-runtimes/codex-primary-runtime/dependencies/python/python.exe
with PYTHONDONTWRITEBYTECODE=1 and the existing read-only jsonschema dependency
copy through PYTHONPATH:
R:/02_PROJECTS/02_Meta_Models_Platforms/Ver.cy/current/archives/codex-sessions/enterprise-vercy-apple-google-openai-2026-09-21/work/pydeps.
No dependency was installed and no repository tool was changed.
''',encoding='utf-8')
(HERE/'LOG-ROW.md').write_text('| 2026-10-06 | WM-BLT-004 local publication | complete | Sequence 289 Utility Service Point written to publications/wm-blt-004-utility-service-point as a noncanonical reviewable draft. Codex source-grounded research, separate frozen no-tools self-audit, local adjudication and synthesis completed; validation valid, zero critical conflicts. 8 sources, 6 bundles, 12 layers, 12 findings, 36 questions, 12 artifacts and 6 proposed local functions. Claude and Grok skipped with zero attempts under the owner-authorized single-provider waiver. Legacy U5 reconciled; physical point, virtual usage aggregate, meter, account, premises and network identities remain distinct. Independent-review, source/version, utility-profile and executable-conformance holds remain visible. Direct HTTP unattempted under owner-reported sandbox restriction; statuses unmeasured and coordinator checker prepared. Shared bookkeeping deferred to coordinator. |\n',encoding='utf-8')
print(json.dumps(report,indent=2))
