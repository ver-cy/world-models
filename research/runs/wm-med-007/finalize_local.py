"""Verify the local package and prepare coordinator handoff; no shared writes."""
import csv
import hashlib
import json
import re
from datetime import datetime, timezone
from pathlib import Path

HERE=Path(__file__).resolve().parent
ROOT=HERE.parents[2]
PACKAGE=ROOT/'publications/wm-med-007-broadcast-stream'
NOW=datetime.now(timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ')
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
content=content.replace('World Models - Published','World Models - Local reviewable draft')
content=content.replace('<strong>Published.</strong>','<strong>Local reviewable draft.</strong> This package was generated locally; remote availability has not been checked.')
page.write_text(content,encoding='utf-8')
agents=PACKAGE/'AGENTS.md'
text=agents.read_text(encoding='utf-8')
assurance='''## Local package assurance

This is a locally generated, noncanonical reviewable draft. Codex is the sole
active provider. Claude and Grok were skipped with zero attempts under the
owner-authorized waiver. The separate no-tools self-audit is not independent
external review. No remote availability or deployment is asserted.

Independent review, live source/version verification, qualified adoption and
executable conformance remain holds. Nine sources received selected-section
web review; direct HTTP checks were not attempted under the owner-reported
sandbox restriction, so no HTTP status was measured. The coordinator checker
is available in the research run folder. See spec.yaml for the full holds.

History preservation is subject to the specification's lawful retention and
disposition rules. It does not require indefinite retention of personal data.

'''
if '## Local package assurance' not in text:
    first,rest=text.split('\n',1)
    agents.write_text(first+'\n\n'+assurance+rest.lstrip(),encoding='utf-8')

queue=HERE/'source-verification.csv'
with queue.open(encoding='utf-8',newline='') as handle:
    reader=csv.DictReader(handle);fields=reader.fieldnames;rows=list(reader)
for row in rows:
    row['live_status']='unverified'
    row['version_status']='unverified'
    row['claim_support_status']='selected-sections-reviewed-by-codex'
    row['notes']='Primary document content accessed through web tool; selected sections reviewed locally. Direct HTTP not attempted; status unmeasured. Current version, errata, scope and independent claim verification remain open. See source-review.md.'
with queue.open('w',encoding='utf-8',newline='') as handle:
    writer=csv.DictWriter(handle,fieldnames=fields,lineterminator='\n');writer.writeheader();writer.writerows(rows)

result=read(HERE/'synthesis.result.json')
validation=read(HERE/'synthesis.validation.json')
adjudication=read(HERE/'adjudication.json')
manifest=read(PACKAGE/'publication.json')
spec=json.loads((PACKAGE/'spec.yaml').read_text(encoding='utf-8').split('\n',1)[1])
synthesis_digest=digest(HERE/'synthesis.result.json')
assert validation['valid'] and not adjudication['critical_conflicts']
assert manifest['synthesis_sha256']==spec['publication']['synthesisSha256']==synthesis_digest
assert manifest['review_state']=='reviewable-draft' and not manifest['canonical_publishable']
assert manifest['providers']==['codex'] and set(manifest['waived_providers'])=={'claude','grok'}
assert spec['model']==result['model'] and spec['structure']==result['structure']
assert spec['functions']==result['functions'] and spec['composition']==result['composition']
assert spec['serviceLayers']==result['service_layers'] and spec['sources']==result['sources']
assert manifest['statistics']==spec['statistics']==validation['counts']
assert manifest['publication_holds']==spec['researchAdjudication']['publicationHolds']==adjudication['publication_holds']
assert not manifest['runtime_requires']
for file in PACKAGE.iterdir():
    body=file.read_text(encoding='utf-8')
    assert body.isascii() and not re.search('[\u2010-\u2015\u2018-\u201f\u00ab\u00bb]',body), file
for file in HERE.iterdir():
    if file.is_file():
        assert file.read_text(encoding='utf-8').isascii(),file
for hold in manifest['publication_holds']:
    assert hold in content
freeze=read(HERE/'audit-freeze.json')
for name,expected in freeze['sha256'].items():
    assert digest(HERE/name)==expected,name
assert (HERE/'check_sources.py').read_text(encoding='utf-8')==(ROOT/'research/runs/wm-pol-017/check_sources.py').read_text(encoding='utf-8').replace('WM-POL-017','WM-MED-007')
context=read(HERE/'registry-context.json')
assert context['supplement_sha256']==digest(ROOT/'card-supplements/wm-med-007-broadcast-stream.json')
report=dict(model_id='WM-MED-007',sequence=326,checked_at=NOW,valid=True,critical_conflicts=0,counts=validation['counts'],synthesis_sha256=synthesis_digest,package_files={f.name:digest(f) for f in PACKAGE.iterdir()},checks=['Research schema and semantic validation passed','Frozen evidence digests intact','Repository adjudication PLAN_SCHEMA passed','Projection identity, content, counts and digest match synthesis','Provider waiver, noncanonical status and holds visible','Package and run ASCII punctuation','Checker equals example with model ID substitution','Supplement digest unchanged'],http_attempt_count=0,http_200_count=0,http_status_measured=False,shared_file_integration='Deferred to coordinator',deployment='Not performed',git_commands='Not run')
write('local-package.validation.json',report)
(HERE/'HANDOFF.md').write_text('''# WM-MED-007 local publication handoff

Sequence 326 is complete through local package generation. Validation is valid
with zero critical conflicts: 9 primary sources, 8 bundles, 16 layers,
16 findings, 48 questions, 16 artifacts and 8 proposed local functions.

Package: publications/wm-med-007-broadcast-stream/.
The package contains spec.yaml, publication.json, AGENTS.md and index.html.
Review state is reviewable-draft, noncanonical. Publication lifecycle metadata
is a local distribution-package state and does not assert remote deployment.
See local-package.validation.json for projection, digest and scope checks.

Claude and Grok were skipped with zero attempts under the owner override and
single-provider waiver. Source-grounded Codex research, separate frozen
no-tools self-audit, repository-schema adjudication, synthesis and validation
are complete. No external provider result was admitted.

The persistent logical service root distinguishes aired occurrences, paths,
media assets and observations. The asset taxonomy parent was qualified as an
optional reference. No legacy alias/specification or relation-ledger row was
registered. The supplement was reconciled as an untrusted lead and unchanged.

Holds remain: independent external review; live source/version verification;
qualified regional and service-profile adoption; executable schema, mapping
and conformance work. The synthesizer additionally repeats the provider-waiver
hold, giving five hold strings across four substantive categories.

All nine sources received selected-section primary-document web review.
Direct HTTP checks were NOT attempted under the owner-reported sandbox block.
No status was measured; zero measured HTTP 200 responses is not nine failures.
The coordinator can run research/runs/wm-med-007/check_sources.py outside the
sandbox. It matches the WM-POL-017 checker except for the model identifier.
HTTP success alone does not verify source claims, current versions or legal
applicability. The unverified audiovisual directive consolidation was excluded.

Only this run folder and its publication folder were written. No shared state,
log, status, registry, supplement, runtime, server or deployment was changed.
No git command was run. LOG-ROW.md is prepared for coordinator integration.
No other model was researched. Stop here; the coordinator handles the batch.

Validation used the bundled interpreter:
C:/Users/archi/.cache/codex-runtimes/codex-primary-runtime/dependencies/python/python.exe
and the existing read-only dependency copy supplied through PYTHONPATH:
R:/02_PROJECTS/02_Meta_Models_Platforms/Ver.cy/current/archives/codex-sessions/enterprise-vercy-apple-google-openai-2026-09-21/work/pydeps
PYTHONDONTWRITEBYTECODE=1 prevented shared tool cache writes.
No dependency was installed and no repository tool was modified.
''',encoding='utf-8')
(HERE/'LOG-ROW.md').write_text('| 2026-10-07 | WM-MED-007 local publication | complete | Sequence 326 Broadcast / Stream packaged at publications/wm-med-007-broadcast-stream as a noncanonical reviewable draft. Validation valid; zero critical conflicts. 9 primary sources, 8 bundles, 16 layers, 16 findings, 48 questions, 16 artifacts and 8 proposed local functions. Codex source-grounded research, separate frozen no-tools self-audit, local adjudication and synthesis completed. Claude and Grok skipped with zero attempts under the owner-authorized single-provider waiver. Persistent service identity distinguishes occurrences, paths, assets and observations; asset parent qualified as an optional reference. Independent-review, source/version, qualified-adoption and executable-conformance holds remain. Direct HTTP unattempted under the owner-reported sandbox block; statuses unmeasured, coordinator checker supplied. Shared bookkeeping deferred to the coordinator. |\n',encoding='utf-8')
print(json.dumps(dict(valid=True,critical_conflicts=0,counts=validation['counts'],publication=str(PACKAGE))))
