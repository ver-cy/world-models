"""Finalize and verify only the Climate run and local publication package."""
import csv
import hashlib
import html
import json
import sys
from datetime import datetime, timezone
from pathlib import Path

HERE=Path(__file__).resolve().parent
ROOT=HERE.parents[2]
PACKAGE=ROOT/'publications/wm-ear-002-climate'
sys.path.insert(0,str(ROOT/'tools'))
from validate_model_research import validate

def read(path):
    text=path.read_text(encoding='utf-8')
    if text.startswith('#'):
        text=text.split('\n',1)[1]
    return json.loads(text)
def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()
def write(path,value):
    path.write_text(json.dumps(value,ensure_ascii=True,indent=2)+'\n',encoding='utf-8')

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

This is a locally generated, noncanonical reviewable draft. Codex is the sole
active provider. Claude and Grok were skipped under the owner-authorized waiver;
the separate frozen local no-tools self-audit is not independent external review.

Independent review, source/version verification, adopting scientific profiles
and executable conformance remain on hold. Five source documents were accessible
in the browser with selected sections reviewed; three IPCC sources were supported
only by indexed excerpts. Direct HTTP checks were not attempted under the
owner-reported sandbox restriction. All direct statuses are unmeasured; the
coordinator checker is in the research run. See spec.yaml for the full holds.

This package owns a climate information record and release history. It does not
own weather observations, station hardware, forecasts, warnings or numerical
simulation engines. Its publication lifecycle value does not assert remote
availability. P4 remains with WM-EAR-001 and is not a prior release of this package.
'''
    agents.write_text(text,encoding='utf-8')

queue=HERE/'source-verification.csv'
with queue.open(encoding='utf-8',newline='') as f:
    reader=csv.DictReader(f)
    fields=reader.fieldnames
    rows=list(reader)
for row in rows:
    indexed=row['source_id'] in ('SRC-005','SRC-006','SRC-007')
    row.update(live_status='unverified',version_status='unverified',claim_support_status='partial-indexed-review' if indexed else 'selected-sections-reviewed')
    row['notes']='Codex review only, not independent verification. '+('Indexed excerpts only; full retrieval failed.' if indexed else 'Full document browser-accessible; selected sections reviewed.')+' Direct HTTP not attempted under owner-reported sandbox restriction; status unmeasured. See source-review.md. Source/version hold stays open.'
with queue.open('w',encoding='utf-8',newline='') as f:
    writer=csv.DictWriter(f,fieldnames=fields,lineterminator='\n')
    writer.writeheader()
    writer.writerows(rows)

result=read(HERE/'synthesis.result.json')
adjudication=read(HERE/'adjudication.json')
spec=read(PACKAGE/'spec.yaml')
publication=read(PACKAGE/'publication.json')
validation=validate(result,'WM-EAR-002')
assert validation['valid'] and not adjudication['critical_conflicts']
assert adjudication['status']=='reviewable-draft' and not adjudication['publishable']
assert publication['review_state']=='reviewable-draft' and not publication['canonical_publishable']
assert spec['publication']['adjudicationStatus']=='reviewable-draft'
assert not spec['publication']['publishableCanonical']
assert publication['providers']==['codex'] and publication['waived_providers']==['claude','grok']
assert spec['metaModel']['previousVersions']==[]
assert publication['synthesis_sha256']==digest(HERE/'synthesis.result.json')==spec['publication']['synthesisSha256']
assert publication['statistics']==spec['statistics']==validation['counts']
for field in ('model','sources','structure','functions','composition','coverage'):
    assert spec[field]==result[field],field
assert spec['serviceLayers']==result['service_layers']
assert publication['publication_holds']==adjudication['publication_holds']==spec['researchAdjudication']['publicationHolds']
for hold in adjudication['publication_holds']:
    assert html.escape(hold) in page.read_text(encoding='utf-8')
for filename,expected in read(HERE/'audit-freeze.json')['sha256'].items():
    assert digest(HERE/filename)==expected,filename
expected=(ROOT/'research/runs/wm-pol-017/check_sources.py').read_text(encoding='utf-8').replace('WM-POL-017','WM-EAR-002')
assert (HERE/'check_sources.py').read_text(encoding='utf-8')==expected
assert len(rows)==8 and all(row['live_status']=='unverified' for row in rows)
punctuation=''.join(chr(n) for n in (0x2010,0x2011,0x2012,0x2013,0x2014,0x2015,0x2018,0x2019,0x201c,0x201d,0xab,0xbb))
for folder in (HERE,PACKAGE):
    for path in folder.iterdir():
        if path.is_file() and path.suffix in ('.md','.json','.yaml','.html','.csv','.py'):
            content=path.read_text(encoding='utf-8')
            assert not any(c in content for c in punctuation),path.name
            if path.suffix=='.json':
                decoded=json.dumps(read(path),ensure_ascii=False)
                assert not any(c in decoded for c in punctuation),path.name

write(HERE/'local-package.validation.json',{'model_id':'WM-EAR-002','sequence':375,'checked_at':datetime.now(timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ'),'valid':True,'validation':validation,'critical_conflicts':0,'review_state':'reviewable-draft','canonical_publishable':False,'package':'publications/wm-ear-002-climate','checks':{'frozen_evidence_intact':True,'publication_matches_synthesis':True,'provider_waiver_preserved':True,'holds_preserved_in_spec_manifest_and_page':True,'agent_assurance_explicit':True,'legacy_predecessor_not_claimed':True,'source_checker_matches_example_except_model_id':True,'source_gate_open':True,'punctuation_check':True},'package_sha256':{name:digest(PACKAGE/name) for name in ('spec.yaml','publication.json','AGENTS.md','index.html')},'http_attempt_count':0,'http_200_count':0,'scope_note':'Only WM-EAR-002 run and package written by this task; no Git or remote actions; shared bookkeeping reserved for coordinator.'})
print(json.dumps({'valid':True,'critical_conflicts':0,'counts':validation['counts'],'package':str(PACKAGE)},indent=2))
