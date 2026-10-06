"""Finalize and verify only WM-REC-011 local artifacts. No shared-file writes."""
import csv
import hashlib
import json
import re
from datetime import datetime, timezone
from pathlib import Path

HERE=Path(__file__).resolve().parent
ROOT=HERE.parents[2]
PACKAGE=ROOT/'publications/wm-rec-011-evidence-supporting-record'

def read(path):
    return json.loads(path.read_text(encoding='utf-8'))

def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()

def write(path,value):
    path.write_text(json.dumps(value,ensure_ascii=True,indent=2)+'\n',encoding='utf-8')

page=PACKAGE/'index.html'
content=page.read_text(encoding='utf-8')
for old,new in [('\u00b7','-'),('\u2026','...'),('\u2190','&lt;-'),('\u2013','-'),('\u2014','-'),('\u2018',"'"),('\u2019',"'"),('\u201c','"'),('\u201d','"'),('\u00ab','"'),('\u00bb','"')]:
    content=content.replace(old,new)
page.write_text(content,encoding='utf-8')
agents=PACKAGE/'AGENTS.md'
text=agents.read_text(encoding='utf-8').replace('Preserve\n   immutable history and resolvable references.','Preserve\n   lawful history and resolvable references under retention and erasure rules.')
if '## Local package assurance' not in text:
    text+='\n## Local package assurance\n\nThis package was generated locally as a noncanonical reviewable draft. Local\npublication status does not establish remote availability. Codex is the sole\nactive provider; Claude and Grok were skipped under the owner-authorized waiver.\nThe separate no-tools self-audit is not independent external review.\n\nIndependent review, source/version verification, jurisdiction and profile\napplicability, and executable conformance remain holds. No direct HTTP checks\nwere attempted in the blocked sandbox. Eight references yielded substantive\nbrowser text; GDPR evidence is limited to official indexed excerpts. The\ncoordinator must run the source checker outside the sandbox and review content.\n\nHistory, payloads and audit metadata remain subject to lawful retention, holds\nand erasure. No bootstrap instruction authorizes indefinite personal-data\nretention or mutation of external masters.\n'
agents.write_text(text,encoding='utf-8')
queue=HERE/'source-verification.csv'
with queue.open(encoding='utf-8',newline='') as f:
    reader=csv.DictReader(f); fields=reader.fieldnames; rows=list(reader)
for row in rows:
    limited=row['source_id']=='SRC-007'
    row['live_status']='not-attempted-sandbox-restriction'
    row['version_status']='indexed-version-only-currentness-unverified' if limited else 'declared-version-reviewed-currentness-unverified'
    row['claim_support_status']='selected-official-indexed-concepts-only' if limited else 'selected-primary-concepts-reviewed'
    row['notes']='See source-review.md. Direct HTTP checks: zero attempts, no measured status. '+('Browser opens challenged; full GDPR text remains unverified.' if limited else 'Substantive browser text accessible; no full clause or conformance audit claimed.')
with queue.open('w',encoding='utf-8',newline='') as f:
    writer=csv.DictWriter(f,fieldnames=fields,lineterminator='\n'); writer.writeheader(); writer.writerows(rows)

result=read(HERE/'synthesis.result.json')
validation=read(HERE/'synthesis.validation.json')
adjudication=read(HERE/'adjudication.json')
publication=read(PACKAGE/'publication.json')
raw=(PACKAGE/'spec.yaml').read_text(encoding='utf-8')
spec=json.loads(raw.split('\n',1)[1] if raw.startswith('#') else raw)
assert validation['valid'] and not adjudication['critical_conflicts']
assert publication['model_id']=='WM-REC-011'
assert publication['review_state']=='reviewable-draft' and not publication['canonical_publishable']
assert publication['statistics']==validation['counts']==spec['statistics']
assert publication['synthesis_sha256']==digest(HERE/'synthesis.result.json')==spec['publication']['synthesisSha256']
assert publication['publication_holds']==adjudication['publication_holds']==spec['researchAdjudication']['publicationHolds']
assert publication['providers']==['codex'] and set(publication['waived_providers'])=={'claude','grok'}
for key in ['model','sources','structure','functions','composition','coverage']:
    assert spec[key]==result[key],key+' projection differs'
assert spec['serviceLayers']==result['service_layers']
freeze=read(HERE/'audit-freeze.json')
for name,expected in freeze['sha256'].items():
    assert digest(HERE/name)==expected,'Frozen evidence changed: '+name
audit=read(HERE/'adjudication-run.manifest.json')
assert audit['output_sha256']==digest(HERE/'synthesis-plan.json')
assert audit['audit_memo_sha256']==digest(HERE/'no-tools-audit.md')
reference=(ROOT/'research/runs/wm-pol-017/check_sources.py').read_text(encoding='utf-8').replace('WM-POL-017','WM-REC-011')
assert (HERE/'check_sources.py').read_text(encoding='utf-8')==reference
assert len(rows)==9 and all(r['live_status']=='not-attempted-sandbox-restriction' for r in rows)

