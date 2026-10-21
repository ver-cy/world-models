"""Verify and document only the WM-MEM-006 local publication package."""
import csv
import hashlib
import html
import json
import re
from datetime import datetime, timezone
from pathlib import Path

HERE=Path(__file__).resolve().parent
ROOT=HERE.parents[2]
PACKAGE=ROOT/'publications/wm-mem-006-memory-formation-event'
NOW=datetime.now(timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ')

def read(path):
    return json.loads(path.read_text(encoding='utf-8'))

def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()

def write(path,value):
    path.write_text(json.dumps(value,ensure_ascii=True,indent=2)+'\n',encoding='utf-8')

# Display-only normalization within the authorized generated package.
page=PACKAGE/'index.html'
content=page.read_text(encoding='utf-8')
for old,new in [('\u00b7','-'),('\u2026','...'),('\u2190','&lt;-'),('\u2013','-'),('\u2014','-'),('\u2018',"'"),('\u2019',"'"),('\u201c','"'),('\u201d','"')]:
    content=content.replace(old,new)
page.write_text(content,encoding='utf-8')
agents=PACKAGE/'AGENTS.md'
content=agents.read_text(encoding='utf-8')
content=content.replace('- Specification:', '- Specification URL:').replace('- Storage type: format-independent; select a binding in the page constructor', '- Storage type URL: unbound; the adopting Dimension must supply a verified storage binding URL before runtime use.').replace('- Interface:', '- Interface URL:').replace('- Processes:', '- Processes URL:')
content=content.replace('Preserve\n   immutable history and resolvable references.', 'Preserve\n   only policy-authorized history and resolvable references; apply the declared\n   retention, minimization and deletion rules to sensitive evidence.')
if '## Local package assurance' not in content:
    content+='\n## Local package assurance\n\nThis package was generated locally as a noncanonical reviewable draft. Local\npublication lifecycle does not establish deployment or remote availability.\nCodex is the sole research provider. Claude and Grok were skipped with zero\nattempts under the owner-authorized waiver. The separate no-tools Codex\nself-audit is not independent external review.\n\nIndependent review, source/version verification, adopting-profile review and\nexecutable-conformance holds remain. Direct HTTP was not attempted in the\nsandbox; statuses and response hashes are unmeasured. Browser-mediated review\ncovered selected source sections only. Read the full holds in spec.yaml.\n'
agents.write_text(content,encoding='utf-8')

queue=HERE/'source-verification.csv'
with queue.open(encoding='utf-8',newline='') as f:
    reader=csv.DictReader(f); fields=reader.fieldnames; rows=list(reader)
for row in rows:
    row['live_status']='unverified'
    row['version_status']='unverified'
    row['claim_support_status']='selected-sections-reviewed-by-codex'
    row['notes']='No direct HTTP attempted: sandbox restriction. Status and hash unmeasured. Selected official content reviewed via web tool; independent claim verification pending. See source-review.md. '+('Exact dated DQV edition remains unpinned.' if row['source_id']=='SRC-005' else 'Displayed edition or baseline recorded; current version and errata review remain open.')
with queue.open('w',encoding='utf-8',newline='') as f:
    writer=csv.DictWriter(f,fieldnames=fields,lineterminator='\n'); writer.writeheader(); writer.writerows(rows)

result=read(HERE/'synthesis.result.json')
validation=read(HERE/'synthesis.validation.json')
adjudication=read(HERE/'adjudication.json')
manifest=read(PACKAGE/'publication.json')
spec=json.loads((PACKAGE/'spec.yaml').read_text(encoding='utf-8').split('\n',1)[1])
assert validation['valid'] and not adjudication['critical_conflicts']
assert manifest['model_id']==spec['metaModel']['id']=='WM-MEM-006'
assert manifest['synthesis_sha256']==spec['publication']['synthesisSha256']==digest(HERE/'synthesis.result.json')
assert manifest['statistics']==validation['counts']
assert spec['structure']==result['structure'] and spec['serviceLayers']==result['service_layers']
assert manifest['review_state']=='reviewable-draft' and not manifest['canonical_publishable']
assert manifest['providers']==['codex'] and set(manifest['waived_providers'])=={'claude','grok'}
assert manifest['runtime_requires']==['WM-MEM-002']
assert len(manifest['publication_holds'])>=4
for hold in manifest['publication_holds']:
    assert hold in spec['researchAdjudication']['publicationHolds']
    assert html.escape(hold) in page.read_text(encoding='utf-8')
freeze=read(HERE/'audit-freeze.json')
for name,expected in freeze['sha256'].items():
    assert digest(HERE/name)==expected, name
audit=read(HERE/'adjudication-run.manifest.json')
assert audit['output_sha256']==digest(HERE/'synthesis-plan.json')
assert audit['audit_memo_sha256']==digest(HERE/'no-tools-audit.md')
for bundle in result['structure']['bundles']:
    for layer in bundle['layers']:
        for finding in layer['findings']:
            ids={d['id'] for d in finding['data_elements']}
            assert all(set(q['answer_data'])<=ids for q in finding['questions'])
for file in PACKAGE.iterdir():
    text=file.read_text(encoding='utf-8')
    assert text.isascii(),file
    assert not re.search('[\u2010-\u2015\u2018-\u201f\u00ab\u00bb]',text),file
report=dict(model_id='WM-MEM-006',sequence=96,checked_at=NOW,valid=True,critical_conflicts=0,counts=validation['counts'],synthesis_sha256=digest(HERE/'synthesis.result.json'),package_files={p.name:digest(p) for p in PACKAGE.iterdir()},checks=['Repository schema and semantic validation', 'Frozen audit inputs and plan/memo digests intact', 'Publication model identity, counts and synthesis digest', 'Structure and service projection match synthesis', 'Question answer-data references resolve within findings', 'Single provider waiver, noncanonical state and full visible holds', 'Required item binding only; optional neighbors do not become runtime prerequisites', 'Generated package plain ASCII punctuation'],http_attempt_count=0,http_status_measured=False,scope='Only this run and publications/wm-mem-006-memory-formation-event were written. No shared bookkeeping or remote operation performed.')
write(HERE/'local-package.validation.json',report)

handoff='''# WM-MEM-006 local publication handoff

Sequence 96 only is complete through local package generation. Validation is
valid with zero critical conflicts: 7 sources, 6 bundles, 12 layers, 12 findings,
48 questions, 12 artifacts and 6 proposed local functions.

Package: `publications/wm-mem-006-memory-formation-event/`.
Files: `spec.yaml`, `publication.json`, `AGENTS.md`, `index.html`.
Research assurance: `reviewable-draft`, noncanonical. The manifest's published
lifecycle describes local distribution, not deployment or remote availability.
See `local-package.validation.json` for package and frozen-evidence checks.

The event boundary describes creation of one memory-item version. Its report,
generating activity, output version and transport message have separate
identities. WM-MEM-002 remains a required reference; other neighbors are optional
proposed bindings. No relation-ledger rows, legacy alias or matching supplement
were found. Historical registry provenance is not a provider result for this run.

Claude and Grok were skipped with zero attempts under the existing waiver.
Codex performed the source-grounded research and a separate frozen no-tools
self-audit. Adjudication used the repository PLAN_SCHEMA and helpers without
invoking the external-provider CLI. No waived provider nodes were admitted.

Four substantive hold categories remain: independent review, source/version
verification, adopting-profile review and executable conformance. The synthesis
also contains the mandatory waiver hold. Seven selected primary source records
were reviewed via web tooling. Direct HTTP was not attempted due to the sandbox
restriction: all statuses and response hashes are unmeasured. Zero measured
HTTP 200 responses is not a claim that seven requests failed.

Coordinator: run `check_sources.py` outside the sandbox. It is the wm-pol-017
checker with only the model ID changed. A successful response does not close
version, errata, license, claim-support or conformance questions. Preserve the
frozen HTTP report evidence before running because the checker writes
`source-http-checks.json`; retain the original audit-evidence-pack.json and
audit-freeze.json unchanged. Append any later verification as new evidence.

No git command, deployment, server access or shared-file update was performed.
STATE.json, shared LOG.md, status.csv, registry and card-supplements remain for
the coordinator. `LOG-ROW.md` contains the proposed bookkeeping row.

Validation used the bundled Python interpreter with bytecode writes disabled
and the existing read-only jsonschema dependency copy via PYTHONPATH:
`R:/02_PROJECTS/02_Meta_Models_Platforms/Ver.cy/current/archives/codex-sessions/enterprise-vercy-apple-google-openai-2026-09-21/work/pydeps`.
No dependencies or repository tools were modified.
'''
(HERE/'HANDOFF.md').write_text(handoff,encoding='utf-8')
log='| 2026-10-21 | WM-MEM-006 local publication | complete | Sequence 96 Memory Formation Event packaged in publications/wm-mem-006-memory-formation-event as a noncanonical reviewable draft. Codex source-grounded research, separate frozen no-tools self-audit, adjudication and synthesis completed; validation valid, zero critical conflicts. 7 sources, 6 bundles, 12 layers, 12 findings, 48 questions, 12 artifacts and 6 proposed local functions. Claude and Grok skipped with zero attempts under the owner-authorized waiver. Occurrence, report revision, generating activity, output version and transport identity remain distinct. Direct HTTP unattempted under sandbox restriction; statuses and hashes unmeasured; coordinator checker prepared. Independent-review, source/version, adopting-profile and executable-conformance holds remain. Shared bookkeeping reserved for the coordinator; stopped after this model. |\n'
(HERE/'LOG-ROW.md').write_text(log,encoding='utf-8')
print(json.dumps(dict(valid=True,critical_conflicts=0,counts=validation['counts'],package=str(PACKAGE),review_state=manifest['review_state'],holds=len(manifest['publication_holds'])),indent=2))
