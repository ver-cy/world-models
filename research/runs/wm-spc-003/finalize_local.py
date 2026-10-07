"""Check the local package and write handoff evidence only in allowed folders."""
import csv
import hashlib
import json
import re
from datetime import datetime, timezone
from pathlib import Path

HERE=Path(__file__).resolve().parent
ROOT=HERE.parents[2]
PACKAGE=ROOT/'publications/wm-spc-003-astronomical-observation'
NOW=datetime.now(timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ')

def read(path):
    return json.loads(path.read_text(encoding='utf-8'))

def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()

def write(name,value):
    (HERE/name).write_text(json.dumps(value,ensure_ascii=True,indent=2)+'\n',encoding='utf-8')

# Shared publisher templates contain typographic characters. Normalize only this
# package's generated HTML; do not modify shared tools or frozen research.
page=PACKAGE/'index.html'
body=page.read_text(encoding='utf-8')
for old,new in [('\u00b7','-'),('\u2026','...'),('\u2190','&lt;-'),('\u2013','-'),('\u2014','-'),('\u2018',"'"),('\u2019',"'"),('\u201c','"'),('\u201d','"')]:
    body=body.replace(old,new)
page.write_text(body,encoding='utf-8')
agents=PACKAGE/'AGENTS.md'
body=agents.read_text(encoding='utf-8')
if '## Local package assurance' not in body:
    body+='\n## Local package assurance\n\nThis is a locally generated reviewable draft, not a canonical release or a\nclaim of remote availability. Codex was the sole research provider. Claude and\nGrok were skipped under the owner-authorized waiver; the separate no-tools\nCodex self-audit is not independent external review.\n\nIndependent review, live source/version verification, archive and instrument\nprofiles, and executable conformance remain holds. Direct HTTP checks were\nnot attempted in the sandbox, giving zero measured HTTP 200 responses.\nSelected browser review and ObsCore retrieval limitations are recorded in the\nresearch source-review.md. Use spec.yaml for the complete publication holds.\n'
    agents.write_text(body,encoding='utf-8')

queue=HERE/'source-verification.csv'
with queue.open(encoding='utf-8',newline='') as f:
    reader=csv.DictReader(f); fields=reader.fieldnames; rows=list(reader)
for row in rows:
    row['notes']='Selected primary-source browser review by Codex only; not independent verification. Direct HTTP not attempted due to reported sandbox blocking. Run check_sources.py externally; source and version gate remains open. '+('ObsCore landing page only; full text and errata not reviewed.' if row['source_id']=='SRC-001' else 'See source-review.md for reviewed sections and limits.')
with queue.open('w',encoding='utf-8',newline='') as f:
    writer=csv.DictWriter(f,fieldnames=fields,lineterminator='\n'); writer.writeheader(); writer.writerows(rows)

result=read(HERE/'synthesis.result.json')
validation=read(HERE/'synthesis.validation.json')
adjudication=read(HERE/'adjudication.json')
manifest=read(PACKAGE/'publication.json')
spec=json.loads((PACKAGE/'spec.yaml').read_text(encoding='utf-8').split('\n',1)[1])
freeze=read(HERE/'audit-freeze.json')
for name,expected in freeze['sha256'].items():
    assert digest(HERE/name)==expected, f'Frozen evidence changed: {name}'
assert validation['valid'] and not adjudication['critical_conflicts']
assert manifest['synthesis_sha256']==spec['publication']['synthesisSha256']==digest(HERE/'synthesis.result.json')
assert manifest['review_state']=='reviewable-draft' and not manifest['canonical_publishable']
assert manifest['statistics']==spec['statistics']==validation['counts']
assert spec['structure']==result['structure'] and spec['serviceLayers']==result['service_layers']
assert spec['functions']==result['functions'] and spec['composition']==result['composition']
assert manifest['providers']==['codex'] and set(manifest['waived_providers'])=={'claude','grok'}
assert manifest['publication_holds']==spec['researchAdjudication']['publicationHolds']
for hold in manifest['publication_holds']:
    assert hold in (PACKAGE/'index.html').read_text(encoding='utf-8')
assert (HERE/'check_sources.py').read_text(encoding='utf-8') == (ROOT/'research/runs/wm-pol-017/check_sources.py').read_text(encoding='utf-8').replace('WM-POL-017','WM-SPC-003')
for file in list(HERE.iterdir())+list(PACKAGE.iterdir()):
    if not file.is_file():
        continue
    content=file.read_text(encoding='utf-8')
    assert not re.search('[\u2010-\u2015\u2018-\u201f\u00ab\u00bb]',content),str(file)
    assert content.isascii(),str(file)
write('local-package.validation.json',dict(model_id='WM-SPC-003',checked_at=NOW,valid=True,critical_conflicts=0,counts=validation['counts'],synthesis_sha256=digest(HERE/'synthesis.result.json'),package_files={p.name:digest(p) for p in PACKAGE.iterdir() if p.is_file()},checks=['Repository schema and semantic validation','Frozen evidence digests and schema-bound local audit','Publication identity, counts, projections and synthesis digest','Codex-only provider contract with visible waiver and holds','Noncanonical reviewable-draft state','Generated text punctuation and exact checker adaptation'],http_attempt_count=0,http_200_count=0,http_limitation='Direct checks not attempted; reported sandbox blocking. Selected browser evidence is separate.'))

(HERE/'LOG-ROW.md').write_text('| 2026-10-07 | WM-SPC-003 local publication | complete | Sequence 398 Astronomical Observation written to publications/wm-spc-003-astronomical-observation as a noncanonical reviewable draft. Validation valid; zero critical conflicts. 9 primary sources, 6 bundles, 12 layers, 12 findings, 36 questions, 12 artifacts and 6 proposed local functions. Codex research and separate frozen no-tools self-audit completed; Claude and Grok skipped under the existing owner-authorized waiver. Scientific time, acquisition grouping, product lineage and policy-qualified access remain explicit. Direct HTTP checks not attempted in sandbox; 0 measured HTTP 200. Independent-review, source/version, archive/instrument-profile and conformance holds remain. Shared coordinator files unchanged. |\n',encoding='utf-8')
(HERE/'HANDOFF.md').write_text('''# WM-SPC-003 local publication handoff

Exactly WM-SPC-003 Astronomical Observation, sequence 398, completed through
local package generation. Validation is valid with zero critical conflicts:
9 primary sources from 5 organizations, 6 bundles, 12 layers, 12 findings,
36 questions, 12 artifacts and 6 proposed local functions.

Package: `publications/wm-spc-003-astronomical-observation/`.
Required spec.yaml, publication.json and AGENTS.md plus index.html are present.
Assurance is reviewable-draft, noncanonical; see local-package.validation.json.

Claude and Grok were skipped with zero attempts under the owner override and
existing single-provider waiver. Codex performed source-grounded research and a
separate frozen no-tools self-audit. Repository adjudication PLAN_SCHEMA and
helpers were used locally; its provider-launching CLI was not invoked.

Independent external review, source/version verification, archive/instrument
profiles and executable conformance remain holds. ObsCore full text and errata
were not retrieved; its reviewed landing page supports only discovery-level
claims. See source-review.md and source-verification.csv for evidence limits.
The root is an archive observation record, not a body or event. The registry
body parent is reconciled as optional reference. No legacy alias applies.
The unreviewed supplement was checked as a lead and was not edited.

Direct HTTP was not attempted because the owner reports sandbox blocking.
There are zero measured HTTP 200 responses, not nine observed request failures.
check_sources.py matches wm-pol-017 exactly except the model ID. The coordinator
can run it externally with Python; it replaces source-http-checks.json with the
actual results. Preserve the initial report first if later rechecking the freeze;
the frozen evidence pack also retains the initial no-attempt record. HTTP 200
alone does not close claim support, current-version or applicability holds.

Only this model's run directory and publication directory were written. No git
command, deployment, server access or shared checkpoint update was performed.
LOG-ROW.md contains the single row for coordinator integration. No other model
was started. The repository branch was not queried because git was prohibited.

Validation used the bundled Python 3.12 interpreter at
`C:/Users/archi/.cache/codex-runtimes/codex-primary-runtime/dependencies/python/python.exe`
and the same read-only dependency copy as wm-pol-017 through PYTHONPATH:
`R:/02_PROJECTS/02_Meta_Models_Platforms/Ver.cy/current/archives/codex-sessions/enterprise-vercy-apple-google-openai-2026-09-21/work/pydeps`.
PYTHONDONTWRITEBYTECODE=1 prevented writes to shared imported tool folders.
No repository tool was modified and no dependency was installed.
''',encoding='utf-8')
print(json.dumps(dict(valid=True,counts=validation['counts'],critical_conflicts=0,publication=str(PACKAGE),review_state=manifest['review_state']),indent=2))
