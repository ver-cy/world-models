"""Verify and finalize only WM-OBJ-023 research and its local package."""
import csv
import hashlib
import json
import re
from datetime import datetime, timezone
from pathlib import Path

HERE=Path(__file__).resolve().parent
ROOT=HERE.parents[2]
PACKAGE=ROOT/'publications/wm-obj-023-meter-measuring-instrument'
NOW=datetime.now(timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ')

def read(path): return json.loads(path.read_text(encoding='utf-8'))
def digest(path): return hashlib.sha256(path.read_bytes()).hexdigest()
def write(path,data): path.write_text(json.dumps(data,ensure_ascii=True,indent=2)+'\n',encoding='utf-8')

# Normalize only generated display punctuation. Frozen semantic inputs stay intact.
page=PACKAGE/'index.html'
content=page.read_text(encoding='utf-8')
for old,new in [('\u00b7','-'),('\u2026','...'),('\u2190','&lt;-'),('\u2013','-'),('\u2014','-'),('\u2018',"'"),('\u2019',"'"),('\u201c','"'),('\u201d','"')]:
    content=content.replace(old,new)
page.write_text(content,encoding='utf-8')
agents=PACKAGE/'AGENTS.md'
text=agents.read_text(encoding='utf-8')
if '## Local package assurance' not in text:
    text+='\n## Local package assurance\n\nThis package was generated locally as a noncanonical reviewable draft. Codex\nis the sole active provider; Claude and Grok were skipped under the owner\nwaiver. The separate frozen no-tools self-audit is not independent review.\n\nHolds: independent external review; direct source and version verification;\njurisdiction and use-profile review; executable schemas, bindings and\nconformance. No direct HTTP checks were attempted under the owner-stated\nsandbox restriction. Eight documents supplied parsed browser content; zero\nHTTP 200 responses were directly measured. The coordinator checker is pending.\nSee spec.yaml for full publication holds. Local generation establishes no\nremote availability.\n\n## Instance bootstrap bindings\n\n- Name: Meter / Measuring Instrument\n- Type: Physical instrument entity; reviewable draft\n- Specification URL: https://ver.cy/models/wm-obj-023-meter-measuring-instrument/spec.yaml\n- Storage type URL: Unbound; adopting Dimension must supply an authorized binding\n- Interface URL: Unbound; adopting Dimension must supply an authorized binding\n- Processes URL: Unbound; adopting Dimension must supply an authorized binding\n\nThe generated catalogue links above are descriptive publication targets. They\ndo not establish a live storage, interface or process binding for any instance.\n'
    agents.write_text(text,encoding='utf-8')

queue=HERE/'source-verification.csv'
with queue.open(encoding='utf-8',newline='') as f:
    reader=csv.DictReader(f); fields=reader.fieldnames; rows=list(reader)
for row in rows:
    row['notes']='Parsed browser document available; selected sections reviewed by Codex only, see source-review.md. Direct HTTP not attempted under owner-stated sandbox restriction; coordinator must run check_sources.py. Independent claim, version and applicability review remains open.'
with queue.open('w',encoding='utf-8',newline='') as f:
    writer=csv.DictWriter(f,fieldnames=fields,lineterminator='\n');writer.writeheader();writer.writerows(rows)

result=read(HERE/'synthesis.result.json')
validation=read(HERE/'synthesis.validation.json')
adjudication=read(HERE/'adjudication.json')
manifest=read(PACKAGE/'publication.json')
spec=json.loads((PACKAGE/'spec.yaml').read_text(encoding='utf-8').split('\n',1)[1])
freeze=read(HERE/'audit-freeze.json')
for name,expected in freeze['sha256'].items():
    assert digest(HERE/name)==expected, name
assert validation['valid'] and not adjudication['critical_conflicts']
assert manifest['model_id']==spec['metaModel']['id']=='WM-OBJ-023'
assert manifest['synthesis_sha256']==spec['publication']['synthesisSha256']==digest(HERE/'synthesis.result.json')
assert manifest['review_state']=='reviewable-draft' and not manifest['canonical_publishable']
assert manifest['providers']==['codex'] and set(manifest['waived_providers'])=={'claude','grok'}
assert manifest['statistics']==validation['counts']==spec['statistics']
for source_key,target_key in [('structure','structure'),('functions','functions'),('composition','composition'),('service_layers','serviceLayers'),('sources','sources')]:
    assert result[source_key]==spec[target_key], source_key
assert manifest['publication_holds']==spec['researchAdjudication']['publicationHolds']
assert all(hold in page.read_text(encoding='utf-8') for hold in manifest['publication_holds'])
assert (HERE/'check_sources.py').read_bytes()==(ROOT/'research/runs/wm-pol-017/check_sources.py').read_bytes().replace(b'WM-POL-017',b'WM-OBJ-023')
questions=[]; data_ids=set()
for b in result['structure']['bundles']:
    for layer in b['layers']:
        for finding in layer['findings']:
            questions+=finding['questions']
            data_ids.update(d['id'] for d in finding['data_elements'])
assert all(ref in data_ids for q in questions for ref in q['answer_data'])
for file in PACKAGE.iterdir():
    body=file.read_text(encoding='utf-8')
    assert body.isascii(), file
    assert not re.search('[\u2010-\u2015\u2018-\u201f\u00ab\u00bb]',body), file
report={'model_id':'WM-OBJ-023','checked_at':NOW,'valid':True,'critical_conflicts':0,'counts':validation['counts'],'candidate_data_elements':len(data_ids),'publication_folder':str(PACKAGE.relative_to(ROOT)).replace('\\','/'),'review_state':'reviewable-draft','canonical_publishable':False,'synthesis_sha256':digest(HERE/'synthesis.result.json'),'package_files':{f.name:digest(f) for f in PACKAGE.iterdir()},'checks':['Repository schema and semantic validation','Frozen local audit inputs and plan manifest','Publication identity, counts, digest and semantic projections','Visible waiver, noncanonical state and holds in package','All question answer references resolve','Example checker identical except model ID','Package ASCII punctuation'],'direct_http_attempted_count':0,'measured_http_200_count':0,'source_verification_status':'pending coordinator and independent review'}
write(HERE/'local-package.validation.json',report)
print(json.dumps(report,indent=2))
