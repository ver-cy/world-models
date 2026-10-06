"""Verify and hand off only this model's local publication package."""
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
PACKAGE=ROOT/'publications/wm-obj-006-equipment-machinery'
sys.path.insert(0,str(ROOT/'tools'))
from validate_model_research import validate
from adjudicate_model_research import PLAN_SCHEMA
from jsonschema import Draft202012Validator
def read(path): return json.loads(path.read_text(encoding='utf-8'))
def digest(path): return hashlib.sha256(path.read_bytes()).hexdigest()
def write(path,value): path.write_text(json.dumps(value,ensure_ascii=True,indent=2)+'\n',encoding='utf-8')

result=read(HERE/'synthesis.result.json')
validation=validate(result,'WM-OBJ-006')
adjudication=read(HERE/'adjudication.json')
manifest=read(PACKAGE/'publication.json')
spec=json.loads((PACKAGE/'spec.yaml').read_text(encoding='utf-8').split('\n',1)[1])
assert validation['valid'] and not adjudication['critical_conflicts']
assert read(HERE/'synthesis.validation.json')==validation
assert manifest['synthesis_sha256']==spec['publication']['synthesisSha256']==digest(HERE/'synthesis.result.json')
assert manifest['model_id']==spec['metaModel']['id']=='WM-OBJ-006'
assert manifest['review_state']=='reviewable-draft' and not manifest['canonical_publishable']
assert manifest['providers']==['codex'] and set(manifest['waived_providers'])=={'claude','grok'}
assert manifest['statistics']==validation['counts']
for sk,rk in [('structure','structure'),('functions','functions'),('composition','composition'),('serviceLayers','service_layers')]:
    assert spec[sk]==result[rk]
assert manifest['publication_holds']==spec['researchAdjudication']['publicationHolds']==adjudication['publication_holds']
freeze=read(HERE/'audit-freeze.json')
for name,expected in freeze['sha256'].items(): assert digest(HERE/name)==expected,name
Draft202012Validator(PLAN_SCHEMA).validate(read(HERE/'synthesis-plan.json'))
audit=read(HERE/'adjudication-run.manifest.json')
assert audit['output_sha256']==digest(HERE/'synthesis-plan.json')
assert audit['audit_memo_sha256']==digest(HERE/'no-tools-audit.md')

page=PACKAGE/'index.html'
content=page.read_text(encoding='utf-8')
for old,new in [('\u00b7','-'),('\u2026','...'),('\u2190','&lt;-'),('\u2013','-'),('\u2014','-'),('\u2018',"'"),('\u2019',"'"),('\u201c','"'),('\u201d','"')]:
    content=content.replace(old,new)
content=content.replace('World Models - Published','World Models - Local reviewable draft').replace('<strong>Published.</strong>','<strong>Local reviewable draft.</strong>')
content=content.replace('<div class="draft-note">','<div class="draft-note"><p>This package was generated locally. Remote availability has not been established.</p>',1)
page.write_text(content,encoding='utf-8')
agents=PACKAGE/'AGENTS.md'
agent_text=agents.read_text(encoding='utf-8')
agent_text+='\n## Local package assurance\n\nThis is a locally generated reviewable draft, not a deployed or canonical release.\nCodex is the sole provider. Claude and Grok were skipped. A separate local\nno-tools self-audit was completed and is not independent external review.\n\nPublication holds:\n\n'+'\n'.join('- '+h for h in manifest['publication_holds'])+'\n'
agents.write_text(agent_text,encoding='utf-8')
for hold in manifest['publication_holds']:
    assert html.escape(hold) in content
    assert hold in agent_text

queue=HERE/'source-verification.csv'
with queue.open(encoding='utf-8',newline='') as handle:
    reader=csv.DictReader(handle); fields=reader.fieldnames; rows=list(reader)
for row in rows:
    row['live_status']='unverified'
    row['version_status']='unverified'
    row['claim_support_status']='selected-browser-content-reviewed-by-codex'
    row['notes']='Direct HTTP not attempted due to stated sandbox restriction; no status measured. See source-review.md for sections and version limits. Coordinator must run check_sources.py; HTTP success alone cannot close substantive verification.'
with queue.open('w',encoding='utf-8',newline='') as handle:
    writer=csv.DictWriter(handle,fieldnames=fields,lineterminator='\n'); writer.writeheader(); writer.writerows(rows)

