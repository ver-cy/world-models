"""Verify and finish only the authorized model run and publication folders."""
import csv
import hashlib
import json
import re
import sys
from datetime import datetime, timezone
from pathlib import Path

HERE=Path(__file__).resolve().parent
ROOT=HERE.parents[2]
PACKAGE=ROOT/'publications/wm-per-005-population-group'
sys.path.insert(0,str(ROOT/'tools'))
from validate_model_research import validate

def read(path):
    return json.loads(path.read_text(encoding='utf-8'))

def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()

assert HERE.resolve()==(ROOT/'research/runs/wm-per-005').resolve()
assert PACKAGE.resolve().parent==(ROOT/'publications').resolve()
for path in PACKAGE.iterdir():
    if path.is_file():
        text=path.read_text(encoding='utf-8')
        for old,new in [('\u00b7','-'),('\u2190','<-'),('\u2026','...'),('\u2013','-'),('\u2014','-'),('\u2018',"'"),('\u2019',"'"),('\u201c','"'),('\u201d','"')]:
            text=text.replace(old,new)
        path.write_text(text,encoding='utf-8')

agents=PACKAGE/'AGENTS.md'
text=agents.read_text(encoding='utf-8')
if '## Local package assurance' not in text:
    text+='\n## Local package assurance\n\nThis is a locally generated reviewable draft, not a canonical release or an\noperational implementation. Remote availability has not been checked. Claude\nand Grok were skipped under the owner-authorized single-provider waiver. The\nseparate frozen local no-tools self-audit is not independent external review.\n\nIndependent review, direct source/version verification, qualified operational\nprofiles and executable conformance remain holds. Eight primary browser\ndocuments were accessed for selected claims; no direct HTTP requests were\nattempted in the sandbox and no direct response statuses were measured. See\n`spec.yaml` for all holds. Historical record preservation remains subject to\napplicable retention, lawful erasure and minimal-tombstone rules.\n'
    agents.write_text(text,encoding='utf-8')

queue=HERE/'source-verification.csv'
with queue.open(encoding='utf-8',newline='') as f:
    reader=csv.DictReader(f);fields=reader.fieldnames;rows=list(reader)
for row in rows:
    row['notes']='Selected primary browser passages reviewed by Codex; see source-review.md. Direct HTTP not attempted under sandbox restriction; status and digest unmeasured. Independent claim support, current version, license and applicability checks remain open.'
with queue.open('w',encoding='utf-8',newline='') as f:
    writer=csv.DictWriter(f,fieldnames=fields,lineterminator='\n');writer.writeheader();writer.writerows(rows)

result=read(HERE/'synthesis.result.json')
validation=validate(result,'WM-PER-005')
assert validation==read(HERE/'synthesis.validation.json')
adjudication=read(HERE/'adjudication.json')
manifest=read(PACKAGE/'publication.json')
spec=json.loads((PACKAGE/'spec.yaml').read_text(encoding='utf-8').split('\n',1)[1])
assert validation['valid'] and not adjudication['critical_conflicts']
assert manifest['model_id']=='WM-PER-005'
assert manifest['review_state']=='reviewable-draft' and not manifest['canonical_publishable']
assert manifest['synthesis_sha256']==spec['publication']['synthesisSha256']==digest(HERE/'synthesis.result.json')
assert manifest['statistics']==validation['counts']==spec['statistics']
assert spec['structure']==result['structure'] and spec['serviceLayers']==result['service_layers']
assert manifest['providers']==['codex'] and manifest['waived_providers']==['claude','grok']
assert manifest['publication_holds']==spec['researchAdjudication']['publicationHolds']==adjudication['publication_holds']
for hold in manifest['publication_holds']:
    import html
    assert html.escape(hold) in (PACKAGE/'index.html').read_text(encoding='utf-8')
freeze=read(HERE/'audit-freeze.json')
for name,expected in freeze['sha256'].items():
    assert digest(HERE/name)==expected
assert (HERE/'check_sources.py').read_text(encoding='utf-8')==(ROOT/'research/runs/wm-pol-017/check_sources.py').read_text(encoding='utf-8').replace('WM-POL-017','WM-PER-005')
for folder in [HERE,PACKAGE]:
    for path in folder.iterdir():
        if path.is_file():
            text=path.read_text(encoding='utf-8')
            assert not re.search('[\u2010-\u2015\u2018-\u201f\u00ab\u00bb]',text),path
            assert text.isascii(),path

report=dict(model_id='WM-PER-005',checked_at=datetime.now(timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ'),valid=True,critical_conflicts=0,counts=validation['counts'],synthesis_sha256=digest(HERE/'synthesis.result.json'),package_files={p.name:digest(p) for p in PACKAGE.iterdir() if p.is_file()},checks=['Repository schema and semantic validation','Frozen evidence and audit digests intact','Publication identity, count and digest consistency','Projected structure and service rules equal synthesis','Visible provider waiver and all holds in specification, manifest and human page','ASCII punctuation in model-owned artifacts','Coordinator HTTP checker equals reference except model ID'],http_200_count=0,measured_direct_response_count=0,http_limitation='No direct request attempted under the owner-declared sandbox restriction; browser source review is separate.')
(HERE/'local-package.validation.json').write_text(json.dumps(report,indent=2)+'\n',encoding='utf-8')
print(json.dumps(report,indent=2))
