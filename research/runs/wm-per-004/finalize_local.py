"""Check only the WM-PER-004 package and write its coordinator handoff."""
import csv
import hashlib
import html
import json
import re
from datetime import datetime, timezone
from pathlib import Path

HERE=Path(__file__).resolve().parent
ROOT=HERE.parents[2]
PACKAGE=ROOT/'publications/wm-per-004-household-family'
def read(path):
    return json.loads(path.read_text(encoding='utf-8'))
def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()
def write(path,value):
    path.write_text(json.dumps(value,ensure_ascii=True,indent=2)+'\n',encoding='utf-8')

# Repository publisher display punctuation is normalized locally, without
# changing the frozen research, synthesis or any shared generator.
page=PACKAGE/'index.html'
text=page.read_text(encoding='utf-8')
for old,new in [('\u00b7','-'),('\u2026','...'),('\u2190','&lt;-'),('\u2013','-'),('\u2014','-'),('\u2018',"'"),('\u2019',"'"),('\u201c','"'),('\u201d','"')]:
    text=text.replace(old,new)
page.write_text(text,encoding='utf-8')
agents=PACKAGE/'AGENTS.md'
text=agents.read_text(encoding='utf-8')
if '## Local package assurance' not in text:
    text+='''
## Local package assurance

This package was generated locally as a noncanonical reviewable draft. Codex
was the sole provider. Claude and Grok were skipped under the owner-authorized
waiver. The separate frozen no-tools self-audit is not independent review.

Independent review, source/version checks, local legal and safeguarding profiles,
and executable conformance remain holds. Six source documents were readable
through the web tool; GDPR support was limited to official indexed excerpts.
No direct HTTP request was attempted under the owner-reported sandbox block;
all seven statuses remain unmeasured. Local package generation does not establish
remote availability. See spec.yaml for every full publication hold.

Preserving history means preserving only lawful necessary continuity metadata;
it does not override erasure, minimisation or retention limits. The specific
subject and field access rules in spec.yaml govern member views. No reference
person, custodian or family relationship grants blanket access or authority.
'''
    agents.write_text(text,encoding='utf-8')

queue=HERE/'source-verification.csv'
with queue.open(encoding='utf-8',newline='') as handle:
    reader=csv.DictReader(handle);fields=reader.fieldnames;rows=list(reader)
for row in rows:
    row['live_status']='unmeasured-not-attempted'
    row['version_status']='pending-coordinator-review'
    row['claim_support_status']='partial-indexed-official-excerpts' if row['source_id']=='SRC-006' else 'selected-sections-reviewed-by-codex'
    row['notes']='No direct HTTP request attempted under owner-reported sandbox block. See source-review.md. '+('Full legal text and current consolidation unverified.' if row['source_id']=='SRC-006' else 'Readable via web tool, not a local HTTP status or independent verification claim.')
with queue.open('w',encoding='utf-8',newline='') as handle:
    writer=csv.DictWriter(handle,fieldnames=fields,lineterminator='\n');writer.writeheader();writer.writerows(rows)

result=read(HERE/'synthesis.result.json')
validation=read(HERE/'synthesis.validation.json')
adjudication=read(HERE/'adjudication.json')
manifest=read(PACKAGE/'publication.json')
spec=json.loads((PACKAGE/'spec.yaml').read_text(encoding='utf-8').split('\n',1)[1])
sha=digest(HERE/'synthesis.result.json')
assert validation['valid'] and not adjudication['critical_conflicts']
assert manifest['model_id']=='WM-PER-004'
assert manifest['synthesis_sha256']==spec['publication']['synthesisSha256']==sha
assert manifest['statistics']==validation['counts']==spec['statistics']
assert manifest['review_state']=='reviewable-draft' and not manifest['canonical_publishable']
assert manifest['providers']==['codex'] and set(manifest['waived_providers'])=={'claude','grok'}
assert spec['structure']==result['structure'] and spec['serviceLayers']==result['service_layers']
assert manifest['publication_holds']==spec['researchAdjudication']['publicationHolds']
rendered=html.unescape((PACKAGE/'index.html').read_text(encoding='utf-8'))
assert all(hold in rendered for hold in manifest['publication_holds'])
freeze=read(HERE/'audit-freeze.json')
assert all(digest(HERE/name)==value for name,value in freeze['sha256'].items())
example=(ROOT/'research/runs/wm-pol-017/check_sources.py').read_text(encoding='utf-8')
assert (HERE/'check_sources.py').read_text(encoding='utf-8')==example.replace('WM-POL-017','WM-PER-004')
for folder in [HERE,PACKAGE]:
    for file in folder.iterdir():
        if file.is_file():
            body=file.read_text(encoding='utf-8')
            assert not re.search('[\u2010-\u2015\u2018-\u201f\u00ab\u00bb]',body),file

