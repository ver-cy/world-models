"""Finalize and verify only this model's permitted local files."""
import csv
import hashlib
import html
import json
import re
from datetime import datetime, timezone
from pathlib import Path

HERE=Path(__file__).resolve().parent
ROOT=HERE.parents[2]
PACKAGE=ROOT/'publications/wm-flw-005-waste-circular'
NOW=datetime.now(timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ')
def read(path):
    return json.loads(path.read_text(encoding='utf-8'))
def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()
def write(path,value):
    path.write_text(json.dumps(value,ensure_ascii=True,indent=2)+'\n',encoding='utf-8')

# Normalize publisher display punctuation without changing the frozen synthesis.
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

This is a locally generated, noncanonical reviewable draft. The package status
does not establish remote availability. Codex is the sole active provider;
Claude and Grok were skipped with zero attempts under the owner waiver.
The separate no-tools Codex self-audit is not independent external review.

Independent review, live source/version verification, adoption-profile review
and executable conformance remain holds. All eight admitted sources returned
browser text for selected review. Direct HTTP was not attempted in the sandbox;
status codes and response hashes remain unmeasured. A coordinator checker is
provided in the research dossier. Preserve the full holds in `spec.yaml`.

- Specification URL: https://ver.cy/models/wm-flw-005-waste-circular/spec.yaml
- Storage type URL: unresolved; select and pin an adopting Dimension binding
- Interface URL: https://ver.cy/models/wm-flw-005-waste-circular/#template-builder
- Processes URL: https://ver.cy/processes/

These catalogue URLs are generated identifiers and references, not evidence
that this local package has been deployed. No executable waste operation,
shipment approval, legal-status determination or claim certification is supplied.
'''
    agents.write_text(content,encoding='utf-8')

queue=HERE/'source-verification.csv'
with queue.open(encoding='utf-8',newline='') as f:
    reader=csv.DictReader(f); fields=reader.fieldnames; rows=list(reader)
for row in rows:
    row['notes']='Selected browser text reviewed by Codex; no independent verification. Direct HTTP not attempted under owner-reported sandbox restriction; status unmeasured. See source-review.md. '
    if row['source_id'] in ['SRC-002','SRC-006']:
        row['notes']+='Dated legal text; complete current amendments and national applicability unresolved.'
    else:
        row['notes']+='Current version and profile applicability remain open.'
with queue.open('w',encoding='utf-8',newline='') as f:
    writer=csv.DictWriter(f,fieldnames=fields,lineterminator='\n');writer.writeheader();writer.writerows(rows)

result=read(HERE/'synthesis.result.json')
validation=read(HERE/'synthesis.validation.json')
adj=read(HERE/'adjudication.json')
manifest=read(PACKAGE/'publication.json')
spec=json.loads((PACKAGE/'spec.yaml').read_text(encoding='utf-8').split('\n',1)[1])
freeze=read(HERE/'audit-freeze.json')
for name,expected in freeze['sha256'].items():
    assert digest(HERE/name)==expected, 'Frozen evidence changed: '+name
audit=read(HERE/'adjudication-run.manifest.json')
assert audit['input_sha256']==digest(HERE/'audit-evidence-pack.json')
assert audit['output_sha256']==digest(HERE/'synthesis-plan.json')
assert audit['audit_memo_sha256']==digest(HERE/'no-tools-audit.md')
assert validation['valid'] and not adj['critical_conflicts']
assert manifest['model_id']==spec['metaModel']['id']=='WM-FLW-005'
assert manifest['synthesis_sha256']==spec['publication']['synthesisSha256']==digest(HERE/'synthesis.result.json')
assert manifest['review_state']=='reviewable-draft' and not manifest['canonical_publishable']
assert not spec['publication']['publishableCanonical']
assert manifest['statistics']==spec['statistics']==validation['counts']
for sk,rk in [('model','model'),('sources','sources'),('structure','structure'),('functions','functions'),('composition','composition'),('serviceLayers','service_layers'),('coverage','coverage')]:
    assert spec[sk]==result[rk], sk
assert manifest['providers']==['codex'] and set(manifest['waived_providers'])=={'claude','grok'}
assert spec['researchAdjudication']['publicationHolds']==manifest['publication_holds']==adj['publication_holds']
page_text=html.unescape((PACKAGE/'index.html').read_text(encoding='utf-8'))
for hold in adj['publication_holds']:
    assert hold in page_text, 'Human page omitted a hold'
assert (HERE/'check_sources.py').read_text(encoding='utf-8')==(ROOT/'research/runs/wm-pol-017/check_sources.py').read_text(encoding='utf-8').replace('WM-POL-017','WM-FLW-005')
http=read(HERE/'source-http-checks.json')
assert http['attempt_count']==0 and all(s['http_status'] is None for s in http['sources'])
for file in PACKAGE.iterdir():
    if file.is_file():
        value=file.read_text(encoding='utf-8')
        assert value.isascii(), 'Non-ASCII package text: '+file.name
        assert not re.search('[\u2010-\u2015\u2018-\u201f\u00ab\u00bb]',value),file.name
for file in HERE.iterdir():
    if file.is_file():
        assert file.read_text(encoding='utf-8').isascii(), 'Non-ASCII research text: '+file.name
report=dict(model_id='WM-FLW-005',sequence=302,checked_at=NOW,valid=True,critical_conflicts=0,counts=validation['counts'],synthesis_sha256=digest(HERE/'synthesis.result.json'),package_files={p.name:digest(p) for p in PACKAGE.iterdir() if p.is_file()},checks=['Repository schema and semantic validation','Frozen evidence and audit output digests intact','Model identity, projected sections, counts and synthesis digest agree','Provider waiver, noncanonical status and all holds visible in spec, manifest and human page','ASCII punctuation in research and package','Coordinator checker matches reference implementation except model ID','HTTP statuses remain unmeasured with zero attempts'],direct_http_attempt_count=0,measured_http_200_count=0,source_verification_status='hold',publication_scope='local package only')
write(HERE/'local-package.validation.json',report)
(HERE/'LOG-ROW.md').write_text('| 2026-10-06 | WM-FLW-005 local publication | complete | Sequence 302 Waste / Circular written to publications/wm-flw-005-waste-circular as a noncanonical reviewable draft. Codex source-grounded research, separate frozen no-tools self-audit, local adjudication and synthesis completed; validation valid, zero critical conflicts. 8 sources, 6 bundles, 12 layers, 12 findings, 48 questions, 12 artifacts and 6 proposed local functions. Claude and Grok skipped with zero attempts under the single-provider waiver. Bounded waste-flow accounts preserve lot lineage, quantity basis, qualified legal status, custody evidence, reporting boundaries and continuing aftercare links. Legacy F4/F6 splits and supplement status claims reconciled. Independent-review, source/version, adoption-profile and executable-conformance holds remain. Direct HTTP unattempted under owner-reported sandbox restriction; statuses unmeasured and coordinator checker prepared. Shared bookkeeping deferred to the coordinator. |\n',encoding='utf-8')
(HERE/'HANDOFF.md').write_text('''# WM-FLW-005 local package handoff

Exactly WM-FLW-005, queue sequence 302, completed through local publication.
Validation: valid. Critical conflicts: zero. Counts: 8 sources, 6 bundles,
12 layers, 12 findings, 48 questions, 12 artifacts and 6 proposed functions.

Package: `publications/wm-flw-005-waste-circular/`.
Version: `0.1.0-reviewable-draft`. Research state: `reviewable-draft`.
Noncanonical; package generation does not establish remote availability.
See `local-package.validation.json` for projection and digest checks.

Codex authored the source-grounded research and completed a separate no-tools
self-audit after the recorded evidence freeze. The repository adjudication
PLAN_SCHEMA and helpers were used locally; its external-provider CLI was not
run. Claude and Grok were skipped with zero attempts, as recorded in
`provider-attempts.json`. No independent external review is claimed.

The F5 legacy specification and unreviewed supplement were reconciled, not
adopted as authority. Waste status, treatment, custody and account closure are
separate; recovery or disposal cannot automatically establish end-of-waste.
Lot split/merge lineage, quantity basis and reporting boundaries prevent
unsupported recycling claims. Candidate movement, emission, land, water, food
and sustainability-claim references preserve their external ownership.

Holds remain: independent review; live source/version verification;
jurisdiction/material adoption-profile review; executable schema, mappings and
conformance. Eight admitted URLs returned browser text for selected review.
Direct HTTP was not attempted under the owner-reported sandbox block, so
response codes and hashes are unmeasured, not failed checks. Run
`research/runs/wm-flw-005/check_sources.py` outside the sandbox for HTTP evidence.
Its implementation matches WM-POL-017 except the model ID. HTTP success alone
does not close legal-version or claim-support review. See `source-review.md`
and the resumable `source-verification.csv`.

Only this research directory and its publication folder were written. No
shared registry, supplement, checkpoint, status or log was changed. No Git
command, remote write or deployment was run. `LOG-ROW.md` is ready for the
coordinator to integrate along with the shared checkpoint updates.

Validation used the bundled Python interpreter and the existing read-only
jsonschema dependency directory through PYTHONPATH:
`R:/02_PROJECTS/02_Meta_Models_Platforms/Ver.cy/current/archives/codex-sessions/enterprise-vercy-apple-google-openai-2026-09-21/work/pydeps`.
PYTHONDONTWRITEBYTECODE=1 prevented tool-module cache writes. No dependency or
repository tool was modified. No blocking problem remains for this local
reviewable package; the listed research holds remain open.
''',encoding='utf-8')
print(json.dumps(dict(valid=True,critical_conflicts=0,counts=validation['counts'],publication_folder=str(PACKAGE),holds=len(adj['publication_holds']))))
