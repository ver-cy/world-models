"""Verify and finalize only the authorized model run and local publication."""
import csv
import hashlib
import json
import re
from datetime import datetime, timezone
from pathlib import Path

HERE=Path(__file__).resolve().parent
ROOT=HERE.parents[2]
PACKAGE=ROOT/'publications/wm-mem-012-memory-portability-package'
NOW=datetime.now(timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ')

def read(path):
    return json.loads(path.read_text(encoding='utf-8'))

def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()

page=PACKAGE/'index.html'
content=page.read_text(encoding='utf-8')
for old,new in [('\u00b7','-'),('\u2026','...'),('\u2190','&lt;-'),('\u2013','-'),('\u2014','-'),('\u2018',"'"),('\u2019',"'"),('\u201c','"'),('\u201d','"')]:
    content=content.replace(old,new)
page.write_text(content,encoding='utf-8')
agents=PACKAGE/'AGENTS.md'
content=agents.read_text(encoding='utf-8')
if '## Local package assurance' not in content:
    content+='\n## Local package assurance\n\nThis is a locally generated, noncanonical reviewable draft. Codex is the sole\nactive provider. Claude and Grok were skipped with zero attempts under the\nowner-authorized waiver. The separate frozen no-tools self-audit is not\nindependent external review.\n\nIndependent-review, source/version, adoption-policy and executable-conformance\nholds remain. Eight admitted source URLs supplied selected web-service text;\ndirect HTTP was not attempted under the owner-reported sandbox restriction.\nNo direct response status was measured. See spec.yaml for the complete holds.\nThe generated publication lifecycle describes this local distribution only;\nremote availability and canonical status have not been established.\n'
    agents.write_text(content,encoding='utf-8')

queue=HERE/'source-verification.csv'
with queue.open(encoding='utf-8',newline='') as handle:
    reader=csv.DictReader(handle); fields=reader.fieldnames; rows=list(reader)
for row in rows:
    row['notes']='Selected primary text reviewed via web service by Codex; not independent verification. Direct HTTP unattempted under owner-reported sandbox restriction; no response code or bytes measured. Version currency, errata and full claim support remain open. See source-review.md.'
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
audit=read(HERE/'adjudication-run.manifest.json')
assert digest(HERE/'synthesis-plan.json')==audit['output_sha256']
assert digest(HERE/'no-tools-audit.md')==audit['audit_memo_sha256']
assert audit['tools_enabled']==[] and not audit['independent_external_review']
assert validation['valid'] and not adjudication['critical_conflicts']
assert manifest['synthesis_sha256']==spec['publication']['synthesisSha256']==digest(HERE/'synthesis.result.json')
assert manifest['review_state']=='reviewable-draft' and not manifest['canonical_publishable']
assert spec['structure']==result['structure'] and spec['serviceLayers']==result['service_layers']
assert manifest['statistics']==validation['counts']
assert all(h in spec['researchAdjudication']['publicationHolds'] for h in manifest['publication_holds'])
assert len(rows)==8 and all(r['live_status']=='unverified' for r in rows)
assert (HERE/'check_sources.py').read_text(encoding='utf-8')==(ROOT/'research/runs/wm-pol-017/check_sources.py').read_text(encoding='utf-8').replace('WM-POL-017','WM-MEM-012')
for file in PACKAGE.iterdir():
    content=file.read_text(encoding='utf-8')
    assert not re.search('[\u2010-\u2015\u2018-\u201f\u00ab\u00bb]',content),file
    assert content.isascii(),(file,sorted(set(c for c in content if not c.isascii())))
report=dict(model_id='WM-MEM-012',sequence=209,checked_at=NOW,valid=True,critical_conflicts=0,counts=validation['counts'],review_state=manifest['review_state'],canonical_publishable=False,synthesis_sha256=digest(HERE/'synthesis.result.json'),package_files={p.name:digest(p) for p in PACKAGE.iterdir()},checks=['Repository research schema and semantic gates','Frozen evidence and adjudication plan hashes','Publication counts and synthesis digest','Projected structure and service layers equal synthesis','Visible waiver and holds; noncanonical reviewable state','ASCII publication punctuation','Coordinator source checker matches completed example except model ID'],direct_http_attempt_count=0,measured_http_response_count=0,http_limitation='Not attempted under owner-reported sandbox restriction; coordinator checker is pending.')
(HERE/'local-package.validation.json').write_text(json.dumps(report,indent=2)+'\n',encoding='utf-8')
(HERE/'HANDOFF.md').write_text('''# WM-MEM-012 local publication handoff

Sequence 209 is complete through local publication only. Repository research
validation is valid with zero critical conflicts: 8 primary sources, 6 bundles,
12 layers, 12 findings, 48 questions, 12 artifacts and 6 proposed local functions.

Package: publications/wm-mem-012-memory-portability-package/.
Files: spec.yaml, publication.json, AGENTS.md and index.html.
Review state: reviewable-draft, noncanonical. See local-package.validation.json.

Codex source-grounded research, a frozen separate no-tools local self-audit,
adjudication schema validation and deterministic synthesis are complete.
Claude and Grok were skipped with zero attempts under the owner override and
existing single-provider waiver. No external provider result was admitted.

The package is an aggregate of member representations, metadata and integrity
evidence. Memory Store is a candidate alignment, not inherited operations.
Original items, grants, trust assessments, conflict rules, indexes, quarantine
and destination mutations remain external. No relation-ledger row, legacy alias
or matching card supplement existed in the selected inputs.

Four substantive hold categories remain: independent external review;
source/version/errata verification; adopting authority/privacy/retention policy;
and executable schemas, cryptographic profiles, mappings and acceptance tests.
The synthesis tool also repeats the mandatory independent-review waiver hold.

All eight admitted URLs supplied selected readable text through the web service.
Direct HTTP was not attempted under the owner-reported sandbox restriction:
zero attempts, zero measured responses, no status assertions. Run
check_sources.py outside the sandbox to replace the pending HTTP report.
The checker is identical to the completed example except for model ID. A 200
response still requires separate version, challenge and claim-support review.
source-verification.csv intentionally retains unverified gate states.

Validation used the bundled interpreter with the existing read-only dependency
copy through PYTHONPATH:
R:/02_PROJECTS/02_Meta_Models_Platforms/Ver.cy/current/archives/codex-sessions/enterprise-vercy-apple-google-openai-2026-09-21/work/pydeps
PYTHONDONTWRITEBYTECODE=1 prevented imports from writing outside this run.
No dependency installation or repository-tool edits were needed.

Only this research run and its publication directory were written. Shared
state, log, status, registry and supplements are reserved for the coordinator.
LOG-ROW.md contains the standalone coordinator row. No deployment, server access
or version-control command was performed. Local generation establishes no
remote publication or availability. Stop after this model; no blocking problem.
''',encoding='utf-8')
(HERE/'LOG-ROW.md').write_text('| 2026-10-21 | WM-MEM-012 local publication | complete | Sequence 209 Memory Portability Package written to publications/wm-mem-012-memory-portability-package/ as a noncanonical reviewable draft. Codex source-grounded research, separate frozen no-tools self-audit, local adjudication and synthesis completed; validation valid, zero critical conflicts. 8 sources, 6 bundles, 12 layers, 12 findings, 48 questions, 12 artifacts and 6 proposed local functions. Claude and Grok skipped with zero attempts under the owner-authorized single-provider waiver. Package aggregate and member representations remain separate from live stores, original memory items, transfer grants and destination execution. Independent-review, source/version, adoption-policy and executable-conformance holds remain. Selected web-service readings support eight primary URLs; direct HTTP unattempted with no measured responses, coordinator checker prepared. Shared bookkeeping reserved for the coordinator; stopped after this model. |\n',encoding='utf-8')
print(json.dumps({'valid':True,'critical_conflicts':0,'counts':validation['counts'],'publication_folder':str(PACKAGE),'holds':len(manifest['publication_holds'])}))
