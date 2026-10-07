"""Verify and finish this model's local package without shared bookkeeping."""
import csv
import hashlib
import json
import re
from datetime import datetime, timezone
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
PACKAGE = ROOT/'publications/wm-obj-021-handling-unit-logistics-container'

def read(path):
    return json.loads(path.read_text(encoding='utf-8'))

def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()

def write(path, value):
    assert path.is_relative_to(HERE) or path.is_relative_to(PACKAGE)
    path.write_text(json.dumps(value,ensure_ascii=True,indent=2)+'\n',encoding='utf-8')

freeze=read(HERE/'audit-freeze.json')
for name, expected in freeze['sha256'].items():
    assert digest(HERE/name)==expected, name
checker=(ROOT/'research/runs/wm-pol-017/check_sources.py').read_text(encoding='utf-8').replace('WM-POL-017','WM-OBJ-021')
assert (HERE/'check_sources.py').read_text(encoding='utf-8')==checker

page=PACKAGE/'index.html'
content=page.read_text(encoding='utf-8')
for old,new in [('\u00b7','-'),('\u2026','...'),('\u2190','&lt;-'),('\u2013','-'),('\u2014','-'),('\u2018',"'"),('\u2019',"'"),('\u201c','"'),('\u201d','"')]:
    content=content.replace(old,new)
content=content.replace('<strong>Published.</strong>','<strong>Local reviewable-draft package.</strong>')
content=content.replace('World Models - Published','World Models - Reviewable draft')
page.write_text(content,encoding='utf-8')
agents=PACKAGE/'AGENTS.md'
text=agents.read_text(encoding='utf-8')
text+='\n## Local research assurance\n\nThis is a locally generated, noncanonical reviewable draft. Codex is the sole\nactive provider. Claude and Grok were skipped with zero attempts under the\nowner-authorized waiver. The separate no-tools Codex self-audit is not an\nindependent external review. Independent review, live source/version checks,\nadoption profiles and executable conformance remain holds. Direct HTTP was not\nattempted under the reported sandbox restriction; no status was measured.\nSix sources returned full text with selected sections reviewed; two have only\nindexed official excerpts. Read the full holds in spec.yaml. Generated catalogue\nURLs do not establish remote availability.\n'
agents.write_text(text,encoding='utf-8')

queue=HERE/'source-verification.csv'
with queue.open(encoding='utf-8',newline='') as h:
    reader=csv.DictReader(h); fields=reader.fieldnames; rows=list(reader)
for row in rows:
    row['live_status']='unverified'
    row['version_status']='unverified'
    row['claim_support_status']='limited-codex-review'
    row['notes']='Direct HTTP unattempted under owner-reported block; status unmeasured. '+('Official indexed excerpt only; full browser retrieval failed.' if row['source_id'] in ('SRC-005','SRC-006') else 'Full text returned by browser; selected sections reviewed only.')+' See source-review.md; current version and applicability remain open.'
with queue.open('w',encoding='utf-8',newline='') as h:
    writer=csv.DictWriter(h,fieldnames=fields,lineterminator='\n');writer.writeheader();writer.writerows(rows)

result=read(HERE/'synthesis.result.json')
validation=read(HERE/'synthesis.validation.json')
adjudication=read(HERE/'adjudication.json')
manifest=read(PACKAGE/'publication.json')
spec=json.loads((PACKAGE/'spec.yaml').read_text(encoding='utf-8').split('\n',1)[1])
synthesis_digest=digest(HERE/'synthesis.result.json')
assert validation['valid'] and not adjudication['critical_conflicts']
assert manifest['model_id']==spec['metaModel']['id']=='WM-OBJ-021'
assert manifest['synthesis_sha256']==spec['publication']['synthesisSha256']==synthesis_digest
assert manifest['review_state']=='reviewable-draft' and not manifest['canonical_publishable']
assert manifest['providers']==['codex'] and set(manifest['waived_providers'])=={'claude','grok'}
assert not spec['publication']['publishableCanonical']
assert manifest['statistics']==validation['counts']==spec['statistics']
for key,target in [('structure','structure'),('functions','functions'),('composition','composition'),('service_layers','serviceLayers'),('sources','sources')]:
    assert result[key]==spec[target],key
assert manifest['publication_holds']==spec['researchAdjudication']['publicationHolds']==adjudication['publication_holds']
assert all(hold in content for hold in manifest['publication_holds'])
assert len(manifest['publication_holds'])>=4
for file in list(HERE.iterdir())+list(PACKAGE.iterdir()):
    if file.is_file():
        body=file.read_text(encoding='utf-8')
        assert not re.search('[\u2010-\u2015\u2018-\u201f\u00ab\u00bb]',body),file
        assert body.isascii(),file
        assert not re.search(r'\b(?:Ork'+'estron|Axia'+'cracy|M'+'OS)\b',body,re.I),file
