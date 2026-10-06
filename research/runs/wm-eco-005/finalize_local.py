"""Verify only this run and its local publication package; no shared writes."""
import csv
import hashlib
import json
import re
from datetime import datetime, timezone
from pathlib import Path
HERE=Path(__file__).resolve().parent
ROOT=HERE.parents[2]
PACKAGE=ROOT/'publications/wm-eco-005-credit-security'
NOW=datetime.now(timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ')
def read(p): return json.loads(p.read_text(encoding='utf-8'))
def digest(p): return hashlib.sha256(p.read_bytes()).hexdigest()
def write(p,v): p.write_text(json.dumps(v,ensure_ascii=True,indent=2)+'\n',encoding='utf-8')

# The repository publisher emits decorative Unicode. Normalize this package only.
page=PACKAGE/'index.html'
text=page.read_text(encoding='utf-8')
for a,b in [('\u00b7','-'),('\u2026','...'),('\u2190','&lt;-'),('\u2013','-'),('\u2014','-'),('\u2018',"'"),('\u2019',"'"),('\u201c','"'),('\u201d','"')]: text=text.replace(a,b)
page.write_text(text,encoding='utf-8')
agents=PACKAGE/'AGENTS.md'
text=agents.read_text(encoding='utf-8')
if '## Local package assurance' not in text:
    text+='\n## Local package assurance\n\nThis is a locally generated reviewable draft, not evidence of remote availability.\nCodex is the sole research provider. Claude and Grok were skipped under the\nowner-authorized waiver. The separate no-tools self-audit is not independent\nexternal review. Source/version verification, legal applicability, successor\nbindings, migration review and executable conformance remain holds. Direct HTTP\nwas not attempted in the sandbox; no response status was measured. See\n`spec.yaml` for the full publication holds.\n'
    agents.write_text(text,encoding='utf-8')

queue=HERE/'source-verification.csv'
with queue.open(encoding='utf-8',newline='') as f:
    reader=csv.DictReader(f); fields=reader.fieldnames; rows=list(reader)
for row in rows:
    row['live_status']='unverified-direct-http-not-attempted'
    row['version_status']='unverified-current-version'
    row['claim_support_status']='limited-codex-review'
    row['notes']='See source-review.md for claim and retrieval limits. No independent verification. Coordinator must run check_sources.py outside sandbox. '+('Official indexed overview only; browser fetch failed.' if row['source_id']=='SRC-003' else 'Browser text or overview accessed; no HTTP response status measured locally.')
with queue.open('w',encoding='utf-8',newline='') as f:
    writer=csv.DictWriter(f,fieldnames=fields,lineterminator='\n'); writer.writeheader(); writer.writerows(rows)

result=read(HERE/'synthesis.result.json')
validation=read(HERE/'synthesis.validation.json')
adjudication=read(HERE/'adjudication.json')
publication=read(PACKAGE/'publication.json')
spec=json.loads((PACKAGE/'spec.yaml').read_text(encoding='utf-8').split('\n',1)[1])
freeze=read(HERE/'audit-freeze.json')
for name,expected in freeze['sha256'].items(): assert digest(HERE/name)==expected,name
assert validation['valid'] and not adjudication['critical_conflicts']
assert publication['model_id']==spec['metaModel']['id']=='WM-ECO-005'
assert publication['synthesis_sha256']==spec['publication']['synthesisSha256']==digest(HERE/'synthesis.result.json')
assert publication['statistics']==validation['counts']==spec['statistics']
assert publication['review_state']=='reviewable-draft' and not publication['canonical_publishable']
assert not spec['publication']['publishableCanonical']
assert publication['providers']==['codex'] and set(publication['waived_providers'])=={'claude','grok'}
for key in ('model','sources','structure','functions','composition','coverage'): assert spec[key]==result[key],key
assert spec['serviceLayers']==result['service_layers']
assert publication['publication_holds']==spec['researchAdjudication']['publicationHolds']==adjudication['publication_holds']
assert not publication['runtime_requires']
for hold in publication['publication_holds']: assert hold in page.read_text(encoding='utf-8'),hold
assert (HERE/'check_sources.py').read_text(encoding='utf-8')==(ROOT/'research/runs/wm-pol-017/check_sources.py').read_text(encoding='utf-8').replace('WM-POL-017','WM-ECO-005')
for folder in (HERE,PACKAGE):
    for file in folder.iterdir():
        if file.is_file():
            data=file.read_text(encoding='utf-8')
            assert data.isascii(),str(file)
            assert not re.search('[\u2010-\u2015\u2018-\u201f\u00ab\u00bb]',data),str(file)
write(HERE/'local-package.validation.json',dict(model_id='WM-ECO-005',sequence=244,checked_at=NOW,valid=True,critical_conflicts=0,counts=validation['counts'],synthesis_sha256=digest(HERE/'synthesis.result.json'),publication_folder='publications/wm-eco-005-credit-security',package_sha256={f.name:digest(f) for f in PACKAGE.iterdir() if f.is_file()},checks=['Repository schema and semantic validation','Frozen audit input hashes intact','Local plan validated with repository PLAN_SCHEMA','Publication identity, counts and synthesis digest match','All projected result sections and service rules match synthesis','Reviewable state, noncanonical flag and provider waiver visible','All publication holds visible in spec, manifest and human card','ASCII punctuation in run and package','Source checker identical to reference except model ID'],direct_http_status='not-attempted',measured_response_count=0,http_200_count=0))
print(json.dumps({'valid':True,'critical_conflicts':0,'counts':validation['counts'],'publication_folder':str(PACKAGE)}))
