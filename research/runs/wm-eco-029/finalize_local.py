"""Verify and finish only WM-ECO-029 run and local publication package."""
import csv
import hashlib
import json
import re
import sys
from datetime import datetime, timezone
from pathlib import Path

HERE=Path(__file__).resolve().parent
ROOT=HERE.parents[2]
PACKAGE=ROOT/'publications/wm-eco-029-loyalty-reward'
sys.path.insert(0,str(ROOT/'tools'))
from validate_model_research import validate

def read(path):
    return json.loads(path.read_text(encoding='utf-8'))
def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()
def write(path,value):
    path.write_text(json.dumps(value,ensure_ascii=True,indent=2)+'\n',encoding='utf-8')

page=PACKAGE/'index.html'
content=page.read_text(encoding='utf-8')
for old,new in [('\u00b7','-'),('\u2026','...'),('\u2190','&lt;-'),('\u2013','-'),('\u2014','-'),('\u2018',"'"),('\u2019',"'"),('\u201c','"'),('\u201d','"')]:
    content=content.replace(old,new)
page.write_text(content,encoding='utf-8')
agents=PACKAGE/'AGENTS.md'
content=agents.read_text(encoding='utf-8')
if '## Local package assurance' not in content:
    content+='''
## Local package assurance

This package was generated locally as a noncanonical reviewable draft. No remote
availability is established. Codex is the sole active provider; Claude and Grok
were skipped under the owner waiver. The separate local no-tools self-audit is
not independent external review. Preserve all holds in spec.yaml.

Independent review, source/version verification, adopting legal/accounting
profiles and executable conformance remain open. Direct HTTP was not attempted
under the owner-reported sandbox block; no status was measured. Browser text
evidence is documented in the run source-review.md. A coordinator checker is
provided, but HTTP success alone cannot establish substantive source support.

- Specification URL: https://ver.cy/models/wm-eco-029-loyalty-reward/spec.yaml
- Storage type URL: select and pin an adopting storage binding before use; no storage binding is supplied by this format-independent research package
- Interface URL: https://ver.cy/models/wm-eco-029-loyalty-reward/#template-builder
- Processes URL: https://ver.cy/processes/

The root is a member-program relationship. Shared program definitions, customer
identity, purchases, fulfillment, payments and accounting retain separate
masters. Functions are proposed local evidence operations and authorize no live
credit, redemption, forfeiture, suspension or message delivery.
'''
    agents.write_text(content,encoding='utf-8')

queue=HERE/'source-verification.csv'
with queue.open(encoding='utf-8',newline='') as f:
    reader=csv.DictReader(f); fields=reader.fieldnames; rows=list(reader)
for row in rows:
    row.update(live_status='unverified',version_status='unverified',claim_support_status='selected-claims-reviewed-by-codex',notes='Browser text accessible; selected support and limitations in source-review.md. Direct HTTP not attempted under owner-reported sandbox restriction; no status measured. Coordinator checker pending; current applicability, release pins and licensing unverified.')
with queue.open('w',encoding='utf-8',newline='') as f:
    writer=csv.DictWriter(f,fieldnames=fields,lineterminator='\n'); writer.writeheader(); writer.writerows(rows)

result=read(HERE/'synthesis.result.json')
validation=validate(result,'WM-ECO-029')
assert validation['valid'],validation
assert read(HERE/'synthesis.validation.json')==validation
adjudication=read(HERE/'adjudication.json')
manifest=read(PACKAGE/'publication.json')
spec=json.loads((PACKAGE/'spec.yaml').read_text(encoding='utf-8').split('\n',1)[1])
assert not adjudication['critical_conflicts']
assert adjudication['reviewable'] and not adjudication['publishable']
assert manifest['synthesis_sha256']==spec['publication']['synthesisSha256']==digest(HERE/'synthesis.result.json')
assert manifest['model_id']==spec['metaModel']['id']=='WM-ECO-029'
assert manifest['review_state']=='reviewable-draft' and not manifest['canonical_publishable']
assert manifest['providers']==['codex'] and set(manifest['waived_providers'])=={'claude','grok'}
assert manifest['statistics']==validation['counts']==spec['statistics']
for target,source in [('structure','structure'),('functions','functions'),('composition','composition'),('serviceLayers','service_layers')]:
    assert spec[target]==result[source],target
assert manifest['publication_holds']==spec['researchAdjudication']['publicationHolds']==adjudication['publication_holds']
assert all(hold in (PACKAGE/'index.html').read_text(encoding='utf-8') for hold in manifest['publication_holds'])
freeze=read(HERE/'audit-freeze.json')
for name,expected in freeze['sha256'].items():
    assert digest(HERE/name)==expected,name
audit=read(HERE/'adjudication-run.manifest.json')
assert audit['output_sha256']==digest(HERE/'synthesis-plan.json')
assert audit['audit_memo_sha256']==digest(HERE/'no-tools-audit.md')
assert (HERE/'check_sources.py').read_text(encoding='utf-8')==(ROOT/'research/runs/wm-pol-017/check_sources.py').read_text(encoding='utf-8').replace('WM-POL-017','WM-ECO-029')

