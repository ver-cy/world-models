"""Verify and finalize only this model run and generated publication package."""
import csv
import hashlib
import json
import re
from datetime import datetime, timezone
from pathlib import Path

HERE=Path(__file__).resolve().parent
ROOT=HERE.parents[2]
PACKAGE=ROOT/'publications/wm-flw-002-water-supply'
def read(path):
    return json.loads(path.read_text(encoding='utf-8'))
def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()

page=PACKAGE/'index.html'
content=page.read_text(encoding='utf-8')
for old,new in [('\u00b7','-'),('\u2026','...'),('\u2190','&lt;-'),('\u2013','-'),('\u2014','-'),('\u2018',"'"),('\u2019',"'"),('\u201c','"'),('\u201d','"')]:
    content=content.replace(old,new)
page.write_text(content,encoding='utf-8')
agents=PACKAGE/'AGENTS.md'
content=agents.read_text(encoding='utf-8')
if '## Local package assurance' not in content:
    content+='\n## Local package assurance\n\nThis is a locally generated, noncanonical reviewable draft. Codex is the sole\nactive provider; Claude and Grok were skipped under the owner waiver. The\nseparate no-tools self-audit is not independent external review. Source/version,\nregional water-domain review and executable conformance holds remain visible in\n`spec.yaml` and `publication.json`. Direct HTTP checks were not attempted under\nthe sandbox restriction; the coordinator checker is in the research run folder.\nGenerated publication status describes this local package and does not establish\nremote availability. Instance bindings and local policy URLs remain to be supplied.\n'
    agents.write_text(content,encoding='utf-8')
queue=HERE/'source-verification.csv'
with queue.open(encoding='utf-8',newline='') as h:
    reader=csv.DictReader(h); fields=reader.fieldnames; rows=list(reader)
for row in rows:
    row['notes']='Selected browser content reviewed by Codex only; see source-review.md. Direct HTTP not attempted under sandbox instruction; coordinator checker prepared. Current edition, applicability and full-document claim support remain open.'
with queue.open('w',encoding='utf-8',newline='') as h:
    writer=csv.DictWriter(h,fieldnames=fields,lineterminator='\n');writer.writeheader();writer.writerows(rows)

result=read(HERE/'synthesis.result.json')
validation=read(HERE/'synthesis.validation.json')
adjudication=read(HERE/'adjudication.json')
manifest=read(PACKAGE/'publication.json')
spec=json.loads((PACKAGE/'spec.yaml').read_text(encoding='utf-8').split('\n',1)[1])
freeze=read(HERE/'audit-freeze.json')
for name,expected in freeze['sha256'].items():
    assert digest(HERE/name)==expected, name
assert validation['valid'] and not adjudication['critical_conflicts']
assert manifest['model_id']=='WM-FLW-002' and manifest['slug']=='wm-flw-002-water-supply'
assert manifest['review_state']=='reviewable-draft' and not manifest['canonical_publishable']
assert manifest['synthesis_sha256']==spec['publication']['synthesisSha256']==digest(HERE/'synthesis.result.json')
assert manifest['statistics']==validation['counts']
assert spec['structure']==result['structure'] and spec['serviceLayers']==result['service_layers']
assert all(h in spec['researchAdjudication']['publicationHolds'] for h in manifest['publication_holds'])
assert manifest['providers']==['codex'] and manifest['waived_providers']==['claude','grok']
for file in PACKAGE.iterdir():
    content=file.read_text(encoding='utf-8')
    assert content.isascii(), 'Non-ASCII package content: '+str(file)
    assert not re.search('[\u2010-\u2015\u2018-\u201f\u00ab\u00bb]',content),file
for file in HERE.iterdir():
    if file.is_file():
        assert not re.search('[\u2010-\u2015\u2018-\u201f\u00ab\u00bb]',file.read_text(encoding='utf-8')),file
assert (HERE/'check_sources.py').read_text(encoding='utf-8')==(ROOT/'research/runs/wm-pol-017/check_sources.py').read_text(encoding='utf-8').replace('WM-POL-017','WM-FLW-002')
report=dict(model_id='WM-FLW-002',checked_at=datetime.now(timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ'),valid=True,critical_conflicts=0,counts=validation['counts'],synthesis_sha256=digest(HERE/'synthesis.result.json'),package_files={f.name:digest(f) for f in PACKAGE.iterdir()},checks=['Repository schema and semantic validation','Frozen evidence hashes unchanged','Publication identity and synthesis hash','Projected structure and service rules match synthesis','Reviewable state, waiver and visible holds','ASCII package and plain punctuation','Coordinator checker matches example except model ID'],direct_http_attempted_count=0,http_200_count=0,http_limitation='Direct requests not attempted because owner reports sandbox block. Browser evidence is separate.')
(HERE/'local-package.validation.json').write_text(json.dumps(report,indent=2)+'\n',encoding='utf-8')
print(json.dumps({'valid':True,'critical_conflicts':0,'counts':validation['counts'],'package':str(PACKAGE)},indent=2))
