"""Verify only this local package, then write its coordinator handoff."""
import csv
import hashlib
import html
import json
import re
from datetime import datetime, timezone
from pathlib import Path

HERE=Path(__file__).resolve().parent
ROOT=HERE.parents[2]
PACKAGE=ROOT/'publications/wm-plc-006-point-of-interest'
def read(path): return json.loads(path.read_text(encoding='utf-8'))
def digest(path): return hashlib.sha256(path.read_bytes()).hexdigest()
def write(path,obj): path.write_text(json.dumps(obj,ensure_ascii=True,indent=2)+'\n',encoding='utf-8')

# Normalize generated display punctuation only. Research synthesis stays frozen.
replacements={'\u00b7':'-','\u2026':'...','\u2190':'&lt;-','\u2010':'-','\u2011':'-','\u2012':'-','\u2013':'-','\u2014':'-','\u2015':'-','\u2018':"'",'\u2019':"'",'\u201c':'"','\u201d':'"','\u00ab':'"','\u00bb':'"'}
page=PACKAGE/'index.html'
body=page.read_text(encoding='utf-8')
for old,new in replacements.items(): body=body.replace(old,new)
page.write_text(body,encoding='utf-8')
agents=PACKAGE/'AGENTS.md'
body=agents.read_text(encoding='utf-8')
if '## Local package assurance' not in body:
    body+='\n## Local package assurance\n\nThis is a locally generated, noncanonical reviewable draft. The publication\nlifecycle describes a package, not remote availability. Codex is the sole\nactive provider. Claude and Grok were skipped with zero attempts under the\nowner-authorized waiver; the local no-tools self-audit is not independent\nexternal review. Independent-review, source/version, applicability-profile\nand executable-conformance holds remain visible in spec.yaml.\n\nNo direct source HTTP request was attempted in the sandbox. Zero HTTP 200\nresponses were measured. The coordinator can run the supplied checker; a\nsuccess response does not establish substantive or current-version verification.\n'
    agents.write_text(body,encoding='utf-8')

queue=HERE/'source-verification.csv'
with queue.open(encoding='utf-8',newline='') as f:
    reader=csv.DictReader(f); fields=reader.fieldnames; rows=list(reader)
for row in rows:
    row.update(live_status='unverified',version_status='unverified',claim_support_status='selected-sections-reviewed-by-codex',notes='Browser-readable document; selected sections reviewed, not independent verification. Direct HTTP not attempted under owner-reported sandbox restriction. Coordinator checker pending. See source-review.md for version and applicability limits.')
with queue.open('w',encoding='utf-8',newline='') as f:
    writer=csv.DictWriter(f,fieldnames=fields,lineterminator='\n'); writer.writeheader(); writer.writerows(rows)

result=read(HERE/'synthesis.result.json')
validation=read(HERE/'synthesis.validation.json')
adjudication=read(HERE/'adjudication.json')
publication=read(PACKAGE/'publication.json')
spec=json.loads((PACKAGE/'spec.yaml').read_text(encoding='utf-8').split('\n',1)[1])
freeze=read(HERE/'audit-freeze.json')
for name,expected in freeze['sha256'].items(): assert digest(HERE/name)==expected,name
assert validation['valid'] and not adjudication['critical_conflicts']
assert publication['model_id']==spec['model']['model_id']=='WM-PLC-006'
assert publication['synthesis_sha256']==spec['publication']['synthesisSha256']==digest(HERE/'synthesis.result.json')
assert publication['statistics']==validation['counts']
assert publication['review_state']=='reviewable-draft' and not publication['canonical_publishable']
assert publication['providers']==['codex'] and set(publication['waived_providers'])=={'claude','grok'}
assert spec['structure']==result['structure'] and spec['functions']==result['functions']
assert spec['serviceLayers']==result['service_layers'] and spec['composition']==result['composition']
assert publication['publication_holds']==spec['researchAdjudication']['publicationHolds']
human=html.unescape(page.read_text(encoding='utf-8'))
for hold in publication['publication_holds']: assert hold in human,'hold missing from human page'
assert (HERE/'check_sources.py').read_text(encoding='utf-8')==(ROOT/'research/runs/wm-pol-017/check_sources.py').read_text(encoding='utf-8').replace('WM-POL-017','WM-PLC-006')
input_context=read(HERE/'input-context.json')
assert digest(ROOT/input_context['legacy_path'])==input_context['legacy_sha256']
assert digest(ROOT/input_context['supplement_path'])==input_context['supplement_sha256']
for directory in (HERE,PACKAGE):
    for path in directory.rglob('*'):
        if path.is_file() and path.suffix in ('.json','.yaml','.md','.html','.py','.csv'):
            text=path.read_text(encoding='utf-8')
            assert not re.search('[\u2010-\u2015\u2018-\u201f\u00ab\u00bb]',text),path

