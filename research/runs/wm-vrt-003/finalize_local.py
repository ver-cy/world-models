"""Verify and finalize only WM-VRT-003 research and its local publication."""
import csv
import hashlib
import html
import json
import re
import sys
from datetime import datetime, timezone
from pathlib import Path
HERE=Path(__file__).resolve().parent
ROOT=HERE.parents[2]
PACKAGE=ROOT/'publications/wm-vrt-003-simulation'
sys.path.insert(0,str(ROOT/'tools'))
from validate_model_research import validate
def read(p): return json.loads(p.read_text(encoding='utf-8'))
def digest(p): return hashlib.sha256(p.read_bytes()).hexdigest()
def write(p,v): p.write_text(json.dumps(v,ensure_ascii=True,indent=2)+'\n',encoding='utf-8')
assert HERE==ROOT/'research/runs/wm-vrt-003'
assert PACKAGE.resolve().parent==(ROOT/'publications').resolve()
result=read(HERE/'synthesis.result.json')
validation=validate(result,'WM-VRT-003')
adjudication=read(HERE/'adjudication.json')
assert validation['valid'] and not adjudication['critical_conflicts']
assert validation==read(HERE/'synthesis.validation.json')
freeze=read(HERE/'audit-freeze.json')
for name,expected in freeze['sha256'].items(): assert digest(HERE/name)==expected,name
audit=read(HERE/'adjudication-run.manifest.json')
assert audit['output_sha256']==digest(HERE/'synthesis-plan.json')
assert audit['audit_memo_sha256']==digest(HERE/'no-tools-audit.md')

# Repository publisher display punctuation is normalized only in this package.
page=PACKAGE/'index.html'
content=page.read_text(encoding='utf-8')
for old,new in [('\u00b7','-'),('\u2026','...'),('\u2190','&lt;-'),('\u2013','-'),('\u2014','-'),('\u2018',"'"),('\u2019',"'"),('\u201c','"'),('\u201d','"')]:
    content=content.replace(old,new)
content=content.replace('<strong>Published.</strong>','<strong>Local publication package.</strong>')
page.write_text(content,encoding='utf-8')
agents=PACKAGE/'AGENTS.md'
text=agents.read_text(encoding='utf-8')
if '## Local package assurance' not in text:
    text+='\n## Local package assurance\n\nThis locally generated package is a noncanonical reviewable draft. Package\ngeneration does not establish remote availability. Codex is the sole active\nprovider. Claude and Grok were skipped with zero attempts under the owner waiver;\nthe separate no-tools self-audit is not independent external review.\n\nIndependent review, live source/version verification, domain applicability and\nexecutable-conformance holds remain open. Direct HTTP checks were not attempted\nunder the sandbox restriction; no response status was measured. The coordinator\ncan run the research check_sources.py. See spec.yaml for all publication holds.\n'
    agents.write_text(text,encoding='utf-8')
manifest=read(PACKAGE/'publication.json')
spec=json.loads((PACKAGE/'spec.yaml').read_text(encoding='utf-8').split('\n',1)[1])
sdigest=digest(HERE/'synthesis.result.json')
assert manifest['model_id']==spec['model']['model_id']=='WM-VRT-003'
assert manifest['synthesis_sha256']==spec['publication']['synthesisSha256']==sdigest
assert manifest['review_state']=='reviewable-draft' and not manifest['canonical_publishable']
assert not spec['publication']['publishableCanonical']
assert manifest['statistics']==spec['statistics']==validation['counts']
for key in ['model','sources','structure','functions','composition','coverage']: assert spec[key]==result[key],key
assert spec['serviceLayers']==result['service_layers']
assert manifest['publication_holds']==spec['researchAdjudication']['publicationHolds']==adjudication['publication_holds']
assert manifest['providers']==['codex'] and set(manifest['waived_providers'])=={'claude','grok'}
assert not manifest['runtime_requires']
for hold in manifest['publication_holds']: assert html.escape(hold) in content
checker=(ROOT/'research/runs/wm-pol-017/check_sources.py').read_text(encoding='utf-8').replace('WM-POL-017','WM-VRT-003')
assert (HERE/'check_sources.py').read_text(encoding='utf-8')==checker
queue=HERE/'source-verification.csv'
with queue.open(encoding='utf-8',newline='') as f:
    reader=csv.DictReader(f); fields=reader.fieldnames; rows=list(reader)
for row in rows:
    row['live_status']='unverified'
    row['version_status']='unverified'
    row['claim_support_status']='selected-sections-reviewed-by-codex'
    row['notes']='Official web document content available; selected concepts reviewed, not independent verification. Direct HTTP not attempted under owner-reported sandbox restriction; no local status measured. See source-review.md. Current versions, rights and applicability remain held.'