report=dict(model_id='WM-OBJ-021',sequence=340,checked_at=datetime.now(timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ'),valid=True,critical_conflicts=0,review_state='reviewable-draft',counts=validation['counts'],synthesis_sha256=synthesis_digest,package_files={f.name:digest(f) for f in PACKAGE.iterdir() if f.is_file()},checks=['Repository research schema and semantic gates passed','Frozen candidate, evidence and local audit intact','Local plan validated using repository adjudication schema','Publication identity, digest, count and projection equality','Visible waiver and source/profile/conformance holds','Plain ASCII punctuation and content checks','Coordinator checker matches completed example except model ID'],direct_http_status='unmeasured; not attempted',write_scope=['research/runs/wm-obj-021/','publications/wm-obj-021-handling-unit-logistics-container/'])
write(HERE/'local-package.validation.json',report)

(HERE/'LOG-ROW.md').write_text('| 2026-10-07 | WM-OBJ-021 local publication | complete | Sequence 340 Handling Unit / Logistics Container written to publications/wm-obj-021-handling-unit-logistics-container as a noncanonical reviewable draft. Codex source-grounded research, separate frozen no-tools self-audit, local adjudication and synthesis completed; validation valid, zero critical conflicts. 8 sources, 6 bundles, 12 layers, 12 findings, 48 questions, 12 artifacts and 6 proposed local functions. Claude and Grok skipped with zero attempts under the owner-authorized single-provider waiver. Load identity is separate from reusable equipment; physical nesting is separate from shipment membership; partial observations, disputed custody and dissolution lineage retain evidence. Independent-review, source/version, adoption-profile and executable-conformance holds remain. Direct HTTP unattempted under the owner-reported sandbox restriction; no status measured and coordinator checker prepared. Shared bookkeeping deferred to the coordinator. |\n',encoding='utf-8')
(HERE/'HANDOFF.md').write_text('''# WM-OBJ-021 local publication handoff

Sequence 340 is complete through local package generation on 2026-10-07 local
time. Validation is valid with zero critical conflicts. Counts: 8 sources,
6 bundles, 12 layers, 12 findings, 48 questions, 12 artifacts and 6 proposed
local functions.

Package: publications/wm-obj-021-handling-unit-logistics-container/.
Required spec.yaml, publication.json and AGENTS.md are present, with index.html.
Review state: reviewable-draft, noncanonical. See local-package.validation.json.

Claude and Grok were skipped with zero attempts under the explicit owner
override and existing single-provider waiver. Codex performed source-grounded
research and a separate frozen no-tools self-audit. The audit is a local
self-review, not independent external review. Repository adjudication helpers
and PLAN_SCHEMA were used without invoking the provider-launching CLI.

The root is an identified logistics load, with reusable equipment separately
bound. Item contents remain references, shipment membership is not physical
nesting, and unconfirmed custody reports remain qualified evidence. The
registry has no legacy_alias or existing_spec_ref. The unreviewed supplement
was reconciled as a lead and was not edited.

Holds: independent review, live sources and versions, adoption-profile review,
and executable conformance. Six sources returned full text with selected
sections reviewed; two were official indexed excerpts only. Resolve the EPCIS
URL/document version discrepancy and CTU revision adoption lead. No direct
HTTP check was attempted because the owner reports the sandbox restriction;
no HTTP status was measured and no success count is claimed.

The coordinator can run check_sources.py outside the sandbox. It matches the
wm-pol-017 checker except for the model ID. Its output replaces
source-http-checks.json; preserve the original frozen evidence before that
step. The original unmeasured record is also inside audit-evidence-pack.json.
HTTP success alone does not close claim, version or profile review.

LOG-ROW.md contains the requested single table row for coordinator integration.
Only this model run and publication directories were written. Shared state,
log, status, registry and supplements were left unchanged by this task. No
Git command, deployment, server access or external provider pass was run.
Generated catalogue URLs do not establish remote availability.

Validation used the bundled Python 3.12 interpreter and the existing read-only
dependency copy through PYTHONPATH:
R:/02_PROJECTS/02_Meta_Models_Platforms/Ver.cy/current/archives/codex-sessions/enterprise-vercy-apple-google-openai-2026-09-21/work/pydeps
PYTHONDONTWRITEBYTECODE=1 prevented imports from writing shared bytecode.
No repository tool was changed and no dependency was installed.
''',encoding='utf-8')
print(json.dumps({'valid':True,'critical_conflicts':0,'counts':validation['counts'],'package':str(PACKAGE)},indent=2))
