"""Verify only WM-POL-027 package and write its coordinator handoff."""
import csv
import hashlib
import json
import re
from datetime import datetime, timezone
from pathlib import Path
HERE=Path(__file__).resolve().parent
ROOT=HERE.parents[2]
PACKAGE=ROOT/'publications/wm-pol-027-property-right-tenure'
NOW=datetime.now(timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ')
def read(path): return json.loads(path.read_text(encoding='utf-8'))
def digest(path): return hashlib.sha256(path.read_bytes()).hexdigest()
def write(path,value): path.write_text(json.dumps(value,ensure_ascii=True,indent=2)+'\n',encoding='utf-8')

page=PACKAGE/'index.html'
text=page.read_text(encoding='utf-8')
for old,new in [('\u00b7','-'),('\u2026','...'),('\u2190','&lt;-'),('\u2013','-'),('\u2014','-'),('\u2018',"'"),('\u2019',"'"),('\u201c','"'),('\u201d','"')]:
    text=text.replace(old,new)
page.write_text(text,encoding='utf-8')
agents=PACKAGE/'AGENTS.md'
text=agents.read_text(encoding='utf-8')
text+='\n## Local package assurance\n\nThis is a locally generated reviewable draft, not a canonical release. Codex is\nthe sole admitted provider; Claude and Grok were skipped under the owner waiver.\nThe separate no-tools self-audit is not independent external review.\n\nIndependent review, source/version verification, jurisdiction and customary\nprofiles, licensed clauses, nested schemas and executable conformance remain\nholds. Direct HTTP checks were not attempted in the blocked sandbox. The\ncoordinator should run research/runs/wm-pol-027/check_sources.py outside it.\nSeven sources received selected browser review; that is not measured HTTP\nsuccess or a current-law certification. No remote availability was checked.\n'
agents.write_text(text,encoding='utf-8')

queue=HERE/'source-verification.csv'
with queue.open(encoding='utf-8',newline='') as f:
    reader=csv.DictReader(f); fields=reader.fieldnames; rows=list(reader)
for row in rows:
    row['live_status']='unverified'
    row['version_status']='displayed-version-reviewed-currentness-open'
    row['claim_support_status']='selected-passages-reviewed-by-codex'
    row['notes']='Direct HTTP not attempted in blocked sandbox; coordinator helper pending. See source-review.md. '+('Public abstract only; licensed clauses unreviewed.' if row['source_id']=='SRC-002' else 'Selected browser content inspected; not independent verification or complete current-law review.')
with queue.open('w',encoding='utf-8',newline='') as f:
    writer=csv.DictWriter(f,fieldnames=fields,lineterminator='\n'); writer.writeheader(); writer.writerows(rows)

result=read(HERE/'synthesis.result.json')
validation=read(HERE/'synthesis.validation.json')
adjudication=read(HERE/'adjudication.json')
manifest=read(PACKAGE/'publication.json')
spec=json.loads((PACKAGE/'spec.yaml').read_text(encoding='utf-8').split('\n',1)[1])
freeze=read(HERE/'audit-freeze.json')
for name,expected in freeze['sha256'].items(): assert digest(HERE/name)==expected,name
assert validation['valid'] and not adjudication['critical_conflicts']
assert manifest['synthesis_sha256']==spec['publication']['synthesisSha256']==digest(HERE/'synthesis.result.json')
assert manifest['review_state']=='reviewable-draft' and not manifest['canonical_publishable']
assert manifest['statistics']==validation['counts']
assert spec['structure']==result['structure'] and spec['serviceLayers']==result['service_layers']
assert all(h in spec['researchAdjudication']['publicationHolds'] for h in manifest['publication_holds'])
assert (HERE/'check_sources.py').read_bytes()==(ROOT/'research/runs/wm-pol-017/check_sources.py').read_bytes().replace(b'WM-POL-017',b'WM-POL-027')
for file in list(HERE.iterdir())+list(PACKAGE.iterdir()):
    if file.is_file():
        content=file.read_text(encoding='utf-8')
        assert not re.search('[\u2010-\u2015\u2018-\u201f\u00ab\u00bb]',content),file
for file in PACKAGE.iterdir(): assert file.read_text(encoding='utf-8').isascii(),file
report=dict(model_id='WM-POL-027',checked_at=NOW,valid=True,critical_conflicts=0,counts=validation['counts'],synthesis_sha256=digest(HERE/'synthesis.result.json'),package_files={f.name:digest(f) for f in PACKAGE.iterdir() if f.is_file()},checks=['Repository research schema and semantic validation','Frozen evidence and local audit plan digests','Publication digest, review state and counts','Structure and service projection equality','Visible holds and noncanonical flag','Plain ASCII package punctuation','Coordinator HTTP helper identical to example except model ID'],direct_http_attempted_count=0,http_200_count=0)
write(HERE/'local-package.validation.json',report)
(HERE/'HANDOFF.md').write_text('''# WM-POL-027 local package handoff

Sequence 204 completed through local package generation on 2026-10-06.
Validation is valid with zero critical conflicts: 7 sources, 6 bundles,
12 layers, 12 findings, 36 questions, 12 artifacts and 6 proposed functions.

Package: publications/wm-pol-027-property-right-tenure/ with spec.yaml,
publication.json, AGENTS.md and index.html. Research state: reviewable-draft,
noncanonical. See local-package.validation.json and adjudication.json.

Codex performed source-grounded research and a separate frozen no-tools local
self-audit. Claude and Grok were skipped, zero attempts, under the owner override
and existing single-provider waiver. The repository adjudication PLAN_SCHEMA,
compact_result and frozen_context helpers were used; its external-provider CLI
was not invoked. The package has no independent second-provider review.

Direct HTTP checks were not attempted because the owner reported the sandbox
block. The check_sources.py helper matches WM-POL-017 byte-for-byte except the
model ID. The coordinator should run it outside the sandbox. The current
source-http-checks.json is an explicit not-run record, not a failure or success
measurement. Browser support and displayed version limits are in source-review.md
and source-verification.csv. ISO evidence is the public abstract only.

Independent-review, source/version, jurisdiction and customary-profile,
licensed-clause, licensing and executable-conformance holds remain visible.
Other asset profiles and detailed resource regimes remain research gaps.

The supplement was read as an untrusted lead and not edited. The registry has no
legacy_alias. Parcel parenthood is reconciled as a reference, not inheritance.
No shared checkpoint, log, status, registry, supplement or other model was edited.
No Git command, external provider call, server access or deployment was run.
LOG-ROW.md contains the isolated row for coordinator integration.

Validation used the bundled interpreter:
C:/Users/archi/.cache/codex-runtimes/codex-primary-runtime/dependencies/python/python.exe
with PYTHONDONTWRITEBYTECODE=1 and the existing read-only PYTHONPATH dependency:
R:/02_PROJECTS/02_Meta_Models_Platforms/Ver.cy/current/archives/codex-sessions/enterprise-vercy-apple-google-openai-2026-09-21/work/pydeps
No dependency was installed and no repository tool was modified.

Tools completed: validate_model_research.py, compare_model_research.py,
adjudicate_model_research.py helpers via freeze_audit.py and record_adjudication.py,
synthesize_model_research.py, build_source_verification_queue.py and
publish_model_research.py --model-id WM-POL-027 --version 0.1.0.
Stopped after this one model. No blocking problem remains for local delivery.
''',encoding='utf-8')
(HERE/'LOG-ROW.md').write_text('| 2026-10-06 | WM-POL-027 local publication | complete | Property Right / Tenure, sequence 204, written to publications/wm-pol-027-property-right-tenure as a noncanonical reviewable draft. Codex source-grounded research and separate frozen no-tools self-audit completed; validation valid, zero critical conflicts. 7 sources, 6 bundles, 12 layers, 12 findings, 36 questions, 12 artifacts and 6 proposed local functions. Claude and Grok skipped with zero attempts under the owner-authorized waiver. Relationship boundary preserves claims, recognition, registration, parties, resources, contested priority and external legal authority. Seven official sources selectively reviewed in browser; direct HTTP not attempted in blocked sandbox, coordinator helper pending. Independent-review, source/version, jurisdiction/customary-profile, licensed-clause and executable-conformance holds remain. Shared files untouched; stopped after this model. |\n',encoding='utf-8')
print(json.dumps(dict(valid=True,model_id='WM-POL-027',critical_conflicts=0,counts=validation['counts'],package=str(PACKAGE))))
