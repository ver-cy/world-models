"""Verify only this model package and write its coordinator handoff."""
import csv
import hashlib
import json
import re
import sys
from datetime import datetime, timezone
from pathlib import Path

HERE=Path(__file__).resolve().parent
ROOT=HERE.parents[2]
PACKAGE=ROOT/'publications/wm-spc-004-satellite-mission-programme'
sys.path.insert(0,str(ROOT/'tools'))
from validate_model_research import validate
from adjudicate_model_research import PLAN_SCHEMA
from jsonschema import Draft202012Validator

def read(path):
    return json.loads(path.read_text(encoding='utf-8'))
def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()
def write(path,value):
    path.write_text(json.dumps(value,ensure_ascii=True,indent=2)+'\n',encoding='utf-8')

# The shared publisher emits non-ASCII display punctuation. Normalize only this page.
page=PACKAGE/'index.html'
text=page.read_text(encoding='utf-8')
for old,new in [('\u00b7','-'),('\u2026','...'),('\u2190','&lt;-'),('\u2013','-'),('\u2014','-'),('\u2018',"'"),('\u2019',"'"),('\u201c','"'),('\u201d','"')]:
    text=text.replace(old,new)
page.write_text(text,encoding='utf-8')
agents=PACKAGE/'AGENTS.md'
text=agents.read_text(encoding='utf-8')
if '## Local package assurance' not in text:
    text+='\n## Local package assurance\n\nThis package was generated locally as a noncanonical reviewable draft. Codex\nis the sole research provider. Claude and Grok were skipped with zero attempts\nunder the owner-authorized waiver. The separate local no-tools self-audit is\nnot independent external review.\n\nIndependent external review, source/version verification, mission/jurisdiction\nprofiles and executable conformance remain holds. Six documents were readable\nthrough the browser and two UNOOSA sources had only indexed-excerpt support.\nDirect HTTP was not attempted under the owner-reported sandbox restriction;\nno response status was measured. The coordinator checker is prepared.\n\nRead the full publication holds in spec.yaml before use. Package lifecycle\nmetadata does not establish remote availability, operational readiness or\ncanonical status. Proposed functions affect local records only.\n'
    agents.write_text(text,encoding='utf-8')

queue=HERE/'source-verification.csv'
with queue.open(encoding='utf-8',newline='') as handle:
    reader=csv.DictReader(handle); fields=reader.fieldnames; rows=list(reader)
for row in rows:
    row['live_status']='unverified-direct-http-not-attempted'
    row['version_status']='unverified-current-edition'
    row['claim_support_status']='selected-indexed-excerpt-reviewed' if row['source_id'] in ('SRC-004','SRC-007') else 'selected-browser-content-reviewed'
    row['notes']='Codex review only; not independent verification. Direct HTTP unattempted under owner-reported sandbox restriction; no measured status. See source-review.md. '
    if row['source_id'] in ('SRC-004','SRC-007'):
        row['notes']+='Full browser retrieval failed; narrow excerpt support only.'
    elif row['source_id']=='SRC-006':
        row['notes']+='Readable e1 PDF; catalogue points to e2 and different month metadata; reconcile errata before use.'
    else:
        row['notes']+='Selected browser sections reviewed; currency and adoption applicability remain open.'
with queue.open('w',encoding='utf-8',newline='') as handle:
    writer=csv.DictWriter(handle,fieldnames=fields,lineterminator='\n'); writer.writeheader(); writer.writerows(rows)

result=read(HERE/'synthesis.result.json')
validation=validate(result,'WM-SPC-004')
adjudication=read(HERE/'adjudication.json')
manifest=read(PACKAGE/'publication.json')
spec=json.loads((PACKAGE/'spec.yaml').read_text(encoding='utf-8').split('\n',1)[1])
freeze=read(HERE/'audit-freeze.json')
for name,expected in freeze['sha256'].items():
    assert digest(HERE/name)==expected, name
assert digest(ROOT/'tools/adjudicate_model_research.py')==freeze['adjudication_tool_sha256']
assert hashlib.sha256(json.dumps(PLAN_SCHEMA,sort_keys=True).encode()).hexdigest()==freeze['plan_schema_sha256']
plan=read(HERE/'synthesis-plan.json')
Draft202012Validator(PLAN_SCHEMA).validate(plan)
audit=read(HERE/'adjudication-run.manifest.json')
assert audit['output_sha256']==digest(HERE/'synthesis-plan.json')
assert audit['input_sha256']==digest(HERE/'audit-evidence-pack.json')
assert audit['audit_memo_sha256']==digest(HERE/'no-tools-audit.md')
assert audit['tools_enabled']==[] and not audit['independent_external_review']
assert validation['valid'] and not adjudication['critical_conflicts']
assert validation==read(HERE/'synthesis.validation.json')
assert adjudication['input_sha256']['codex']==digest(HERE/'codex.result.json')
assert manifest['model_id']==spec['metaModel']['id']=='WM-SPC-004'
assert manifest['slug']==PACKAGE.name
assert manifest['statistics']==spec['statistics']==validation['counts']
assert manifest['synthesis_sha256']==spec['publication']['synthesisSha256']==digest(HERE/'synthesis.result.json')
assert manifest['review_state']==adjudication['status']=='reviewable-draft'
assert not manifest['canonical_publishable'] and not spec['publication']['publishableCanonical']
assert manifest['providers']==['codex'] and manifest['waived_providers']==['claude','grok']
assert manifest['publication_holds']==spec['researchAdjudication']['publicationHolds']==adjudication['publication_holds']
for key in ['model','sources','structure','functions','composition','coverage']:
    assert spec[key]==result[key],key
