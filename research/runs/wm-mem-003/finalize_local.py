"""Normalize and verify only this local package; write coordinator handoff."""
import csv
import hashlib
import json
import re
from pathlib import Path
HERE=Path(__file__).resolve().parent
ROOT=HERE.parents[2]
PACKAGE=ROOT/'publications/wm-mem-003-interaction-episode'
def read(path):
    return json.loads(path.read_text(encoding='utf-8'))
def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()
def write(path,obj):
    path.write_text(json.dumps(obj,ensure_ascii=True,indent=2)+'\n',encoding='utf-8')

page=PACKAGE/'index.html'
content=page.read_text(encoding='utf-8')
for old,new in [('\u2013','-'),('\u2014','-'),('\u2018',"'"),('\u2019',"'"),('\u201c','"'),('\u201d','"'),('\u00ab','"'),('\u00bb','"'),('\u00b7','-'),('\u2026','...'),('\u2190','&lt;-')]:
    content=content.replace(old,new)
page.write_text(content,encoding='utf-8')
agents=PACKAGE/'AGENTS.md'
content=agents.read_text(encoding='utf-8')
assurance='''
## Local package assurance

This is a locally generated noncanonical reviewable draft. Codex is the sole
active provider. Claude and Grok were skipped with zero attempts under the
owner-authorized waiver; the separate local no-tools self-audit is not
independent external review. Local package generation establishes no remote
availability. Publication status describes the distribution package only.

Independent review, direct source/version verification, adoption-profile review
and executable conformance remain holds. Seven primary documents supplied
selected web-service evidence. Direct HTTP checks were not attempted under the
owner-reported sandbox restriction; every status is unmeasured. The coordinator
checker is in research/runs/wm-mem-003/check_sources.py. Consult the full holds in
spec.yaml before adoption. Do not promote this package to canonical status.

The root is a memory entity describing an interaction, not the interaction
occurrence itself. Preserve separate memory, occurrence, source and revision
identities. History preservation above is subject to the adopting retention and
redaction policy; it never mandates indefinite retention of personal payloads.
All functions are proposed and unimplemented. Candidate parent alignment and
neighbor links require tested bindings before operational use.
'''
if '## Local package assurance' not in content:
    content+=assurance
agents.write_text(content,encoding='utf-8')

queue=HERE/'source-verification.csv'
with queue.open(encoding='utf-8',newline='') as f:
    reader=csv.DictReader(f); fields=reader.fieldnames; rows=list(reader)
for row in rows:
    row.update(live_status='unmeasured-direct-http',version_status='selected-edition-currency-unverified',claim_support_status='selected-sections-reviewed',notes='Selected web-service evidence recorded in source-review.md; zero direct requests. Coordinator HTTP check and substantive version/applicability review pending.')
with queue.open('w',encoding='utf-8',newline='') as f:
    writer=csv.DictWriter(f,fieldnames=fields,lineterminator='\n');writer.writeheader();writer.writerows(rows)

validation=read(HERE/'synthesis.validation.json')
adjudication=read(HERE/'adjudication.json')
synthesis=read(HERE/'synthesis.result.json')
publication=read(PACKAGE/'publication.json')
spec=json.loads((PACKAGE/'spec.yaml').read_text(encoding='utf-8').split('\n',1)[1])
assert validation['valid'] and not adjudication['critical_conflicts']
assert publication['review_state']=='reviewable-draft' and not publication['canonical_publishable']
assert publication['synthesis_sha256']==digest(HERE/'synthesis.result.json')
assert publication['publication_holds']==adjudication['publication_holds']==spec['researchAdjudication']['publicationHolds']
assert spec['model']==synthesis['model'] and spec['structure']==synthesis['structure']
assert spec['functions']==synthesis['functions'] and spec['serviceLayers']==synthesis['service_layers']
assert spec['sources']==synthesis['sources'] and spec['composition']==synthesis['composition']
for name,expected in read(HERE/'audit-freeze.json')['sha256'].items():
    assert digest(HERE/name)==expected, name
expected_checker=(ROOT/'research/runs/wm-pol-017/check_sources.py').read_text(encoding='utf-8').replace('WM-POL-017','WM-MEM-003')
assert (HERE/'check_sources.py').read_text(encoding='utf-8')==expected_checker
for folder in [HERE,PACKAGE]:
    for path in folder.iterdir():
        if path.is_file() and path.suffix in ['.md','.json','.yaml','.html','.csv','.py']:
            txt=path.read_text(encoding='utf-8')
            assert not re.search('[\u2013\u2014\u2018\u2019\u201c\u201d\u00ab\u00bb]',txt), path.name
