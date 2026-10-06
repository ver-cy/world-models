"""Verify and hand off exactly this local package; never update shared state."""
import csv
import hashlib
import json
import re
import sys
from datetime import datetime, timezone
from pathlib import Path

HERE=Path(__file__).resolve().parent
ROOT=HERE.parents[2]
PACKAGE=ROOT/'publications/wm-obj-015-consumable-supply'
sys.path.insert(0,str(ROOT/'tools'))
from validate_model_research import validate
from adjudicate_model_research import PLAN_SCHEMA
from jsonschema import Draft202012Validator
def read(path):
    return json.loads(path.read_text(encoding='utf-8'))
def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()
def write(name,value):
    (HERE/name).write_text(json.dumps(value,ensure_ascii=True,indent=2)+'\n',encoding='utf-8')

# Normalize display punctuation introduced by the publisher without altering
# frozen research or the publication's synthesis digest.
page=PACKAGE/'index.html'
content=page.read_text(encoding='utf-8')
for old,new in [('\u00b7','-'),('\u2026','...'),('\u2190','&lt;-'),('\u2013','-'),('\u2014','-'),('\u2018',"'"),('\u2019',"'"),('\u201c','"'),('\u201d','"')]:
    content=content.replace(old,new)
page.write_text(content,encoding='utf-8')
agents=PACKAGE/'AGENTS.md'
content=agents.read_text(encoding='utf-8')
if '## Local package assurance' not in content:
    content+='\n## Local package assurance\n\nThis is a locally generated reviewable draft, not a canonical release.\nCodex is the sole active provider. Claude and Grok were skipped under the\nowner-authorized waiver. The separate no-tools self-audit is not independent\nexternal review. Independent review, source/version verification, qualified\nsector profiles and executable conformance remain holds. Direct HTTP checks\nwere not attempted in the restricted sandbox; zero responses were measured.\nFive source documents had readable web-service text; two were limited to\nofficial indexed excerpts. See spec.yaml for complete holds. Package generation\ndoes not establish remote availability.\n'
    agents.write_text(content,encoding='utf-8')

with (HERE/'source-verification.csv').open(encoding='utf-8',newline='') as f:
    reader=csv.DictReader(f); fields=reader.fieldnames; rows=list(reader)
for row in rows:
    row['notes']='Direct HTTP not attempted in restricted sandbox; coordinator check pending. '+('Official indexed excerpts only; full text and release unverified.' if row['source_id'] in ('SRC-002','SRC-003') else 'Selected readable document text reviewed by Codex, not independently; current applicability remains unverified.')+' See source-review.md.'
    if row['source_id']=='SRC-001':
        row['notes']+=' URL 2.0.1 versus retrieved Release 2.0 must be reconciled.'
with (HERE/'source-verification.csv').open('w',encoding='utf-8',newline='') as f:
    writer=csv.DictWriter(f,fieldnames=fields,lineterminator='\n'); writer.writeheader(); writer.writerows(rows)

result=read(HERE/'synthesis.result.json')
validation=validate(result,'WM-OBJ-015')
assert validation['valid'],validation
assert validation==read(HERE/'synthesis.validation.json')
adjudication=read(HERE/'adjudication.json')
assert not adjudication['critical_conflicts']
assert adjudication['reviewable'] and not adjudication['publishable']
manifest=read(PACKAGE/'publication.json')
spec=json.loads((PACKAGE/'spec.yaml').read_text(encoding='utf-8').split('\n',1)[1])
synthesis_digest=digest(HERE/'synthesis.result.json')
assert manifest['synthesis_sha256']==spec['publication']['synthesisSha256']==synthesis_digest
assert manifest['review_state']=='reviewable-draft' and not manifest['canonical_publishable']
assert manifest['statistics']==validation['counts']==spec['statistics']
assert spec['structure']==result['structure'] and spec['serviceLayers']==result['service_layers']
assert spec['functions']==result['functions'] and spec['composition']==result['composition']
assert manifest['publication_holds']==spec['researchAdjudication']['publicationHolds']==adjudication['publication_holds']
freeze=read(HERE/'audit-freeze.json')
for name,expected in freeze['sha256'].items():
    assert digest(HERE/name)==expected,name
plan=read(HERE/'synthesis-plan.json')
Draft202012Validator(PLAN_SCHEMA).validate(plan)
audit=read(HERE/'adjudication-run.manifest.json')
assert digest(HERE/'synthesis-plan.json')==audit['output_sha256']
assert digest(HERE/'no-tools-audit.md')==audit['audit_memo_sha256']
assert not audit['independent_external_review']
original=(ROOT/'research/runs/wm-pol-017/check_sources.py').read_text(encoding='utf-8')
assert (HERE/'check_sources.py').read_text(encoding='utf-8')==original.replace('WM-POL-017','WM-OBJ-015')
for file in PACKAGE.iterdir():
    if file.is_file():
        text=file.read_text(encoding='utf-8')
        assert not re.search('[\u2010-\u2015\u2018-\u201f\u00ab\u00bb]',text),file
        assert text.isascii(),file
