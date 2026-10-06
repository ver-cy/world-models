"""Verify and finish only WM-POL-021's run and local publication package."""
import csv
import hashlib
import json
import re
from datetime import datetime, timezone
from pathlib import Path

HERE=Path(__file__).resolve().parent
ROOT=HERE.parents[2]
PACKAGE=ROOT/'publications/wm-pol-021-judgment-legal-decision'

def read(path):
    return json.loads(path.read_text(encoding='utf-8'))
def write(path,value):
    path.write_text(json.dumps(value,ensure_ascii=True,indent=2)+'\n',encoding='utf-8')
def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()

# Publisher display punctuation is normalized only inside this model package.
page=PACKAGE/'index.html'
text=page.read_text(encoding='utf-8')
for old,new in [('\u00b7','-'),('\u2026','...'),('\u2190','&lt;-'),('\u2013','-'),('\u2014','-'),('\u2018',"'"),('\u2019',"'"),('\u201c','"'),('\u201d','"')]:
    text=text.replace(old,new)
page.write_text(text,encoding='utf-8')
adjudication=read(HERE/'adjudication.json')
agents=PACKAGE/'AGENTS.md'
text=agents.read_text(encoding='utf-8')
marker='\n## Local research assurance\n'
if marker not in text:
    text+=marker+'\nGenerated locally as a noncanonical reviewable draft. Codex is the sole active\nprovider. Claude and Grok were skipped under the owner waiver. The separate\nno-tools self-audit is not independent external review. Distribution metadata\nuses published as a package lifecycle value, not a remote deployment claim.\nPreserve history only within lawful retention rules in spec.yaml.\n\nPublication holds:\n\n'+'\n'.join('- '+h for h in adjudication['publication_holds'])+'\n'
    agents.write_text(text,encoding='utf-8')

queue=HERE/'source-verification.csv'
with queue.open(encoding='utf-8',newline='') as handle:
    reader=csv.DictReader(handle); fields=reader.fieldnames; rows=list(reader)
for row in rows:
    row['live_status']='unverified'
    row['version_status']='unverified'
    row['claim_support_status']='limited-codex-review' if row['source_id'] in ['SRC-001','SRC-007'] else 'selected-sections-codex-reviewed'
    row['notes']='Direct HTTP not attempted due to owner-reported sandbox restriction; no measured status. '+('Official indexed evidence only; full retrieval unresolved. ' if row['source_id'] in ['SRC-001','SRC-007'] else 'Full web text available; selected sections reviewed. ')+'Current version, legal applicability and independent verification remain open. See source-review.md.'
with queue.open('w',encoding='utf-8',newline='') as handle:
    writer=csv.DictWriter(handle,fieldnames=fields,lineterminator='\n'); writer.writeheader(); writer.writerows(rows)

result=read(HERE/'synthesis.result.json')
validation=read(HERE/'synthesis.validation.json')
manifest=read(PACKAGE/'publication.json')
spec=json.loads((PACKAGE/'spec.yaml').read_text(encoding='utf-8').split('\n',1)[1])
sha=digest(HERE/'synthesis.result.json')
assert validation['valid'] and not adjudication['critical_conflicts']
assert adjudication['input_sha256']['codex']==digest(HERE/'codex.result.json')
assert manifest['synthesis_sha256']==spec['publication']['synthesisSha256']==sha
assert manifest['model_id']==spec['metaModel']['id']=='WM-POL-021'
assert manifest['review_state']=='reviewable-draft' and not manifest['canonical_publishable']
assert manifest['providers']==['codex'] and set(manifest['waived_providers'])=={'claude','grok'}
assert spec['structure']==result['structure'] and spec['serviceLayers']==result['service_layers']
assert manifest['statistics']==spec['statistics']==validation['counts']
assert manifest['publication_holds']==spec['researchAdjudication']['publicationHolds']==adjudication['publication_holds']
for hold in manifest['publication_holds']:
    assert hold in agents.read_text(encoding='utf-8')
assert len(rows)==10 and all(r['live_status']=='unverified' for r in rows)
checker=(ROOT/'research/runs/wm-pol-017/check_sources.py').read_text(encoding='utf-8').replace('WM-POL-017','WM-POL-021')
assert (HERE/'check_sources.py').read_text(encoding='utf-8')==checker
freeze=read(HERE/'audit-freeze.json')
for name,expected in freeze['sha256'].items():
    assert digest(HERE/name)==expected, name
audit=read(HERE/'adjudication-run.manifest.json')
assert audit['output_sha256']==digest(HERE/'synthesis-plan.json')
assert audit['audit_memo_sha256']==digest(HERE/'no-tools-audit.md')
assert audit['tools_enabled']==[] and not audit['independent_external_review']
for folder in [HERE,PACKAGE]:
    for file in folder.iterdir():
        if file.is_file():
            content=file.read_text(encoding='utf-8')
            assert content.isascii(), f'Non-ASCII content: {file.name}'
            assert not re.search('[\u2010-\u2015\u2018-\u201f\u00ab\u00bb]',content),file.name