with queue.open('w',encoding='utf-8',newline='') as f:
    writer=csv.DictWriter(f,fieldnames=fields,lineterminator='\n');writer.writeheader();writer.writerows(rows)
assert len(rows)==6
for file in PACKAGE.iterdir():
    if file.is_file():
        text=file.read_text(encoding='utf-8')
        assert text.isascii(),file
        assert not re.search('[\u2010-\u2015\u2018-\u201f\u00ab\u00bb]',text),file
        assert not re.search(r'\b(?:Orkestron|Axiacracy|MOS)\b',text,re.I),file
report=dict(model_id='WM-VRT-003',checked_at=datetime.now(timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ'),valid=True,critical_conflicts=0,counts=validation['counts'],synthesis_sha256=sdigest,package_files={p.name:digest(p) for p in PACKAGE.iterdir() if p.is_file()},checks=['Repository schema and semantic validation','Frozen result, context and evidence hashes','Adjudication schema, memo and plan integrity','Package identity, statistics and synthesis digest','All research projections equal synthesis','Reviewable state, noncanonical flag and visible holds','Package ASCII content and punctuation','Checker identical to example except model ID','Six-source verification queue with explicit HTTP limits'],http_attempt_count=0,http_statuses_measured=0,external_provider_attempts=0)
write(HERE/'local-package.validation.json',report)
(HERE/'HANDOFF.md').write_text('''# WM-VRT-003 local publication handoff

Sequence 366 only is complete through local package generation on 2026-10-07.
Validation is valid with zero critical conflicts: 6 sources, 6 bundles, 12 layers,
12 findings, 48 questions, 12 artifacts and 6 proposed local functions.

Package: publications/wm-vrt-003-simulation/.
Review state: reviewable-draft; canonical_publishable is false.
See local-package.validation.json for checked package hashes and evidence.

The root is an execution occurrence (event), with planned and failed attempts
explicitly distinguished from actual computation. Model, scenario, twin, dataset
and ensemble masters remain separate. No legacy alias or known relation-ledger
entry exists for this row. The unreviewed supplement was used only as a lead;
overbroad no-properties and twin-exclusion claims were qualified.

Claude and Grok were skipped with zero attempts under the owner override.
Codex source-grounded research, frozen no-tools self-audit, repository plan-schema
adjudication, deterministic synthesis and validation completed. No independent
external review is claimed. The adjudicator CLI that launches Claude was not run;
its compact_result, frozen_context and PLAN_SCHEMA helpers were used locally.

Official web content was available for all six sources, with selected sections
reviewed. Direct HTTP was not attempted under the owner-reported sandbox block;
there are zero measured statuses, not six failed requests. The coordinator may
run check_sources.py outside the sandbox. It matches WM-POL-017 with the model
identifier substituted. Source/version, independent-review, domain applicability
and executable-conformance holds remain visible in the package.

Shared bookkeeping remains for the coordinator. Only this research directory and
the named publication directory were written. No Git command, deployment, server
operation or external provider pass was performed. LOG-ROW.md contains the row
for coordinator integration. Stop here; no next model was started.

Validation used the bundled Python interpreter with PYTHONDONTWRITEBYTECODE=1
and the existing read-only dependency directory via PYTHONPATH:
R:/02_PROJECTS/02_Meta_Models_Platforms/Ver.cy/current/archives/codex-sessions/enterprise-vercy-apple-google-openai-2026-09-21/work/pydeps
No dependency was installed and no repository tool was modified.
''',encoding='utf-8')
(HERE/'LOG-ROW.md').write_text('| 2026-10-07 | WM-VRT-003 local publication | complete | Sequence 366 Simulation packaged in publications/wm-vrt-003-simulation as a noncanonical reviewable draft. Codex source-grounded research, separate frozen no-tools self-audit and local adjudication completed; validation valid, zero critical conflicts. 6 sources, 6 bundles, 12 layers, 12 findings, 48 questions, 12 artifacts and 6 proposed local functions. Claude and Grok skipped with zero attempts under the owner-authorized single-provider waiver. Execution occurrence, optional scenario/twin references, steady-state support, restart lineage, output provenance and use-scoped credibility preserve external masters. Independent-review, source/version, applicability-profile and executable-conformance holds remain. Direct HTTP not attempted under sandbox restriction; no status measured and coordinator checker prepared. Shared bookkeeping deferred to the coordinator. |\n',encoding='utf-8')
print(json.dumps(dict(valid=True,critical_conflicts=0,counts=validation['counts'],publication=str(PACKAGE)),indent=2))
