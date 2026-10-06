"""Verify the generated package and write only this model's handoff files."""
import csv
import hashlib
import json
import re
from datetime import datetime, timezone
from pathlib import Path
HERE=Path(__file__).resolve().parent
ROOT=HERE.parents[2]
PACKAGE=ROOT/'publications/wm-liv-015-phenotype-trait'
def read(path): return json.loads(path.read_text(encoding='utf-8'))
def digest(path): return hashlib.sha256(path.read_bytes()).hexdigest()
def write(path,value): path.write_text(json.dumps(value,ensure_ascii=True,indent=2)+'\n',encoding='utf-8')

# Repository publisher display punctuation is normalized within this package only.
page=PACKAGE/'index.html'
content=page.read_text(encoding='utf-8')
for old,new in [('\u00b7','-'),('\u2026','...'),('\u2190','&lt;-'),('\u2013','-'),('\u2014','-'),('\u2018',"'"),('\u2019',"'"),('\u201c','"'),('\u201d','"')]:
    content=content.replace(old,new)
page.write_text(content,encoding='utf-8')
agents=PACKAGE/'AGENTS.md'
text=agents.read_text(encoding='utf-8')
if '## Local package assurance' not in text:
    text+='\n## Local package assurance\n\nThis package was generated locally as a noncanonical reviewable draft. Codex\nis the sole active provider; Claude and Grok were skipped under the owner\nwaiver. The separate no-tools self-audit is not independent external review.\n\nIndependent review, live source/version checks, domain and jurisdiction profiles,\nand executable conformance remain holds. Nine source pages were reviewed\nthrough the browsing tool. Direct HTTP checks were not attempted in the\nsandbox; no HTTP statuses or response hashes were measured. The coordinator\ncan run research/runs/wm-liv-015/check_sources.py outside the sandbox.\nThe publication URLs are intended catalogue locations; local generation does\nnot establish remote availability.\n'
    agents.write_text(text,encoding='utf-8')

queue=HERE/'source-verification.csv'
with queue.open(encoding='utf-8',newline='') as handle:
    reader=csv.DictReader(handle); fields=reader.fieldnames; rows=list(reader)
for row in rows:
    row['live_status']='unverified-direct-http-not-run'
    row['version_status']='pinned-historical-edition-read' if row['source_id'] in ['SRC-007','SRC-008'] else 'unverified-release-pin'
    row['claim_support_status']='codex-selected-support-reviewed-not-independent'
    row['notes']='Browser content reviewed on local date 2026-10-07; see source-review.md for exact sections and limitations. Direct HTTP attempts: 0. Coordinator check pending; no response hash measured.'
with queue.open('w',encoding='utf-8',newline='') as handle:
    writer=csv.DictWriter(handle,fieldnames=fields,lineterminator='\n'); writer.writeheader(); writer.writerows(rows)

result=read(HERE/'synthesis.result.json')
validation=read(HERE/'synthesis.validation.json')
adjudication=read(HERE/'adjudication.json')
manifest=read(PACKAGE/'publication.json')
spec=json.loads((PACKAGE/'spec.yaml').read_text(encoding='utf-8').split('\n',1)[1])
freeze=read(HERE/'audit-freeze.json')
for name,expected in freeze['sha256'].items():
    assert digest(HERE/name)==expected, name
assert validation['valid'] and not adjudication['critical_conflicts']
assert manifest['model_id']==spec['metaModel']['id']=='WM-LIV-015'
assert manifest['synthesis_sha256']==spec['publication']['synthesisSha256']==digest(HERE/'synthesis.result.json')
assert manifest['review_state']=='reviewable-draft' and not manifest['canonical_publishable']
assert manifest['statistics']==validation['counts']==spec['statistics']
for key in ['model','sources','structure','functions','composition','coverage']:
    assert spec[key]==result[key],key
assert spec['serviceLayers']==result['service_layers']
assert manifest['providers']==['codex'] and manifest['waived_providers']==['claude','grok']
assert manifest['publication_holds']==spec['researchAdjudication']['publicationHolds']
assert all(hold in page.read_text(encoding='utf-8') for hold in manifest['publication_holds'])
assert (HERE/'check_sources.py').read_text(encoding='utf-8')==(ROOT/'research/runs/wm-pol-017/check_sources.py').read_text(encoding='utf-8').replace('WM-POL-017','WM-LIV-015')
for folder in [HERE,PACKAGE]:
    for path in folder.iterdir():
        if path.is_file():
            text=path.read_text(encoding='utf-8')
            assert not re.search('[\u2010-\u2015\u2018-\u201f\u00ab\u00bb]',text),path
            assert text.isascii(),path

