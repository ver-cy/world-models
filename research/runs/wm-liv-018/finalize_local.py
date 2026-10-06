"""Check the local package and prepare coordinator handoff; no shared writes."""
import csv
import hashlib
import json
import re
from datetime import datetime, timezone
from pathlib import Path
HERE=Path(__file__).resolve().parent
ROOT=HERE.parents[2]
PACKAGE=ROOT/'publications/wm-liv-018-crop-variety-cultivar'
def read(path):
    return json.loads(path.read_text(encoding='utf-8'))
def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()

# Generated template typography is normalized locally, leaving synthesis intact.
page=PACKAGE/'index.html'
text=page.read_text(encoding='utf-8')
for old,new in [('\u00b7','-'),('\u2026','...'),('\u2190','&lt;-'),('\u2013','-'),('\u2014','-'),('\u2018',"'"),('\u2019',"'"),('\u201c','"'),('\u201d','"')]:
    text=text.replace(old,new)
page.write_text(text,encoding='utf-8')
agents=PACKAGE/'AGENTS.md'
text=agents.read_text(encoding='utf-8')
if '## Local package assurance' not in text:
    text+='\n## Local package assurance\n\nThis is a local noncanonical reviewable draft. Codex is the sole active provider.\nClaude and Grok were skipped with zero attempts under the owner waiver. The\nseparate frozen no-tools self-audit is not independent external review.\n\nIndependent review, source/version verification, crop and jurisdiction profiles,\nand executable conformance remain holds. All eight direct HTTP statuses are\nunmeasured; checks were not attempted under the owner-reported sandbox block.\nThe coordinator checker is prepared. See spec.yaml for complete holds.\nLocal package generation establishes no remote availability.\n'
    agents.write_text(text,encoding='utf-8')

result=read(HERE/'synthesis.result.json')
validation=read(HERE/'synthesis.validation.json')
adjudication=read(HERE/'adjudication.json')
manifest=read(PACKAGE/'publication.json')
spec=json.loads((PACKAGE/'spec.yaml').read_text(encoding='utf-8').split('\n',1)[1])
assert validation['valid'] and not adjudication['critical_conflicts']
assert manifest['model_id']=='WM-LIV-018'
assert manifest['synthesis_sha256']==spec['publication']['synthesisSha256']==digest(HERE/'synthesis.result.json')
assert manifest['review_state']=='reviewable-draft' and not manifest['canonical_publishable']
assert manifest['providers']==['codex'] and manifest['waived_providers']==['claude','grok']
assert spec['structure']==result['structure'] and spec['serviceLayers']==result['service_layers']
assert spec['functions']==result['functions'] and spec['composition']==result['composition']
assert manifest['statistics']==validation['counts']
assert manifest['publication_holds']==spec['researchAdjudication']['publicationHolds']
freeze=read(HERE/'audit-freeze.json')
for name,expected in freeze['sha256'].items():
    assert digest(HERE/name)==expected, name
assert (HERE/'check_sources.py').read_text(encoding='utf-8')==(ROOT/'research/runs/wm-pol-017/check_sources.py').read_text(encoding='utf-8').replace('WM-POL-017','WM-LIV-018')
for file in PACKAGE.iterdir():
    if not file.is_file(): continue
    text=file.read_text(encoding='utf-8')
    assert not re.search('[\u2010-\u2015\u2018-\u201f\u00ab\u00bb]',text),file
    assert text.isascii(),file
for file in HERE.iterdir():
    if file.is_file() and file.suffix in ('.json','.md','.py','.csv'):
        assert not re.search('[\u2010-\u2015\u2018-\u201f\u00ab\u00bb]',file.read_text(encoding='utf-8')),file

with (HERE/'source-verification.csv').open('w',encoding='utf-8',newline='') as f:
    writer=csv.DictWriter(f,fieldnames=['model_id','source_id','url','version_or_date','http_status','verification_status','notes'],lineterminator='\n')
    writer.writeheader()
    for s in result['sources']:
        writer.writerow(dict(model_id='WM-LIV-018',source_id=s['id'],url=s['url'],version_or_date=s['version_or_date'],http_status='',verification_status='hold',notes='Selected browser evidence reviewed locally; see source-review.md. Direct HTTP unattempted under owner-reported sandbox block. Full source/version and applicability verification remain open.'))
report=dict(model_id='WM-LIV-018',checked_at=datetime.now(timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ'),valid=True,critical_conflicts=0,counts=validation['counts'],synthesis_sha256=digest(HERE/'synthesis.result.json'),package_files={f.name:digest(f) for f in PACKAGE.iterdir() if f.is_file()},checks=['Repository research schema and semantic gate','Frozen no-tools evidence and adjudication plan binding','Publication identity, counts, digest and exact semantic projection','Noncanonical reviewable state and provider/source holds','Package ASCII punctuation','Source checker matches precedent except model ID'],http_200_count=0,http_limitation='Unattempted under owner-reported block; all direct statuses unmeasured',write_scope=['research/runs/wm-liv-018/','publications/wm-liv-018-crop-variety-cultivar/'])
(HERE/'local-package.validation.json').write_text(json.dumps(report,indent=2)+'\n',encoding='utf-8')
print(json.dumps(report,indent=2))
