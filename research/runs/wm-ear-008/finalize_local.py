"""Verify and finish only this run and its local publication package."""
import csv
import hashlib
import json
import re
import sys
from datetime import datetime, timezone
from pathlib import Path

HERE=Path(__file__).resolve().parent
ROOT=HERE.parents[2]
PACKAGE=ROOT/'publications/wm-ear-008-biodiversity-occurrence'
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

# The shared publisher emits decorative punctuation; normalize only the local page.
page=PACKAGE/'index.html'
content=page.read_text(encoding='utf-8')
for old,new in [('\u00b7','-'),('\u2026','...'),('\u2190','&lt;-'),('\u2013','-'),('\u2014','-'),('\u2018',"'"),('\u2019',"'"),('\u201c','"'),('\u201d','"')]:
    content=content.replace(old,new)
local_note='This package was generated locally; remote availability has not been checked.'
if local_note not in content:
    content=content.replace('<section class="facts">', '<p>'+local_note+'</p>\n<section class="facts">')
page.write_text(content,encoding='utf-8')

agents=PACKAGE/'AGENTS.md'
body=agents.read_text(encoding='utf-8')
if '## Local package assurance' not in body:
    body+='\n## Local package assurance\n\nThis is a locally generated noncanonical reviewable draft. Codex is the sole\nactive provider. Claude and Grok were skipped with zero attempts under the\nowner-authorized waiver. The separate frozen local no-tools self-audit is not\nindependent external review.\n\nIndependent review, source/version verification, adopting-profile policy review\nand executable conformance remain open. Nine source documents were browser-read\nfor selected claims; direct HTTP was not attempted under the owner-reported\nsandbox restriction, so no HTTP status or response-body digest was measured.\nRun research/runs/wm-ear-008/check_sources.py outside that sandbox to record\ntransport checks, then verify substantive versions and claims separately.\n\nSpecification URLs identify intended publication locations, not verified remote\navailability. Read all holds in spec.yaml.\n'
    agents.write_text(body,encoding='utf-8')

queue=HERE/'source-verification.csv'
with queue.open(encoding='utf-8',newline='') as f:
    reader=csv.DictReader(f); fields=reader.fieldnames; rows=list(reader)
for row in rows:
    row['notes']='Selected claims reviewed locally through browser text; see source-review.md. No direct HTTP attempts or measured status. Stable version and independent claim verification remain open.'
    if row['source_id']=='SRC-004':
        row['notes']+=' URL 1.0 differs from displayed v1.1.2 and unresolved date placeholder.'
with queue.open('w',encoding='utf-8',newline='') as f:
    writer=csv.DictWriter(f,fieldnames=fields,lineterminator='\n'); writer.writeheader(); writer.writerows(rows)

freeze=read(HERE/'audit-freeze.json')
for name,expected in freeze['sha256'].items():
    assert digest(HERE/name)==expected, name
assert digest(ROOT/'tools/adjudicate_model_research.py')==freeze['adjudication_tool_sha256']
plan=read(HERE/'synthesis-plan.json')
Draft202012Validator(PLAN_SCHEMA).validate(plan)
audit=read(HERE/'adjudication-run.manifest.json')
assert audit['output_sha256']==digest(HERE/'synthesis-plan.json')
assert audit['audit_memo_sha256']==digest(HERE/'no-tools-audit.md')
assert audit['input_sha256']==digest(HERE/'audit-evidence-pack.json')
assert audit['tools_enabled']==[] and not audit['independent_external_review']
result=read(HERE/'synthesis.result.json')
validation=validate(result,'WM-EAR-008')
assert validation['valid'],validation
assert validation==read(HERE/'synthesis.validation.json')
adjudication=read(HERE/'adjudication.json')
assert not adjudication['critical_conflicts'] and adjudication['reviewable'] and not adjudication['publishable']
assert adjudication['input_sha256']['codex']==digest(HERE/'codex.result.json')
manifest=read(PACKAGE/'publication.json')
spec=json.loads((PACKAGE/'spec.yaml').read_text(encoding='utf-8').split('\n',1)[1])
assert manifest['model_id']==spec['metaModel']['id']=='WM-EAR-008'
assert manifest['synthesis_sha256']==spec['publication']['synthesisSha256']==digest(HERE/'synthesis.result.json')
assert manifest['review_state']=='reviewable-draft' and not manifest['canonical_publishable']
assert manifest['providers']==['codex'] and set(manifest['waived_providers'])=={'claude','grok'}
assert manifest['statistics']==spec['statistics']==validation['counts']
for key in ('model','sources','structure','functions','composition','coverage'):
    assert spec[key]==result[key],key
assert spec['serviceLayers']==result['service_layers']
assert manifest['publication_holds']==spec['researchAdjudication']['publicationHolds']==adjudication['publication_holds']
assert all(hold in page.read_text(encoding='utf-8') for hold in manifest['publication_holds'])
assert (HERE/'check_sources.py').read_text(encoding='utf-8')==(ROOT/'research/runs/wm-pol-017/check_sources.py').read_text(encoding='utf-8').replace('WM-POL-017','WM-EAR-008')
for folder in (HERE,PACKAGE):
    for file in folder.iterdir():
        if file.is_file():
            text=file.read_text(encoding='utf-8')
            assert text.isascii(),file
            assert not re.search('[\u2010-\u2015\u2018-\u201f\u00ab\u00bb]',text),file
report=dict(model_id='WM-EAR-008',sequence=381,checked_at=datetime.now(timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ'),valid=True,critical_conflicts=0,counts=validation['counts'],review_state='reviewable-draft',canonical_publishable=False,synthesis_sha256=digest(HERE/'synthesis.result.json'),package_files={p.name:digest(p) for p in PACKAGE.iterdir() if p.is_file()},checks=['Repository schema and semantic validation','Repository adjudication plan schema and frozen evidence digests','Audit manifest bindings','Model identity, counts and synthesis digest','All publication projections equal synthesis','Visible provider waiver and publication holds','Plain ASCII content and punctuation','Coordinator source checker matches example except model ID'],direct_http_attempts=0,http_status_measured=False,shared_bookkeeping='Reserved for coordinator; this script writes only the model run and its publication package.')
write('local-package.validation.json',report)
print(json.dumps({'valid':True,'critical_conflicts':0,'counts':validation['counts'],'publication':str(PACKAGE)},indent=2))