write(HERE/'local-package.validation.json',dict(model_id='WM-LIV-015',sequence=311,checked_at=datetime.now(timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ'),valid=True,critical_conflicts=0,counts=validation['counts'],synthesis_sha256=digest(HERE/'synthesis.result.json'),package_files={p.name:digest(p) for p in PACKAGE.iterdir() if p.is_file()},checks=['Repository schema and semantic validation','Frozen audit input digests intact','Publication identity and synthesis hash','All projected model sections match synthesis','Reviewable state and provider waiver visible','Holds present in specification, manifest and human card','English ASCII punctuation','Coordinator HTTP checker matches reference except model ID'],direct_http_attempts=0,measured_http_200=0,remote_availability_verified=False))

(HERE/'HANDOFF.md').write_text('''# WM-LIV-015 local publication handoff

Queue sequence 311 only is complete through local package generation.
Validation is valid with zero critical conflicts. Counts: 9 sources, 6 bundles,
12 layers, 12 findings, 36 questions, 12 artifacts and 6 proposed functions.

Package: publications/wm-liv-015-phenotype-trait/.
Files: spec.yaml, publication.json, AGENTS.md and index.html.
Research assurance: reviewable-draft, noncanonical. The manifest's published
lifecycle describes the locally generated distribution, not a remote rollout.
See local-package.validation.json for projection and integrity checks.

Claude and Grok were skipped with zero external attempts under the owner
override. Codex source-grounded research and a separate frozen no-tools local
self-audit completed. The repository adjudication PLAN_SCHEMA and helpers were
used without invoking its provider-launching CLI. Synthesis, research validation,
source queue generation and publication used the unmodified repository tools.

The root is a phenotype assertion record, not an organism or a trait dictionary.
Subject level, explicit absence, uncertainty, predictions, derivations and
measurement scales remain distinct. Registry legacy_alias and existing_spec_ref
are empty. No relation-ledger rows exist for this model. The unreviewed
supplement was reconciled as a lead and was not edited.

Holds: independent review; live source and version verification; species, domain
and jurisdiction profiles; executable instance schemas and tested mappings.
The generated adjudication adds the standard waiver reminder, giving five hold
strings that express these four substantive hold categories.

All nine admitted source pages were read through the browsing tool for the
selected claims documented in source-review.md. Direct HTTP checks were NOT
run because of the sandbox restriction: 0 attempts, 0 measured HTTP 200, no
response hashes. This is not evidence of source failure. The coordinator should
run check_sources.py outside the sandbox and then review versions and claims;
HTTP success alone will not clear those holds. source-verification.csv remains
open. The checker matches WM-POL-017 except for the model identifier.

Only this run folder and its publication folder were written. Shared state,
queue, log, registry and supplement are left for the coordinator. LOG-ROW.md
contains the requested single row. No git command, deployment, server access,
SSH or remote application write was performed. Stop after this model.

The bundled Python interpreter lacked jsonschema. Validation used the same
existing read-only dependency copy as WM-POL-017 through PYTHONPATH:
R:/02_PROJECTS/02_Meta_Models_Platforms/Ver.cy/current/archives/codex-sessions/enterprise-vercy-apple-google-openai-2026-09-21/work/pydeps.
PYTHONDONTWRITEBYTECODE=1 kept imported shared tool directories unchanged.
Run timestamps are UTC; the research work date is 2026-10-07 in Asia/Nicosia.
''',encoding='utf-8')
(HERE/'LOG-ROW.md').write_text('| 2026-10-07 | WM-LIV-015 local publication | complete | Sequence 311, Phenotype / Trait package written to publications/wm-liv-015-phenotype-trait as a noncanonical reviewable draft. Codex source-grounded research, separate frozen no-tools self-audit and repository synthesis completed; validation valid, zero critical conflicts. 9 sources, 6 bundles, 12 layers, 12 findings, 36 questions, 12 artifacts and 6 proposed local functions. Claude and Grok skipped under the owner-authorized waiver with zero attempts. Assertion identity, subject level, trait meaning, explicit absence, measurement scales, context and revision evidence remain distinct. Browser source review completed; direct HTTP checks not run in sandbox, coordinator checker supplied. Independent-review, source/version, profile and conformance holds remain. Shared coordination files left unchanged; stopped after this model. |\n',encoding='utf-8')
print(json.dumps(dict(valid=True,critical_conflicts=0,counts=validation['counts'],publication_folder=str(PACKAGE),hold_categories=4)))
