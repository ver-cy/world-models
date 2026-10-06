"""Verify and document only this model's local publication package."""
import csv
import hashlib
import html
import json
import re
from datetime import datetime, timezone
from pathlib import Path

HERE=Path(__file__).resolve().parent
ROOT=HERE.parents[2]
PACKAGE=ROOT/'publications/wm-pol-019-legal-filing-pleading'
NOW=datetime.now(timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ')
def read(path):
    return json.loads(path.read_text(encoding='utf-8'))
def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()
def write(name,value):
    (HERE/name).write_text(json.dumps(value,ensure_ascii=True,indent=2)+'\n',encoding='utf-8')

# Normalize generated display punctuation only, preserving research bytes.
page=PACKAGE/'index.html'
content=page.read_text(encoding='utf-8')
for old,new in [('\u00b7','-'),('\u2026','...'),('\u2190','&lt;-'),('\u2013','-'),('\u2014','-'),('\u2018',"'"),('\u2019',"'"),('\u201c','"'),('\u201d','"')]:
    content=content.replace(old,new)
page.write_text(content,encoding='utf-8')
agents=PACKAGE/'AGENTS.md'
content=agents.read_text(encoding='utf-8')
if '## Local package assurance' not in content:
    content+='\n## Local package assurance\n\nThis package was generated locally as a reviewable draft. Codex is the sole\nactive provider. Claude and Grok were skipped under the owner-authorized\nwaiver; the separate local no-tools self-audit is not independent review.\n\nIndependent review, source/version checks, jurisdiction-specific legal review\nand executable conformance remain holds. Direct HTTP checks were not attempted\nin the blocked sandbox; all eight statuses are unmeasured. Browser readings\nare documented in the research source review. The publication lifecycle does\nnot establish remote availability or canonical status.\n'
    agents.write_text(content,encoding='utf-8')

queue=HERE/'source-verification.csv'
with queue.open(encoding='utf-8',newline='') as handle:
    reader=csv.DictReader(handle); fields=reader.fieldnames; rows=list(reader)
for row in rows:
    row['live_status']='unmeasured-direct-http'
    row['version_status']='unverified-for-adoption'
    row['claim_support_status']='selected-sections-reviewed-by-codex'
    row['notes']='Browser text available for selected review; not independently verified. Direct checks not attempted because sandbox blocks them. Coordinator should run check_sources.py and verify current applicability; see source-review.md.'
with queue.open('w',encoding='utf-8',newline='') as handle:
    writer=csv.DictWriter(handle,fieldnames=fields,lineterminator='\n'); writer.writeheader(); writer.writerows(rows)

result=read(HERE/'synthesis.result.json')
validation=read(HERE/'synthesis.validation.json')
adj=read(HERE/'adjudication.json')
manifest=read(PACKAGE/'publication.json')
spec=json.loads((PACKAGE/'spec.yaml').read_text(encoding='utf-8').split('\n',1)[1])
assert validation['valid'] and not adj['critical_conflicts']
assert manifest['synthesis_sha256']==spec['publication']['synthesisSha256']==digest(HERE/'synthesis.result.json')
assert manifest['review_state']=='reviewable-draft' and not manifest['canonical_publishable']
assert manifest['providers']==['codex'] and set(manifest['waived_providers'])=={'claude','grok'}
assert manifest['statistics']==validation['counts']==spec['statistics']
for key in ('model','sources','structure','functions','composition','coverage'):
    assert spec[key]==result[key],key
assert spec['serviceLayers']==result['service_layers']
assert spec['researchAdjudication']['publicationHolds']==manifest['publication_holds']==adj['publication_holds']
page_text=html.unescape(page.read_text(encoding='utf-8'))
for hold in adj['publication_holds']:
    assert hold in page_text,'Hold absent from human page'
assert 'reviewable-draft' in page_text
freeze=read(HERE/'audit-freeze.json')
for name,expected in freeze['sha256'].items():
    assert digest(HERE/name)==expected,name
assert (HERE/'check_sources.py').read_text(encoding='utf-8')==(ROOT/'research/runs/wm-pol-017/check_sources.py').read_text(encoding='utf-8').replace('WM-POL-017','WM-POL-019')
for path in list(HERE.iterdir())+list(PACKAGE.iterdir()):
    if path.is_file():
        value=path.read_text(encoding='utf-8')
        assert not re.search('[\u2010-\u2015\u2018-\u201f\u00ab\u00bb]',value),path
        assert value.isascii(),(path,sorted(set(c for c in value if ord(c)>127)))
write('local-package.validation.json',dict(model_id='WM-POL-019',sequence=200,checked_at=NOW,valid=True,critical_conflicts=0,counts=validation['counts'],synthesis_sha256=digest(HERE/'synthesis.result.json'),package_files={p.name:digest(p) for p in PACKAGE.iterdir() if p.is_file()},checks=['Research schema and semantic validation passed','Adjudication plan schema and frozen evidence hashes intact','Publication synthesis hash, counts and all content projections match','Provider waiver and every hold visible in manifest, spec and human page','Explicit local package and waiver assurance in AGENTS.md','ASCII content and plain punctuation','Coordinator source checker matches WM-POL-017 except model identifier'],scope='Only research/runs/wm-pol-019/ and publications/wm-pol-019-legal-filing-pleading/ written; shared-state updates remain coordinator work.',source_http_status='Not attempted: sandbox blocked; 0 attempts, 0 measured HTTP 200 responses; all 8 statuses unmeasured'))

(HERE/'HANDOFF.md').write_text('''# WM-POL-019 local publication handoff

Sequence 200 is complete through local package generation. Validation is valid
with zero critical conflicts: 8 primary sources from 4 organizations, 6 bundles,
12 layers, 12 findings, 36 questions, 12 artifacts and 7 proposed local functions.

Package: `publications/wm-pol-019-legal-filing-pleading/`.
Version: `0.1.0-reviewable-draft`. Review state: `reviewable-draft`, noncanonical.
The package includes spec.yaml, publication.json, AGENTS.md and index.html.
See local-package.validation.json for projection and integrity checks.

Claude and Grok were skipped with zero attempts under the explicit owner
override and existing single-provider waiver. Codex conducted source-grounded
research, froze the evidence and performed a separate no-tools local self-audit.
The repository adjudication helpers and PLAN_SCHEMA were used without invoking
the external-provider CLI. The self-audit is not independent external review.

The root is one procedural document entity. Case, electronic transaction,
message, rendition and evidence masters stay distinct. No legacy_alias or
existing_spec_ref is registered. The unreviewed supplement was reconciled in
source-review.md and left unchanged.

Open holds: independent external review; direct source/version verification;
qualified jurisdiction-specific legal review; executable schemas and mappings.
The generated adjudication contains five hold entries because the synthesizer
also appends its standard single-provider hold. There are four substantive
hold categories. No critical semantic conflict or validation problem remains.

All eight official source URLs yielded browser text for selected review. Direct
HTTP requests were not attempted in the blocked sandbox: zero attempts, zero
measured HTTP 200 responses, all statuses unmeasured. This does not mean eight
failed requests or fully verified current legal texts. The coordinator can run
`check_sources.py` outside the sandbox. Its code matches WM-POL-017 except for
the model ID. HTTP success alone does not resolve versions or claim support.

Only this run directory and its publication directory were written. No shared
state, stream log, status queue, registry or supplement was edited. No Git
command or deployment was run. No server, integration or site tree was touched.
LOG-ROW.md provides one coordinator-ready Markdown row. The coordinator handles
shared-state updates and the commit; no further model was started.

Validation used the bundled interpreter at
`C:/Users/archi/.cache/codex-runtimes/codex-primary-runtime/dependencies/python/python.exe`
with PYTHONDONTWRITEBYTECODE=1 and the same existing dependency copy as WM-POL-017:
`R:/02_PROJECTS/02_Meta_Models_Platforms/Ver.cy/current/archives/codex-sessions/enterprise-vercy-apple-google-openai-2026-09-21/work/pydeps`.
No dependency was installed and no repository tool was modified.
''',encoding='utf-8')
(HERE/'LOG-ROW.md').write_text('| 2026-10-06 | WM-POL-019 local publication | complete | Sequence 200 Legal Filing / Pleading package generated at publications/wm-pol-019-legal-filing-pleading as a noncanonical reviewable draft. Codex source-grounded research and separate frozen no-tools self-audit completed; validation valid, zero critical conflicts. 8 primary sources, 6 bundles, 12 layers, 12 findings, 36 questions, 12 artifacts and 7 proposed local functions. Claude and Grok skipped with zero attempts under the owner-authorized waiver. Document, transaction, case, service and legal effect remain distinct. Eight browser source readings; direct HTTP checks not attempted in the blocked sandbox, 0 measured HTTP 200 responses. Independent-review, source/version, legal-profile and conformance holds remain. Shared-state updates remain coordinator work. |\n',encoding='utf-8')
print(json.dumps(dict(valid=True,critical_conflicts=0,counts=validation['counts'],publication=str(PACKAGE)),indent=2))
