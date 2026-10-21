"""Verify only WM-AI-011 local outputs; never touch shared state or Git."""
import csv
import hashlib
import json
import re
import sys
from datetime import datetime, timezone
from pathlib import Path

HERE=Path(__file__).resolve().parent
ROOT=HERE.parents[2]
PACKAGE=ROOT/'publications/wm-ai-011-evaluation-harness-and-scorer'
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

# Repository page generator uses decorative punctuation. Normalize only display
# output, leaving the frozen provider result and synthesis byte-for-byte intact.
page=PACKAGE/'index.html'
content=page.read_text(encoding='utf-8')
for a,b in [('\u00b7','-'),('\u2026','...'),('\u2190','&lt;-'),('\u2013','-'),('\u2014','-'),('\u2018',"'"),('\u2019',"'"),('\u201c','"'),('\u201d','"')]:
    content=content.replace(a,b)
page.write_text(content,encoding='utf-8')
agents=PACKAGE/'AGENTS.md'
content=agents.read_text(encoding='utf-8')
if '## Local package assurance' not in content:
    content+='\n## Local package assurance\n\nThis is a locally generated, noncanonical reviewable draft. Remote publication\nwas not performed or checked. Codex is the sole research provider. Claude and\nGrok were skipped under the owner-authorized waiver; the separate local\nno-tools self-audit is not independent review.\n\nIndependent review, source/version verification, empirical task and judge\nqualification, and executable conformance remain holds. Direct HTTP checks\nwere not attempted under the stated sandbox restriction; no measured HTTP\nresponses exist. The source checker is provided for the coordinator.\n\nNo scorer implementation, benchmark run or calibration experiment is supplied.\nCandidate fields require conditional instance constraints before adoption.\nSee spec.yaml for complete publication holds and source limitations.\n'
    agents.write_text(content,encoding='utf-8')

queue=HERE/'source-verification.csv'
with queue.open(encoding='utf-8',newline='') as f:
    reader=csv.DictReader(f); fields=reader.fieldnames; rows=list(reader)
for row in rows:
    row.update(live_status='unverified',version_status='unverified',claim_support_status='locally-reviewed-selected-content',notes='Selected primary content reviewed by Codex through the web tool; not independently. Direct HTTP checks not attempted under owner-declared sandbox restriction. Current version, licensing and full profile applicability remain open; see source-review.md.')
with queue.open('w',encoding='utf-8',newline='') as f:
    writer=csv.DictWriter(f,fieldnames=fields,lineterminator='\n'); writer.writeheader(); writer.writerows(rows)

freeze=read(HERE/'audit-freeze.json')
for name,expected in freeze['sha256'].items():
    assert digest(HERE/name)==expected, 'Frozen evidence changed: '+name
assert digest(ROOT/'tools/adjudicate_model_research.py')==freeze['adjudication_tool_sha256']
assert hashlib.sha256(json.dumps(PLAN_SCHEMA,sort_keys=True).encode()).hexdigest()==freeze['plan_schema_sha256']
plan=read(HERE/'synthesis-plan.json')
Draft202012Validator(PLAN_SCHEMA).validate(plan)
audit=read(HERE/'adjudication-run.manifest.json')
assert audit['output_sha256']==digest(HERE/'synthesis-plan.json')
assert audit['audit_memo_sha256']==digest(HERE/'no-tools-audit.md')
assert audit['input_sha256']==digest(HERE/'audit-evidence-pack.json')
assert audit['tools_enabled']==[] and not audit['independent_external_review']
assert not plan['critical_conflicts'] and not plan['add_findings'] and not plan['add_functions']
assert plan['confidence']!='high'
result=read(HERE/'synthesis.result.json')
validation=read(HERE/'synthesis.validation.json')
assert validation==validate(result,'WM-AI-011') and validation['valid']
adjudication=read(HERE/'adjudication.json')
assert not adjudication['critical_conflicts'] and adjudication['reviewable']
assert adjudication['input_sha256']['codex']==digest(HERE/'codex.result.json')
manifest=read(PACKAGE/'publication.json')
spec=json.loads((PACKAGE/'spec.yaml').read_text(encoding='utf-8').split('\n',1)[1])
assert manifest['model_id']==spec['metaModel']['id']=='WM-AI-011'
assert manifest['slug']==PACKAGE.name
assert manifest['review_state']=='reviewable-draft' and not manifest['canonical_publishable']
assert manifest['providers']==['codex'] and set(manifest['waived_providers'])=={'claude','grok'}
assert manifest['synthesis_sha256']==spec['publication']['synthesisSha256']==digest(HERE/'synthesis.result.json')
assert manifest['statistics']==spec['statistics']==validation['counts']
for key in ['model','sources','structure','functions','composition','coverage']:
    assert spec[key]==result[key], key
assert spec['serviceLayers']==result['service_layers']
assert manifest['publication_holds']==spec['researchAdjudication']['publicationHolds']==adjudication['publication_holds']
assert all(h in page.read_text(encoding='utf-8') for h in manifest['publication_holds'])
assert 'Independent review' in agents.read_text(encoding='utf-8')
checker=(HERE/'check_sources.py').read_text(encoding='utf-8')
assert checker==(ROOT/'research/runs/wm-pol-017/check_sources.py').read_text(encoding='utf-8').replace('WM-POL-017','WM-AI-011')
for directory in (HERE,PACKAGE):
    for path in directory.iterdir():
        if path.is_file():
            text=path.read_text(encoding='utf-8')
            assert not re.search('[\u2010-\u2015\u2018-\u201f\u00ab\u00bb]',text), str(path)
            assert text.isascii(),str(path)
report=dict(model_id='WM-AI-011',sequence=157,checked_at=datetime.now(timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ'),valid=True,critical_conflicts=0,counts=validation['counts'],review_state='reviewable-draft',canonical_publishable=False,synthesis_sha256=digest(HERE/'synthesis.result.json'),package_files={p.name:digest(p) for p in PACKAGE.iterdir() if p.is_file()},checks=['Repository research schema and semantic validation','Frozen audit inputs and PLAN_SCHEMA validation','Audit plan and memo digest binding','Publication identity, statistics and synthesis digest','All research content projected without semantic changes','Visible provider waiver, source and operational holds','Plain ASCII punctuation across run and package','Source checker matches example except model ID'],direct_http_attempted_count=0,measured_http_response_count=0,scope='Only research/runs/wm-ai-011 and publications/wm-ai-011-evaluation-harness-and-scorer were intentionally written. No Git or remote publication was performed.')
write(HERE/'local-package.validation.json',report)
print(json.dumps({'valid':True,'critical_conflicts':0,'counts':validation['counts'],'publication':str(PACKAGE),'holds':len(manifest['publication_holds'])}))
