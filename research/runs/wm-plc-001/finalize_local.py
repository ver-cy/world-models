"""Verify only WM-PLC-001 and its local publication; no shared-state updates."""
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
PACKAGE=ROOT/'publications/wm-plc-001-terrain-landform'
sys.path.insert(0,str(ROOT/'tools'))
from validate_model_research import validate

def read(path):
    return json.loads(path.read_text(encoding='utf-8'))

def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()

def write(name,value):
    (HERE/name).write_text(json.dumps(value,ensure_ascii=True,indent=2)+'\n',encoding='utf-8')

# Normalize only generated display punctuation. The audited synthesis stays intact.
page=PACKAGE/'index.html'
text=page.read_text(encoding='utf-8')
for old,new in [('\u00b7','-'),('\u2026','...'),('\u2190','&lt;-'),('\u2192','-&gt;'),('\u2013','-'),('\u2014','-'),('\u2018',"'"),('\u2019',"'"),('\u201c','"'),('\u201d','"')]:
    text=text.replace(old,new)
page.write_text(text,encoding='utf-8')
agents=PACKAGE/'AGENTS.md'
text=agents.read_text(encoding='utf-8')
if '## Local package assurance' not in text:
    text+='\n## Local package assurance\n\nThis is a locally generated, noncanonical reviewable draft. Codex is the sole\nactive provider; Claude and Grok were skipped under the owner-authorized waiver.\nThe separate no-tools self-audit is not independent external review.\n\nIndependent review, source/version verification, adopting-profile review and\nexecutable conformance remain holds. Direct HTTP was not attempted in the\nsandbox: zero attempts and zero measured HTTP 200 responses. The coordinator\ncan run research/runs/wm-plc-001/check_sources.py outside the sandbox.\n\nThe publication lifecycle field describes the generated package, not verified\nremote availability. Read the full holds in spec.yaml before use.\n'
    agents.write_text(text,encoding='utf-8')

queue=HERE/'source-verification.csv'
with queue.open(encoding='utf-8',newline='') as handle:
    reader=csv.DictReader(handle)
    fields=reader.fieldnames
    rows=list(reader)
for row in rows:
    row['notes']='Direct HTTP not attempted under supplied sandbox restriction; coordinator run of check_sources.py pending. Selected browser claim review by Codex only; see source-review.md. '
    row['notes']+=('Scientific abstract only; full article not reviewed.' if row['source_id']=='SRC-006' else 'Official explanatory page; linked naming procedures not verified.' if row['source_id']=='SRC-007' else 'Selected technical sections reviewed; full current-version and conformance audit incomplete.')
with queue.open('w',encoding='utf-8',newline='') as handle:
    writer=csv.DictWriter(handle,fieldnames=fields,lineterminator='\n')
    writer.writeheader()
    writer.writerows(rows)

result=read(HERE/'synthesis.result.json')
report=validate(result,'WM-PLC-001')
assert report['valid'],report
assert report==read(HERE/'synthesis.validation.json')
adjudication=read(HERE/'adjudication.json')
assert not adjudication['critical_conflicts']
manifest=read(PACKAGE/'publication.json')
spec=json.loads((PACKAGE/'spec.yaml').read_text(encoding='utf-8').split('\n',1)[1])
assert manifest['model_id']==spec['metaModel']['id']=='WM-PLC-001'
assert manifest['synthesis_sha256']==spec['publication']['synthesisSha256']==digest(HERE/'synthesis.result.json')
assert manifest['review_state']=='reviewable-draft' and not manifest['canonical_publishable']
assert manifest['providers']==['codex'] and manifest['waived_providers']==['claude','grok']
assert manifest['statistics']==spec['statistics']==report['counts']
for sk,rk in [('model','model'),('sources','sources'),('structure','structure'),('functions','functions'),('composition','composition'),('serviceLayers','service_layers'),('coverage','coverage')]:
    assert spec[sk]==result[rk],sk
assert manifest['publication_holds']==spec['researchAdjudication']['publicationHolds']==adjudication['publication_holds']
assert all(html.escape(h) in page.read_text(encoding='utf-8') for h in manifest['publication_holds'])
freeze=read(HERE/'audit-freeze.json')
for name,expected in freeze['sha256'].items():
    assert digest(HERE/name)==expected,name
audit=read(HERE/'adjudication-run.manifest.json')
assert audit['input_sha256']==digest(HERE/'audit-evidence-pack.json')
assert audit['output_sha256']==digest(HERE/'synthesis-plan.json')
assert audit['audit_memo_sha256']==digest(HERE/'no-tools-audit.md')
expected=(ROOT/'research/runs/wm-pol-017/check_sources.py').read_text(encoding='utf-8').replace('WM-POL-017','WM-PLC-001')
assert (HERE/'check_sources.py').read_text(encoding='utf-8')==expected
assert len(rows)==report['counts']['sources']
assert all(row['live_status']=='unverified' for row in rows)
for file in list(PACKAGE.iterdir())+list(HERE.iterdir()):
    if not file.is_file():
        continue
    text=file.read_text(encoding='utf-8')
    assert text.isascii(),(file,sorted({c for c in text if not c.isascii()}))
    assert not re.search('[\u2010-\u2015\u2018-\u201f\u00ab\u00bb]',text),file

write('local-package.validation.json',{'model_id':'WM-PLC-001','sequence':346,'checked_at':datetime.now(timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ'),'valid':True,'critical_conflicts':0,'counts':report['counts'],'review_state':'reviewable-draft','canonical_publishable':False,'publication_folder':str(PACKAGE.relative_to(ROOT)).replace('\\','/'),'synthesis_sha256':digest(HERE/'synthesis.result.json'),'package_files':{f.name:digest(f) for f in PACKAGE.iterdir() if f.is_file()},'checks':['Repository schema and semantic validation','Frozen evidence and adjudication-plan digests intact','Published model, sources, structure, functions, composition, service rules and coverage equal synthesis','Publication identity, counts and synthesis hash agree','Provider waiver, noncanonical review state and all holds visible','Source checker matches example except model ID','Source verification queue remains unverified','Run and package content use ASCII punctuation'],'http_attempt_count':0,'http_200_count':0,'http_status_measured':False})
print(json.dumps({'valid':True,'critical_conflicts':0,'counts':report['counts'],'package':str(PACKAGE)},indent=2))
