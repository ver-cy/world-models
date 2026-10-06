"""Verify and finish only WM-ECO-014 research and its local publication package."""
import csv
import hashlib
import json
import re
from datetime import datetime, timezone
from pathlib import Path

HERE=Path(__file__).resolve().parent
ROOT=HERE.parents[2]
PACKAGE=ROOT/'publications/wm-eco-014-sustainability-claim-pcf'
NOW=datetime.now(timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ')

def read(path):
    return json.loads(path.read_text(encoding='utf-8'))
def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()
def write(name,obj):
    (HERE/name).write_text(json.dumps(obj,ensure_ascii=True,indent=2)+'\n',encoding='utf-8')

result=read(HERE/'synthesis.result.json')
validation=read(HERE/'synthesis.validation.json')
adjudication=read(HERE/'adjudication.json')
publication=read(PACKAGE/'publication.json')
spec=json.loads((PACKAGE/'spec.yaml').read_text(encoding='utf-8').split('\n',1)[1])
assert validation['valid'] and not adjudication['critical_conflicts']
assert publication['synthesis_sha256']==spec['publication']['synthesisSha256']==digest(HERE/'synthesis.result.json')
assert publication['review_state']=='reviewable-draft' and not publication['canonical_publishable']
assert publication['providers']==['codex'] and publication['waived_providers']==['claude','grok']
assert publication['statistics']==validation['counts']==spec['statistics']
assert spec['structure']==result['structure'] and spec['serviceLayers']==result['service_layers']
assert spec['model']==result['model'] and spec['functions']==result['functions']
assert spec['sources']==result['sources'] and spec['composition']==result['composition']
assert publication['publication_holds']==spec['researchAdjudication']['publicationHolds']==adjudication['publication_holds']
assert not publication['runtime_requires']

# Normalize generated template punctuation only, without changing frozen research.
page=PACKAGE/'index.html'
body=page.read_text(encoding='utf-8')
for old,new in [('\u00b7','-'),('\u2026','...'),('\u2190','&lt;-'),('\u2013','-'),('\u2014','-'),('\u2018',"'"),('\u2019',"'"),('\u201c','"'),('\u201d','"')]:
    body=body.replace(old,new)
page.write_text(body,encoding='utf-8')
agents=PACKAGE/'AGENTS.md'
body=agents.read_text(encoding='utf-8')
marker='## Local package assurance'
if marker not in body:
    body+='\n'+marker+'\n\nThis is a locally generated, noncanonical reviewable draft. Codex is the sole\nactive research provider. Claude and Grok were skipped with zero attempts under\nthe owner waiver. The separate local no-tools self-audit is not independent\nexternal review. Local generation does not establish remote availability.\n\nPublication holds:\n\n'
    body+='\n'.join('- '+h for h in adjudication['publication_holds'])+'\n'
    agents.write_text(body,encoding='utf-8')

queue=HERE/'source-verification.csv'
with queue.open(encoding='utf-8',newline='') as f:
    reader=csv.DictReader(f); fields=reader.fieldnames; rows=list(reader)
for row in rows:
    row['notes']='Direct HTTP not attempted under owner-reported sandbox restriction; status unmeasured. Codex reviewed selected browser evidence, not independently. See source-review.md. '
    if row['source_id'] in ('SRC-001','SRC-002'):
        row['notes']+='Public abstract only; full text and amendment verification pending.'
    elif row['source_id']=='SRC-006':
        row['notes']+='Official indexed excerpts only; canonical browser pages returned a challenge. Full instrument and national implementation pending.'
    else:
        row['notes']+='Selected sections reviewed; current version and applicability not fully verified.'
with queue.open('w',encoding='utf-8',newline='') as f:
    writer=csv.DictWriter(f,fieldnames=fields,lineterminator='\n');writer.writeheader();writer.writerows(rows)

freeze=read(HERE/'audit-freeze.json')
for name,expected in freeze['sha256'].items():
    assert digest(HERE/name)==expected, 'Frozen input changed: '+name
audit=read(HERE/'adjudication-run.manifest.json')
assert audit['output_sha256']==digest(HERE/'synthesis-plan.json')
assert audit['audit_memo_sha256']==digest(HERE/'no-tools-audit.md')
assert (HERE/'check_sources.py').read_text(encoding='utf-8')==(ROOT/'research/runs/wm-pol-017/check_sources.py').read_text(encoding='utf-8').replace('WM-POL-017','WM-ECO-014')
for file in PACKAGE.iterdir():
    if file.is_file():
        text=file.read_text(encoding='utf-8')
        assert text.isascii(),file
        assert not re.search('[\u2010-\u2015\u2018-\u201f\u00ab\u00bb]',text),file
for hold in publication['publication_holds']:
    assert hold in agents.read_text(encoding='utf-8')

report=dict(model_id='WM-ECO-014',sequence=249,checked_at=NOW,valid=True,critical_conflicts=0,counts=validation['counts'],review_state='reviewable-draft',canonical_publishable=False,synthesis_sha256=digest(HERE/'synthesis.result.json'),package_files={f.name:digest(f) for f in PACKAGE.iterdir() if f.is_file()},checks=['Repository research schema and semantic validation','Frozen audit input, plan and memo digests','Publication identity, synthesis digest and all statistics','Exact projection of model, sources, structure, functions, composition and service layers','Codex-only waiver and publication holds visible in manifest, specification, page and AGENTS.md','ASCII output punctuation','Source checker matches WM-POL-017 except model ID'],http_status_measured=False,http_200_count=0,http_limitation='No direct requests attempted; coordinator check pending.')
write('local-package.validation.json',report)

(HERE/'HANDOFF.md').write_text('''# WM-ECO-014 local publication handoff

Sequence 249 is complete through local package generation on 2026-10-06.
Validation is valid with zero critical conflicts: 7 primary sources, 7 bundles,
14 layers, 14 findings, 42 questions, 14 artifacts and 7 proposed local functions.

Package: `publications/wm-eco-014-sustainability-claim-pcf/`.
Files: spec.yaml, publication.json, AGENTS.md and index.html.
Research assurance: reviewable-draft, noncanonical. The publication lifecycle
value describes the generated distribution and does not establish deployment.
See local-package.validation.json for digests and projection checks.

Claude and Grok were skipped with zero attempts under the explicit owner
override and existing single-provider waiver. Codex performed source-grounded
research and a separate frozen local no-tools self-audit. The audit is not an
independent provider review. Repository adjudication helpers and PLAN_SCHEMA
were used without invoking the default external-provider CLI.

The registry legacy alias F6 was reconciled with the owner split resolution:
physical emission material belongs to WM-FLW-006; this model maintains an
environmental assertion with separately identified PCF evidence. The unreviewed
supplement was treated as a lead and left unchanged. Candidate composition
links are optional and do not certify neighboring implementations.

Holds remain for independent review, source and version verification, qualified
jurisdiction and sector review, method and broader sustainability profiles,
and executable schemas/adapters/conformance. The synthesis tool also records
its standard provider-waiver hold, so the manifest has six hold entries covering
five substantive groups.

Direct HTTP checks were not attempted under the owner-reported sandbox
restriction. All seven statuses are unmeasured; zero HTTP 200 responses were
measured, not seven failures. Source-review.md distinguishes ISO abstracts,
selected full-document sections and official indexed EU excerpts. The EU full
instrument and national implementation are not verified.

Coordinator next step: run `check_sources.py` outside the sandbox. It uses the
WM-POL-017 implementation unchanged except the model ID and writes only this
run's source-http-checks.json. An HTTP 200 does not close substantive source,
version, licensing or applicability holds. The original unmeasured report is
preserved in the frozen audit pack. A later HTTP report is post-audit evidence;
do not rerun the old freeze or claim the local audit assessed that new evidence.

LOG-ROW.md contains the single Markdown row for coordinator integration.
No shared checkpoint, status, registry or supplement file was edited. No git
command was run. No deployment or server action was performed. Work stopped
after this model's local package and validation.

Validation used the bundled Python interpreter with PYTHONDONTWRITEBYTECODE=1
and the same read-only dependency copy as WM-POL-017 through PYTHONPATH:
`R:/02_PROJECTS/02_Meta_Models_Platforms/Ver.cy/current/archives/codex-sessions/enterprise-vercy-apple-google-openai-2026-09-21/work/pydeps`.
No dependency installation or repository tool modification was needed.
''',encoding='utf-8')
(HERE/'LOG-ROW.md').write_text('| 2026-10-06 | WM-ECO-014 local publication | complete | Sequence 249 Sustainability Claim / PCF written to publications/wm-eco-014-sustainability-claim-pcf as a noncanonical reviewable draft. Codex source-grounded research and separate frozen no-tools self-audit completed; validation valid, zero critical conflicts. 7 primary sources, 7 bundles, 14 layers, 14 findings, 42 questions, 14 artifacts and 7 proposed local functions. Claude and Grok skipped with zero attempts under the owner-authorized single-provider waiver. Claim, PCF study, physical emission, assurance scope and release authority remain distinct; legacy F6 reconciled to WM-FLW-006. Direct HTTP checks not attempted under owner-reported sandbox restriction; all statuses unmeasured. Independent-review, source/version, jurisdiction, method/coverage and executable-conformance holds remain. Local package and per-model handoff only; coordinator owns shared-file integration. |\n',encoding='utf-8')
print(json.dumps(dict(valid=True,critical_conflicts=0,counts=validation['counts'],package=str(PACKAGE),holds=len(publication['publication_holds'])),indent=2))
