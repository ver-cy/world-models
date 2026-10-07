"""Verify and finalize only the Population run and its local publication package."""
import csv
import hashlib
import json
import re
from datetime import datetime, timezone
from pathlib import Path
HERE=Path(__file__).resolve().parent
ROOT=HERE.parents[2]
PACKAGE=ROOT/'publications/wm-liv-003-population'
NOW=datetime.now(timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ')
def read(path):
    return json.loads(path.read_text(encoding='utf-8'))
def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()
def write(name,data):
    (HERE/name).write_text(json.dumps(data,ensure_ascii=True,indent=2)+'\n',encoding='utf-8')

# Repository publisher display punctuation is normalized in this package only.
page=PACKAGE/'index.html'
content=page.read_text(encoding='utf-8')
for old,new in [('\u00b7','-'),('\u2026','...'),('\u2190','&lt;-'),('\u2013','-'),('\u2014','-'),('\u2018',"'"),('\u2019',"'"),('\u201c','"'),('\u201d','"')]:
    content=content.replace(old,new)
content=content.replace('<strong>Published.</strong>','<strong>Local reviewable-draft package.</strong> Generated locally; remote availability is not asserted.')
page.write_text(content,encoding='utf-8')
agents=PACKAGE/'AGENTS.md'
text=agents.read_text(encoding='utf-8')
if '## Local package assurance' not in text:
    text+='''
## Local package assurance

Generated locally for review. Codex is the sole active provider. Claude and
Grok were skipped under the owner-authorized waiver with zero attempts. The
separate frozen no-tools self-audit is not independent external review.

Independent review, live source/version verification, taxon-specific profiles,
rights and disclosure policy, and executable conformance remain holds. Seven
source pages supported selected browser passage review; IUCN evidence was
indexed text only. Direct HTTP checks are unrun: zero measured HTTP 200
responses, not eight failed requests. See spec.yaml for the complete holds.
Local package generation does not establish remote availability or canonicality.
'''
    agents.write_text(text,encoding='utf-8')

queue=HERE/'source-verification.csv'
with queue.open(encoding='utf-8',newline='') as handle:
    reader=csv.DictReader(handle); fields=reader.fieldnames; rows=list(reader)
for row in rows:
    row['live_status']='unverified'
    row['version_status']='unverified'
    row['claim_support_status']='selected-indexed-text-reviewed' if row['source_id']=='SRC-005' else 'selected-browser-passages-reviewed'
    row['notes']='Codex-only review; see source-review.md. Direct HTTP not run due stated sandbox restriction; coordinator checker prepared. Current version and license verification remain open. '+('Browser open failed; selected official indexed text only.' if row['source_id']=='SRC-005' else 'Browser content access is not direct HTTP verification or a full-document audit.')
with queue.open('w',encoding='utf-8',newline='') as handle:
    writer=csv.DictWriter(handle,fieldnames=fields,lineterminator='\n');writer.writeheader();writer.writerows(rows)

result=read(HERE/'synthesis.result.json')
validation=read(HERE/'synthesis.validation.json')
adjudication=read(HERE/'adjudication.json')
manifest=read(PACKAGE/'publication.json')
spec=json.loads((PACKAGE/'spec.yaml').read_text(encoding='utf-8').split('\n',1)[1])
synthesis_digest=digest(HERE/'synthesis.result.json')
assert validation['valid'] and not adjudication['critical_conflicts']
assert manifest['model_id']==spec['metaModel']['id']=='WM-LIV-003'
assert manifest['synthesis_sha256']==spec['publication']['synthesisSha256']==synthesis_digest
assert manifest['review_state']=='reviewable-draft' and not manifest['canonical_publishable']
assert manifest['providers']==['codex'] and set(manifest['waived_providers'])=={'claude','grok'}
assert manifest['statistics']==validation['counts']
assert spec['structure']==result['structure'] and spec['serviceLayers']==result['service_layers']
assert spec['model']==result['model'] and spec['functions']==result['functions'] and spec['composition']==result['composition']
assert manifest['publication_holds']==spec['researchAdjudication']['publicationHolds']==adjudication['publication_holds']
for hold in manifest['publication_holds']:
    assert hold in content
freeze=read(HERE/'audit-freeze.json')
for name,expected in freeze['sha256'].items():
    assert digest(HERE/name)==expected, name
audit_manifest=read(HERE/'adjudication-run.manifest.json')
assert audit_manifest['output_sha256']==digest(HERE/'synthesis-plan.json')
assert audit_manifest['audit_memo_sha256']==digest(HERE/'no-tools-audit.md')
assert (HERE/'check_sources.py').read_text(encoding='utf-8')==(ROOT/'research/runs/wm-pol-017/check_sources.py').read_text(encoding='utf-8').replace('WM-POL-017','WM-LIV-003')
for file in PACKAGE.iterdir():
    body=file.read_text(encoding='utf-8')
    assert body.isascii(), file
    assert not re.search('[\u2010-\u2015\u2018-\u201f\u00ab\u00bb]',body), file
write('local-package.validation.json',dict(model_id='WM-LIV-003',checked_at=NOW,valid=True,critical_conflicts=0,counts=validation['counts'],synthesis_sha256=synthesis_digest,package_files={f.name:digest(f) for f in PACKAGE.iterdir()},checks=['Repository research schema and semantic validation','Frozen evidence and adjudication hashes','Publication identity, synthesis digest and counts','Exact structure, functions, model, composition and service projection','Reviewable state, noncanonical flag and visible holds','Package ASCII punctuation','Prepared checker matches example except model ID'],http_200_count=0,http_status='not-run; coordinator verification required'))
(HERE/'HANDOFF.md').write_text('''# WM-LIV-003 local publication handoff

Exactly queue sequence 384, Population, is complete through local package
generation. Validation is valid, with zero critical conflicts: 8 sources,
6 bundles, 12 layers, 12 findings, 36 questions, 12 artifacts and 6 proposed
local record functions. Package: publications/wm-liv-003-population/.
Research state is reviewable-draft, noncanonical. See local-package.validation.json.

Both legacy P6 and P7 specifications were reconciled as untrusted inputs.
The unreviewed supplement was left unchanged. The model represents a delimited
single-species group, separates observations from estimates and projections,
and references taxa, individuals, habitat and assessments without owning their
operations. Sensitive disclosure and field interventions require separate authority.

Claude and Grok were skipped with zero attempts under the owner override and
existing single-provider waiver. Codex source research was validated, frozen,
audited in a separate no-tools phase, adjudicated through the repository plan
schema and helpers, then synthesized and validated by the repository tools.
The Claude-launching adjudication CLI was not called.

Holds remain: independent external review; current source/version and license
verification; taxon-specific methods; actual rights, disclosure and jurisdiction
policies; executable schemas, mappings and conformance fixtures. Seven browser
pages were available for selected passage review. IUCN support was limited to
official indexed text; full browser retrieval failed. Direct HTTP checks were
not attempted because the owner states they are blocked in the sandbox.
Zero measured HTTP 200 responses does not mean eight failed requests.

The coordinator can run research/runs/wm-liv-003/check_sources.py outside the
sandbox. It matches the completed-example checker except for the model ID.
Its output overwrites source-http-checks.json, so preserve the original frozen
report or record a new verification revision and freeze before later re-audits.
The frozen audit-evidence-pack.json retains the original not-run report.
HTTP success alone does not close claim, version, licensing or review holds.

Only this run folder and its publication folder were written. Shared state,
log, status, registry and supplements were not edited. No git command, server
action or deployment was run. LOG-ROW.md contains a row for coordinator use.
No other model was researched.

Validation used the bundled interpreter:
C:/Users/archi/.cache/codex-runtimes/codex-primary-runtime/dependencies/python/python.exe
with PYTHONDONTWRITEBYTECODE=1 and the existing read-only jsonschema dependency
copy on PYTHONPATH:
R:/02_PROJECTS/02_Meta_Models_Platforms/Ver.cy/current/archives/codex-sessions/enterprise-vercy-apple-google-openai-2026-09-21/work/pydeps
No dependency installation or repository-tool modification was needed.
''',encoding='utf-8')
(HERE/'LOG-ROW.md').write_text('| 2026-10-07 | WM-LIV-003 local publication | complete | Sequence 384 Population written to publications/wm-liv-003-population as a reviewable draft. Codex source-grounded research and separate frozen no-tools self-audit completed; validation valid, zero critical conflicts. 8 sources, 6 bundles, 12 layers, 12 findings, 36 questions, 12 artifacts and 6 proposed local functions. Claude and Grok skipped with zero attempts under the owner-authorized single-provider waiver. P6 and P7 reconciled; observations, estimates, projections, population scope and assessment authority remain distinct. Seven selected browser source readings and one indexed-only source; direct HTTP unrun, zero measured HTTP 200, coordinator checker prepared. Independent-review, source/version, biological-profile, rights/disclosure and conformance holds remain. |\n',encoding='utf-8')
print(json.dumps(dict(valid=True,critical_conflicts=0,counts=validation['counts'],publication=str(PACKAGE),holds=len(manifest['publication_holds']))))
