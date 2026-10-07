"""Verify this package, document handoff and leave shared files untouched."""
import csv
import hashlib
import json
import re
from datetime import datetime, timezone
from pathlib import Path

HERE=Path(__file__).resolve().parent
ROOT=HERE.parents[2]
PACKAGE=ROOT/'publications/wm-plc-005-settlement-urban-form'
def read(path): return json.loads(path.read_text(encoding='utf-8'))
def digest(path): return hashlib.sha256(path.read_bytes()).hexdigest()

# Generated display punctuation only; never modify frozen synthesis bytes.
page=PACKAGE/'index.html'
content=page.read_text(encoding='utf-8')
for old,new in [('\u00b7','-'),('\u2026','...'),('\u2190','&lt;-'),('\u2010','-'),('\u2011','-'),('\u2012','-'),('\u2013','-'),('\u2014','-'),('\u2015','-'),('\u2018',"'"),('\u2019',"'"),('\u201c','"'),('\u201d','"')]:
    content=content.replace(old,new)
page.write_text(content,encoding='utf-8')
agents=PACKAGE/'AGENTS.md'
text=agents.read_text(encoding='utf-8')
if '## Local package assurance' not in text:
    text+='\n## Local package assurance\n\nThis is a locally generated noncanonical reviewable draft. Package lifecycle\nmetadata does not establish remote availability. Codex is the sole active\nprovider; Claude and Grok were skipped with zero attempts under the owner\nwaiver. The separate local no-tools self-audit is not independent review.\n\nIndependent-review, source/version, adopting-profile and executable-conformance\nholds remain. Five source documents were browser-readable with selected\nsections reviewed; CityGML has indexed-excerpt support only. Direct HTTP was\nnot attempted under the owner-reported sandbox restriction. All six statuses\nare unmeasured. See spec.yaml for the complete publication holds.\n'
    agents.write_text(text,encoding='utf-8')

queue=HERE/'source-verification.csv'
with queue.open(encoding='utf-8',newline='') as f:
    reader=csv.DictReader(f); fields=reader.fieldnames; rows=list(reader)
for row in rows:
    row['live_status']='unmeasured'
    row['version_status']='unverified-current'
    row['claim_support_status']='selected-concepts-reviewed-by-codex'
    row['notes']='Direct HTTP not attempted under owner-reported sandbox block; coordinator checker prepared. '+('Official indexed excerpts only; full CityGML document retrieval unresolved. ' if row['source_id']=='SRC-002' else 'Browser-readable document; only cited sections reviewed. ')+'See source-review.md; independent review and current-version/applicability verification remain open.'
with queue.open('w',encoding='utf-8',newline='') as f:
    writer=csv.DictWriter(f,fieldnames=fields,lineterminator='\n');writer.writeheader();writer.writerows(rows)

result=read(HERE/'synthesis.result.json')
validation=read(HERE/'synthesis.validation.json')
adj=read(HERE/'adjudication.json')
manifest=read(PACKAGE/'publication.json')
spec=json.loads((PACKAGE/'spec.yaml').read_text(encoding='utf-8').split('\n',1)[1])
sha=digest(HERE/'synthesis.result.json')
assert validation['valid'] and not adj['critical_conflicts']
assert manifest['synthesis_sha256']==spec['publication']['synthesisSha256']==sha
assert manifest['review_state']=='reviewable-draft' and not manifest['canonical_publishable']
assert spec['structure']==result['structure'] and spec['serviceLayers']==result['service_layers']
assert manifest['statistics']==validation['counts']
assert all(h in spec['researchAdjudication']['publicationHolds'] for h in manifest['publication_holds'])
assert adj['input_sha256']['codex']==digest(HERE/'codex.result.json')
freeze=read(HERE/'audit-freeze.json')
for name,expected in freeze['sha256'].items(): assert digest(HERE/name)==expected,name
expected_checker=(ROOT/'research/runs/wm-pol-017/check_sources.py').read_text(encoding='utf-8').replace('WM-POL-017','WM-PLC-005')
assert (HERE/'check_sources.py').read_text(encoding='utf-8')==expected_checker
for file in PACKAGE.iterdir():
    if file.is_file():
        text=file.read_text(encoding='utf-8')
        assert not re.search('[\u2010-\u2015\u2018-\u201f\u00ab\u00bb]',text),file
        assert text.isascii(),file

