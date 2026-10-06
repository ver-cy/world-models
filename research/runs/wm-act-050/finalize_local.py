"""Verify and hand off only WM-ACT-050; never update shared bookkeeping."""
import csv
import hashlib
import json
import re
from datetime import datetime, timezone
from pathlib import Path

HERE=Path(__file__).resolve().parent
ROOT=HERE.parents[2]
PACKAGE=ROOT/'publications/wm-act-050-environmental-impact-assessment'
NOW=datetime.now(timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ')
def read(path):
    return json.loads(path.read_text(encoding='utf-8'))
def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()
def write(name,value):
    (HERE/name).write_text(json.dumps(value,ensure_ascii=True,indent=2)+'\n',encoding='utf-8')

# Normalize only generated display punctuation, preserving frozen evidence.
page=PACKAGE/'index.html'
content=page.read_text(encoding='utf-8')
for old,new in [('\u00b7','-'),('\u2026','...'),('\u2190','&lt;-'),('\u2013','-'),('\u2014','-'),('\u2018',"'"),('\u2019',"'"),('\u201c','"'),('\u201d','"')]:
    content=content.replace(old,new)
page.write_text(content,encoding='utf-8')
agents=PACKAGE/'AGENTS.md'
assurance='''
## Local package assurance

This package was generated locally as a noncanonical reviewable draft. Codex
is the sole active provider. Claude and Grok were skipped with zero attempts
under the owner waiver. The separate no-tools self-audit is not independent
external review. The four substantive holds are independent review, source and
version verification, jurisdiction and sector profiles, and executable
conformance. Full hold text is in spec.yaml and publication.json.

Five source URLs were readable through browser text and two UNECE pages through
indexed official content. Direct HTTP was not attempted under the owner-reported
sandbox restriction; no HTTP status was measured. The coordinator's checker is
research/runs/wm-act-050/check_sources.py. Local generation does not establish
remote availability. See the run HANDOFF.md for evidence and validation.

For this case, history preservation is subject to applicable retention and
lawful payload disposal; keep only lawful minimal tombstones. Registration pins
proposal/profile inputs; existing-case mutation also checks the case revision.
Candidate object groups and named master references require implementation
schemas and actual bindings before operational use.
'''
current=agents.read_text(encoding='utf-8')
if '## Local package assurance' not in current:
    agents.write_text(current+assurance,encoding='utf-8')

queue=HERE/'source-verification.csv'
with queue.open(encoding='utf-8',newline='') as handle:
    reader=csv.DictReader(handle); fields=reader.fieldnames; rows=list(reader)
for row in rows:
    row['live_status']='unverified'
    row['version_status']='unverified'
    row['claim_support_status']='selected-claims-reviewed-by-codex'
    row['notes']='Direct HTTP not attempted under owner-reported sandbox block; no measured status. '+('Indexed official content only after browser-open failure; full retrieval unresolved.' if row['source_id'] in ('SRC-003','SRC-004') else 'Browser document text available; review limited to selected sections.')+' See source-review.md; current applicability and independent verification remain open.'
with queue.open('w',encoding='utf-8',newline='') as handle:
    writer=csv.DictWriter(handle,fieldnames=fields,lineterminator='\n'); writer.writeheader(); writer.writerows(rows)

result=read(HERE/'synthesis.result.json')
validation=read(HERE/'synthesis.validation.json')
adjudication=read(HERE/'adjudication.json')
manifest=read(PACKAGE/'publication.json')
spec=json.loads((PACKAGE/'spec.yaml').read_text(encoding='utf-8').split('\n',1)[1])
assert validation['valid'] and not adjudication['critical_conflicts']
assert manifest['model_id']==spec['metaModel']['id']=='WM-ACT-050'
assert manifest['review_state']=='reviewable-draft' and not manifest['canonical_publishable']
assert manifest['synthesis_sha256']==spec['publication']['synthesisSha256']==digest(HERE/'synthesis.result.json')
assert manifest['statistics']==spec['statistics']==validation['counts']
assert spec['structure']==result['structure'] and spec['serviceLayers']==result['service_layers']
assert manifest['publication_holds']==spec['researchAdjudication']['publicationHolds']==adjudication['publication_holds']
assert manifest['providers']==['codex'] and set(manifest['waived_providers'])=={'claude','grok'}
freeze=read(HERE/'audit-freeze.json')
for name,expected in freeze['sha256'].items():
    assert digest(HERE/name)==expected, name
audit=read(HERE/'adjudication-run.manifest.json')
assert audit['output_sha256']==digest(HERE/'synthesis-plan.json')
assert audit['audit_memo_sha256']==digest(HERE/'no-tools-audit.md')
assert (HERE/'check_sources.py').read_text(encoding='utf-8')==(ROOT/'research/runs/wm-pol-017/check_sources.py').read_text(encoding='utf-8').replace('WM-POL-017','WM-ACT-050')
for file in PACKAGE.iterdir():
    if file.is_file():
        value=file.read_text(encoding='utf-8')
        assert not re.search('[\u2010-\u2015\u2018-\u201f\u00ab\u00bb]',value),file
        assert value.isascii(),file
for hold in adjudication['publication_holds']:
    # Human page must expose every hold, allowing HTML escaping.
    import html
    assert html.escape(hold) in content or hold in html.unescape(content)
write('local-package.validation.json',dict(model_id='WM-ACT-050',checked_at=NOW,valid=True,critical_conflicts=0,counts=validation['counts'],synthesis_sha256=digest(HERE/'synthesis.result.json'),package_files={p.name:digest(p) for p in PACKAGE.iterdir() if p.is_file()},checks=['Repository schema and semantic validation','Frozen evidence and audit manifest digests','Publication identity, counts, projected structure and service rules','Reviewable state, provider waiver and all visible holds','Generated package ASCII punctuation','Coordinator checker matches reference except model ID'],direct_http_attempted=False,http_statuses_measured=0))

handoff='''# WM-ACT-050 local publication handoff

Queue sequence 286, Environmental Impact Assessment, is complete through local
package generation only. Validation is valid with zero critical conflicts:
7 primary sources from 5 organizations, 6 bundles, 12 layers, 24 findings,
72 questions, 24 artifacts and 6 proposed local functions.

Package: `publications/wm-act-050-environmental-impact-assessment/`.
Files: spec.yaml, publication.json, AGENTS.md and index.html.
Review state: reviewable-draft, noncanonical. Repository validation and local
package checks are recorded in synthesis.validation.json and
local-package.validation.json.

Codex authored source-grounded research and completed a separate frozen no-tools
self-audit. The local plan was checked against PLAN_SCHEMA from
tools/adjudicate_model_research.py using the reference helper pattern. Its
external-provider CLI was not invoked. Claude and Grok were skipped with zero
attempts under the owner override; provider-attempts.json records this.

The root is a persistent assessment case, distinct from the project, report,
legal procedure definition, consent, specialist assessment and monitoring
programme. Preliminary screening can end without a full EIA. Optional formal
scoping, uncertain evidence, residual impacts and conclusion currency are
explicit. There is no legacy alias. The unreviewed supplement was reconciled
as a lead only and was not edited. See source-review.md.

Four substantive holds remain: independent review; source and version checks;
jurisdiction and sector profiles; executable conformance and pinned bindings.
The publication also carries the synthesizer's standard waiver reminder.
Five URLs yielded browser text and two UNECE pages yielded indexed official
content after browser opens failed. Direct HTTP was not attempted under the
owner-reported sandbox block, so no HTTP statuses were measured. The checker
is identical to wm-pol-017/check_sources.py except the model ID. The coordinator
should run it outside the sandbox; a successful response alone does not close
substantive, legal-version or applicability checks.

Only this run and its publication folder were written. Shared state, log,
status, registry and supplements were not changed. No Git command, deployment
or server action was performed. LOG-ROW.md contains the single row for the
coordinator. No next model was started.

Validation used the bundled interpreter at
`C:/Users/archi/.cache/codex-runtimes/codex-primary-runtime/dependencies/python/python.exe`
and the existing read-only dependency directory through PYTHONPATH:
`R:/02_PROJECTS/02_Meta_Models_Platforms/Ver.cy/current/archives/codex-sessions/enterprise-vercy-apple-google-openai-2026-09-21/work/pydeps`.
PYTHONDONTWRITEBYTECODE=1 prevented writes to shared tool cache directories.
No dependency was installed and no repository tool was modified.
'''
(HERE/'HANDOFF.md').write_text(handoff,encoding='utf-8')
row='| 2026-10-06 | WM-ACT-050 local publication | complete | Sequence 286 Environmental Impact Assessment written to publications/wm-act-050-environmental-impact-assessment as a noncanonical reviewable draft. Codex source-grounded research, separate frozen no-tools self-audit, local adjudication and synthesis completed; validation valid, zero critical conflicts. 7 primary sources, 6 bundles, 12 layers, 24 findings, 72 questions, 24 artifacts and 6 proposed local functions. Claude and Grok skipped with zero attempts under the single-provider waiver. Persistent assessment case separates screening, report, reasoned conclusion, consent and monitoring masters. Independent-review, source/version, jurisdiction-profile and executable-conformance holds remain visible. Five sources browser-readable and two UNECE pages reviewed through indexed official text. Direct HTTP not attempted under owner-reported sandbox restriction; no statuses measured and coordinator checker prepared. Shared bookkeeping deferred to the coordinator. |\n'
(HERE/'LOG-ROW.md').write_text(row,encoding='utf-8')
print(json.dumps(dict(valid=True,critical_conflicts=0,counts=validation['counts'],publication_folder=str(PACKAGE),holds=len(adjudication['publication_holds']))))
