"""Verify the local package and write only WM-OBJ-016 handoff evidence."""
import csv
import hashlib
import json
import re
from datetime import datetime, timezone
from pathlib import Path

HERE=Path(__file__).resolve().parent
ROOT=HERE.parents[2]
PACKAGE=ROOT/'publications/wm-obj-016-cultural-artifact'
NOW=datetime.now(timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ')

def read(path):
    return json.loads(path.read_text(encoding='utf-8'))
def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()
def write(path,value):
    path.write_text(json.dumps(value,ensure_ascii=True,indent=2)+'\n',encoding='utf-8')

# Normalize generated display punctuation without editing the frozen synthesis.
page=PACKAGE/'index.html'
content=page.read_text(encoding='utf-8')
for old,new in [('\u00b7','-'),('\u2026','...'),('\u2190','&lt;-'),('\u2013','-'),('\u2014','-'),('\u2018',"'"),('\u2019',"'"),('\u201c','"'),('\u201d','"')]:
    content=content.replace(old,new)
page.write_text(content,encoding='utf-8')
agents=PACKAGE/'AGENTS.md'
content=agents.read_text(encoding='utf-8')
if '## Local package assurance' not in content:
    content+='\n## Local package assurance\n\nThis package was generated locally as a noncanonical reviewable draft. Codex\nis the sole active provider. Claude and Grok were skipped with zero attempts\nunder the owner-authorized waiver. The separate frozen no-tools Codex self-audit\nis not independent external review.\n\nIndependent review, source/version verification, qualified adoption profiles\nand executable conformance remain holds. No direct HTTP requests were attempted\nunder the owner-reported sandbox restriction; zero responses were measured.\nSelected browser source text was reviewed. See spec.yaml for the full holds.\nLocal package generation does not establish remote availability.\n'
    agents.write_text(content,encoding='utf-8')

queue=HERE/'source-verification.csv'
with queue.open(encoding='utf-8',newline='') as f:
    reader=csv.DictReader(f); fields=reader.fieldnames; rows=list(reader)
for row in rows:
    row['live_status']='unverified'
    row['version_status']='unverified'
    row['claim_support_status']='selected-sections-reviewed-by-codex'
    row['notes']='Selected official browser text inspected; see source-review.md. Direct HTTP not attempted under owner-reported sandbox restriction; status and binary integrity unmeasured. Coordinator checker prepared. Version, licence and profile applicability remain open.'
with queue.open('w',encoding='utf-8',newline='') as f:
    writer=csv.DictWriter(f,fieldnames=fields,lineterminator='\n'); writer.writeheader(); writer.writerows(rows)

result=read(HERE/'synthesis.result.json')
validation=read(HERE/'synthesis.validation.json')
adjudication=read(HERE/'adjudication.json')
manifest=read(PACKAGE/'publication.json')
spec=json.loads((PACKAGE/'spec.yaml').read_text(encoding='utf-8').split('\n',1)[1])
sha=digest(HERE/'synthesis.result.json')
assert validation['valid'] and not adjudication['critical_conflicts']
assert manifest['model_id']==spec['metaModel']['id']=='WM-OBJ-016'
assert manifest['synthesis_sha256']==spec['publication']['synthesisSha256']==sha
assert manifest['review_state']=='reviewable-draft' and not manifest['canonical_publishable']
assert manifest['providers']==['codex'] and set(manifest['waived_providers'])=={'claude','grok'}
assert spec['structure']==result['structure'] and spec['serviceLayers']==result['service_layers']
assert spec['functions']==result['functions'] and spec['composition']==result['composition']
assert manifest['statistics']==validation['counts']
assert manifest['publication_holds']==spec['researchAdjudication']['publicationHolds']==adjudication['publication_holds']
for hold in manifest['publication_holds']:
    import html
    assert html.escape(hold) in page.read_text(encoding='utf-8')
for file in PACKAGE.iterdir():
    if file.is_file():
        content=file.read_text(encoding='utf-8')
        assert not re.search('[\u2010-\u2015\u2018-\u201f\u00ab\u00bb]',content),file
        assert content.isascii(),file
assert (HERE/'check_sources.py').read_text(encoding='utf-8')==(ROOT/'research/runs/wm-pol-017/check_sources.py').read_text(encoding='utf-8').replace('WM-POL-017','WM-OBJ-016')
freeze=read(HERE/'audit-freeze.json')
for name,expected in freeze['sha256'].items():
    assert digest(HERE/name)==expected,name
audit=read(HERE/'adjudication-run.manifest.json')
assert audit['output_sha256']==digest(HERE/'synthesis-plan.json')
assert audit['audit_memo_sha256']==digest(HERE/'no-tools-audit.md')
assert audit['independent_external_review'] is False
assert read(HERE/'source-http-checks.json')['measured_response_count']==0
report=dict(model_id='WM-OBJ-016',sequence=339,checked_at=NOW,valid=True,critical_conflicts=0,counts=validation['counts'],synthesis_sha256=sha,review_state='reviewable-draft',canonical_publishable=False,package_files={f.name:digest(f) for f in PACKAGE.iterdir() if f.is_file()},checks=['Repository research schema and semantic validation','Frozen input and local audit digests intact','Repository PLAN_SCHEMA validated without external provider invocation','Publication identity, counts and synthesis digest','Structure, functions, composition and service rules equal synthesis','Provider waiver and holds visible in spec, manifest, human page and bootstrap','Generated package ASCII punctuation','Coordinator checker matches example except model ID'],http_200_count=0,measured_response_count=0,http_limitation='Direct HTTP not attempted under owner-reported sandbox restriction; browser content review is separate',write_scope=['research/runs/wm-obj-016/','publications/wm-obj-016-cultural-artifact/'])
write(HERE/'local-package.validation.json',report)
(HERE/'LOG-ROW.md').write_text('| 2026-10-07 | WM-OBJ-016 local publication | complete | Sequence 339 Cultural Artifact written to publications/wm-obj-016-cultural-artifact as a noncanonical reviewable draft. Codex source-grounded research, separate frozen no-tools self-audit, local adjudication and synthesis completed; validation valid, zero critical conflicts. 8 primary sources, 6 bundles, 12 layers, 12 findings, 36 questions, 12 evidence artifacts and 6 proposed local functions. Claude and Grok skipped with zero attempts under the owner-authorized single-provider waiver. Legacy M9 and the unreviewed supplement reconciled; title, custody, loans, functional sets, community protocols and surrogate rights remain distinct. Legacy P1 is not reused as generic place. Independent-review, source/version, adoption-profile and executable-conformance holds remain. Direct HTTP unattempted under owner-reported sandbox restriction; no responses measured and coordinator checker prepared. Shared bookkeeping deferred to the coordinator. |\n',encoding='utf-8')
(HERE/'HANDOFF.md').write_text('''# WM-OBJ-016 local publication handoff

Sequence 339 only is complete through local package generation. Validation is
valid with zero critical conflicts: 8 primary sources, 6 bundles, 12 layers,
12 findings, 36 questions, 36 candidate data elements, 12 documentary evidence
artifacts and 6 proposed local functions.

Package: `publications/wm-obj-016-cultural-artifact/` containing spec.yaml,
publication.json, AGENTS.md and index.html. The review state is reviewable-draft,
noncanonical. The generator's published lifecycle records package generation;
it does not establish remote availability. See local-package.validation.json.

Claude and Grok were skipped with zero attempts under the owner override and
single-provider waiver. The Codex result and evidence pack were frozen before
a separate local no-tools semantic self-audit. Repository adjudication helpers
and PLAN_SCHEMA were used; the Claude-launching CLI was not invoked. The audit
is not independent external review. All frozen digests passed local verification.

Legacy M9 0.2.0 and the unreviewed 2026-10-06 supplement were read as leads and
reconciled. No legacy conformance claim or provider attribution was admitted.
The draft separates physical identity, title, custody, loan agreements, legal
claims, community protocols, digital surrogates and documentary evidence.
Legacy P1 now maps to Terrain / Landform and is not reused as generic place.
Current neighbor bindings and the functional-set identity profile remain
adoption work. See boundary-design.md and acceptance-design.md.

Holds remain for independent external review, live source/version and licence
verification, qualified jurisdiction/community/institutional adoption profiles,
and executable instance schemas, mappings, policy enforcement and fixtures.
The 2026 ICOM ethics text was retrieved through the browser and pinned; the
selected source readings and limits are in source-review.md.

No direct HTTP requests were attempted under the owner-reported sandbox block.
Zero responses were measured, not eight endpoint failures. check_sources.py
matches the wm-pol-017 checker except the model ID and is ready for coordinator
execution outside the sandbox. It replaces source-http-checks.json; the original
pre-check state remains embedded in the frozen audit-evidence-pack.json. A
successful HTTP status alone must not close claim, version or applicability holds.

Only this model run and publication folder were written. Shared STATE.json,
LOG.md, status.csv, registry and card supplements were not edited. LOG-ROW.md
contains one proposed table row for coordinator integration. No Git command,
deployment, server, SSH, Bitrix or external write was performed. No other model
was researched or started. The coordinator owns shared bookkeeping and commits.

Validation used the bundled interpreter:
`C:/Users/archi/.cache/codex-runtimes/codex-primary-runtime/dependencies/python/python.exe`.
Its missing jsonschema dependency was supplied read-only through PYTHONPATH:
`R:/02_PROJECTS/02_Meta_Models_Platforms/Ver.cy/current/archives/codex-sessions/enterprise-vercy-apple-google-openai-2026-09-21/work/pydeps`.
PYTHONDONTWRITEBYTECODE=1 and -B prevented shared Python cache writes. No dependency
was installed and no repository tool was modified.
''',encoding='utf-8')
print(json.dumps(dict(valid=True,critical_conflicts=0,counts=validation['counts'],publication=str(PACKAGE)),indent=2))
