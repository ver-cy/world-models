"""Finalize only the WM-SFT-002 run and its local publication package."""
import csv
import hashlib
import html
import json
import re
from datetime import datetime, timezone
from pathlib import Path
HERE=Path(__file__).resolve().parent
ROOT=HERE.parents[2]
PACKAGE=ROOT/'publications/wm-sft-002-deployed-system'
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
assert manifest['model_id']==spec['model']['model_id']=='WM-SFT-002'
assert manifest['slug']=='wm-sft-002-deployed-system'
assert manifest['synthesis_sha256']==spec['publication']['synthesisSha256']==digest(HERE/'synthesis.result.json')
assert manifest['review_state']=='reviewable-draft' and not manifest['canonical_publishable']
assert manifest['providers']==['codex'] and set(manifest['waived_providers'])=={'claude','grok'}
assert manifest['statistics']==validation['counts']==spec['statistics']
for key,projected in [('structure','structure'),('service_layers','serviceLayers'),('composition','composition'),('functions','functions')]:
    assert spec[projected]==result[key]
assert manifest['publication_holds']==spec['researchAdjudication']['publicationHolds']
assert (HERE/'check_sources.py').read_text(encoding='utf-8')==(ROOT/'research/runs/wm-pol-017/check_sources.py').read_text(encoding='utf-8').replace('WM-POL-017','WM-SFT-002')
freeze=read(HERE/'audit-freeze.json')
for name,expected in freeze['sha256'].items():
    assert digest(HERE/name)==expected

# Publisher emits decorative Unicode; normalize only generated display content.
page=PACKAGE/'index.html'
body=page.read_text(encoding='utf-8')
for old,new in [('\u00b7','-'),('\u2026','...'),('\u2190','&lt;-'),('\u2013','-'),('\u2014','-'),('\u2018',"'"),('\u2019',"'"),('\u201c','"'),('\u201d','"')]:
    body=body.replace(old,new)
note='This package was generated locally. Remote availability is not established. Codex is the sole active provider; the local self-audit is not independent external review.'
if note not in body:
    body=body.replace('<strong>Published.</strong>','<strong>Local publication package.</strong> '+note)
page.write_text(body,encoding='utf-8')
for hold in manifest['publication_holds']:
    assert html.escape(hold) in body
agents=PACKAGE/'AGENTS.md'
content=agents.read_text(encoding='utf-8')
if '## Local package assurance' not in content:
    content+='\n## Local package assurance\n\nGenerated locally as a noncanonical reviewable draft. Remote availability is not\nestablished. Codex is the sole active provider; Claude and Grok were skipped\nwith zero attempts under the owner-authorized waiver. The separate frozen\nno-tools Codex self-audit is not independent external review.\n\nIndependent review, source/version verification, adoption-profile review and\nexecutable conformance remain holds. Direct HTTP checks were not attempted\nunder the owner-reported sandbox block; no HTTP status was measured. See\n`spec.yaml` for all holds and the research run for the coordinator checker.\n\nThe logical system can persist without a running instance. Product, release,\ndeployment, runtime and organizational masters remain externally owned.\n'
    agents.write_text(content,encoding='utf-8')

queue=HERE/'source-verification.csv'
with queue.open(encoding='utf-8',newline='') as handle:
    reader=csv.DictReader(handle)
    fields=reader.fieldnames
    rows=list(reader)
for row in rows:
    row['live_status']='unverified'
    row['version_status']='selected-version-reviewed; adoption-pin-unverified'
    row['claim_support_status']='selected-sections-reviewed-by-codex; independent-review-pending'
    row['notes']='Browser text reviewed, not measured direct HTTP. Zero HTTP attempts under owner-reported sandbox restriction. See source-review.md; coordinator can run check_sources.py. Full claim, release-version and licensing verification remains open.'
with queue.open('w',encoding='utf-8',newline='') as handle:
    writer=csv.DictWriter(handle,fieldnames=fields,lineterminator='\n')
    writer.writeheader()
    writer.writerows(rows)

# Validate answer-data links in addition to the repository structural checks.
for bundle in result['structure']['bundles']:
    for layer in bundle['layers']:
        for finding in layer['findings']:
            element_ids={e['id'] for e in finding['data_elements']}
            assert all(set(q['answer_data'])<=element_ids for q in finding['questions'])
for file in PACKAGE.iterdir():
    text=file.read_text(encoding='utf-8')
    assert text.isascii(),file
    assert not re.search('[\u2010-\u2015\u2018-\u201f\u00ab\u00bb]',text),file
