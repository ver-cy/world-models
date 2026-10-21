"""Verify and finalize only WM-MEM-016 run and publication artifacts."""
import csv
import hashlib
import json
import re
from datetime import datetime, timezone
from pathlib import Path

HERE=Path(__file__).resolve().parent
ROOT=HERE.parents[2]
PACKAGE=ROOT/'publications/wm-mem-016-answer-grounding'
NOW=datetime.now(timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ')
def read(path):
    return json.loads(path.read_text(encoding='utf-8'))
def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()
def write(path,value):
    path.write_text(json.dumps(value,ensure_ascii=True,indent=2)+'\n',encoding='utf-8')

# Normalize generated display punctuation only; frozen research bytes are untouched.
page=PACKAGE/'index.html'
content=page.read_text(encoding='utf-8')
for old,new in [('\u00b7','-'),('\u2026','...'),('\u2190','&lt;-'),('\u2013','-'),('\u2014','-'),('\u2018',"'"),('\u2019',"'"),('\u201c','"'),('\u201d','"')]:
    content=content.replace(old,new)
page.write_text(content,encoding='utf-8')
agents=PACKAGE/'AGENTS.md'
text=agents.read_text(encoding='utf-8')
if '## Local package assurance' not in text:
    text+='\n## Local package assurance\n\nThis is a locally generated, noncanonical reviewable draft for WM-MEM-016.\nCodex is the sole active provider. Claude and Grok were skipped with zero\nattempts under the owner-authorized waiver. The separate local no-tools\nself-audit is not independent external review.\n\nIndependent review, source/version verification, adoption-profile approval\nand executable conformance remain holds. Seven source URLs supplied selected\nreadable web-service evidence. Direct HTTP was not attempted under the owner\nsandbox restriction: statuses and body hashes remain unmeasured.\n\nLocal generation does not establish remote availability. This package defines\na proposed relationship profile, not a truth engine or running evaluator.\nPreserve the full publication holds in spec.yaml and publication.json.\n'
    agents.write_text(text,encoding='utf-8')

queue=HERE/'source-verification.csv'
with queue.open(encoding='utf-8',newline='') as handle:
    reader=csv.DictReader(handle)
    fields=reader.fieldnames
    rows=list(reader)
for row in rows:
    row['live_status']='unverified'
    row['version_status']='unverified'
    row['claim_support_status']='selected-sections-reviewed-by-codex'
    row['notes']='Selected text available through web service, not independent review. Direct HTTP unattempted under owner restriction; statuses and body hashes unmeasured. Full-document currency and errata remain unverified. See source-review.md; coordinator checker prepared.'
with queue.open('w',encoding='utf-8',newline='') as handle:
    writer=csv.DictWriter(handle,fieldnames=fields,lineterminator='\n')
    writer.writeheader()
    writer.writerows(rows)

result=read(HERE/'synthesis.result.json')
validation=read(HERE/'synthesis.validation.json')
adjudication=read(HERE/'adjudication.json')
manifest=read(PACKAGE/'publication.json')
spec=json.loads((PACKAGE/'spec.yaml').read_text(encoding='utf-8').split('\n',1)[1])
synthesis_digest=digest(HERE/'synthesis.result.json')
assert validation['valid'] and not adjudication['critical_conflicts']
assert manifest['synthesis_sha256']==spec['publication']['synthesisSha256']==synthesis_digest
assert manifest['model_id']=='WM-MEM-016'
assert manifest['review_state']=='reviewable-draft' and not manifest['canonical_publishable']
assert manifest['providers']==['codex'] and set(manifest['waived_providers'])=={'claude','grok'}
assert spec['structure']==result['structure'] and spec['serviceLayers']==result['service_layers']
assert manifest['statistics']==validation['counts']
assert len(manifest['publication_holds'])>=4
assert all(hold in spec['researchAdjudication']['publicationHolds'] for hold in manifest['publication_holds'])
assert all(hold in content for hold in manifest['publication_holds'])
for name,expected in read(HERE/'audit-freeze.json')['sha256'].items():
    assert digest(HERE/name)==expected, name
audit_manifest=read(HERE/'adjudication-run.manifest.json')
assert audit_manifest['output_sha256']==digest(HERE/'synthesis-plan.json')
assert audit_manifest['audit_memo_sha256']==digest(HERE/'no-tools-audit.md')
for bundle in result['structure']['bundles']:
    for layer in bundle['layers']:
        for finding in layer['findings']:
            names={field['name'] for field in finding['data_elements']}
            assert all(set(q['answer_data'])<=names for q in finding['questions']),finding['id']
expected_checker=(ROOT/'research/runs/wm-pol-017/check_sources.py').read_text(encoding='utf-8').replace('WM-POL-017','WM-MEM-016')
assert (HERE/'check_sources.py').read_text(encoding='utf-8')==expected_checker
for file in PACKAGE.iterdir():
    if file.is_file():
        text=file.read_text(encoding='utf-8')
        assert text.isascii(),file
        assert not re.search('[\u2010-\u2015\u2018-\u201f\u00ab\u00bb]',text),file
report=dict(model_id='WM-MEM-016',checked_at=NOW,valid=True,critical_conflicts=0,counts=validation['counts'],synthesis_sha256=synthesis_digest,package_files={file.name:digest(file) for file in PACKAGE.iterdir() if file.is_file()},checks=['Repository research schema and semantic validation','Frozen evidence and local audit output hashes','Question answer-data references resolve to candidate fields','Publication identity, counts, synthesis hash and projected content','Reviewable/noncanonical state and complete visible holds','ASCII publication punctuation','Coordinator checker identical to example except model ID'],direct_http_attempts=0,http_200_count=0,http_limitation='Not attempted under owner environment restriction; statuses unmeasured')
write(HERE/'local-package.validation.json',report)

(HERE/'HANDOFF.md').write_text('''# WM-MEM-016 local publication handoff

Sequence 211, Answer Grounding, is complete through local package generation.
Validation is valid with zero critical conflicts. Counts: 7 primary sources
from 3 organizations, 6 bundles, 12 layers, 12 findings, 48 questions,
12 artifacts and 6 proposed local functions.

Package: publications/wm-mem-016-answer-grounding/
State: reviewable-draft, noncanonical. See local-package.validation.json.

The root is a relationship from one statement occurrence in one answer revision
to one passage revision. Joint support uses explicit set membership; assessment,
retrieval, generation and endpoint lifecycle remain external. No explicit
relation-ledger rows, legacy specification or matching supplement were admitted.
The registry parent remains a qualified candidate alignment.

Claude and Grok were skipped with zero attempts under the owner-authorized
single-provider waiver. Codex performed source-grounded research and a separate
frozen no-tools self-audit. The local plan was checked with PLAN_SCHEMA and the
repository adjudication helpers; the external-provider CLI was not invoked.

Holds remain: independent external review; live source/version verification;
adoption-profile approval; executable schemas, mappings and calibrated assessment
conformance. Seven URLs supplied selected readable web-service evidence.
Direct HTTP was not attempted under the owner-reported restriction, so statuses
and body hashes are unmeasured, with zero measured HTTP 200 responses.
check_sources.py is copied from the completed example with only its model ID
changed. The coordinator can run it outside the sandbox; HTTP success alone
does not close substantive source, version or claim-support review.

Only this run and publication folder were written. Shared state, log, status,
registry and supplements are reserved for the coordinator. LOG-ROW.md contains
the proposed single row. No Git, deployment, server or external-provider action
was performed. Work stopped after this one model.

Validation used the bundled Python interpreter with PYTHONDONTWRITEBYTECODE=1
and the existing read-only jsonschema dependency directory via PYTHONPATH:
R:/02_PROJECTS/02_Meta_Models_Platforms/Ver.cy/current/archives/codex-sessions/enterprise-vercy-apple-google-openai-2026-09-21/work/pydeps
No repository tool or dependency installation was changed.
''',encoding='utf-8')
(HERE/'LOG-ROW.md').write_text('| 2026-10-21 | WM-MEM-016 local publication | complete | Sequence 211 Answer Grounding packaged in publications/wm-mem-016-answer-grounding/ as a noncanonical reviewable draft. Codex source-grounded research, separate frozen no-tools self-audit, local adjudication and synthesis completed; validation valid, zero critical conflicts. 7 primary sources from 3 organizations, 6 bundles, 12 layers, 12 findings, 48 questions, 12 artifacts and 6 proposed local functions. Claude and Grok skipped with zero attempts under the owner-authorized waiver. One statement occurrence and one passage revision per relationship; explicit joint-evidence references preserve external endpoint and evaluator ownership. Seven selected web-service readings; direct HTTP unattempted and statuses unmeasured, coordinator checker prepared. Independent-review, source/version, adoption-profile and executable-conformance holds remain. Shared bookkeeping reserved for the coordinator; stopped after this model. |\n',encoding='utf-8')
print(json.dumps(dict(valid=True,critical_conflicts=0,counts=validation['counts'],publication=str(PACKAGE),holds=len(manifest['publication_holds'])),indent=2))
