"""Verify and finish only the Procurement run and local publication package."""
import csv
import hashlib
import json
import re
from datetime import datetime, timezone
from pathlib import Path

HERE=Path(__file__).resolve().parent
ROOT=HERE.parents[2]
PACKAGE=ROOT/'publications/wm-eco-007-procurement'
NOW=datetime.now(timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ')

def read(path):
    return json.loads(path.read_text(encoding='utf-8'))

def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()

def write(name,value):
    (HERE/name).write_text(json.dumps(value,ensure_ascii=True,indent=2)+'\n',encoding='utf-8')

# The repository page renderer emits display punctuation; normalize this package only.
page=PACKAGE/'index.html'
text=page.read_text(encoding='utf-8')
for old,new in [('\u00b7','-'),('\u2026','...'),('\u2190','&lt;-'),('\u2013','-'),('\u2014','-'),('\u2018',"'"),('\u2019',"'"),('\u201c','"'),('\u201d','"')]:
    text=text.replace(old,new)
page.write_text(text,encoding='utf-8')
agents=PACKAGE/'AGENTS.md'
text=agents.read_text(encoding='utf-8')
if '## Local package assurance' not in text:
    text+='\n## Local package assurance\n\nThis is a locally generated reviewable draft, not a verified remote release or\ncanonical specification. Codex is the sole active provider. Claude and Grok\nwere skipped under the owner waiver; the separate no-tools Codex self-audit\nis not independent review.\n\nIndependent review, source/version verification, legal and private-policy\nprofiles, and executable conformance remain holds. Direct HTTP checks were\nnot run under the owner-reported sandbox restriction: no direct response was\nmeasured. Six source bodies were browser-accessible and two UNCITRAL sources\nused official indexed evidence. Full legal retrieval remains incomplete.\nSee spec.yaml for complete holds; coordinator source checks remain required.\n'
    agents.write_text(text,encoding='utf-8')

queue=HERE/'source-verification.csv'
with queue.open(encoding='utf-8',newline='') as f:
    reader=csv.DictReader(f); fields=reader.fieldnames; rows=list(reader)
for row in rows:
    row['notes']='Direct HTTP unmeasured: not attempted under owner-reported sandbox restriction. Selected claim support reviewed by Codex only; see source-review.md. '+('Official indexed text only; full legal retrieval and version unresolved.' if row['source_id'] in ('SRC-004','SRC-008') else 'Browser body accessible; only cited sections reviewed. Version, applicability and independent verification remain open.')
with queue.open('w',encoding='utf-8',newline='') as f:
    writer=csv.DictWriter(f,fieldnames=fields,lineterminator='\n');writer.writeheader();writer.writerows(rows)

result=read(HERE/'synthesis.result.json')
validation=read(HERE/'synthesis.validation.json')
adjudication=read(HERE/'adjudication.json')
manifest=read(PACKAGE/'publication.json')
spec=json.loads((PACKAGE/'spec.yaml').read_text(encoding='utf-8').split('\n',1)[1])
freeze=read(HERE/'audit-freeze.json')
for name,expected in freeze['sha256'].items():
    assert digest(HERE/name)==expected, name
assert validation['valid'] and not adjudication['critical_conflicts']
assert result['model']['model_id']==manifest['model_id']==spec['metaModel']['id']=='WM-ECO-007'
assert manifest['synthesis_sha256']==spec['publication']['synthesisSha256']==digest(HERE/'synthesis.result.json')
assert manifest['review_state']=='reviewable-draft' and not manifest['canonical_publishable']
assert manifest['providers']==['codex'] and manifest['waived_providers']==['claude','grok']
assert manifest['statistics']==validation['counts']==spec['statistics']
assert spec['structure']==result['structure'] and spec['serviceLayers']==result['service_layers']
assert spec['functions']==result['functions'] and spec['composition']==result['composition']
assert spec['sources']==result['sources']
assert manifest['publication_holds']==spec['researchAdjudication']['publicationHolds']==adjudication['publication_holds']
assert not manifest['runtime_requires']
for file in PACKAGE.iterdir():
    text=file.read_text(encoding='utf-8')
    assert text.isascii(), file
    assert not re.search('[\u2010-\u2015\u2018-\u201f\u00ab\u00bb]',text),file
for file in HERE.iterdir():
    if file.suffix in ('.json','.md','.py','.csv'):
        assert not re.search('[\u2010-\u2015\u2018-\u201f\u00ab\u00bb]',file.read_text(encoding='utf-8')),file
assert (HERE/'check_sources.py').read_text(encoding='utf-8')==(ROOT/'research/runs/wm-pol-017/check_sources.py').read_text(encoding='utf-8').replace('WM-POL-017','WM-ECO-007')

write('local-package.validation.json',dict(model_id='WM-ECO-007',checked_at=NOW,valid=True,critical_conflicts=0,counts=validation['counts'],synthesis_sha256=digest(HERE/'synthesis.result.json'),package_files={p.name:digest(p) for p in PACKAGE.iterdir()},checks=['Repository schema and semantic validation','Frozen evidence and audit-plan schema validation','Model identity, counts and synthesis digest','Exact source, structure, function, composition and service projection','Noncanonical reviewable state and visible provider/source/profile/conformance holds','ASCII package and required punctuation','Source checker matches reference implementation with model identifier adapted'],http_checks='not-run-sandbox-restriction',measured_response_count=0,http_200_count=0))

(HERE/'LOG-ROW.md').write_text('| 2026-10-06 | WM-ECO-007 local publication | complete | Sequence 245 Procurement written to publications/wm-eco-007-procurement as a noncanonical reviewable draft. Codex source-grounded research and separate frozen no-tools self-audit completed; validation valid, zero critical conflicts. 8 sources, 7 bundles, 14 layers, 14 findings, 42 questions, 14 artifacts and 7 proposed local functions. Claude and Grok skipped with zero attempts under the owner-authorized waiver. Legacy cardinality, bid ownership and blanket custody claims reconciled. Direct HTTP checks not run under owner-reported sandbox restriction; zero measured responses. Independent-review, source/version, profile and executable-conformance holds remain. Coordinator source checker and handoff included; shared files untouched. |\n',encoding='utf-8')
(HERE/'HANDOFF.md').write_text('''# WM-ECO-007 local publication handoff

Sequence 245 only is complete through local package generation. Validation is
valid with zero critical conflicts: 8 sources, 7 bundles, 14 layers,
14 findings, 42 questions, 14 artifacts and 7 proposed local functions.

Package: `publications/wm-eco-007-procurement/` contains spec.yaml,
publication.json, AGENTS.md and index.html. Assurance is reviewable-draft and
noncanonical; see local-package.validation.json. Generated published lifecycle
metadata denotes a local distribution package, not evidence of a remote release.

Claude and Grok were skipped with zero attempts under the existing owner waiver.
The local Codex no-tools self-audit is separate but not independent external
review. Repository adjudication PLAN_SCHEMA and helpers were used without
invoking the default external-provider CLI. The frozen evidence hashes and
schema-valid plan are recorded in audit-freeze.json and the audit manifest.

The legacy O7 specification and unreviewed 2026-10-06 supplement were reconciled
as leads. No ownership transfer on opening, mandatory one-to-one award/contract,
universal sealed procedure, universal standstill or blanket audit access is
assumed. Procurement performance, payment, party identity, security enforcement
and dispute masters remain outside the root. Candidate successor links are not
certified runtime bindings.

Holds: independent external review; source/version and full legal verification;
adopted jurisdiction/private-policy, licensing and rights review; executable
schemas, exchange mappings, custody assurance and conformance fixtures.

Direct HTTP requests were not attempted because the owner reported sandbox
blocking. Zero responses and zero HTTP 200 statuses were measured; do not
describe these as observed failures. Six browser bodies were accessible and
two UNCITRAL sources used official indexed evidence. EUR-Lex robot challenges
and incomplete full legal retrieval are recorded in source-review.md.

Coordinator: run `check_sources.py` outside the sandbox, review substantive
source support and versions, and update source-verification.csv with actual
evidence. The checker matches WM-POL-017 except for the model identifier.
Use LOG-ROW.md when consolidating the batch. Shared state, log, status, registry,
supplement and other models were not edited. No Git command, deployment or
server action was run. No next model was started.

Validation used the bundled interpreter at
`C:/Users/archi/.cache/codex-runtimes/codex-primary-runtime/dependencies/python/python.exe`
with PYTHONDONTWRITEBYTECODE=1 and the same existing jsonschema dependency copy
as WM-POL-017 through PYTHONPATH:
`R:/02_PROJECTS/02_Meta_Models_Platforms/Ver.cy/current/archives/codex-sessions/enterprise-vercy-apple-google-openai-2026-09-21/work/pydeps`.
No repository tool was modified and no dependency was installed.
''',encoding='utf-8')
print(json.dumps(dict(valid=True,critical_conflicts=0,counts=validation['counts'],folder=str(PACKAGE),holds=len(manifest['publication_holds']))))