handoff='''# WM-REC-011 local publication handoff

Queue 207 is complete through local package generation only. Validation is
valid with zero critical conflicts: 9 sources, 6 bundles, 12 layers, 12 findings,
36 questions, 12 artifacts and 6 proposed local functions.

Package: publications/wm-rec-011-evidence-supporting-record/.
Research assurance: reviewable-draft, noncanonical. Publication lifecycle is a
local package label and does not establish remote availability.

Claude and Grok were skipped with zero attempts under the explicit owner
override and existing single-provider waiver. Codex authored source-grounded
research and performed a separate frozen no-tools self-audit. The audit used
the repository adjudication helpers and plan schema without invoking its
external-provider CLI. The supplement remained an untrusted lead and was not
edited. No legacy alias exists for this model.

Independent-review, source/version, jurisdiction/profile and executable
conformance holds remain. Eight references yielded substantive browser text;
GDPR was available only through selected official indexed excerpts. Direct
HTTP checks were not attempted because the sandbox restriction was declared
by the owner. Zero measured HTTP 200 responses is not a failed-request count.
check_sources.py matches the WM-POL-017 checker except for the model ID. The
coordinator can run it outside the sandbox, then review response content,
versions and claim support. A successful HTTP response does not close all holds.

Only this run folder and its publication folder were written. No shared state,
log, status, registry or supplement was changed. No git command, external
provider call, deployment or server operation was run. LOG-ROW.md supplies the
one-row coordinator log input. Stop here; no next-model work is authorized.

Validation used the bundled Python interpreter with -B and this existing
read-only dependency directory through PYTHONPATH:
R:/02_PROJECTS/02_Meta_Models_Platforms/Ver.cy/current/archives/codex-sessions/enterprise-vercy-apple-google-openai-2026-09-21/work/pydeps
No dependency was installed and no repository tool was modified.

See local-package.validation.json for package equality, digest, audit-freeze,
provider-waiver, hold visibility and content-style checks. Designed runtime
acceptance cases are unexecuted; structural validity is not instance conformance.
'''
(HERE/'HANDOFF.md').write_text(handoff,encoding='utf-8')
log='| 2026-10-06 | WM-REC-011 local publication | complete | Evidence / Supporting Record written to publications/wm-rec-011-evidence-supporting-record as a noncanonical reviewable draft. Codex source-grounded research and separate frozen no-tools self-audit completed; validation valid, zero critical conflicts. 9 sources, 6 bundles, 12 layers, 12 findings, 36 questions, 12 artifacts and 6 proposed local functions. Claude and Grok skipped with zero attempts under the owner-authorized single-provider waiver. Persistent descriptor identity, separately qualified evidential uses, source and representation provenance, baseline-qualified integrity observations, custody gaps, scoped assessments, access, retention and loss-aware exchange. Eight substantive browser source readings and selected official indexed GDPR evidence; direct HTTP checks not attempted in the blocked sandbox, zero measured HTTP 200 responses. Independent-review, source/version, jurisdiction/profile and executable-conformance holds remain. Coordinator source checker and handoff included. |\n'
(HERE/'LOG-ROW.md').write_text(log,encoding='utf-8')
bad=[]
for directory in [HERE,PACKAGE]:
    for path in directory.rglob('*'):
        if path.is_file() and path.suffix in ['.json','.md','.py','.csv','.yaml','.html']:
            text=path.read_text(encoding='utf-8')
            if re.search('[\u2010-\u2015\u2018-\u201f\u00ab\u00bb]',text):
                bad.append(str(path.relative_to(ROOT))+': forbidden punctuation')
            if re.search(r'\b(?:Orke'+'stron|Axia'+'cracy|M'+'OS)\b',text,re.I):
                bad.append(str(path.relative_to(ROOT))+': prohibited name')
assert not bad,bad
report=dict(model_id='WM-REC-011',validated_at=datetime.now(timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ'),valid=True,critical_conflicts=[],counts=validation['counts'],review_state=publication['review_state'],canonical_publishable=False,checks=dict(research_validation=True,publication_digest=True,projection_equality=True,audit_freeze=True,plan_and_memo_hashes=True,provider_waiver_visible=True,holds_visible=True,source_check_script_matches_example=True,source_measurements_honest=True,content_style=True),publication_folder=str(PACKAGE.relative_to(ROOT)).replace('\\','/'),hold_categories=['independent-review','source-version-verification','jurisdiction-profile-review','executable-conformance'],source_http_attempts=0,measured_http_200=0,files={p.name:digest(p) for p in PACKAGE.iterdir() if p.is_file()})
write(HERE/'local-package.validation.json',report)
print(json.dumps(report,indent=2))