handoff='''# WM-PLC-005 local publication handoff

Exactly sequence 348 completed through local package generation. Validation is
valid with zero critical conflicts. Counts: 6 sources, 6 bundles, 12 layers,
12 findings, 48 questions, 12 artifacts and 6 proposed local functions.

Package: publications/wm-plc-005-settlement-urban-form/.
Review state: reviewable-draft, noncanonical. See local-package.validation.json.
The publication lifecycle in generated metadata describes the package; remote
availability is not asserted.

Codex source-grounded research, comparison, separate frozen no-tools self-audit,
local adjudication-plan validation and deterministic synthesis are complete.
Claude and Grok were skipped with zero attempts under the existing waiver.
The adjudication CLI was not invoked; its PLAN_SCHEMA, compact_result and
frozen_context helpers were used locally. No independent provider review exists.

The legacy U4 specification and unreviewed supplement were reconciled as leads.
See boundary-design.md for rejected universal containment, tiling, contiguity,
automatic openness and legacy conformance assumptions. Settlement is the entity;
form observations and statistical classifications remain qualified views.

Holds: independent external review; source/version verification; adopting-profile
review; executable schemas, mappings and conformance. Five source documents were
browser-readable with selected sections reviewed, and CityGML was available only
through official indexed excerpts. Direct HTTP was not attempted because the
owner reported the sandbox block. Six statuses are unmeasured; zero measured
HTTP 200 responses does not mean six failed requests.

The coordinator can run check_sources.py outside the sandbox. It is the
WM-POL-017 implementation with only the model ID changed. Follow with substantive
content, version, licensing and applicability review; HTTP success alone does
not close those holds. source-verification.csv records the remaining work.

Only this run and its publication folder were written. Shared queue, state,
log, registry, supplements and tools were not edited. No git command, external
provider pass, deployment or server action was performed. LOG-ROW.md contains
the proposed single bookkeeping row; the coordinator handles shared updates.
No other model was started.

Validation used the bundled interpreter:
C:/Users/archi/.cache/codex-runtimes/codex-primary-runtime/dependencies/python/python.exe
with PYTHONDONTWRITEBYTECODE=1 and the same read-only jsonschema copy as
WM-POL-017 through PYTHONPATH:
R:/02_PROJECTS/02_Meta_Models_Platforms/Ver.cy/current/archives/codex-sessions/enterprise-vercy-apple-google-openai-2026-09-21/work/pydeps

Human run date is 2026-10-07 in Asia/Nicosia. Machine timestamps preserve the
actual UTC clock, which was still 2026-10-06 during this run.
'''
(HERE/'HANDOFF.md').write_text(handoff,encoding='utf-8')
(HERE/'LOG-ROW.md').write_text('| 2026-10-07 | WM-PLC-005 local publication | complete | Sequence 348 Settlement / Urban Form packaged in publications/wm-plc-005-settlement-urban-form as a noncanonical reviewable draft. Codex source-grounded research, separate frozen no-tools self-audit, local adjudication and synthesis completed; validation valid, zero critical conflicts. 6 sources, 6 bundles, 12 layers, 12 findings, 48 questions, 12 artifacts and 6 proposed local functions. Claude and Grok skipped with zero attempts under the owner-authorized single-provider waiver. Persistent settlement identity, alternative extents, optional subdivisions, qualified measurements and change preserve external masters. Legacy universal containment, parcel tiling and automatic openness rejected. Five browser-readable source documents and one indexed-excerpt source; direct HTTP unattempted and unmeasured, coordinator checker prepared. Independent-review, source/version, adopting-profile and executable-conformance holds remain. Shared bookkeeping reserved for the coordinator; stopped after this model. |\n',encoding='utf-8')
for file in HERE.iterdir():
    if file.is_file():
        text=file.read_text(encoding='utf-8')
        assert not re.search('[\u2010-\u2015\u2018-\u201f\u00ab\u00bb]',text),file
report=dict(model_id='WM-PLC-005',checked_at=datetime.now(timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ'),valid=True,critical_conflicts=0,counts=validation['counts'],synthesis_sha256=sha,package_files={p.name:digest(p) for p in PACKAGE.iterdir() if p.is_file()},checks=['Repository schema and semantic validation','Frozen audit input and result hashes intact','Local plan conforms to repository PLAN_SCHEMA','Publication identity, counts and synthesis digest','Projected structure and service rules match synthesis','Noncanonical review state and visible holds','Package ASCII and plain punctuation','Coordinator HTTP checker identical except model ID'],http_attempts=0,http_200_count=0,http_status='unmeasured')
(HERE/'local-package.validation.json').write_text(json.dumps(report,indent=2)+'\n',encoding='utf-8')
print(json.dumps(report,indent=2))
