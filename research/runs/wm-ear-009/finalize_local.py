"""Verify and finalize only WM-EAR-009 research and local publication files."""
import csv
import hashlib
import json
import re
from datetime import datetime, timezone
from pathlib import Path

HERE=Path(__file__).resolve().parent
ROOT=HERE.parents[2]
PACKAGE=ROOT/'publications/wm-ear-009-eo-product'
NOW=datetime.now(timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ')

def read(path):
    return json.loads(path.read_text(encoding='utf-8'))
def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()
def write(path,value):
    path.write_text(json.dumps(value,ensure_ascii=True,indent=2)+'\n',encoding='utf-8')

# Normalize display punctuation inserted by the unchanged repository publisher.
for path in PACKAGE.iterdir():
    if path.is_file():
        text=path.read_text(encoding='utf-8')
        for old,new in [('\u00b7','-'),('\u2026','...'),('\u2190','&lt;-'),('\u2013','-'),('\u2014','-'),('\u2018',"'"),('\u2019',"'"),('\u201c','"'),('\u201d','"')]:
            text=text.replace(old,new)
        path.write_text(text,encoding='utf-8')

adjudication=read(HERE/'adjudication.json')
agents=PACKAGE/'AGENTS.md'
text=agents.read_text(encoding='utf-8')
if '## Local package assurance' not in text:
    text+='\n## Local package assurance\n\nThis is a locally generated noncanonical reviewable draft. Codex is the sole\nactive provider. Claude and Grok were skipped with zero attempts under the\nowner-authorized waiver. The separate no-tools self-audit is not independent\nexternal review. Local files and generated catalogue URLs do not establish\nremote availability. Direct HTTP has not been attempted in this sandbox.\n\nPublication holds:\n\n'+'\n'.join('- '+hold for hold in adjudication['publication_holds'])+'\n'
    agents.write_text(text,encoding='utf-8')

queue=HERE/'source-verification.csv'
with queue.open(encoding='utf-8',newline='') as f:
    reader=csv.DictReader(f); fields=reader.fieldnames; rows=list(reader)
for row in rows:
    row['notes']='Official browser document readable; selected concept support reviewed by Codex only. Direct HTTP not attempted under owner-reported sandbox restriction. Coordinator status, version, integrity and independent claim checks pending; see source-review.md.'
with queue.open('w',encoding='utf-8',newline='') as f:
    writer=csv.DictWriter(f,fieldnames=fields,lineterminator='\n');writer.writeheader();writer.writerows(rows)

result=read(HERE/'synthesis.result.json')
validation=read(HERE/'synthesis.validation.json')
manifest=read(PACKAGE/'publication.json')
spec=json.loads((PACKAGE/'spec.yaml').read_text(encoding='utf-8').split('\n',1)[1])
freeze=read(HERE/'audit-freeze.json')
for name,expected in freeze['sha256'].items():
    assert digest(HERE/name)==expected, name
assert validation['valid'] and not adjudication['critical_conflicts']
assert manifest['model_id']==result['model']['model_id']=='WM-EAR-009'
assert manifest['synthesis_sha256']==spec['publication']['synthesisSha256']==digest(HERE/'synthesis.result.json')
assert manifest['review_state']=='reviewable-draft' and not manifest['canonical_publishable']
assert spec['structure']==result['structure'] and spec['serviceLayers']==result['service_layers']
assert spec['functions']==result['functions'] and spec['composition']==result['composition']
assert manifest['statistics']==validation['counts']
assert manifest['providers']==['codex'] and set(manifest['waived_providers'])=={'claude','grok'}
assert spec['researchAdjudication']['publicationHolds']==manifest['publication_holds']
for hold in manifest['publication_holds']:
    assert hold in agents.read_text(encoding='utf-8')
for folder in (HERE,PACKAGE):
    for path in folder.iterdir():
        if path.is_file():
            text=path.read_text(encoding='utf-8')
            assert not re.search('[\u2010-\u2015\u2018-\u201f\u00ab\u00bb]',text), path
assert (HERE/'check_sources.py').read_text(encoding='utf-8')==(ROOT/'research/runs/wm-pol-017/check_sources.py').read_text(encoding='utf-8').replace('WM-POL-017','WM-EAR-009')
report={'model_id':'WM-EAR-009','sequence':382,'checked_at':NOW,'valid':True,'critical_conflicts':0,'counts':validation['counts'],'synthesis_sha256':digest(HERE/'synthesis.result.json'),'package_files':{p.name:digest(p) for p in PACKAGE.iterdir() if p.is_file()},'checks':['Repository research schema and semantic validation','Local audit PLAN_SCHEMA validation and frozen evidence digests','Publication identity, statistics and synthesis digest','Projected structure, functions, composition and service rules equal synthesis','Reviewable-draft state, provider waiver and visible holds','Plain punctuation in run and package files','Coordinator checker matches example with model ID substitution'],'http_attempt_count':0,'http_200_count':0,'source_verification':'Pending direct coordinator checks; six browser documents readable','write_scope':['research/runs/wm-ear-009/','publications/wm-ear-009-eo-product/']}
write(HERE/'local-package.validation.json',report)
(HERE/'HANDOFF.md').write_text('''# WM-EAR-009 local publication handoff

Sequence 382, EO Product, completed through local package generation only.
Validation is valid with zero critical conflicts: 6 sources, 6 bundles,
12 layers, 12 findings, 48 questions, 12 artifacts and 6 proposed functions.

Package: publications/wm-ear-009-eo-product/.
Version: 0.1.0. Research state: reviewable-draft, noncanonical.
See local-package.validation.json for package digests and assurance checks.

Claude and Grok were skipped with zero attempts under the owner override and
single-provider waiver. Codex completed source-grounded research, a separate
frozen no-tools self-audit, local plan validation, synthesis and package checks.
The no-tools audit is a self-audit and not an independent provider review.

Six admitted official documents were readable through browser tools. Direct
HTTP was not attempted under the owner-reported sandbox restriction: zero
measured HTTP 200 responses. The unchanged example checker with the model ID
adapted is check_sources.py. The coordinator can run it outside the sandbox;
HTTP success alone does not verify substantive claims or applicability. The
audit pack retains the original pending-check state if the checker later
updates source-http-checks.json. Do not silently rewrite the frozen audit.

Holds: independent external review; live source/version verification;
specialist mission/modality and rights/access/retention profiles; nested schemas,
pinned bindings, mappings and executable conformance. No critical conflict
prevents this local reviewable draft. No operational scientific certification
is claimed.

Registry legacy_alias and existing_spec_ref are empty. No relation-ledger
entries exist for this model. Supplement leads were independently assessed and
qualified in boundary-review.md; the supplement was not edited.

Only this research folder and publication folder were written. Shared state,
log, status, registry and supplement updates are reserved for the coordinator.
LOG-ROW.md contains the proposed single table row. No Git command, external
provider call, server operation or deployment was performed. No other model
was processed. Generated public URLs are intended catalogue locations, not
verified remote availability.

Validation used the bundled interpreter:
C:/Users/archi/.cache/codex-runtimes/codex-primary-runtime/dependencies/python/python.exe
with PYTHONDONTWRITEBYTECODE=1 and the existing read-only dependency copy:
R:/02_PROJECTS/02_Meta_Models_Platforms/Ver.cy/current/archives/codex-sessions/enterprise-vercy-apple-google-openai-2026-09-21/work/pydeps
on PYTHONPATH. No tool modification or dependency installation was required.
''',encoding='utf-8')
(HERE/'LOG-ROW.md').write_text('| 2026-10-07 | WM-EAR-009 local publication | complete | Sequence 382 EO Product packaged in publications/wm-ear-009-eo-product as a noncanonical reviewable draft. Codex source-grounded research, separate frozen no-tools self-audit, local adjudication and synthesis completed; validation valid, zero critical conflicts. 6 sources, 6 bundles, 12 layers, 12 findings, 48 questions, 12 artifacts and 6 proposed local functions. Claude and Grok skipped with zero attempts under the single-provider waiver. Product content identity, metadata revision, acquisition and composite support, profile-qualified level and QA, external lineage, use-specific fitness and governed delivery preserve external masters. Six browser documents readable; direct HTTP unattempted under owner-reported sandbox restriction, coordinator checker prepared. Independent-review, source/version, applicability-profile and executable-conformance holds remain. Shared bookkeeping reserved for the coordinator; stopped after this model. |\n',encoding='utf-8')
print(json.dumps({'valid':True,'critical_conflicts':0,'counts':validation['counts'],'publication_folder':str(PACKAGE)},indent=2))
