"""Verify and finish only WM-ACT-017 local artifacts; no shared bookkeeping."""
import csv
import hashlib
import json
import re
from datetime import datetime, timezone
from pathlib import Path
HERE=Path(__file__).resolve().parent
ROOT=HERE.parents[2]
PACKAGE=ROOT/'publications/wm-act-017-situation'
def read(path):
    return json.loads(path.read_text(encoding='utf-8'))
def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()
def write(name,value):
    (HERE/name).write_text(json.dumps(value,ensure_ascii=True,indent=2)+'\n',encoding='utf-8')

# Normalize generated display punctuation only; audited research bytes stay frozen.
page=PACKAGE/'index.html'
text=page.read_text(encoding='utf-8')
for old,new in [('\u00b7','-'),('\u2026','...'),('\u2190','&lt;-'),('\u2013','-'),('\u2014','-'),('\u2018',"'"),('\u2019',"'"),('\u201c','"'),('\u201d','"')]:
    text=text.replace(old,new)
page.write_text(text,encoding='utf-8')
agents=PACKAGE/'AGENTS.md'
text=agents.read_text(encoding='utf-8')
if '## Local package assurance' not in text:
    text+='\n## Local package assurance\n\nThis package was generated locally as a noncanonical reviewable draft. Codex\nis the sole active provider. Claude and Grok were skipped under the owner waiver;\nthe separate local no-tools audit is self-review, not independent external review.\n\nIndependent review, live source/version verification, adopting profiles and\nexecutable conformance remain open. Seven sources had selected browser content\nreviewed. Direct HTTP was not attempted under the reported sandbox restriction;\nzero HTTP 200 responses were measured. Read the full holds in spec.yaml. Local\npackage generation establishes no remote availability.\n'
    agents.write_text(text,encoding='utf-8')

queue=HERE/'source-verification.csv'
with queue.open(encoding='utf-8',newline='') as h:
    reader=csv.DictReader(h); fields=reader.fieldnames; rows=list(reader)
for row in rows:
    row['notes']='Selected browser text reviewed by Codex; see source-review.md. Direct HTTP not attempted under owner-reported sandbox restriction; status unmeasured. Version currency, errata and independent claim review remain open.'
with queue.open('w',encoding='utf-8',newline='') as h:
    writer=csv.DictWriter(h,fieldnames=fields,lineterminator='\n'); writer.writeheader(); writer.writerows(rows)

validation=read(HERE/'synthesis.validation.json')
result=read(HERE/'synthesis.result.json')
adjudication=read(HERE/'adjudication.json')
manifest=read(PACKAGE/'publication.json')
spec=json.loads((PACKAGE/'spec.yaml').read_text(encoding='utf-8').split('\n',1)[1])
freeze=read(HERE/'audit-freeze.json')
for name,expected in freeze['sha256'].items():
    assert digest(HERE/name)==expected, name
assert validation['valid'] and not adjudication['critical_conflicts']
assert manifest['model_id']=='WM-ACT-017' and manifest['slug']=='wm-act-017-situation'
assert manifest['review_state']=='reviewable-draft' and not manifest['canonical_publishable']
assert manifest['providers']==['codex'] and manifest['waived_providers']==['claude','grok']
assert manifest['synthesis_sha256']==spec['publication']['synthesisSha256']==digest(HERE/'synthesis.result.json')
assert manifest['statistics']==validation['counts']
assert spec['structure']==result['structure'] and spec['serviceLayers']==result['service_layers']
assert spec['functions']==result['functions'] and spec['composition']==result['composition']
assert spec['researchAdjudication']['publicationHolds']==manifest['publication_holds']
assert len(rows)==7 and all(row['live_status']=='unverified' for row in rows)
assert (HERE/'check_sources.py').read_text(encoding='utf-8')==(ROOT/'research/runs/wm-pol-017/check_sources.py').read_text(encoding='utf-8').replace('WM-POL-017','WM-ACT-017')
for file in PACKAGE.iterdir():
    text=file.read_text(encoding='utf-8')
    assert not re.search('[\u2010-\u2015\u2018-\u201f\u00ab\u00bb]',text), file
    assert text.isascii(), file
report=dict(model_id='WM-ACT-017',checked_at=datetime.now(timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ'),valid=True,critical_conflicts=0,counts=validation['counts'],review_state='reviewable-draft',synthesis_sha256=digest(HERE/'synthesis.result.json'),package_files={f.name:digest(f) for f in PACKAGE.iterdir()},checks=['Repository schema and semantic validation','Frozen audit evidence and plan schema','Publication identity, digest and statistics','Structure, functions, composition and services equal synthesis','Single-provider waiver and visible holds','ASCII publication punctuation check','Coordinator source checker matches reference except model ID'],direct_http_attempts=0,http_200_count=0,source_gate='Unverified; selected browser content reviewed separately')
write('local-package.validation.json',report)
print(json.dumps(dict(valid=True,critical_conflicts=0,counts=validation['counts'],publication_folder=str(PACKAGE)),indent=2))