report=dict(model_id='WM-PLC-006',sequence=349,checked_at=datetime.now(timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ'),valid=True,critical_conflicts=0,counts=validation['counts'],synthesis_sha256=digest(HERE/'synthesis.result.json'),package_files={p.name:digest(p) for p in PACKAGE.iterdir() if p.is_file()},checks=['Repository schema and semantic validation','Frozen input digests and local adjudication schema','Publication identity, counts and synthesis digest','Exact structure, function, composition and service projections','Noncanonical reviewable state with provider and source holds in machine and human files','Plain punctuation in authored and generated artifacts','Unmodified legacy/supplement inputs','Coordinator checker matches reference except model ID'],direct_http_attempt_count=0,http_200_count=0,source_check_status='deferred to coordinator; no status measured')
write(HERE/'local-package.validation.json',report)
(HERE/'HANDOFF.md').write_text('''# WM-PLC-006 local package handoff

Sequence 349, Point of Interest, complete through local package generation only.
Repository schema and semantic validation are valid with zero critical conflicts.
Counts: 8 sources, 6 bundles, 12 layers, 12 findings, 36 questions, 12 artifacts
and 6 proposed local functions. Package: `publications/wm-plc-006-point-of-interest/`.
Review state: `reviewable-draft`, noncanonical. See `local-package.validation.json`.

Claude and Grok were skipped with zero attempts under the existing owner waiver.
Codex authored source-grounded research, then performed a separate no-tools
self-audit of frozen evidence. The local plan was validated using PLAN_SCHEMA
and helpers from tools/adjudicate_model_research.py; its external-provider CLI
was not invoked. Repository comparison, synthesis, validation and publication
tools completed successfully. Provider attribution is explicit in the package.

Legacy U7 and the unreviewed supplement were reconciled, not adopted as truth.
Their hashes remain unchanged. Address management is outside this POI boundary;
represented features, source listings and the POI retain separate identities.
Candidate neighbor bindings require later pinned review.

Holds: independent external review; direct source/version verification;
applicability and policy profiles; executable schemas, mappings and conformance.
Eight source documents were readable through the web tool with selected sections
reviewed. No direct HTTP checks were attempted under the owner-reported sandbox
restriction, and no HTTP statuses were measured. `check_sources.py` matches the
wm-pol-017 checker except for the model ID. The coordinator can run it outside
the sandbox. HTTP success alone will not close substantive verification holds.

Only this run and its publication package were written. Shared queue, state,
log, registry, supplements and runtime files were not edited. LOG-ROW.md contains
the single row for coordinator use. No git command, deployment, remote server
operation or external-provider attempt was performed. Package URLs are generated
identifiers and do not assert that this run made anything remotely available.

Python used -B to avoid shared bytecode writes and the same read-only jsonschema
dependency copy as wm-pol-017 through PYTHONPATH:
`R:/02_PROJECTS/02_Meta_Models_Platforms/Ver.cy/current/archives/codex-sessions/enterprise-vercy-apple-google-openai-2026-09-21/work/pydeps`.
UTC timestamps can show 2026-10-06; the local research date is 2026-10-07.
No dependency installation or repository tool modification was needed.
''',encoding='utf-8')
(HERE/'LOG-ROW.md').write_text('| 2026-10-07 | WM-PLC-006 local publication | complete | Sequence 349 Point of Interest packaged in publications/wm-plc-006-point-of-interest as a noncanonical reviewable draft. Codex source-grounded research, separate frozen no-tools self-audit, local adjudication and synthesis completed; validation valid, zero critical conflicts. 8 sources, 6 bundles, 12 layers, 12 findings, 36 questions, 12 artifacts and 6 proposed local functions. Claude and Grok skipped with zero attempts under the owner-authorized single-provider waiver. POI, represented feature and source listing identities stay separate; legacy address management remains external. Independent-review, source/version, applicability-profile and executable-conformance holds remain. Eight browser-readable sources; direct HTTP not attempted under the sandbox restriction, no status measured, coordinator checker supplied. Shared bookkeeping is reserved for the coordinator; stopped after this model. |\n',encoding='utf-8')
print(json.dumps(dict(valid=True,counts=validation['counts'],critical_conflicts=0,package=str(PACKAGE))))
