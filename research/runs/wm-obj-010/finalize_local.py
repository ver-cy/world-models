"""Verify and finish only the permitted model run and publication folder."""
import csv
import hashlib
import json
import re
from datetime import datetime, timezone
from pathlib import Path

HERE=Path(__file__).resolve().parent
ROOT=HERE.parents[2]
PACKAGE=ROOT/'publications/wm-obj-010-textile-apparel-ppe'
def read(path): return json.loads(path.read_text(encoding='utf-8'))
def digest(path): return hashlib.sha256(path.read_bytes()).hexdigest()
def write(path,obj): path.write_text(json.dumps(obj,ensure_ascii=True,indent=2)+'\n',encoding='utf-8')
validation=read(HERE/'synthesis.validation.json')
adjudication=read(HERE/'adjudication.json')
result=read(HERE/'synthesis.result.json')
manifest=read(PACKAGE/'publication.json')
spec=json.loads((PACKAGE/'spec.yaml').read_text(encoding='utf-8').split('\n',1)[1])
assert validation['valid'] and not adjudication['critical_conflicts']
assert manifest['synthesis_sha256']==spec['publication']['synthesisSha256']==digest(HERE/'synthesis.result.json')
assert manifest['review_state']=='reviewable-draft' and not manifest['canonical_publishable']
assert manifest['statistics']==validation['counts']
assert spec['structure']==result['structure'] and spec['serviceLayers']==result['service_layers']
assert all(h in spec['researchAdjudication']['publicationHolds'] for h in manifest['publication_holds'])
for name,sha in read(HERE/'audit-freeze.json')['sha256'].items():
    assert digest(HERE/name)==sha

# The repository publisher includes decorative punctuation. Normalize this model's display only.
page=PACKAGE/'index.html'
content=page.read_text(encoding='utf-8')
for old,new in [('\u00b7','-'),('\u2026','...'),('\u2190','&lt;-'),('\u2013','-'),('\u2014','-'),('\u2018',"'"),('\u2019',"'"),('\u201c','"'),('\u201d','"')]:
    content=content.replace(old,new)
page.write_text(content,encoding='utf-8')
agents=PACKAGE/'AGENTS.md'
content=agents.read_text(encoding='utf-8')
content+='\n## Local package assurance\n\nGenerated locally as a noncanonical reviewable draft. Remote availability is not established by this package. Codex was the sole active provider. Claude and Grok were skipped with zero attempts under the owner-authorized waiver. The separate local no-tools self-audit is not independent external review.\n\n'
content+='\n'.join('- '+h for h in manifest['publication_holds'])+'\n\nThe adopting owner package must provide Name, Type, Specification URL, Storage type URL, Interface URL and Processes URL. Storage and interface bindings remain adoption choices. The model retention and lawful erasure rules govern personal payloads; revision history does not authorize indefinite retention.\n'
agents.write_text(content,encoding='utf-8')

queue=HERE/'source-verification.csv'
with queue.open(encoding='utf-8',newline='') as f:
    reader=csv.DictReader(f); fields=reader.fieldnames; rows=list(reader)
for row in rows:
    row['live_status']='unverified'
    row['version_status']='partial-review'
    row['claim_support_status']='selected-passages-reviewed-by-codex'
    row['notes']='Direct HTTP not attempted; no status measured. Selected official browser/indexed evidence only. See source-review.md for source-specific limits; coordinator checker pending.'
with queue.open('w',encoding='utf-8',newline='') as f:
    writer=csv.DictWriter(f,fieldnames=fields,lineterminator='\n'); writer.writeheader(); writer.writerows(rows)

for path in PACKAGE.iterdir():
    content=path.read_text(encoding='utf-8')
    assert content.isascii(),path
    assert not re.search('[\u2010-\u2015\u2018-\u201f\u00ab\u00bb]',content),path
    assert 'reviewable-draft' in content,path
    assert all(token in content.casefold() for token in ['codex','claude','grok']),path
checker=(ROOT/'research/runs/wm-pol-017/check_sources.py').read_text(encoding='utf-8').replace('WM-POL-017','WM-OBJ-010')
assert (HERE/'check_sources.py').read_text(encoding='utf-8')==checker
write(HERE/'local-package.validation.json',dict(model_id='WM-OBJ-010',checked_at=datetime.now(timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ'),valid=True,critical_conflicts=0,counts=validation['counts'],synthesis_sha256=digest(HERE/'synthesis.result.json'),package_files={p.name:digest(p) for p in PACKAGE.iterdir()},checks=['Repository schema and semantic validation','Frozen audit evidence unchanged','Repository adjudication PLAN_SCHEMA','Package identity, counts and synthesis digest','Structure and services equal synthesis','Visible provider waiver and publication holds','Package ASCII punctuation','Coordinator checker matches example except model identifier'],http_attempted_count=0,measured_http_status_count=0))
print(json.dumps(dict(valid=True,critical_conflicts=0,counts=validation['counts'],publication_folder=str(PACKAGE))))
