"""Verify and finalize only the WM-MAT-007 local package and handoff."""
import csv
import hashlib
import json
import re
from datetime import datetime, timezone
from pathlib import Path

HERE=Path(__file__).resolve().parent
ROOT=HERE.parents[2]
PACKAGE=ROOT/'publications/wm-mat-007-laboratory-test-analysis'
NOW=datetime.now(timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ')
def read(path):
    return json.loads(path.read_text(encoding='utf-8'))
def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()
def write(name,value):
    (HERE/name).write_text(json.dumps(value,ensure_ascii=True,indent=2)+'\n',encoding='utf-8')

# Normalize publisher display punctuation only; never mutate the frozen evidence.
page=PACKAGE/'index.html'
body=page.read_text(encoding='utf-8')
for old,new in [('\u00b7','-'),('\u2026','...'),('\u2190','&lt;-'),('\u2013','-'),('\u2014','-'),('\u2018',"'"),('\u2019',"'"),('\u201c','"'),('\u201d','"')]:
    body=body.replace(old,new)
page.write_text(body,encoding='utf-8')
agents=PACKAGE/'AGENTS.md'
body=agents.read_text(encoding='utf-8')
if '## Local package assurance' not in body:
    body+='''
## Local package assurance

This locally generated package is a noncanonical reviewable draft. The
publication lifecycle label describes the package, not verified remote
availability. Codex is the sole active research provider. Claude and Grok were
skipped with zero attempts under the owner-authorized waiver. The separate
local no-tools self-audit is not independent external review.

Independent review, source/version verification, adoption profiles and
executable conformance remain holds. Direct HTTP checks were not attempted
under the owner-reported sandbox restriction; no response status or byte hash
was measured. Selected web-tool content review is documented in the research
run. The coordinator can run its check_sources.py outside the sandbox.

The functions are proposed and unimplemented. Do not infer laboratory
accreditation, scientific validity or authority to release a result from this
package. Specimen custody, method studies, shared runs and downstream decisions
remain independently governed.
'''
    agents.write_text(body,encoding='utf-8')

queue=HERE/'source-verification.csv'
with queue.open(encoding='utf-8',newline='') as f:
    reader=csv.DictReader(f); fields=reader.fieldnames; rows=list(reader)
for row in rows:
    row['notes']='Selected web-tool content reviewed by Codex, not independently. Direct HTTP not attempted under owner-reported sandbox restriction; no status or response hash measured. See source-review.md for per-source limitations. Coordinator checker prepared.'
with queue.open('w',encoding='utf-8',newline='') as f:
    writer=csv.DictWriter(f,fieldnames=fields,lineterminator='\n'); writer.writeheader(); writer.writerows(rows)

result=read(HERE/'synthesis.result.json')
validation=read(HERE/'synthesis.validation.json')
adjudication=read(HERE/'adjudication.json')
manifest=read(PACKAGE/'publication.json')
spec=json.loads((PACKAGE/'spec.yaml').read_text(encoding='utf-8').split('\n',1)[1])
freeze=read(HERE/'audit-freeze.json')
for name,expected in freeze['sha256'].items():
    assert digest(HERE/name)==expected, name
audit=read(HERE/'adjudication-run.manifest.json')
assert audit['output_sha256']==digest(HERE/'synthesis-plan.json')
assert audit['audit_memo_sha256']==digest(HERE/'no-tools-audit.md')
assert validation['valid'] and not adjudication['critical_conflicts']
sha=digest(HERE/'synthesis.result.json')
assert manifest['synthesis_sha256']==spec['publication']['synthesisSha256']==sha
assert manifest['review_state']=='reviewable-draft' and not manifest['canonical_publishable']
assert manifest['statistics']==validation['counts']
assert spec['structure']==result['structure']
assert spec['serviceLayers']==result['service_layers']
assert spec['researchAdjudication']['publicationHolds']==adjudication['publication_holds']
assert manifest['publication_holds']==adjudication['publication_holds']
assert len(rows)==validation['counts']['sources']
assert all(r['live_status']=='unverified' for r in rows)
checker=(ROOT/'research/runs/wm-pol-017/check_sources.py').read_text(encoding='utf-8').replace('WM-POL-017','WM-MAT-007')
assert (HERE/'check_sources.py').read_text(encoding='utf-8')==checker
for file in PACKAGE.iterdir():
    body=file.read_text(encoding='utf-8')
    assert body.isascii(),file
    assert not re.search('[\u2010-\u2015\u2018-\u201f\u00ab\u00bb]',body),file
for file in HERE.iterdir():
    if file.suffix in ('.json','.md','.py','.csv'):
        assert not re.search('[\u2010-\u2015\u2018-\u201f\u00ab\u00bb]',file.read_text(encoding='utf-8')),file
write('local-package.validation.json',dict(model_id='WM-MAT-007',sequence=322,checked_at=NOW,valid=True,critical_conflicts=0,counts=validation['counts'],synthesis_sha256=sha,package_files={f.name:digest(f) for f in PACKAGE.iterdir()},checks=['Repository research schema and semantic validation','Frozen evidence digests and local audit plan binding','Publication identity, synthesis digest and counts','Structure and service projection equality','Reviewable state, noncanonical flag and full holds','ASCII publication content and plain punctuation','Checker equivalent to WM-POL-017 except model ID'],direct_http_attempted_count=0,direct_http_200_count=0,http_limitation='Direct HTTP not attempted under owner-reported sandbox restriction; status unmeasured.'))

handoff='''# WM-MAT-007 local publication handoff

Exactly WM-MAT-007 (Laboratory Test / Analysis), sequence 322, is complete
through local package generation on 2026-10-07 local time. Validation is valid
with zero critical conflicts: 8 sources, 6 bundles, 12 layers, 12 findings,
48 questions, 12 artifacts and 6 proposed local functions.

Package: publications/wm-mat-007-laboratory-test-analysis/.
Files include spec.yaml, publication.json, AGENTS.md and the human index.html.
The state is reviewable-draft and noncanonical. The generated publication
lifecycle is not a claim that the package is available on a remote server.
See local-package.validation.json for digest and projection checks.

Claude and Grok were skipped with zero attempts under the owner override and
existing single-provider waiver. The Codex result was validated and frozen,
then assessed in a separate local no-tools self-audit. The local audit plan
was checked using PLAN_SCHEMA from tools/adjudicate_model_research.py; its
external-provider CLI was not invoked. Repository comparison, synthesis,
validation, source-queue and publication tools completed successfully.

The model keeps one persistent test identity while specimen, method,
instrument and shared-run masters stay external. The registry sample parent
is qualified as contextual placement rather than specimen inheritance; the
incoming clinical specimen relationship is preserved. The registry has no
legacy alias. The unreviewed supplement was read and reconciled as a lead,
then left unchanged.

Holds remain for independent external review, source/version verification,
sector and jurisdiction profiles, and executable conformance. The source
review records selected web-tool access for eight admitted URLs. Direct HTTP
was not attempted under the owner-reported sandbox restriction: zero measured
HTTP 200 responses, with all direct statuses unmeasured. Run check_sources.py
outside the sandbox and inspect content/challenge/version evidence before
closing the source hold. ISO full normative text, linked WHO files and
qualitative validation evidence remain incomplete.

Only this run and its publication folder were written. Shared STATE.json,
LOG.md, status.csv, registry and supplements were not edited. No git command,
external-provider call, deployment, server action or remote write was run.
The branch and tree were not inspected with git under the explicit prohibition.
The coordinator owns integration and shared bookkeeping. LOG-ROW.md contains
the prepared single table row. No next model was started.

Validation used:
- C:/Users/archi/.cache/codex-runtimes/codex-primary-runtime/dependencies/python/python.exe
- Existing read-only jsonschema dependencies through PYTHONPATH:
  R:/02_PROJECTS/02_Meta_Models_Platforms/Ver.cy/current/archives/codex-sessions/enterprise-vercy-apple-google-openai-2026-09-21/work/pydeps
- Python -B prevented bytecode writes outside the permitted folders.

No repository tool was modified and no dependency was installed. There is no
blocking problem beyond the explicit review and source-verification holds.
'''
(HERE/'HANDOFF.md').write_text(handoff,encoding='utf-8')
row='| 2026-10-07 | WM-MAT-007 local publication | complete | Sequence 322 Laboratory Test / Analysis written to publications/wm-mat-007-laboratory-test-analysis as a noncanonical reviewable draft. Codex source-grounded research, separate frozen no-tools self-audit, local adjudication and synthesis completed; validation valid, zero critical conflicts. 8 sources, 6 bundles, 12 layers, 12 findings, 48 questions, 12 artifacts and 6 proposed local functions. Claude and Grok skipped with zero attempts under the owner-authorized single-provider waiver. Persistent test identity, external specimen and method masters, shared run references, typed results, qualified release and correction lineage. Independent-review, source/version, adoption-profile and executable-conformance holds remain. Direct HTTP unattempted under owner-reported sandbox restriction; all statuses unmeasured and coordinator checker prepared. Shared bookkeeping deferred to the coordinator. |\n'
(HERE/'LOG-ROW.md').write_text(row,encoding='utf-8')
print(json.dumps(dict(valid=True,critical_conflicts=0,counts=validation['counts'],publication=str(PACKAGE))))