report=dict(model_id='WM-POL-021',checked_at=datetime.now(timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ'),valid=True,critical_conflicts=0,review_state='reviewable-draft',counts=validation['counts'],synthesis_sha256=sha,checks=['Schema and semantic gates valid','Frozen research, evidence and audit hashes intact','Publication and AI specification digest and content agreement','All provider waivers and holds visible in manifest, specification, human page and agent instructions','ASCII content and permitted punctuation','Checker matches prior example with model ID substitution','Per-source direct HTTP and version gates remain unverified'],scope='Only this model run and publication package; no shared checkpoint updates',source_http_attempted=0,source_http_200_count=0,source_http_note='Unmeasured; not attempted in restricted sandbox')
write(HERE/'local-package.validation.json',report)
(HERE/'HANDOFF.md').write_text('''# WM-POL-021 local package handoff

Sequence 202 is complete through local publication package generation only.
Validation is valid with zero critical conflicts. Counts: 10 primary sources,
6 bundles, 12 layers, 12 findings, 36 questions, 12 artifacts and 6 proposed
local functions. Package: publications/wm-pol-021-judgment-legal-decision/.
Version: 0.1.0-reviewable-draft. Status is noncanonical reviewable-draft.

Codex performed source-grounded research and a separate frozen no-tools
self-audit. The plan was checked with the repository adjudication schema and
helpers; its provider-launching CLI was not invoked. Claude and Grok were
skipped with zero attempts under the explicit owner override and existing
single-provider waiver. No provider agreement or independent review is claimed.

Registry has no legacy alias or specification. The supplement was an untrusted
lead and was not edited. Its blanket finality/appeal claim was rejected. Identity,
operative outcome, reasoning, effect, finality, appeal and stay remain distinct.
Case, sanction and enforcement ownership boundaries are preserved.

Holds: independent external review; direct source/version verification;
jurisdiction/legal/privacy/retention/licensing profiles; executable schemas,
neighbor bindings, mappings and conformance. Eight documents were available as
full web text with selected-section review; ECLI and UNCITRAL were indexed-only.
Direct HTTP was not attempted because the owner reports sandbox restrictions.
Zero measured HTTP 200 responses must not be interpreted as failed sources.

Coordinator: run check_sources.py outside the sandbox. It matches the WM-POL-017
checker except for the model ID. Preserve the original source-http-checks.json
before replacing it if retaining reproducible audit-freeze verification; the
original report is also embedded in audit-evidence-pack.json. A later network
check is new evidence, not retrospective proof that this audit verified HTTP.
An HTTP 200 alone does not close version or substantive claim-support holds.
LOG-ROW.md is ready for the coordinator's batch checkpoint update.

Only research/runs/wm-pol-021/ and this model's publication folder were written.
No git commands, deployment, server operations or shared-file edits were made.
Branch state was not independently checked because the owner prohibited git.
No other model was processed.

Validation used the bundled interpreter at
C:/Users/archi/.cache/codex-runtimes/codex-primary-runtime/dependencies/python/python.exe
with PYTHONDONTWRITEBYTECODE=1 and the existing read-only dependency copy:
R:/02_PROJECTS/02_Meta_Models_Platforms/Ver.cy/current/archives/codex-sessions/enterprise-vercy-apple-google-openai-2026-09-21/work/pydeps
No dependencies were installed and no repository tool was edited.
See local-package.validation.json for package checks and source-review.md for
source evidence and limits. Work stops after this single local package.
''',encoding='utf-8')
(HERE/'LOG-ROW.md').write_text('| 2026-10-06 | WM-POL-021 local publication | complete | Judgment / Legal Decision package written to publications/wm-pol-021-judgment-legal-decision as a noncanonical reviewable draft. Sequence 202 only; validation valid, zero critical conflicts. 10 sources, 6 bundles, 12 layers, 12 findings, 36 questions, 12 artifacts and 6 proposed local functions. Codex source-grounded research and separate frozen no-tools self-audit completed; Claude and Grok skipped under the owner-authorized single-provider waiver. Persistent decision identity; scoped disposition, reasoning, effect, finality, appeal and stay; optional sanction composition and separate enforcement ownership. Eight documents available as full web text with selected review; two indexed-only. Direct HTTP not attempted under sandbox restriction: zero measured HTTP 200 responses. Independent-review, source/version, jurisdiction-profile and executable-conformance holds remain. Coordinator handles shared checkpoint updates. |\n',encoding='utf-8')
print(json.dumps(report,indent=2))
