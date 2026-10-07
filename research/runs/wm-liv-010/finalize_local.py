"""Verify this local package and write only model-specific handoff records."""
import csv
import hashlib
import json
import re
import sys
from datetime import datetime, timezone
from pathlib import Path

HERE=Path(__file__).resolve().parent
ROOT=HERE.parents[2]
PACKAGE=ROOT/'publications/wm-liv-010-habitat'
sys.path.insert(0,str(ROOT/'tools'))
from validate_model_research import validate
from adjudicate_model_research import PLAN_SCHEMA
from jsonschema import Draft202012Validator

def read(path):
    return json.loads(path.read_text(encoding='utf-8'))

def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()

def write(name,value):
    (HERE/name).write_text(json.dumps(value,ensure_ascii=True,indent=2)+'\n',encoding='utf-8')

# The publisher emits decorative punctuation; normalize only display output.
page=PACKAGE/'index.html'
text=page.read_text(encoding='utf-8')
for old,new in [('\u00b7','-'),('\u2026','...'),('\u2190','&lt;-'),('\u2013','-'),('\u2014','-'),('\u2018',"'"),('\u2019',"'"),('\u201c','"'),('\u201d','"')]:
    text=text.replace(old,new)
page.write_text(text,encoding='utf-8')
agents=PACKAGE/'AGENTS.md'
text=agents.read_text(encoding='utf-8')
if '## Local package assurance' not in text:
    text+='''
## Local package assurance

This local package is a noncanonical reviewable draft. Codex is the sole active
provider. Claude and Grok were skipped with zero attempts under the existing
owner-authorized waiver. The separate frozen no-tools self-audit is not an
independent second-provider review.

Independent review, source/version verification, adopting-profile review and
executable conformance remain holds. Direct HTTP checks were not attempted
under the owner-reported sandbox block; no response status or body hash was
measured. Five sources supplied readable browser documents or extracted text;
one supplied official indexed excerpts only. INSPIRE version labels differ
inside the inspected document, and full current legal text remains unverified.
Read the complete holds in spec.yaml before any operational use. Local package
generation is not evidence of remote availability.
'''
    agents.write_text(text,encoding='utf-8')

queue=HERE/'source-verification.csv'
with queue.open(encoding='utf-8',newline='') as handle:
    reader=csv.DictReader(handle); fields=reader.fieldnames; rows=list(reader)
for row in rows:
    row['live_status']='unverified'
    row['version_status']='unverified'
    row['claim_support_status']='selected-excerpts-reviewed' if row['source_id']=='SRC-005' else 'selected-content-reviewed'
    row['notes']='Codex only; not independent verification. Direct HTTP not attempted, statuses unmeasured; coordinator checker prepared. See source-review.md. '
    if row['source_id']=='SRC-003':
        row['notes']+='Cover v4.0.0 / 2024-01-31 and retained internal 3.0 labels need release reconciliation.'
    elif row['source_id']=='SRC-005':
        row['notes']+='Official indexed excerpts only; full consolidated retrieval and applicable current version unverified.'
    else:
        row['notes']+='Selected readable browser content reviewed; release pin and applicability remain open.'
with queue.open('w',encoding='utf-8',newline='') as handle:
    writer=csv.DictWriter(handle,fieldnames=fields,lineterminator='\n'); writer.writeheader(); writer.writerows(rows)

result=read(HERE/'synthesis.result.json')
validation=validate(result,'WM-LIV-010')
assert validation['valid'],validation
assert validation==read(HERE/'synthesis.validation.json')
adjudication=read(HERE/'adjudication.json')
assert not adjudication['critical_conflicts'] and adjudication['reviewable']
assert not adjudication['publishable'] and adjudication['status']=='reviewable-draft'
freeze=read(HERE/'audit-freeze.json')
for name,expected in freeze['sha256'].items():
    assert digest(HERE/name)==expected,name
assert digest(ROOT/'tools/adjudicate_model_research.py')==freeze['adjudication_tool_sha256']
assert hashlib.sha256(json.dumps(PLAN_SCHEMA,sort_keys=True).encode()).hexdigest()==freeze['plan_schema_sha256']
Draft202012Validator(PLAN_SCHEMA).validate(read(HERE/'synthesis-plan.json'))
audit=read(HERE/'adjudication-run.manifest.json')
assert audit['input_sha256']==digest(HERE/'audit-evidence-pack.json')
assert audit['output_sha256']==digest(HERE/'synthesis-plan.json')
assert audit['audit_memo_sha256']==digest(HERE/'no-tools-audit.md')
assert audit['tools_enabled']==[] and not audit['independent_external_review']
manifest=read(PACKAGE/'publication.json')
spec=json.loads((PACKAGE/'spec.yaml').read_text(encoding='utf-8').split('\n',1)[1])
synthesis_hash=digest(HERE/'synthesis.result.json')
assert manifest['model_id']==spec['metaModel']['id']=='WM-LIV-010'
assert manifest['slug']=='wm-liv-010-habitat'
assert manifest['synthesis_sha256']==spec['publication']['synthesisSha256']==synthesis_hash
assert manifest['statistics']==spec['statistics']==validation['counts']
assert manifest['review_state']=='reviewable-draft' and not manifest['canonical_publishable']
assert manifest['providers']==['codex'] and manifest['waived_providers']==['claude','grok']
assert manifest['publication_holds']==spec['researchAdjudication']['publicationHolds']==adjudication['publication_holds']
for key,projected in [('model','model'),('sources','sources'),('structure','structure'),('functions','functions'),('composition','composition'),('service_layers','serviceLayers'),('coverage','coverage')]:
    assert result[key]==spec[projected],key
assert (HERE/'check_sources.py').read_text(encoding='utf-8')==(ROOT/'research/runs/wm-pol-017/check_sources.py').read_text(encoding='utf-8').replace('WM-POL-017','WM-LIV-010')
assert read(HERE/'source-http-checks.json')['attempt_count']==0
for file in list(PACKAGE.rglob('*'))+list(HERE.iterdir()):
    if not file.is_file():
        continue
    value=file.read_text(encoding='utf-8')
    assert not re.search('[\u2010-\u2015\u2018-\u201f\u00ab\u00bb]',value),file
    assert value.isascii(),file

report=dict(model_id='WM-LIV-010',checked_at=datetime.now(timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ'),valid=True,critical_conflicts=0,counts=validation['counts'],synthesis_sha256=synthesis_hash,package_files={file.name:digest(file) for file in PACKAGE.iterdir() if file.is_file()},checks=['Repository schema and semantic validation','Frozen evidence, audit plan schema and manifest digests','Publication identity, statistics, synthesis digest and exact projections','Visible provider waiver, reviewable state and every publication hold','Coordinator checker matches reference except model label','ASCII text and plain punctuation'],http_attempt_count=0,http_200_count=0,http_limitation='No direct HTTP requests attempted; owner-reported sandbox restriction, all statuses unmeasured.')
write('local-package.validation.json',report)
print(json.dumps({'valid':True,'critical_conflicts':0,'counts':validation['counts'],'publication':str(PACKAGE)}))