for hold in adjudication['publication_holds']:
    import html
    assert html.escape(hold) in page.read_text(encoding='utf-8'), 'Missing visible hold'
report=dict(model_id='WM-MEM-003',valid=True,critical_conflicts=0,review_state='reviewable-draft',canonical=False,counts=validation['counts'],package='publications/wm-mem-003-interaction-episode/',checks=['Schema and semantic synthesis validation passed.','Frozen evidence hashes intact.','Package source hash, structure, functions, sources, service layers and composition match synthesis.','Full holds present in specification, manifest and human page; assurance summarized in AGENTS.md.','Requested punctuation restrictions satisfied.','Coordinator checker identical to example except model identifier.'],direct_http_attempts=0,direct_http_status='unmeasured',files={p.name:digest(p) for p in PACKAGE.iterdir() if p.is_file()})
write(HERE/'local-package.validation.json',report)
(HERE/'HANDOFF.md').write_text('''# WM-MEM-003 local publication handoff

Sequence 203 only is complete through local package generation on 2026-10-21.
Validation is valid with zero critical conflicts: 7 primary sources, 6 bundles,
12 layers, 12 findings, 48 questions, 12 artifacts and 6 proposed local functions.
Package: publications/wm-mem-003-interaction-episode/ (version 0.1.0).
Review state: reviewable-draft, noncanonical. See local-package.validation.json.

The root is an episode-memory entity describing a bounded interaction. Memory,
occurrence, session, source message and revision identities remain distinct.
WM-MEM-002 is a candidate alignment, not tested inheritance. The relationship
ledger has no model rows. All twelve neighbor links are explicitly proposed.
No legacy alias/specification or matching card supplement was registered.

Claude and Grok were skipped with zero attempts under the existing waiver.
Codex performed source-grounded research and a separate frozen no-tools local
self-audit. The adjudication helper PLAN_SCHEMA was used locally; the external
adjudication CLI was not invoked. This is not independent external review.

Independent review, direct source/version verification, adoption-profile review
and executable conformance remain holds. All seven sources supplied selected
readable web-service evidence, not full-text or latest-version certification.
Direct HTTP was not attempted under the owner-reported sandbox restriction:
zero attempts, zero measured HTTP 200 responses and all statuses unmeasured.
Run check_sources.py outside the sandbox, then separately adjudicate source
version, applicability and claim-support limits. HTTP success alone is not
substantive verification. The checker matches WM-POL-017 except the model ID.

Only this research run and its publication folder were written. Shared state,
log, status, registry and supplements were not edited. No Git command, server
operation, deployment or external provider pass was run. LOG-ROW.md is ready
for the coordinator. No next model was started.

Repository tools used: validate_model_research.py, compare_model_research.py,
adjudicate_model_research.py helpers, synthesize_model_research.py,
build_source_verification_queue.py and publish_model_research.py.
Validation interpreter:
C:/Users/archi/.cache/codex-runtimes/codex-primary-runtime/dependencies/python/python.exe
with PYTHONDONTWRITEBYTECODE=1 and the same read-only dependency copy as WM-POL-017:
R:/02_PROJECTS/02_Meta_Models_Platforms/Ver.cy/current/archives/codex-sessions/enterprise-vercy-apple-google-openai-2026-09-21/work/pydeps
No dependency was installed and no shared tool was modified.
''',encoding='utf-8')
(HERE/'LOG-ROW.md').write_text('| 2026-10-21 | WM-MEM-003 local publication | complete | Sequence 203 Interaction Episode packaged in publications/wm-mem-003-interaction-episode/ as a noncanonical reviewable draft. Validation valid; zero critical conflicts. 7 primary sources, 6 bundles, 12 layers, 12 findings, 48 questions, 12 artifacts and 6 proposed local functions. Codex source-grounded research and separate frozen no-tools self-audit completed; Claude and Grok skipped with zero attempts under the owner-authorized waiver. Memory entity, interaction occurrence, sessions and source revisions remain distinct. Independent-review, source/version, adoption-profile and executable-conformance holds remain. Selected web-service evidence reviewed for all seven sources; direct HTTP unattempted, statuses unmeasured, coordinator checker prepared. Shared bookkeeping reserved for the coordinator; stopped after this model. |\n',encoding='utf-8')
print(json.dumps(report,indent=2))
