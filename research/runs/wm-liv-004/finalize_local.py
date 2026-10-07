"""Finalize and verify only the WM-LIV-004 run and local publication package."""
import csv
import hashlib
import json
import sys
from datetime import datetime, timezone
from pathlib import Path
HERE=Path(__file__).resolve().parent
ROOT=HERE.parents[2]
PACKAGE=ROOT/'publications/wm-liv-004-vegetation-cover'
sys.path.insert(0,str(ROOT/'tools'))
from validate_model_research import validate
from publish_model_research import load_json_projection
def read(path): return json.loads(path.read_text(encoding='utf-8'))
def digest(path): return hashlib.sha256(path.read_bytes()).hexdigest()
def write(path,value): path.write_text(json.dumps(value,ensure_ascii=True,indent=2)+'\n',encoding='utf-8')

# The repository publisher uses ornamental punctuation. Normalize only the
# generated presentation; frozen research evidence remains byte-identical.
page=PACKAGE/'index.html'
text=page.read_text(encoding='utf-8')
for old,new in [(chr(0xb7),'-'),(chr(0x2026),'...'),(chr(0x2190),'&lt;-'),(chr(0x2013),'-'),(chr(0x2014),'-'),(chr(0x2018),"'"),(chr(0x2019),"'"),(chr(0x201c),'"'),(chr(0x201d),'"'),(chr(0xab),'"'),(chr(0xbb),'"')]:
    text=text.replace(old,new)
page.write_text(text,encoding='utf-8')
agents=PACKAGE/'AGENTS.md'
text=agents.read_text(encoding='utf-8')
if '## Local package assurance' not in text:
    text+='''
## Local package assurance

This is a local, noncanonical reviewable draft. Codex was the sole active
provider; Claude and Grok were skipped under the owner-authorized waiver.
The separate frozen no-tools self-audit is not independent external review.
Independent review, source and version checks, specialist ecological profiles
and executable conformance remain holds. See spec.yaml for their full text.
Direct HTTP checks were not attempted in the blocked sandbox; no direct
responses were measured. Browser evidence is documented in the research run.
Local package generation does not establish remote availability.

The cover unit is distinct from its observations and from a collection of units.
Preserve metric, support, method, time, missingness and uncertainty. Interpret
history preservation subject to authorized payload disposition and minimal
retained tombstones under the adopting retention policy. No scientific accuracy,
ecological condition, legal authority or operational conformance is certified.
'''
    agents.write_text(text,encoding='utf-8')

queue=HERE/'source-verification.csv'
with queue.open(encoding='utf-8',newline='') as handle:
    reader=csv.DictReader(handle); fields=reader.fieldnames; rows=list(reader)
for row in rows:
    row['live_status']='unverified'
    row['version_status']='unverified'
    row['claim_support_status']='partial-codex-review'
    row['notes']='No direct HTTP attempted under sandbox constraint. Coordinator checker pending. See source-review.md. '+(
        'Official indexed excerpt only; full browser PDF retrieval failed.' if row['source_id']=='SRC-004' else
        'Publication landing-page abstract only; full article and dataset not reviewed.' if row['source_id']=='SRC-008' else
        'Browser PDF identifies I1.20, 2026-07-16; indexed excerpt was older. Mutable URL needs byte pin.' if row['source_id']=='SRC-003' else
        'Selected browser document sections reviewed; current applicability, licenses and version pin remain open.')
with queue.open('w',encoding='utf-8',newline='') as handle:
    writer=csv.DictWriter(handle,fieldnames=fields,lineterminator='\n'); writer.writeheader();writer.writerows(rows)

result=read(HERE/'synthesis.result.json')
adjudication=read(HERE/'adjudication.json')
publication=read(PACKAGE/'publication.json')
spec=load_json_projection(PACKAGE/'spec.yaml')
validation=validate(result,'WM-LIV-004')
assert validation['valid'] and not adjudication['critical_conflicts']
assert publication['review_state']=='reviewable-draft' and not publication['canonical_publishable']
assert publication['providers']==['codex'] and set(publication['waived_providers'])=={'claude','grok'}
assert publication['statistics']==validation['counts']==spec['statistics']
assert publication['synthesis_sha256']==digest(HERE/'synthesis.result.json')==spec['publication']['synthesisSha256']
assert publication['publication_holds']==spec['researchAdjudication']['publicationHolds']==adjudication['publication_holds']
for key in ['model','sources','structure','functions','composition','coverage']:
    assert spec[key]==result[key],key
assert spec['serviceLayers']==result['service_layers']
assert spec['metaModel']['previousVersions']==[{'version':'0.2.0-legacy','url':'https://ver.cy/models/world-p6-flora-and-vegetation/'}]
assert all(hold in page.read_text(encoding='utf-8') for hold in publication['publication_holds'])
freeze=read(HERE/'audit-freeze.json')
assert all(digest(HERE/name)==value for name,value in freeze['sha256'].items())
manifest=read(HERE/'adjudication-run.manifest.json')
assert manifest['output_sha256']==digest(HERE/'synthesis-plan.json')
assert manifest['audit_memo_sha256']==digest(HERE/'no-tools-audit.md')
assert (HERE/'check_sources.py').read_text(encoding='utf-8')==(ROOT/'research/runs/wm-pol-017/check_sources.py').read_text(encoding='utf-8').replace('WM-POL-017','WM-LIV-004')
punctuation={chr(n) for n in [0x2013,0x2014,0x2018,0x2019,0x201c,0x201d,0xab,0xbb]}
for directory in (HERE,PACKAGE):
    for path in directory.iterdir():
        if path.is_file() and path.suffix in ('.json','.yaml','.md','.html','.csv','.py'):
            text=path.read_text(encoding='utf-8')
            assert not any(char in text for char in punctuation),str(path)
            if path.suffix=='.json':
                decoded=json.dumps(json.loads(text),ensure_ascii=False)
                assert not any(char in decoded for char in punctuation),str(path)
report=dict(model_id='WM-LIV-004',sequence=385,checked_at=datetime.now(timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ'),
    valid=True,critical_conflicts=0,review_state='reviewable-draft',canonical=False,counts=validation['counts'],
    checks=['Research schema and semantic validator','Publication counts and synthesis digest','Full model, sources, structure, functions, composition, service and coverage projection parity','Holds present in manifest, spec and human page','Provider waiver and local assurance visible','Frozen audit input, memo and plan integrity','Legacy previous-version reference','Checker equals reference except model ID','Plain punctuation check'],
    files={name:digest(PACKAGE/name) for name in ['spec.yaml','publication.json','AGENTS.md','index.html']},
    limits=['No direct HTTP responses measured','No external independent review','No operational or scientific conformance tests','No remote publication availability claimed'])
write(HERE/'local-package.validation.json',report)
print(json.dumps(report,indent=2))