report=dict(model_id='WM-PER-004',checked_at=datetime.now(timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ'),valid=True,critical_conflicts=0,counts=validation['counts'],synthesis_sha256=sha,package_files={p.name:digest(p) for p in PACKAGE.iterdir() if p.is_file()},checks=['Repository schema and semantic validation','Frozen evidence hashes and adjudication plan schema','Publication identity, counts and synthesis hash','Projected structure and service layers equal synthesis','Provider waiver, noncanonical review state and complete holds visible','Checker identical to completed example except model identifier','Plain punctuation in run and package'],direct_http_attempted_count=0,http_200_count=0,http_limitation='Unmeasured, not attempted under owner-reported sandbox restriction')
write(HERE/'local-package.validation.json',report)
(HERE/'LOG-ROW.md').write_text('| 2026-10-06 | WM-PER-004 local publication | complete | Sequence 259 Household / Family written to publications/wm-per-004-household-family as a noncanonical reviewable draft. Codex source-grounded research, separate frozen no-tools self-audit, local adjudication and synthesis completed; validation valid, zero critical conflicts. 7 primary sources, 6 bundles, 12 layers, 12 findings, 36 questions, 12 artifacts and 6 proposed local functions. Claude and Grok skipped with zero attempts under the owner-authorized single-provider waiver. Typed household and family-network contexts preserve independent statistical definitions, person and dwelling masters, qualified kinship, care, residence and per-person access. Six source documents readable through the web tool; GDPR evidence limited to official indexed excerpts. Direct HTTP unmeasured with zero attempts; coordinator checker prepared. Independent-review, source/version, legal-profile and executable-conformance holds remain. Shared bookkeeping is deferred to the coordinator. |\n',encoding='utf-8')
(HERE/'HANDOFF.md').write_text('''# WM-PER-004 local publication handoff

Sequence 259 only is complete through local package generation on 2026-10-06.
Validation is valid with zero critical conflicts. Counts: 7 primary sources,
6 bundles, 12 layers, 12 findings, 36 questions, 12 artifacts and 6 proposed
local functions. Package version: 0.3.0.

Package: publications/wm-per-004-household-family/ with spec.yaml,
publication.json, AGENTS.md and index.html. The publisher's lifecycle value
published denotes this generated distribution; no remote availability is
claimed. Review state remains reviewable-draft, noncanonical. See
local-package.validation.json for digest and package checks.

Claude and Grok were skipped with zero attempts under the existing waiver and
owner override. Codex authored the source-grounded result. A separate no-tools
self-audit used frozen evidence, then the repository adjudication PLAN_SCHEMA
and helpers validated its plan. The Claude-launching adjudication CLI was not
called. Comparison, synthesis, validation, source queue and publication used
the repository tools without changing them.

The H2 legacy specification and unreviewed supplement were reconciled as leads.
Households and family networks have explicit separate context kinds; statistical
family groups are qualified projections. The legacy blanket member-view and
joint-authority assumptions were rejected. No legal relationship registration,
custody decision, payment or certified extract issuance is implemented.

Holds: independent external review; source/version verification; local legal,
privacy and safeguarding profiles; executable instance schemas and conformance.
Six documents were readable through the web tool. GDPR retrieval produced
challenge content, so only selected official indexed excerpts support it.
All seven direct HTTP statuses remain unmeasured: zero requests attempted,
zero measured HTTP 200 responses. check_sources.py matches wm-pol-017's checker
except the model ID and is ready for coordinator execution outside the sandbox.
HTTP success alone does not close version, content, legal or licensing review.

Only this run and this model's publication folder were written. Shared state,
log, status, registry and supplements were not edited. LOG-ROW.md contains the
coordinator's proposed single table row. No git command, deployment, server,
remote publication or other model work was performed. The requested branch is
owner-supplied context, not independently verified with git.

Python used the bundled interpreter at
C:/Users/archi/.cache/codex-runtimes/codex-primary-runtime/dependencies/python/python.exe
with PYTHONDONTWRITEBYTECODE=1 and the existing read-only dependency path:
R:/02_PROJECTS/02_Meta_Models_Platforms/Ver.cy/current/archives/codex-sessions/enterprise-vercy-apple-google-openai-2026-09-21/work/pydeps
No dependency was installed. Shell script execution was disabled; direct Python
invocation completed all checks successfully.

Coordinator next steps: run the direct-source checker, review remaining holds,
and integrate shared bookkeeping and commit under batch authority. Do not
reinterpret this self-audit as independent review. Preserve the pre-check audit
freeze as historical evidence if coordinator checks update source-http-checks.json.
No blocking problem remains for the local reviewable package. Stop here.
''',encoding='utf-8')
print(json.dumps(dict(valid=True,critical_conflicts=0,counts=validation['counts'],package=str(PACKAGE)),indent=2))
