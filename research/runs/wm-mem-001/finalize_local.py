"""Finish and verify only WM-MEM-001 artifacts; never update shared state."""
import csv
import hashlib
import html
import json
import re
import sys
from datetime import datetime, timezone
from pathlib import Path

HERE=Path(__file__).resolve().parent
ROOT=HERE.parents[2]
PACKAGE=ROOT/'publications/wm-mem-001-memory-store'
sys.path.insert(0,str(ROOT/'tools'))
from validate_model_research import validate
from adjudicate_model_research import PLAN_SCHEMA
from jsonschema import Draft202012Validator

def read(path):
    return json.loads(path.read_text(encoding='utf-8'))
def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()
def write(path,data):
    path.write_text(json.dumps(data,ensure_ascii=True,indent=2)+'\n',encoding='utf-8')

result=read(HERE/'synthesis.result.json')
validation=validate(result,'WM-MEM-001')
adjudication=read(HERE/'adjudication.json')
assert validation['valid'] and not adjudication['critical_conflicts']
assert validation==read(HERE/'synthesis.validation.json')
assert adjudication['validation']==validation
freeze=read(HERE/'audit-freeze.json')
for name,expected in freeze['sha256'].items():
    assert digest(HERE/name)==expected, name
plan=read(HERE/'synthesis-plan.json')
Draft202012Validator(PLAN_SCHEMA).validate(plan)
audit=read(HERE/'adjudication-run.manifest.json')
assert audit['output_sha256']==digest(HERE/'synthesis-plan.json')
assert audit['audit_memo_sha256']==digest(HERE/'no-tools-audit.md')
assert audit['input_sha256']==digest(HERE/'audit-evidence-pack.json')
assert audit['tools_enabled']==[] and not audit['independent_external_review']
assert (HERE/'check_sources.py').read_text(encoding='utf-8')==(ROOT/'research/runs/wm-pol-017/check_sources.py').read_text(encoding='utf-8').replace('WM-POL-017','WM-MEM-001')

# The shared publisher inserts display punctuation; normalize only this page.
page=PACKAGE/'index.html'
content=page.read_text(encoding='utf-8')
for old,new in [('\u00b7','-'),('\u2026','...'),('\u2190','&lt;-'),('\u2192','-&gt;'),('\u2013','-'),('\u2014','-'),('\u2018',"'"),('\u2019',"'"),('\u201c','"'),('\u201d','"'),('\u00ab','"'),('\u00bb','"')]:
    content=content.replace(old,new)
page.write_text(content,encoding='utf-8')
agents=PACKAGE/'AGENTS.md'
text=agents.read_text(encoding='utf-8')
text=text.replace('mutation. Preserve history and provenance.', 'mutation. Preserve policy-permitted history and provenance.')
text=text.replace('immutable history and resolvable references.', 'only policy-permitted history and minimal resolvable references; lawful\n   payload erasure and evidence minimization take precedence.')
if '## Local package assurance' not in text:
    text+='''
## Local package assurance

This is a locally generated, noncanonical reviewable draft. Codex is the sole
active provider. Claude and Grok were skipped with zero attempts under the
owner-authorized waiver. The separate no-tools phase is a local self-audit,
not independent external review.

Independent review, source/version verification, qualified adoption profiles and
executable conformance remain holds. Selected web-service content was reviewed
for all seven admitted sources. Direct HTTP was not attempted under the
owner-reported sandbox restriction; no response status was measured. The source
checker is prepared for the coordinator. See spec.yaml for the full holds.

The published lifecycle describes the generated distribution, not a deployment
or remote availability claim. Store operations are proposed and unimplemented.
Never infer global erasure, access permission, factual truth or runtime safety
from this package's structural validation.
'''
agents.write_text(text,encoding='utf-8')

queue=HERE/'source-verification.csv'
with queue.open(encoding='utf-8',newline='') as f:
    reader=csv.DictReader(f); fields=reader.fieldnames; rows=list(reader)
for row in rows:
    row['live_status']='unverified'
    row['version_status']='unverified'
    row['claim_support_status']='selected-passages-reviewed-by-codex'
    row['notes']='Selected primary-source passages reviewed via web service; see source-review.md. Direct HTTP unattempted; status unmeasured. Current versions, errata and independent claim review remain open.'
    if row['source_id']=='SRC-004':
        row['notes']+=' Retrieved PDF is September 2020 with 2020-12-10 updates; later control releases not reconciled.'
with queue.open('w',encoding='utf-8',newline='') as f:
    writer=csv.DictWriter(f,fieldnames=fields,lineterminator='\n'); writer.writeheader(); writer.writerows(rows)

manifest=read(PACKAGE/'publication.json')
spec=json.loads((PACKAGE/'spec.yaml').read_text(encoding='utf-8').split('\n',1)[1])
sha=digest(HERE/'synthesis.result.json')
assert manifest['model_id']==spec['model']['model_id']=='WM-MEM-001'
assert manifest['synthesis_sha256']==spec['publication']['synthesisSha256']==sha
assert manifest['review_state']=='reviewable-draft' and not manifest['canonical_publishable']
assert not spec['publication']['publishableCanonical']
assert manifest['providers']==['codex'] and set(manifest['waived_providers'])=={'claude','grok'}
assert manifest['statistics']==spec['statistics']==validation['counts']
for key in ('model','sources','structure','functions','composition','coverage'):
    assert spec[key]==result[key], key
