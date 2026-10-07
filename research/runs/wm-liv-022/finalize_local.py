"""Check and document only the authorized WM-LIV-022 local package."""
import csv
import hashlib
import json
import re
from datetime import datetime, timezone
from pathlib import Path

HERE=Path(__file__).resolve().parent
ROOT=HERE.parents[2]
PACKAGE=ROOT/'publications/wm-liv-022-conservation-status-assessment'
NOW=datetime.now(timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ')

def read(path):
    return json.loads(path.read_text(encoding='utf-8'))

def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()

def write(name,value):
    (HERE/name).write_text(json.dumps(value,ensure_ascii=True,indent=2)+'\n',encoding='utf-8')

# Generated display punctuation is normalized without modifying frozen research.
page=PACKAGE/'index.html'
content=page.read_text(encoding='utf-8')
for old,new in [('\u00b7','-'),('\u2026','...'),('\u2190','&lt;-'),('\u2010','-'),('\u2011','-'),('\u2012','-'),('\u2013','-'),('\u2014','-'),('\u2015','-'),('\u2018',"'"),('\u2019',"'"),('\u201c','"'),('\u201d','"')]:
    content=content.replace(old,new)
page.write_text(content,encoding='utf-8')
agents=PACKAGE/'AGENTS.md'
text=agents.read_text(encoding='utf-8')
if '## Local package assurance' not in text:
    text+='\n## Local package assurance\n\nThis is a locally generated, noncanonical reviewable draft. Codex is the sole\nactive research provider. Claude and Grok were skipped under the owner waiver;\nthe separate no-tools self-audit is not independent external review.\n\nIndependent review, source/version verification, operational scheme profiles,\nexecutable conformance and disclosure/rights review remain holds. Seven source\ndocuments opened through the browser service and three were available only as\nindexed excerpts. Direct HTTP was not attempted under the owner-reported\nsandbox restriction; no statuses were measured. All holds are in spec.yaml.\nLocal package generation does not establish remote availability or an\nauthoritative conservation assessment release.\n'
    agents.write_text(text,encoding='utf-8')

queue=HERE/'source-verification.csv'
with queue.open(encoding='utf-8',newline='') as handle:
    reader=csv.DictReader(handle); fields=reader.fieldnames; rows=list(reader)
for row in rows:
    mode='Official indexed excerpts only; full browser retrieval returned 403.' if row['source_id'] in ('SRC-002','SRC-003','SRC-004') else 'Browser document opened; selected sections reviewed locally.'
    row['notes']=mode+' Direct HTTP not attempted; no statuses measured. Claim support is a Codex reading, not independent verification. Version, profile applicability and rights remain open; see source-review.md.'
with queue.open('w',encoding='utf-8',newline='') as handle:
    writer=csv.DictWriter(handle,fieldnames=fields,lineterminator='\n');writer.writeheader();writer.writerows(rows)

result=read(HERE/'synthesis.result.json')
validation=read(HERE/'synthesis.validation.json')
adjudication=read(HERE/'adjudication.json')
manifest=read(PACKAGE/'publication.json')
spec=json.loads((PACKAGE/'spec.yaml').read_text(encoding='utf-8').split('\n',1)[1])
freeze=read(HERE/'audit-freeze.json')
for name,expected in freeze['sha256'].items():
    assert digest(HERE/name)==expected, name
assert validation['valid'] and not adjudication['critical_conflicts']
assert adjudication['input_sha256']['codex']==digest(HERE/'codex.result.json')
assert manifest['synthesis_sha256']==spec['publication']['synthesisSha256']==digest(HERE/'synthesis.result.json')
assert manifest['review_state']=='reviewable-draft' and not manifest['canonical_publishable']
assert manifest['providers']==['codex'] and set(manifest['waived_providers'])=={'claude','grok'}
assert spec['structure']==result['structure'] and spec['serviceLayers']==result['service_layers']
assert spec['functions']==result['functions'] and spec['composition']==result['composition']
assert manifest['statistics']==validation['counts']==spec['statistics']
assert manifest['publication_holds']==spec['researchAdjudication']['publicationHolds']==adjudication['publication_holds']
assert (HERE/'check_sources.py').read_text(encoding='utf-8')==(ROOT/'research/runs/wm-pol-017/check_sources.py').read_text(encoding='utf-8').replace('WM-POL-017','WM-LIV-022')
audit=read(HERE/'adjudication-run.manifest.json')
assert audit['output_sha256']==digest(HERE/'synthesis-plan.json')
assert audit['audit_memo_sha256']==digest(HERE/'no-tools-audit.md')
assert audit['tools_enabled']==[] and not audit['independent_external_review']
for file in PACKAGE.iterdir():
    content=file.read_text(encoding='utf-8')
    assert not re.search('[\u2010-\u2015\u2018-\u201f\u00ab\u00bb]',content),file
    assert content.isascii(),file
    assert 'reviewable' in content,file

write('local-package.validation.json',dict(model_id='WM-LIV-022',sequence=397,checked_at=NOW,valid=True,critical_conflicts=0,counts=validation['counts'],synthesis_sha256=digest(HERE/'synthesis.result.json'),package_files={f.name:digest(f) for f in PACKAGE.iterdir()},checks=['Repository schema and semantic validation','Frozen audit input and output digests','Publication identity, statistics and synthesis hash','Projected structure, functions, composition and services equal synthesis','Noncanonical reviewable state, provider waiver and all holds visible','ASCII package punctuation','Coordinator checker matches required example except model ID'],direct_http_attempted=False,http_200_count=0,http_note='No direct HTTP responses measured; coordinator check remains pending.'))

(HERE/'HANDOFF.md').write_text('''# WM-LIV-022 local publication handoff

Sequence 397 only is complete through local package generation. Validation is
valid with zero critical conflicts: 10 primary sources from 6 organizations,
6 bundles, 12 layers, 12 findings, 48 questions, 24 candidate data elements,
12 artifacts and 6 proposed local functions.

Package: publications/wm-liv-022-conservation-status-assessment/.
Files: spec.yaml, publication.json, AGENTS.md and index.html.
Review state: reviewable-draft, noncanonical. See local-package.validation.json.

Claude and Grok were skipped with zero attempts under the owner-authorized
single-provider waiver. The separate frozen no-tools audit is a local Codex
self-audit and not independent external review. The repository adjudication
schema and helpers were used without invoking its external-provider CLI.

Seven source documents opened through the browser service; three IUCN sources
were reviewed only through official indexed excerpts. Full current criteria,
regional guidance and procedures remain unverified. The 2012 rank methodology
is an explicitly historical example. Direct HTTP was not attempted under the
owner-reported sandbox restriction: zero response statuses and zero HTTP 200
successes were measured. check_sources.py matches the required example except
for the model ID and is ready for coordinator execution outside the sandbox.
HTTP success alone will not establish current version or claim support.

Holds: independent external review; source/version verification; operational
scheme and jurisdiction profiles; nested schemas, mappings and executable
conformance; source rights, consent, sensitive disclosure and retention review.
The synthesis also carries the repository's standard provider-waiver hold.

The root is a versioned assessment entity. Registry Taxon parent is qualified
as a subject reference, not inheritance. Conditional population, habitat and
ecosystem profiles retain separate subject semantics. The supplement is
unchanged and untrusted; reconciliation is documented in source-review.md.
No legacy alias or existing specification reference is registered.

Only this run folder and its publication folder were written. Shared state,
queue, log, registry and supplement updates are reserved for the coordinator.
LOG-ROW.md contains the requested single row. No repository version-control
commands, external-provider passes, deployment or server actions were run.
No other model was processed. Remote publication is not claimed.

Validation used the bundled Python interpreter with -B and the existing
read-only dependency copy supplied through PYTHONPATH:
R:/02_PROJECTS/02_Meta_Models_Platforms/Ver.cy/current/archives/codex-sessions/enterprise-vercy-apple-google-openai-2026-09-21/work/pydeps.
No dependency was installed and no repository tool was modified.
''',encoding='utf-8')
(HERE/'LOG-ROW.md').write_text('| 2026-10-07 | WM-LIV-022 local publication | complete | Sequence 397 Conservation Status Assessment packaged in publications/wm-liv-022-conservation-status-assessment/ as a noncanonical reviewable draft. Codex source-grounded research, separate frozen no-tools self-audit, local adjudication and synthesis completed; validation valid, zero critical conflicts. 10 primary sources, 6 bundles, 12 layers, 12 findings, 48 questions, 12 artifacts and 6 proposed local functions. Claude and Grok skipped with zero attempts under the owner-authorized single-provider waiver. Versioned assessment identity, typed concept/scheme/region bindings, qualified uncertainty and change reasons, and sensitive evidence projections preserve external masters. Independent-review, source/version, operational-profile, conformance and disclosure/rights holds remain. Seven browser documents and three indexed-only sources; direct HTTP not attempted under the owner-reported sandbox restriction, no statuses measured, coordinator checker prepared. Shared bookkeeping deferred to the coordinator; stopped after this model. |\n',encoding='utf-8')
print(json.dumps(dict(valid=True,critical_conflicts=0,counts=validation['counts'],publication=str(PACKAGE))))
