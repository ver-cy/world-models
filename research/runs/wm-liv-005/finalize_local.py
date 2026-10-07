"""Normalize and verify only the WM-LIV-005 local publication package."""
import csv
import hashlib
import json
import re
from datetime import datetime, timezone
from pathlib import Path

HERE=Path(__file__).resolve().parent
ROOT=HERE.parents[2]
PACKAGE=ROOT/'publications/wm-liv-005-wildlife'
def read(path): return json.loads(path.read_text(encoding='utf-8'))
def digest(path): return hashlib.sha256(path.read_bytes()).hexdigest()

page=PACKAGE/'index.html'
content=page.read_text(encoding='utf-8')
for old,new in [('\u00b7','-'),('\u2026','...'),('\u2190','&lt;-'),('\u2013','-'),('\u2014','-'),('\u2018',"'"),('\u2019',"'"),('\u201c','"'),('\u201d','"')]:
    content=content.replace(old,new)
page.write_text(content,encoding='utf-8')

agents=PACKAGE/'AGENTS.md'
content=agents.read_text(encoding='utf-8')
if '## Local package assurance' not in content:
    content+='\n## Local package assurance\n\nThis package was generated locally as a noncanonical reviewable draft. Local\npublication metadata does not establish remote availability. Codex is the sole\nactive provider; Claude and Grok were skipped under the owner waiver. The\nseparate no-tools local self-audit is not independent external review.\n\nHolds remain for independent review, source and version verification, qualified\njurisdiction profiles and executable conformance. Six sources were readable for\nselected browser review; two had indexed-only evidence. Direct HTTP checks were\nnot attempted under the known sandbox restriction: zero attempts and zero\nmeasured HTTP 200 responses. The coordinator can run the research checker\noutside the sandbox. See spec.yaml for the complete holds and source limits.\n'
    agents.write_text(content,encoding='utf-8')

queue=HERE/'source-verification.csv'
with queue.open(encoding='utf-8',newline='') as f:
    reader=csv.DictReader(f); fields=reader.fieldnames; rows=list(reader)
for row in rows:
    row['notes']='Direct HTTP unmeasured: zero attempts under owner-described sandbox block. Coordinator checker pending. '+('Indexed evidence only; full retrieval failed. No current legal or assessment-status claim.' if row['source_id'] in ('SRC-005','SRC-006') else 'Selected browser content reviewed by Codex; full claim/version verification and independent review remain pending.')
with queue.open('w',encoding='utf-8',newline='') as f:
    writer=csv.DictWriter(f,fieldnames=fields,lineterminator='\n');writer.writeheader();writer.writerows(rows)

result=read(HERE/'synthesis.result.json')
validation=read(HERE/'synthesis.validation.json')
adjudication=read(HERE/'adjudication.json')
manifest=read(PACKAGE/'publication.json')
spec=json.loads((PACKAGE/'spec.yaml').read_text(encoding='utf-8').split('\n',1)[1])
sha=digest(HERE/'synthesis.result.json')
assert validation['valid'] and not adjudication['critical_conflicts']
assert manifest['model_id']=='WM-LIV-005' and manifest['slug']=='wm-liv-005-wildlife'
assert manifest['synthesis_sha256']==spec['publication']['synthesisSha256']==sha
assert manifest['review_state']=='reviewable-draft' and not manifest['canonical_publishable']
assert manifest['providers']==['codex'] and set(manifest['waived_providers'])=={'claude','grok'}
assert manifest['statistics']==validation['counts']
assert spec['structure']==result['structure'] and spec['serviceLayers']==result['service_layers']
assert spec['functions']==result['functions'] and spec['composition']==result['composition']
for hold in manifest['publication_holds']:
    assert hold in spec['researchAdjudication']['publicationHolds']
for name,expected in read(HERE/'audit-freeze.json')['sha256'].items():
    assert digest(HERE/name)==expected, name
assert (HERE/'check_sources.py').read_text(encoding='utf-8')==(ROOT/'research/runs/wm-pol-017/check_sources.py').read_text(encoding='utf-8').replace('WM-POL-017','WM-LIV-005')
for folder in (HERE,PACKAGE):
    for file in folder.iterdir():
        if not file.is_file(): continue
        text=file.read_text(encoding='utf-8')
        if file.suffix=='.json': text=json.dumps(json.loads(text),ensure_ascii=False)
        assert not re.search('[\u2010-\u2015\u2018-\u201f\u00ab\u00bb]',text),file
for file in PACKAGE.iterdir():
    assert file.read_text(encoding='utf-8').isascii(),file
report=dict(model_id='WM-LIV-005',checked_at=datetime.now(timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ'),valid=True,critical_conflicts=0,counts=validation['counts'],synthesis_sha256=sha,package_files={f.name:digest(f) for f in PACKAGE.iterdir() if f.is_file()},checks=['Repository schema and semantic validation passed','Local adjudication PLAN_SCHEMA validated and frozen evidence hashes preserved','Publication model identity, provider contract, counts and synthesis digest match','Structure, functions, composition and service layers equal synthesis','Noncanonical review state and source/review holds visible','Plain punctuation checked in run and package; generated package ASCII','HTTP checker matches WM-POL-017 except model ID'],http_attempt_count=0,http_200_count=0,http_limitation='No direct requests attempted under owner-described sandbox restriction; coordinator checks pending.')
(HERE/'local-package.validation.json').write_text(json.dumps(report,indent=2)+'\n',encoding='utf-8')
print(json.dumps(report,indent=2))
