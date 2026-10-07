"""Verify only this run and package; never mutate shared bookkeeping."""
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
PACKAGE=ROOT/'publications/wm-obj-022-asset-lifecycle-record'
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

result=read(HERE/'synthesis.result.json')
adjudication=read(HERE/'adjudication.json')
manifest=read(PACKAGE/'publication.json')
spec=json.loads((PACKAGE/'spec.yaml').read_text(encoding='utf-8').split('\n',1)[1])
validation=validate(result,'WM-OBJ-022')
assert validation['valid'] and not adjudication['critical_conflicts']
assert validation==read(HERE/'synthesis.validation.json')==adjudication['validation']
Draft202012Validator(PLAN_SCHEMA).validate(read(HERE/'synthesis-plan.json'))
for name,expected in read(HERE/'audit-freeze.json')['sha256'].items():
    assert digest(HERE/name)==expected,name
audit=read(HERE/'adjudication-run.manifest.json')
assert audit['output_sha256']==digest(HERE/'synthesis-plan.json')
assert audit['audit_memo_sha256']==digest(HERE/'no-tools-audit.md')
assert audit['input_sha256']==digest(HERE/'audit-evidence-pack.json')
assert adjudication['input_sha256']['codex']==digest(HERE/'codex.result.json')
assert manifest['synthesis_sha256']==digest(HERE/'synthesis.result.json')==spec['publication']['synthesisSha256']
assert manifest['review_state']=='reviewable-draft' and not manifest['canonical_publishable']
assert spec['publication']['adjudicationStatus']=='reviewable-draft' and not spec['publication']['publishableCanonical']
assert manifest['statistics']==validation['counts']==spec['statistics']
for k in ['model','sources','structure','functions','composition','coverage']:
    assert spec[k]==result[k],k
assert spec['serviceLayers']==result['service_layers']
assert spec['researchAdjudication']['publicationHolds']==manifest['publication_holds']==adjudication['publication_holds']
assert manifest['providers']==['codex'] and set(manifest['waived_providers'])=={'claude','grok'}
assert manifest['runtime_requires']==['WM-OBJ-001']
assert (HERE/'check_sources.py').read_text(encoding='utf-8').replace('WM-OBJ-022','WM-POL-017')==(ROOT/'research/runs/wm-pol-017/check_sources.py').read_text(encoding='utf-8')

# Normalize generated display punctuation only. The frozen research is untouched.
page=PACKAGE/'index.html'
body=page.read_text(encoding='utf-8')
for old,new in [('\u00b7','-'),('\u2026','...'),('\u2190','&lt;-'),('\u2013','-'),('\u2014','-'),('\u2018',"'"),('\u2019',"'"),('\u201c','"'),('\u201d','"')]:
    body=body.replace(old,new)
page.write_text(body,encoding='utf-8')
for hold in manifest['publication_holds']:
    assert html.escape(hold) in body or hold in body
agents=PACKAGE/'AGENTS.md'
agent_text=agents.read_text(encoding='utf-8')
if '## Local package assurance' not in agent_text:
    agent_text+='\n## Local package assurance\n\nThis is a locally generated, noncanonical reviewable draft. Codex is the sole\nactive provider; Claude and Grok were skipped with zero attempts under the\nowner-authorized waiver. The separate no-tools self-audit is local, not an\nindependent second-provider review. Local generation establishes no remote\navailability. The aggregate represents a derived view, not a second asset\nmaster. Required item binding: WM-OBJ-001.\n\nPublication holds:\n\n'+'\n'.join('- '+h for h in manifest['publication_holds'])+'\n'
    agents.write_text(agent_text,encoding='utf-8')
queue=HERE/'source-verification.csv'
with queue.open(encoding='utf-8',newline='') as handle:
    reader=csv.DictReader(handle); fields=reader.fieldnames; rows=list(reader)
for row in rows:
    row['live_status']='unverified-direct-http-not-attempted'
    row['version_status']='unverified-exact-artifact-and-applicability'
    row['claim_support_status']='selected-concepts-reviewed-by-codex'
    row['notes']='Official browser content accessed; selected concepts reviewed, not independently verified. Direct HTTP unattempted under owner-reported sandbox restriction; status unmeasured. See source-review.md. Authored hierarchy and controls are proposals.'
    if row['source_id']=='SRC-003':
        row['notes']+=' URL 2.0.1 versus PDF Release 2.0 mismatch remains open.'
    if row['source_id'] in ['SRC-001','SRC-002']:
        row['notes']+=' Public catalogue/abstract only; paid clauses not read.'
with queue.open('w',encoding='utf-8',newline='') as handle:
    writer=csv.DictWriter(handle,fieldnames=fields,lineterminator='\n'); writer.writeheader(); writer.writerows(rows)
for file in [*PACKAGE.iterdir(),*HERE.iterdir()]:
    if file.is_file():
        text=file.read_text(encoding='utf-8')
        assert not re.search('[\u2010-\u2015\u2018-\u201f\u00ab\u00bb]',text),file
        assert text.isascii(),file
write('local-package.validation.json',dict(model_id='WM-OBJ-022',checked_at=datetime.now(timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ'),valid=True,critical_conflicts=0,counts=validation['counts'],synthesis_sha256=digest(HERE/'synthesis.result.json'),package_files={p.name:digest(p) for p in PACKAGE.iterdir() if p.is_file()},checks=['Repository research schema and semantic validation','Frozen input hashes and PLAN_SCHEMA validation','Local audit plan and memo hash binding','Package identity, counts, synthesis digest and complete semantic projection','Noncanonical reviewable state and holds in spec, manifest, page and AGENTS.md','Required item master reference and optional maintenance composition','Source checker equals example except model identifier','ASCII punctuation throughout model-local text files'],direct_http_attempted=False,http_statuses_measured=0,http_200_count=0))
print(json.dumps(dict(valid=True,critical_conflicts=0,counts=validation['counts'],publication_folder=str(PACKAGE))))