for file in HERE.iterdir():
    if file.is_file():
        assert not re.search('[\u2010-\u2015\u2018-\u201f\u00ab\u00bb]',file.read_text(encoding='utf-8')),file
for value in (manifest['publication_holds'][0], 'Source and version verification remains incomplete.'):
    assert value in page.read_text(encoding='utf-8'),value
report=dict(model_id='WM-OBJ-015',sequence=338,checked_at=datetime.now(timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ'),valid=True,critical_conflicts=0,counts=validation['counts'],synthesis_sha256=synthesis_digest,package_files={f.name:digest(f) for f in PACKAGE.iterdir() if f.is_file()},checks=['Repository schema and semantic validation','Frozen evidence and audit-plan hashes','PLAN_SCHEMA local adjudication validation','Publication counts, digest and projection equality','Noncanonical reviewable state and visible provider/source holds','ASCII package and plain punctuation','Coordinator checker identical to example except model ID'],direct_http_attempts=0,measured_http_responses=0,holds=adjudication['publication_holds'])
write('local-package.validation.json',report)
(HERE/'HANDOFF.md').write_text('''# WM-OBJ-015 local package handoff

Exactly WM-OBJ-015 (Consumable / Supply), queue sequence 338, is complete
through local publication on 2026-10-07 (Asia/Nicosia). Validation is valid with
zero critical conflicts: 7 sources, 6 bundles, 12 layers, 12 findings,
36 questions, 12 artifacts and 6 proposed local functions.

Package: `publications/wm-obj-015-consumable-supply/`.
Assurance: `reviewable-draft`, noncanonical. See `local-package.validation.json`.
The publication tool's `published` lifecycle denotes the generated package,
not a remote deployment or canonicality claim.

Codex performed source-grounded research and a separate frozen no-tools local
self-audit. Claude and Grok were skipped with zero attempts under the existing
owner waiver. The repository adjudication helpers and PLAN_SCHEMA were used;
the CLI that calls an external provider was not invoked.

The supply entity has explicit unit-or-bounded-quantity granularity. Product,
lot, position and event masters remain external. Issue is not consumption;
condition or availability assertions do not authorize use. All functions are
proposed local evidence/view operations, not implemented physical actions.

The registry has no legacy alias; no legacy reconciliation applies. The
unreviewed supplement was read, qualified against sources and left unchanged.
No relationship-ledger entries apply; candidate neighbor links remain unpinned.

Holds: independent external review; source/full-text/version verification;
qualified sector and jurisdiction profiles; executable schemas and conformance.
Five source documents provided readable web-service text. Two were limited to
official indexed excerpts. EPCIS URL 2.0.1 returned text labelled Release 2.0.
Direct HTTP checks were not attempted: zero attempts, zero measured responses.
The coordinator can run `check_sources.py` outside the sandbox. It is copied
from WM-POL-017 with only the model ID changed. Successful HTTP responses alone
will not close claim-support, version or applicability gates.

Only this run folder and this publication folder were written. Shared state,
log, status, registry and supplements were not edited. No git command, server
operation or deployment was run. `LOG-ROW.md` is ready for coordinator review.
Stop after this model; no work on another model was started.

Validation used:
`C:/Users/archi/.cache/codex-runtimes/codex-primary-runtime/dependencies/python/python.exe`
with `PYTHONDONTWRITEBYTECODE=1` and the same read-only jsonschema copy as
WM-POL-017 via `PYTHONPATH`:
`R:/02_PROJECTS/02_Meta_Models_Platforms/Ver.cy/current/archives/codex-sessions/enterprise-vercy-apple-google-openai-2026-09-21/work/pydeps`.
No dependency installation or repository-tool modification was needed.
''',encoding='utf-8')
(HERE/'LOG-ROW.md').write_text('| 2026-10-07 | WM-OBJ-015 local publication | complete | Sequence 338 Consumable / Supply packaged in publications/wm-obj-015-consumable-supply as a noncanonical reviewable draft. Codex source-grounded research and separate frozen no-tools self-audit completed; validation valid, zero critical conflicts. 7 sources, 6 bundles, 12 layers, 12 findings, 36 questions, 12 artifacts and 6 proposed local functions. Claude and Grok skipped under the owner-authorized single-provider waiver. Product, lot, supply subject and stock position remain distinct; issue is not consumption and local records do not authorize physical release or disposal. Five readable source documents and two indexed-excerpt sources; direct HTTP checks pending with zero attempts. Independent-review, source/version, applicability-profile and executable-conformance holds remain. Shared queue updates are reserved for the coordinator; stopped after this model. |\n',encoding='utf-8')
print(json.dumps(dict(valid=True,critical_conflicts=0,counts=validation['counts'],package=str(PACKAGE)),indent=2))