handoff='''# WM-ECO-029 local publication handoff

Sequence 298 only is complete through local package generation. Model name:
Loyalty / Reward. Root kind: relationship. Validation is valid with zero critical
conflicts: 9 primary sources from six source organizations, 6 bundles, 12 layers,
12 findings, 48 questions, 12 artifacts and 6 proposed local functions.

Package: publications/wm-eco-029-loyalty-reward/.
Version: 0.1.0. Research assurance: reviewable-draft, noncanonical.
Required spec.yaml, publication.json and AGENTS.md plus index.html are present.
See local-package.validation.json for projection, digest and content checks.

Codex performed source-grounded research, a separate frozen no-tools self-audit,
local adjudication via repository PLAN_SCHEMA and helpers, synthesis and
validation. Claude and Grok were skipped with zero attempts under the explicit
owner override and existing waiver. No independent external review is claimed.

The membership boundary preserves program, customer, purchase, fulfillment,
payment and accounting masters. Membership tiers differ from reward cost
brackets. Non-point and paid eligibility remain expressible. Event attribution,
qualified balances, reservation uncertainty and contested forfeiture are
explicit. The unreviewed supplement was reconciled as a lead and not edited.
The registry has no legacy alias; WM-ORG-014 remains a candidate reference.

Holds: independent external review; live source/version/licensing verification;
adopting legal, accounting and program profiles; executable instance schemas,
concurrency, mappings and conformance fixtures. The synthesis includes the
standard additional waiver hold, so there are five hold strings in four areas.

Direct HTTP was not attempted under the owner's reported sandbox restriction.
Zero successful responses were measured because no statuses were measured.
Nine source pages were accessible via browser text; selected claim support is
documented in source-review.md. The coordinator can run check_sources.py outside
the sandbox. It is the WM-POL-017 checker with only model ID changed. HTTP 200 is
not a source-content, current-law or current-version verification by itself.

No shared file was edited. No Git command, provider CLI, deployment, server,
remote message or external write was attempted. LOG-ROW.md is the isolated row
for coordinator integration. Shared bookkeeping and any commit belong to the
coordinator. No other model was processed and no next-model work was started.

Validation used the bundled Python interpreter and the same read-only local
jsonschema dependency directory used by WM-POL-017, supplied via PYTHONPATH:
R:/02_PROJECTS/02_Meta_Models_Platforms/Ver.cy/current/archives/codex-sessions/enterprise-vercy-apple-google-openai-2026-09-21/work/pydeps
PYTHONDONTWRITEBYTECODE=1 prevented shared tool cache writes. No dependencies
were installed and no repository tool was modified. No blocking problem remains
for a reviewable local package; the holds prevent canonical promotion.
'''
(HERE/'HANDOFF.md').write_text(handoff,encoding='utf-8')
log='| 2026-10-06 | WM-ECO-029 local publication | complete | Sequence 298 Loyalty / Reward written to publications/wm-eco-029-loyalty-reward as a noncanonical reviewable draft. Codex source-grounded research, separate frozen no-tools self-audit, local adjudication and synthesis completed; validation valid, zero critical conflicts. 9 primary sources, 6 bundles, 12 layers, 12 findings, 48 questions, 12 artifacts and 6 proposed local functions. Claude and Grok skipped with zero attempts under the single-provider waiver. Member-program relationship boundary preserves shared program, customer, purchase, fulfillment and accounting masters; membership tiers, reward brackets, reserved points and fulfillment are distinct. Independent-review, source/version, adoption-profile and executable-conformance holds remain. Direct HTTP not attempted under owner-reported sandbox restriction; no status measured, coordinator checker supplied. Shared-file integration deferred to the coordinator. |\n'
(HERE/'LOG-ROW.md').write_text(log,encoding='utf-8')
for folder in (HERE,PACKAGE):
    for file in folder.iterdir():
        if file.is_file():
            content=file.read_text(encoding='utf-8')
            assert content.isascii(),file
            assert not re.search('[\u2010-\u2015\u2018-\u201f\u00ab\u00bb]',content),file
report=dict(model_id='WM-ECO-029',checked_at=datetime.now(timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ'),valid=True,critical_conflicts=0,counts=validation['counts'],review_state='reviewable-draft',canonical_publishable=False,synthesis_sha256=digest(HERE/'synthesis.result.json'),package_files={p.name:digest(p) for p in PACKAGE.iterdir() if p.is_file()},checks=['Repository schema and semantic validation','Frozen input and audit plan digests','Publication identity, counts, source digest and projected content','Noncanonical waiver and holds visible in manifest, spec, page and agent instructions','ASCII punctuation in run and publication files','Coordinator HTTP checker matches completed example except model ID'],http_attempt_count=0,http_200_count=0,http_status='unmeasured; coordinator check pending')
write(HERE/'local-package.validation.json',report)
print(json.dumps(dict(valid=True,critical_conflicts=0,counts=validation['counts'],publication=str(PACKAGE),holds=len(manifest['publication_holds'])),indent=2))
