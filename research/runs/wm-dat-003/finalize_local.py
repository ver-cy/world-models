"""Verify and finalize only WM-DAT-003's local run and publication package."""
import csv
import hashlib
import json
import re
from datetime import datetime, timezone
from pathlib import Path

HERE=Path(__file__).resolve().parent
ROOT=HERE.parents[2]
PACKAGE=ROOT/'publications/wm-dat-003-map-product'
NOW=datetime.now(timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ')

def read(path):
    return json.loads(path.read_text(encoding='utf-8'))
def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()
def write(path,value):
    path.write_text(json.dumps(value,ensure_ascii=True,indent=2)+'\n',encoding='utf-8')

result=read(HERE/'synthesis.result.json')
validation=read(HERE/'synthesis.validation.json')
adjudication=read(HERE/'adjudication.json')
manifest=read(PACKAGE/'publication.json')
spec=json.loads((PACKAGE/'spec.yaml').read_text(encoding='utf-8').split('\n',1)[1])
assert validation['valid'] and not adjudication['critical_conflicts']
assert manifest['model_id']==result['model']['model_id']=='WM-DAT-003'
assert manifest['synthesis_sha256']==spec['publication']['synthesisSha256']==digest(HERE/'synthesis.result.json')
assert manifest['review_state']=='reviewable-draft' and not manifest['canonical_publishable']
assert not adjudication['publishable'] and adjudication['reviewable']
assert manifest['providers']==['codex'] and set(manifest['waived_providers'])=={'claude','grok'}
assert manifest['statistics']==validation['counts']
assert spec['structure']==result['structure']
assert spec['serviceLayers']==result['service_layers']
assert spec['functions']==result['functions']
assert spec['composition']==result['composition']
assert manifest['publication_holds']==spec['researchAdjudication']['publicationHolds']
for name,expected in read(HERE/'audit-freeze.json')['sha256'].items():
    assert digest(HERE/name)==expected,name
audit=read(HERE/'adjudication-run.manifest.json')
assert audit['status']=='complete' and audit['tools_enabled']==[] and audit['independent_external_review'] is False
assert audit['output_sha256']==digest(HERE/'synthesis-plan.json')
assert audit['audit_memo_sha256']==digest(HERE/'no-tools-audit.md')
assert (HERE/'check_sources.py').read_text(encoding='utf-8')==(ROOT/'research/runs/wm-pol-017/check_sources.py').read_text(encoding='utf-8').replace('WM-POL-017','WM-DAT-003')
http=read(HERE/'source-http-checks.json')
assert http['attempt_count']==0 and all(row['http_status'] is None for row in http['sources'])

# The repository page template contains display punctuation. Normalize only this
# generated package, leaving the audited result, tools and shared files intact.
page=PACKAGE/'index.html'
text=page.read_text(encoding='utf-8')
for old,new in [('\u00b7','-'),('\u2026','...'),('\u2190','&lt;-'),('\u2013','-'),('\u2014','-'),('\u2018',"'"),('\u2019',"'"),('\u201c','"'),('\u201d','"')]:
    text=text.replace(old,new)
page.write_text(text,encoding='utf-8')
agents=PACKAGE/'AGENTS.md'
text=agents.read_text(encoding='utf-8')
assert '## Local package assurance' not in text
text+='\n## Local package assurance\n\nThis package was generated locally only. Publication lifecycle metadata does\nnot establish remote availability. Research assurance is reviewable-draft and\nnoncanonical. Codex is the sole active provider; the local no-tools self-audit\nis not independent external review.\n\nPreserve these holds in downstream use:\n\n'
text+='\n'.join('- '+hold for hold in manifest['publication_holds'])+'\n'
text+='\nPreserving issued revision identity does not require indefinite retention of\nprotected payloads. Follow the specification and adopting retention policy for\nlawful erasure, redacted evidence and minimal tombstones.\n'
agents.write_text(text,encoding='utf-8')

queue=HERE/'source-verification.csv'
with queue.open(encoding='utf-8',newline='') as f:
    reader=csv.DictReader(f); fields=reader.fieldnames; rows=list(reader)
for row in rows:
    row['live_status']='unverified'
    row['version_status']='unverified'
    row['claim_support_status']='locally-reviewed-limited'
    row['notes']='Selected browser evidence reviewed by Codex; no independent review. Direct HTTP unattempted under owner-reported sandbox restriction; no status measured. See source-review.md. '+('Official overview only; full normative text and current applicable version unresolved.' if row['source_id'] in ('SRC-001','SRC-002','SRC-003') else 'Document/date recorded; latest version, applicability and full implementation claim verification remain open.')
with queue.open('w',encoding='utf-8',newline='') as f:
    writer=csv.DictWriter(f,fieldnames=fields,lineterminator='\n'); writer.writeheader(); writer.writerows(rows)

for path in PACKAGE.iterdir():
    content=path.read_text(encoding='utf-8')
    assert content.isascii(),path
    assert not re.search('[\u2010-\u2015\u2018-\u201f\u00ab\u00bb]',content),path
for path in HERE.iterdir():
    if path.is_file():
        content=path.read_text(encoding='utf-8')
        assert content.isascii(),path
        assert not re.search('[\u2010-\u2015\u2018-\u201f\u00ab\u00bb]',content),path

report=dict(model_id='WM-DAT-003',sequence=242,checked_at=NOW,valid=True,critical_conflicts=0,review_state='reviewable-draft',canonical_publishable=False,counts=validation['counts'],synthesis_sha256=digest(HERE/'synthesis.result.json'),package_files={path.name:digest(path) for path in PACKAGE.iterdir()},checks=['Repository schema and semantic validation','Frozen local audit evidence and plan/memo digests','Publication identity, counts, providers, holds and synthesis digest','Projected structure, functions, composition and service rules match synthesis','All generated package and run files use ASCII punctuation','Coordinator checker matches completed example except model ID'],http_attempt_count=0,http_200_count=0,http_limitation='No direct HTTP status measured; owner-reported block, checker prepared for coordinator',write_scope=['research/runs/wm-dat-003/','publications/wm-dat-003-map-product/'])
write(HERE/'local-package.validation.json',report)

handoff='''# WM-DAT-003 local publication handoff

Exactly model WM-DAT-003 (Map Product), queue sequence 242, is complete through local package generation. Repository validation is valid with zero critical conflicts: 8 sources from 4 organizations, 6 bundles, 12 layers, 12 findings, 48 questions, 12 artifacts and 6 proposed local functions.

Package: `publications/wm-dat-003-map-product/` with `spec.yaml`, `publication.json`, `AGENTS.md` and `index.html`. Research assurance is noncanonical `reviewable-draft`. Publication lifecycle fields describe the generated distribution, not a deployment. See `local-package.validation.json` for package and synthesis digests.

Claude and Grok were skipped with zero attempts under the owner override and existing waiver; see `provider-attempts.json`. Codex performed source-grounded research and then a separate frozen no-tools self-audit. The local plan was checked against `PLAN_SCHEMA` from `tools/adjudicate_model_research.py`; its provider-launching CLI was not invoked. Repository comparison, synthesis, validation, source-queue and publication tools completed locally.

The registry has no legacy alias or registered relation edges for this model. The supplement was read as an untrusted lead and left unchanged. `boundary-design.md` explains qualified series identity, optional spatial applicability, direct properties, EO overlap and deferred specialist chart coverage. Candidate bindings preserve source and service ownership.

Holds remain: independent external review; source and version verification; executable schemas, bindings and protocol conformance; adopting rights, exposure and use-authority profiles; specialist cartographic coverage. No operational, navigation or compliance approval is claimed.

All eight admitted URLs returned browser-readable evidence for selected sections, documented in `source-review.md`. Direct HTTP checks were not attempted under the owner-reported sandbox block. Zero measured HTTP 200 responses means no measurement, not eight failures. `check_sources.py` is the completed example's checker with only the model ID changed. The coordinator should run it outside the sandbox and separately verify source versions and substantive claims. Full OGC protocol documents were not retrieved; the spatial best-practices note is a draft.

Only this run and its publication package were written. No shared queue, STATE, LOG, status, registry, supplement or other-model file was edited by this run. No git command, server access, deployment, external provider pass or remote mutation was attempted. `LOG-ROW.md` is ready for coordinator integration. Stop after this model.

Validation used `C:/Users/archi/.cache/codex-runtimes/codex-primary-runtime/dependencies/python/python.exe`. The interpreter lacks jsonschema; the existing read-only dependency copy was used through PYTHONPATH: `R:/02_PROJECTS/02_Meta_Models_Platforms/Ver.cy/current/archives/codex-sessions/enterprise-vercy-apple-google-openai-2026-09-21/work/pydeps`. PYTHONDONTWRITEBYTECODE=1 prevented cache writes to tools or dependencies. No installation or tool modification was needed.
'''
(HERE/'HANDOFF.md').write_text(handoff,encoding='utf-8')
row='| 2026-10-06 | WM-DAT-003 local publication | complete | Sequence 242 Map Product packaged at publications/wm-dat-003-map-product as a noncanonical reviewable draft. Validation valid; zero critical conflicts. 8 primary sources from 4 organizations, 6 bundles, 12 layers, 12 findings, 48 questions, 12 artifacts and 6 proposed local functions. Codex source-grounded research and separate frozen no-tools self-audit completed; Claude and Grok skipped with zero attempts under the owner-authorized waiver. Stable product identity separates editions, renditions, source data and delivery services; qualified spatial applicability, scale, portrayal, lineage, quality, rights and disposition. Direct HTTP unattempted under owner-reported sandbox block, no measured status; coordinator checker supplied. Independent-review, source/version, executable-conformance, adopting-policy and specialist-coverage holds remain. Shared-file integration reserved for coordinator. |\n'
(HERE/'LOG-ROW.md').write_text(row,encoding='utf-8')
print(json.dumps(dict(valid=True,critical_conflicts=0,counts=validation['counts'],package=str(PACKAGE),review_state=manifest['review_state']),indent=2))