expected_checker=(ROOT/'research/runs/wm-pol-017/check_sources.py').read_text(encoding='utf-8').replace('WM-POL-017','WM-OBJ-006')
assert (HERE/'check_sources.py').read_text(encoding='utf-8')==expected_checker
for directory in (HERE,PACKAGE):
    for path in directory.iterdir():
        if path.is_file():
            data=path.read_text(encoding='utf-8')
            assert not re.search('[\u2010-\u2015\u2018-\u201f\u00ab\u00bb]',data),path
            assert data.isascii(),path

report=dict(model_id='WM-OBJ-006',sequence=330,checked_at=datetime.now(timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ'),valid=True,critical_conflicts=0,counts=validation['counts'],synthesis_sha256=digest(HERE/'synthesis.result.json'),package_files={p.name:digest(p) for p in PACKAGE.iterdir() if p.is_file()},checks=['Repository schema and semantic validation','PLAN_SCHEMA validation and frozen evidence digests','Publication identity, synthesis hash, statistics and exact structure projections','Noncanonical review state, provider waiver and all holds visible in spec, manifest, human page and AGENTS.md','ASCII punctuation in this run and package','Coordinator source checker matches reference implementation except model ID'],http_attempt_count=0,http_measured_response_count=0,http_status_note='Unmeasured; source checker supplied for the coordinator',write_scope=['research/runs/wm-obj-006/','publications/wm-obj-006-equipment-machinery/'])
write(HERE/'local-package.validation.json',report)
(HERE/'LOG-ROW.md').write_text('| 2026-10-07 | WM-OBJ-006 local publication | complete | Sequence 330 Equipment / Machinery written to publications/wm-obj-006-equipment-machinery/ as a noncanonical reviewable draft. Validation valid, zero critical conflicts; 8 sources, 6 bundles, 12 layers, 18 findings, 54 questions, 18 artifacts and 6 proposed local functions. Codex source-grounded research, separate frozen no-tools self-audit and adjudication completed. Claude and Grok skipped under the owner-authorized waiver. Legacy M6 and unreviewed supplement reconciled. Independent-review, source/version, qualified-profile, conformance and licensed-source holds remain visible. Direct HTTP not attempted: zero measured responses; coordinator checker supplied. Shared state left for the coordinator. |\n',encoding='utf-8')
(HERE/'HANDOFF.md').write_text('''# WM-OBJ-006 local publication handoff

Sequence 330 only is complete through local package generation.
Validation: valid. Critical conflicts: 0.
Counts: 8 sources, 6 bundles, 12 layers, 18 findings, 54 questions,
18 artifacts and 6 proposed local record functions.

Package: publications/wm-obj-006-equipment-machinery/.
Version: 0.3.0-draft. Research state: reviewable-draft, noncanonical.
The publication lifecycle value describes the generated distribution and does
not establish remote availability. See local-package.validation.json.

Claude and Grok were skipped with zero attempts under the owner override and
existing single-provider waiver. Codex authored source-grounded research and
then completed a separate no-tools self-audit of frozen evidence. This is not
independent external review. Repository adjudication helpers and PLAN_SCHEMA
were used locally; the external-provider CLI was not called.

Legacy M6 and the unreviewed 2026-10-06 supplement were read and reconciled in
boundary-design.md. Neither input was modified. Their conformance claims and
wildcard imports were not adopted. Product, physical item, vehicle, device,
site, material, work and authority boundaries remain explicit.

Open holds: independent review; live source and version verification; qualified
jurisdiction and specialist equipment profiles; executable nested schemas and
exchange conformance; full licensed standards and dictionary review.

Direct HTTP checks were not attempted because the owner reported sandbox
blocking. Zero attempts and zero measured responses are recorded honestly;
they are not failed source checks. All eight admitted URLs supplied readable
browser content, with selected sections documented in source-review.md.
Run check_sources.py outside the sandbox to replace the unmeasured HTTP report,
then review version and substantive claim support before closing any hold.
The checker matches wm-pol-017 with only the model ID substituted.

Only research/runs/wm-obj-006/ and this publication folder were written.
Shared state, logs, status, registry and supplements were not edited.
LOG-ROW.md contains the single row for coordinator integration.
No git command, external provider pass, deployment or server operation ran.
The branch was supplied by the owner and was not checked through git.
No additional model was started.

Validation used the bundled Python interpreter with -B to prevent shared
bytecode writes and the existing read-only dependency copy via PYTHONPATH:
R:/02_PROJECTS/02_Meta_Models_Platforms/Ver.cy/current/archives/codex-sessions/enterprise-vercy-apple-google-openai-2026-09-21/work/pydeps.
Repository tools were not modified and no dependency was installed.
''',encoding='utf-8')
print(json.dumps({'valid':True,'critical_conflicts':0,'counts':validation['counts'],'package':str(PACKAGE),'holds':len(manifest['publication_holds'])}))
