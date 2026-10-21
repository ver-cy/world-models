"""Finalize and verify only WM-AI-014 run and local publication artifacts."""
import csv
import hashlib
import html
import json
import re
from datetime import datetime, timezone
from pathlib import Path

HERE=Path(__file__).resolve().parent
ROOT=HERE.parents[2]
PACKAGE=ROOT/'publications/wm-ai-014-ground-truth-label-set'
NOW=datetime.now(timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ')
def read(path):
    return json.loads(path.read_text(encoding='utf-8'))
def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()
def write(path,value):
    path.write_text(json.dumps(value,ensure_ascii=True,indent=2)+'\n',encoding='utf-8')

# Normalize generated presentation punctuation only; evidence remains frozen.
page=PACKAGE/'index.html'
content=page.read_text(encoding='utf-8')
for old,new in [('\u00b7','-'),('\u2026','...'),('\u2190','&lt;-'),('\u2013','-'),('\u2014','-'),('\u2018',"'"),('\u2019',"'"),('\u201c','"'),('\u201d','"')]:
    content=content.replace(old,new)
page.write_text(content,encoding='utf-8')
agents=PACKAGE/'AGENTS.md'
content=agents.read_text(encoding='utf-8')
if '## Local package assurance' not in content:
    content+='\n## Local package assurance\n\nThis package was generated locally as a noncanonical reviewable draft. Codex\nis the sole active provider. Claude and Grok were skipped with zero attempts\nunder the owner-authorized waiver. The separate local no-tools self-audit is\nnot independent external review.\n\nIndependent-review, source/version, domain-profile and executable-conformance\nholds remain. Direct HTTP was not attempted under the sandbox restriction;\nno response status was measured. Selected web-service evidence is documented\nin the run source-review.md. The coordinator can run check_sources.py outside\nthe sandbox. Generated publication URLs are intended catalogue locations and\ndo not establish remote availability.\n'
    agents.write_text(content,encoding='utf-8')

queue=HERE/'source-verification.csv'
with queue.open(encoding='utf-8',newline='') as f:
    reader=csv.DictReader(f); fields=reader.fieldnames; rows=list(reader)
for row in rows:
    row['live_status']='unverified'
    row['version_status']='unverified'
    row['claim_support_status']='selected-content-reviewed-by-codex'
    row['notes']='Direct HTTP unattempted due to owner-declared sandbox restriction; status unmeasured. Selected web-service evidence only; see source-review.md. '+('Author abstract and metadata only; full text not reviewed.' if row['source_id'] in ['SRC-007','SRC-008'] else 'Current version, errata, license and independent review remain open.')
with queue.open('w',encoding='utf-8',newline='') as f:
    writer=csv.DictWriter(f,fieldnames=fields,lineterminator='\n'); writer.writeheader(); writer.writerows(rows)

result=read(HERE/'synthesis.result.json')
validation=read(HERE/'synthesis.validation.json')
adjudication=read(HERE/'adjudication.json')
manifest=read(PACKAGE/'publication.json')
spec=json.loads((PACKAGE/'spec.yaml').read_text(encoding='utf-8').split('\n',1)[1])
freeze=read(HERE/'audit-freeze.json')
for name,expected in freeze['sha256'].items():
    assert digest(HERE/name)==expected, name
assert validation['valid'] and not adjudication['critical_conflicts']
assert manifest['model_id']==spec['metaModel']['id']=='WM-AI-014'
assert manifest['synthesis_sha256']==spec['publication']['synthesisSha256']==digest(HERE/'synthesis.result.json')
assert manifest['review_state']=='reviewable-draft' and not manifest['canonical_publishable']
assert spec['structure']==result['structure'] and spec['serviceLayers']==result['service_layers']
assert manifest['statistics']==validation['counts']
assert manifest['providers']==['codex'] and set(manifest['waived_providers'])=={'claude','grok'}
for hold in manifest['publication_holds']:
    assert hold in spec['researchAdjudication']['publicationHolds']
    assert hold in html.unescape(page.read_text(encoding='utf-8'))
assert (HERE/'check_sources.py').read_text(encoding='utf-8')==(ROOT/'research/runs/wm-pol-017/check_sources.py').read_text(encoding='utf-8').replace('WM-POL-017','WM-AI-014')
for file in PACKAGE.iterdir():
    text=file.read_text(encoding='utf-8')
    assert not re.search('[\u2010-\u2015\u2018-\u201f\u00ab\u00bb]',html.unescape(text)),file
    assert text.isascii(),file
for file in HERE.iterdir():
    if file.is_file():
        text=file.read_text(encoding='utf-8')
        assert not re.search('[\u2010-\u2015\u2018-\u201f\u00ab\u00bb]',text),file

report=dict(model_id='WM-AI-014',sequence=252,checked_at=NOW,valid=True,critical_conflicts=0,counts=validation['counts'],review_state='reviewable-draft',canonical=False,synthesis_sha256=digest(HERE/'synthesis.result.json'),package_files={f.name:digest(f) for f in PACKAGE.iterdir()},checks=['Repository research schema and semantic validation','Frozen audit evidence digests intact','Local PLAN_SCHEMA validated without provider invocation','Publication identity, counts and synthesis digest match','Projected structure and service layers equal synthesis','Provider waiver and all holds visible in manifest, specification and human card','Bootstrap assurance explicitly qualified','Generated package ASCII punctuation','Source checker matches example except model identifier'],http_attempt_count=0,http_status_measured=False,source_verification='Selected web-service content reviewed; coordinator direct HTTP and version review pending',write_scope=['research/runs/wm-ai-014/','publications/wm-ai-014-ground-truth-label-set/'])
write(HERE/'local-package.validation.json',report)
print(json.dumps({'valid':True,'critical_conflicts':0,'counts':validation['counts'],'publication':str(PACKAGE)},indent=2))