for file in HERE.iterdir():
    if file.suffix in ('.md','.json','.csv','.py'):
        text=file.read_text(encoding='utf-8')
        assert not re.search('[\u2010-\u2015\u2018-\u201f\u00ab\u00bb]',text),file
write(HERE/'local-package.validation.json',dict(model_id='WM-SFT-002',checked_at=datetime.now(timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ'),valid=True,critical_conflicts=0,counts=validation['counts'],synthesis_sha256=digest(HERE/'synthesis.result.json'),package_files={file.name:digest(file) for file in PACKAGE.iterdir()},checks=['Repository schema and semantic validation','Frozen input integrity and repository plan schema','Publication identity, counts, source digest and exact projections','Single-provider reviewable state and visible holds in specification, manifest, agent instructions and page','Question answer-data references resolve locally','Source checker identical to reference implementation except model ID','ASCII package and plain punctuation'],http_attempt_count=0,http_200_count=0,http_status_measured=False))

handoff='''# WM-SFT-002 local publication handoff

Exactly queue sequence 277 is complete through local package generation.
Validation: valid. Critical conflicts: 0. Counts: 7 primary sources from four
organizations, 6 bundles, 12 layers, 12 findings, 48 questions, 12 artifacts and
6 proposed local functions. See local-package.validation.json.

Package: publications/wm-sft-002-deployed-system/ with spec.yaml,
publication.json, AGENTS.md and index.html. The package is a noncanonical
reviewable draft; its publication lifecycle is not a claim of remote availability.

The queue label Deployed System is retained. The current registry names the
subject Software System / Business Application. Both are reconciled to one
operator-governed logical system; no shared naming file was changed. Legacy N4
and its unreviewed supplement were read only and split into external product,
release, deployment and runtime references. The owner archetype is the
accountable operator; it is not automatically the producer.

Claude and Grok were skipped with zero attempts under the owner override and
research/provider-policy.json. Codex source-grounded research, comparison,
frozen separate no-tools local self-audit, PLAN_SCHEMA validation, synthesis and
repository validation are complete. No independent external review is claimed.

Holds: independent review; live source/version, licensing and full claim
verification; qualified adoption profiles and master bindings; executable
instance schemas, mappings and conformance fixtures. Direct HTTP was not
attempted under the owner-reported sandbox restriction. No HTTP status was
measured. Browser-selected primary evidence is documented in source-review.md.
The coordinator should run check_sources.py outside the sandbox and assess
substantive source support separately; a successful response alone closes no
semantic or version hold.

Only this run and this package were written. Shared STATE.json, LOG.md,
status.csv, registry, supplement and other model files were not edited. No Git
command, deployment, server, Bitrix, iblock or SSH operation was performed.
The requested branch was not verified because all Git use was prohibited.
LOG-ROW.md is ready for coordinator integration. No next model was started.

Validation used the bundled interpreter:
C:/Users/archi/.cache/codex-runtimes/codex-primary-runtime/dependencies/python/python.exe
with -B and PYTHONDONTWRITEBYTECODE=1. Existing read-only dependencies came from:
R:/02_PROJECTS/02_Meta_Models_Platforms/Ver.cy/current/archives/codex-sessions/enterprise-vercy-apple-google-openai-2026-09-21/work/pydeps
through PYTHONPATH. No dependency installation or repository-tool modification
was required. The external-provider adjudication CLI was not invoked; its
compact_result, frozen_context and PLAN_SCHEMA helpers were used locally.
'''
(HERE/'HANDOFF.md').write_text(handoff,encoding='utf-8')
line='| 2026-10-06 | WM-SFT-002 local publication | complete | Sequence 277 Deployed System written to publications/wm-sft-002-deployed-system as a noncanonical reviewable draft. Codex source-grounded research, separate frozen no-tools self-audit, adjudication and synthesis completed; validation valid, zero critical conflicts. 7 primary sources, 6 bundles, 12 layers, 12 findings, 48 questions, 12 artifacts and 6 proposed local functions. Claude and Grok skipped with zero attempts under the owner-authorized single-provider waiver. Queue and registry names reconciled to a persistent operator-governed logical system; legacy N4 product, release, deployment and runtime masters remain external. Independent-review, source/version, adoption-profile and executable-conformance holds remain. Direct HTTP unattempted under owner-reported sandbox restriction; no HTTP status measured; coordinator checker prepared. Shared checkpoint integration is deferred to the coordinator. |\n'
(HERE/'LOG-ROW.md').write_text(line,encoding='utf-8')
print(json.dumps(dict(valid=True,critical_conflicts=0,counts=validation['counts'],package=str(PACKAGE),holds=len(manifest['publication_holds'])),indent=2))
