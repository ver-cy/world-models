"""Verify and finalize only the WM-ECO-003 run and its local package."""
import csv
import hashlib
import html
import json
import re
import sys
from datetime import datetime, timezone
from pathlib import Path
HERE=Path(__file__).resolve().parent
ROOT=HERE.parents[2]
PACKAGE=ROOT/'publications/wm-eco-003-insurance'
sys.path.insert(0,str(ROOT/'tools'))
from validate_model_research import validate
def read(path):
    text=path.read_text(encoding='utf-8')
    if text.startswith('#'):
        text=text.split('\n',1)[1]
    return json.loads(text)
def write(path,value):
    path.write_text(json.dumps(value,ensure_ascii=True,indent=2)+'\n',encoding='utf-8')
def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()
page=PACKAGE/'index.html'
text=page.read_text(encoding='utf-8')
for old,new in [('\u00b7','-'),('\u2026','...'),('\u2190','&lt;-'),('\u2013','-'),('\u2014','-'),('\u2018',"'"),('\u2019',"'"),('\u201c','"'),('\u201d','"'),('\u00ab','"'),('\u00bb','"')]:
    text=text.replace(old,new)
page.write_text(text,encoding='utf-8')
agents=PACKAGE/'AGENTS.md'
text=agents.read_text(encoding='utf-8')
if '## Local package assurance' not in text:
    text+='\n## Local package assurance\n\nThis is a local, noncanonical reviewable draft. Codex is the sole active provider.\nClaude and Grok were skipped with zero attempts under the owner-authorized\nsingle-provider waiver. The separate local no-tools self-audit is not independent\nexternal review. Independent review, source/version verification, specialist\nprofiles, executable conformance and broader insurance coverage remain holds.\n\nDirect HTTP checks were not attempted in the restricted sandbox. HTTP statuses\nare unmeasured, with zero measured HTTP 200 responses. See the research run\nsource-review.md and coordinator check_sources.py. Generated URLs are intended\npublication addresses; package generation does not establish remote availability.\n'
    agents.write_text(text,encoding='utf-8')
queue=HERE/'source-verification.csv'
with queue.open(encoding='utf-8',newline='') as f:
    reader=csv.DictReader(f); fields=reader.fieldnames; rows=list(reader)
for row in rows:
    row['notes']='Browser content reviewed by Codex for selected concepts; not independently verified. Direct HTTP not attempted under owner restriction; status unmeasured. Current version and applicability remain held. See source-review.md.'
with queue.open('w',encoding='utf-8',newline='') as f:
    writer=csv.DictWriter(f,fieldnames=fields,lineterminator='\n'); writer.writeheader(); writer.writerows(rows)
synthesis=read(HERE/'synthesis.result.json')
adjudication=read(HERE/'adjudication.json')
publication=read(PACKAGE/'publication.json')
spec=read(PACKAGE/'spec.yaml')
report=validate(synthesis,'WM-ECO-003')
assert report['valid'] and not adjudication['critical_conflicts']
assert publication['review_state']=='reviewable-draft' and not publication['canonical_publishable']
assert publication['providers']==['codex'] and set(publication['waived_providers'])=={'claude','grok'}
assert publication['synthesis_sha256']==digest(HERE/'synthesis.result.json')==spec['publication']['synthesisSha256']
for key in ('model','sources','structure','functions','composition','coverage'):
    assert spec[key]==synthesis[key],key
assert spec['serviceLayers']==synthesis['service_layers']
assert spec['researchAdjudication']['publicationHolds']==adjudication['publication_holds']==publication['publication_holds']
page_text=html.unescape(page.read_text(encoding='utf-8'))
for hold in adjudication['publication_holds']:
    assert hold in page_text,'Hold missing from human card'
for filename,expected in read(HERE/'audit-freeze.json')['sha256'].items():
    assert digest(HERE/filename)==expected,'Frozen evidence changed: '+filename
checker=(ROOT/'research/runs/wm-pol-017/check_sources.py').read_text(encoding='utf-8').replace('WM-POL-017','WM-ECO-003')
assert (HERE/'check_sources.py').read_text(encoding='utf-8')==checker
for folder in (HERE,PACKAGE):
    for path in folder.rglob('*'):
        if path.is_file() and path.suffix in ('.json','.md','.yaml','.html','.csv','.py'):
            content=path.read_text(encoding='utf-8')
            # Decode JSON escapes for prose checks as well as raw glyph checks.
            if path.suffix=='.json':
                content=json.dumps(json.loads(content),ensure_ascii=False)
            assert not any(c in content for c in '\u2013\u2014\u2018\u2019\u201c\u201d\u00ab\u00bb'),path
            forbidden=['Orke'+'stron','Axia'+'cracy',r'\bM'+'OS'+r'\b']
            assert not any(re.search(p,content,re.I) for p in forbidden),path
report.update(model_id='WM-ECO-003',checked_at=datetime.now(timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ'),critical_conflicts=0,review_state='reviewable-draft',canonical_publishable=False,checks=['Research schema and semantic gate','Package equals synthesis with matching SHA-256','Provider waiver and all holds visible in spec, manifest and human card','AGENTS.md explicitly records local audit and review limits','Frozen evidence integrity','Source checker matches example apart from model ID','Restricted punctuation and content scan'],publication_files={n:digest(PACKAGE/n) for n in ['spec.yaml','publication.json','AGENTS.md','index.html']},direct_http_attempts=0,http_status='unmeasured',scope_note='Only this run and publications/wm-eco-003-insurance were written by this workflow; no shared bookkeeping or remote actions.')
write(HERE/'local-package.validation.json',report)
print(json.dumps(report,indent=2))