assert spec['serviceLayers']==result['service_layers']
assert all(hold in page.read_text(encoding='utf-8') for hold in manifest['publication_holds'])
assert 'Claude and Grok were skipped with zero attempts' in agents.read_text(encoding='utf-8')
original=(ROOT/'research/runs/wm-pol-017/check_sources.py').read_text(encoding='utf-8')
assert (HERE/'check_sources.py').read_text(encoding='utf-8')==original.replace('WM-POL-017','WM-SPC-004')
assert not result['coverage']['conflicts']
assert set(p.name for p in PACKAGE.iterdir())=={'AGENTS.md','spec.yaml','publication.json','index.html'}
for folder in [HERE,PACKAGE]:
    for file in folder.iterdir():
        if file.is_file():
            content=file.read_text(encoding='utf-8')
            assert content.isascii(),file
            assert not re.search('[\u2010-\u2015\u2018-\u201f\u00ab\u00bb]',content),file

write(HERE/'local-package.validation.json',dict(model_id='WM-SPC-004',sequence=399,checked_at=datetime.now(timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ'),valid=True,critical_conflicts=0,counts=validation['counts'],synthesis_sha256=digest(HERE/'synthesis.result.json'),package_files={p.name:digest(p) for p in PACKAGE.iterdir()},checks=['Repository schema and semantic validation','Frozen evidence digests and repository adjudication PLAN_SCHEMA','Audit manifest, plan and memo binding','Package identity, counts and synthesis digest','Full projection equality, reviewable state and visible holds','Checker matches reference except model identifier','ASCII punctuation in model dossier and package'],source_verification=dict(browser_readable=6,indexed_excerpt_only=2,direct_http_attempts=0,http_200_count=0,status='Coordinator checks pending; no response status measured')))

(HERE/'HANDOFF.md').write_text('''# WM-SPC-004 local publication handoff

Sequence 399 only is complete through local package generation. Validation is
valid with zero critical conflicts: 8 sources, 6 bundles, 12 layers, 12 findings,
48 questions, 12 artifacts and 6 proposed local functions.

Package: publications/wm-spc-004-satellite-mission-programme/.
Version: 0.1.0-reviewable-draft. Assurance: reviewable-draft, noncanonical.
See local-package.validation.json for digest and projection checks.

The model describes a logical undertaking aggregate. Mission and programme are
separate typed instances with scoped governance and conditional membership.
Spacecraft, orbit, payload, data products and operational masters remain
delegated. The registry parent field is not adopted as physical-object
inheritance. No legacy alias is registered. The supplement was treated as an
untrusted lead and not edited.

Claude and Grok were skipped with zero attempts under the explicit owner
override and existing single-provider waiver. Codex performed source-grounded
research and a separate frozen no-tools self-audit. The repository adjudication
helpers and PLAN_SCHEMA were used locally; the provider-launching CLI was not
called. The plan contains 13 dispositions and no critical conflicts.

Six source documents were browser-readable; two UNOOSA documents have only
indexed-excerpt support after browser retrieval errors. Direct HTTP checks were
not attempted under the owner-reported sandbox restriction, and no response
status was measured. check_sources.py matches the reference checker except its
model identifier. The coordinator can run it outside the sandbox; its output
will replace the provisional source-http-checks.json and must not be mistaken
for the frozen audit-time evidence. Preserve audit-freeze.json and the embedded
audit-evidence-pack.json when recording later checks.

Independent review, source/version verification, mission/jurisdiction profiles
and executable conformance remain holds. Specifically retrieve both UNOOSA full
texts, reconcile the CCSDS e1/e2 and April/May metadata, pin current editions and
legal applicability, and develop nested schemas and fixtures before adoption.

Only this run folder and its publication folder were written. Shared state,
logs, status, registry and supplement were not edited. No Git command, server
operation or deployment was performed. The publication tool's published field
describes package lifecycle and is not a remote-availability claim. LOG-ROW.md
contains the proposed coordinator log row. Stop after this model.

Validation used the bundled Python interpreter with -B and the existing
read-only jsonschema dependency directory via PYTHONPATH:
R:/02_PROJECTS/02_Meta_Models_Platforms/Ver.cy/current/archives/codex-sessions/enterprise-vercy-apple-google-openai-2026-09-21/work/pydeps.
No repository tool was modified and no dependency was installed.
''',encoding='utf-8')
(HERE/'LOG-ROW.md').write_text('| 2026-10-07 | WM-SPC-004 local publication | complete | Sequence 399 Satellite Mission / Programme packaged in publications/wm-spc-004-satellite-mission-programme/ as a noncanonical reviewable draft. Codex source-grounded research, separate frozen no-tools self-audit, local adjudication and synthesis completed; validation valid, zero critical conflicts. 8 primary sources, 6 bundles, 12 layers, 12 findings, 48 questions, 12 artifacts and 6 proposed local functions. Claude and Grok skipped with zero attempts under the owner-authorized single-provider waiver. Separate mission/programme instances and conditional membership preserve spacecraft and operational masters. Six browser-readable documents and two indexed-excerpt sources; direct HTTP unattempted under owner-reported sandbox restriction, statuses unmeasured, coordinator checker prepared. Independent review, source/version, adoption-profile and executable-conformance holds remain. Shared bookkeeping deferred to the coordinator; stopped after this model. |\n',encoding='utf-8')
print(json.dumps(dict(valid=True,critical_conflicts=0,counts=validation['counts'],publication=str(PACKAGE))))