assert spec['serviceLayers']==result['service_layers']
assert manifest['publication_holds']==spec['researchAdjudication']['publicationHolds']==adjudication['publication_holds']
page_text=html.unescape(page.read_text(encoding='utf-8'))
assert all(hold in page_text for hold in manifest['publication_holds'])
for file in PACKAGE.iterdir():
    if file.is_file():
        data=file.read_text(encoding='utf-8')
        assert data.isascii(), file
        assert not re.search('[\u2010-\u2015\u2018-\u201f\u00ab\u00bb]',data),file
assert all((PACKAGE/name).is_file() for name in ('spec.yaml','publication.json','AGENTS.md','index.html'))
write(HERE/'local-package.validation.json',dict(model_id='WM-MEM-001',sequence=94,checked_at=datetime.now(timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ'),valid=True,critical_conflicts=0,counts=validation['counts'],review_state='reviewable-draft',canonical_publishable=False,synthesis_sha256=sha,package_files={p.name:digest(p) for p in PACKAGE.iterdir() if p.is_file()},checks=['Repository schema and semantic validator','Frozen evidence and audit-plan schema/digest binding','Package identity, counts, synthesis digest and complete content projection','All holds visible in specification, manifest and human page; provider and hold notice in AGENTS.md','ASCII display punctuation','Coordinator source checker equals example except model ID'],direct_http_attempts=0,measured_http_200=0,source_verification='Selected web-service passages only; direct HTTP and version checks remain open.'))

(HERE/'HANDOFF.md').write_text('''# WM-MEM-001 local publication handoff

Sequence 94 Memory Store is complete through local package generation only.
Validation is valid with zero critical conflicts: 7 sources, 6 bundles,
12 layers, 12 findings, 48 questions, 12 artifacts and 6 proposed local functions.

Package: publications/wm-mem-001-memory-store/.
Version: 0.1.0-reviewable-draft. Research state: reviewable-draft, noncanonical.
See local-package.validation.json for projection, content and digest checks.

The source-grounded Codex result, comparison, frozen evidence, separate no-tools
self-audit, plan, adjudication and synthesis are present. The local audit used
the repository adjudication plan schema and helpers; its external-provider CLI
was not invoked. Claude and Grok were skipped with zero attempts under the
owner override and existing single-provider waiver.

Boundary: one logical store entity, independent of physical backend, member
items, indexes, recall and context assembly. Dataset is a qualified catalog
alignment. No legacy alias or matching supplement exists. Registry provider
provenance is not treated as evidence of independent review of this run.

Holds: independent external review; live source/version/errata verification;
qualified adoption profiles; nested schemas, pinned bindings and executable
conformance. These appear in the package. The generated agent instructions
qualify generic history preservation by the model's retention and disposal rules.

Seven primary source URLs supplied selected readable web-service evidence.
Direct HTTP was not attempted under the owner-reported sandbox block; zero
HTTP 200 responses were measured and no failure status is invented.
check_sources.py is identical to the completed example except for the model ID.
The coordinator can run it outside the sandbox. HTTP success alone does not
close substantive source, version or applicability review. The source queue
records these distinctions.

Only this run and its publication folder were written. Shared state, log,
status, registry and supplements were left for the coordinator. LOG-ROW.md
contains the requested single table row. No git command, deployment, server,
site-tree, SSH or external-provider pass was run. Stopped after this model.

Validation used the bundled Python interpreter with PYTHONDONTWRITEBYTECODE=1
and the same read-only dependency directory as the completed example:
R:/02_PROJECTS/02_Meta_Models_Platforms/Ver.cy/current/archives/codex-sessions/enterprise-vercy-apple-google-openai-2026-09-21/work/pydeps
No shared tool was changed and no dependency was installed.
''',encoding='utf-8')
(HERE/'LOG-ROW.md').write_text('| 2026-10-21 | WM-MEM-001 local publication | complete | Sequence 94 Memory Store packaged in publications/wm-mem-001-memory-store/ as a noncanonical reviewable draft. Codex source-grounded research, separate frozen no-tools self-audit, local adjudication and synthesis completed; validation valid, zero critical conflicts. 7 primary sources, 6 bundles, 12 layers, 12 findings, 48 questions, 12 artifacts and 6 proposed local functions. Claude and Grok skipped with zero attempts under the owner-authorized single-provider waiver. Logical store identity, qualified Dataset alignment, referenced membership, current release eligibility and bounded erasure evidence preserve external masters. Selected web-service passages reviewed; direct HTTP unattempted and statuses unmeasured, coordinator checker prepared. Independent-review, source/version, adoption-profile and executable-conformance holds remain. Shared bookkeeping reserved for the coordinator; stopped after this model. |\n',encoding='utf-8')
print(json.dumps(dict(valid=True,critical_conflicts=0,counts=validation['counts'],publication=str(PACKAGE),holds=len(manifest['publication_holds'])),indent=2))
