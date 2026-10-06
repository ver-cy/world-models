"""Verify only this model's local package and prepare coordinator handoff."""
import csv
import hashlib
import json
import sys
from datetime import datetime, timezone
from pathlib import Path
HERE=Path(__file__).resolve().parent
ROOT=HERE.parents[2]
PACKAGE=ROOT/'publications/wm-act-001-function-capability'
sys.path.insert(0,str(ROOT/'tools'))
from validate_model_research import validate
NOW=datetime.now(timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ')
def read(path):
    return json.loads(path.read_text(encoding='utf-8'))
def write(path,value):
    path.write_text(json.dumps(value,ensure_ascii=True,indent=2)+'\n',encoding='utf-8')
def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()

page=PACKAGE/'index.html'
body=page.read_text(encoding='utf-8')
for point,replacement in [(0x00b7,'-'),(0x2026,'...'),(0x2190,'&lt;-'),(0x2013,'-'),(0x2014,'-'),(0x2018,"'"),(0x2019,"'"),(0x201c,'"'),(0x201d,'"')]:
    body=body.replace(chr(point),replacement)
page.write_text(body,encoding='utf-8')
agents=PACKAGE/'AGENTS.md'
body=agents.read_text(encoding='utf-8')
if '## Local package assurance' not in body:
    body+='''
## Local package assurance

This is a locally generated, noncanonical reviewable draft. Package lifecycle
status does not establish remote availability. Codex is the only active provider;
Claude and Grok were skipped with zero attempts under the owner waiver. A separate
local no-tools self-audit is not independent external review.

Holds remain for independent review, source/version verification, qualified domain
profiles and executable conformance. Direct HTTP checks were not attempted in
the restricted sandbox; zero statuses were measured. See spec.yaml for the full
holds and research evidence for selected official web readings.

Name: Function / Capability
Type: Function/capability dossier aggregate, reviewable draft
Specification URL: https://ver.cy/models/wm-act-001-function-capability/spec.yaml
Storage type URL: unresolved - bind the adopting storage profile before instance writes
Interface URL: unresolved - bind the authorized local interface before instance writes
Processes URL: https://ver.cy/processes/

Storage and interface bindings above are requirements, not implemented services.
The six described local operations do not execute work, assess competence,
allocate capacity, issue credentials or make consequential decisions.
'''
agents.write_text(body,encoding='utf-8')

queue=HERE/'source-verification.csv'
with queue.open(encoding='utf-8',newline='') as h:
    reader=csv.DictReader(h);fields=reader.fieldnames;rows=list(reader)
for row in rows:
    row['notes']='Selected official web sections reviewed by Codex; see source-review.md. Direct HTTP not attempted; no status measured. Source currency, licensing and substantive independent verification remain open.'
with queue.open('w',encoding='utf-8',newline='') as h:
    writer=csv.DictWriter(h,fieldnames=fields,lineterminator='\n');writer.writeheader();writer.writerows(rows)

result=read(HERE/'synthesis.result.json')
validation=validate(result,'WM-ACT-001')
assert validation['valid'],validation
assert read(HERE/'synthesis.validation.json')==validation
adj=read(HERE/'adjudication.json')
assert adj['critical_conflicts']==[] and adj['reviewable'] and not adj['publishable']
assert adj['status']=='reviewable-draft'
spec=json.loads((PACKAGE/'spec.yaml').read_text(encoding='utf-8').split('\n',1)[1])
pub=read(PACKAGE/'publication.json')
digest=sha(HERE/'synthesis.result.json')
assert pub['model_id']=='WM-ACT-001' and pub['review_state']=='reviewable-draft'
assert not pub['canonical_publishable'] and not spec['publication']['publishableCanonical']
assert pub['synthesis_sha256']==digest==spec['publication']['synthesisSha256']
assert pub['statistics']==validation['counts']==spec['statistics']
for key in ['model','sources','structure','functions','composition','coverage']:
    assert spec[key]==result[key],key
assert spec['serviceLayers']==result['service_layers']
assert pub['publication_holds']==adj['publication_holds']==spec['researchAdjudication']['publicationHolds']
assert pub['providers']==['codex'] and pub['waived_providers']==['claude','grok']
for hold in adj['publication_holds']:
    assert hold in page.read_text(encoding='utf-8')
freeze=read(HERE/'audit-freeze.json')
for name,expected in freeze['sha256'].items():
    assert sha(HERE/name)==expected,name
manifest=read(HERE/'adjudication-run.manifest.json')
assert manifest['output_sha256']==sha(HERE/'synthesis-plan.json')
assert manifest['audit_memo_sha256']==sha(HERE/'no-tools-audit.md')
assert (HERE/'check_sources.py').read_text(encoding='utf-8')==(ROOT/'research/runs/wm-pol-017/check_sources.py').read_text(encoding='utf-8').replace('WM-POL-017','WM-ACT-001')
for directory in (HERE,PACKAGE):
    for path in directory.iterdir():
        if path.is_file() and path.suffix in ['.md','.json','.yaml','.html','.py','.csv']:
            text=path.read_text(encoding='utf-8')
            assert all(ord(c)<128 for c in text),f'Non-ASCII content: {path.name}'

write(HERE/'local-package.validation.json',dict(model_id='WM-ACT-001',sequence=227,checked_at=NOW,valid=True,critical_conflicts=0,counts=validation['counts'],synthesis_sha256=digest,package_files={p.name:sha(p) for p in sorted(PACKAGE.iterdir()) if p.is_file()},checks=['Repository research schema and semantic validation','Frozen evidence and audit plan digests','Publication identity, counts and synthesis digest','Published projections equal synthesis','Noncanonical review state and visible holds in manifest, spec, page and agent instructions','ASCII-only content in run and publication','Coordinator source checker matches reference logic'],http_attempt_count=0,http_200_count=0,http_limitation='No HTTP status measured; direct checks not attempted under owner-reported sandbox restriction.'))

(HERE/'HANDOFF.md').write_text('''# WM-ACT-001 local publication handoff

Exactly sequence 227 is complete through local package generation. Validation
is valid with zero critical conflicts: 8 primary sources from 4 organizations,
6 bundles, 12 layers, 12 findings, 48 questions, 12 artifacts and 6 proposed
local operations. See local-package.validation.json for digest and projection checks.

Package: publications/wm-act-001-function-capability/.
Review state: reviewable-draft, noncanonical. spec.yaml, publication.json,
AGENTS.md and the human card were generated by tools/publish_model_research.py.

The root is a proposed function/capability dossier aggregate with distinct
function, capability and claim identities. Legacy K1 and the unreviewed card
supplement were reconciled, not treated as authority. Skill/competency schemes
remain in WM-PER-009; actual acts, assessments, schedules and credential status
retain external ownership. No existing relation-ledger edges were found.

Claude and Grok were skipped with zero attempts under the owner override and
single-provider waiver. Codex performed source-grounded research followed by a
separate frozen no-tools self-audit. The repository adjudication plan schema
and helpers were used without invoking its provider-launching CLI. Repository
comparison, synthesis, source-queue, validation and publication tools completed.

Holds: independent external review; source/version/licensing verification;
qualified adopting-domain policy; nested schemas, pinned bindings and executable
conformance. The synthesis adds a repeated independent-review reminder, so the
manifest contains five hold entries covering these four substantive categories.

Direct HTTP checks were not attempted under the owner-reported sandbox block.
Zero HTTP 200 responses means zero measured statuses, not failed requests.
Selected sections of eight official documents were reviewed through the web
tool; see source-review.md. check_sources.py matches WM-POL-017 with only the
model ID changed. The coordinator can run it outside the sandbox. Preserve the
original report, or consult its copy in audit-evidence-pack.json, when recording
new observations. An HTTP 200 alone does not close substantive verification.

Only this model's run and publication folder were written. No shared state,
status, registry, card supplement, index or log was changed. No Git command,
deployment, server access or external provider pass was performed. Branch and
clean-tree checks were omitted under the no-Git override. LOG-ROW.md is ready
for coordinator integration. No next model was started.

Validation used:
C:/Users/archi/.cache/codex-runtimes/codex-primary-runtime/dependencies/python/python.exe
with PYTHONDONTWRITEBYTECODE=1 and the same read-only jsonschema dependency copy
used for WM-POL-017 on PYTHONPATH:
R:/02_PROJECTS/02_Meta_Models_Platforms/Ver.cy/current/archives/codex-sessions/enterprise-vercy-apple-google-openai-2026-09-21/work/pydeps
No dependencies were installed and no repository tool was edited.
''',encoding='utf-8')
(HERE/'LOG-ROW.md').write_text('| 2026-10-06 | WM-ACT-001 local publication | complete | Sequence 227 Function / Capability packaged at publications/wm-act-001-function-capability as a noncanonical reviewable draft. Validation valid; zero critical conflicts. 8 primary sources from 4 organizations, 6 bundles, 12 layers, 12 findings, 48 questions, 12 artifacts and 6 proposed local operations. Codex source-grounded research, separate frozen no-tools self-audit, adjudication and synthesis completed. Claude and Grok skipped with zero attempts under the owner waiver. K1 reconciliation preserves distinct function, capability and claim identities and delegates skill schemes to WM-PER-009. Independent-review, source/version, adopting-profile and executable-conformance holds remain. Direct HTTP unattempted and unmeasured; coordinator checker prepared. Shared bookkeeping remains with coordinator. |\n',encoding='utf-8')
print(json.dumps(read(HERE/'local-package.validation.json'),indent=2))
