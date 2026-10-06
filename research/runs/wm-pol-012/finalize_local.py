"""Verify only this model's local package and write its handoff."""
import csv
import hashlib
import json
import re
from datetime import datetime, timezone
from pathlib import Path

HERE=Path(__file__).resolve().parent
ROOT=HERE.parents[2]
PACKAGE=ROOT/'publications/wm-pol-012-public-benefit-program'

def read(path):
    return json.loads(path.read_text(encoding='utf-8'))
def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()

page=PACKAGE/'index.html'
content=page.read_text(encoding='utf-8')
for old,new in [('\u00b7','-'),('\u2026','...'),('\u2190','&lt;-'),('\u2013','-'),('\u2014','-'),('\u2018',"'"),('\u2019',"'"),('\u201c','"'),('\u201d','"')]:
    content=content.replace(old,new)
page.write_text(content,encoding='utf-8')
agents=PACKAGE/'AGENTS.md'
content=agents.read_text(encoding='utf-8')
if '## Local package assurance' not in content:
    content+='\n## Local package assurance\n\nThis is a locally generated, noncanonical reviewable draft. Codex is the sole\nactive provider; Claude and Grok were skipped with zero attempts under the\nowner-authorized waiver. A separate frozen no-tools local self-audit is not\nindependent external review.\n\nIndependent review, source/version verification, jurisdictional profile review\nand executable conformance remain holds. Direct HTTP checks were not attempted\nunder the owner-reported sandbox block; no HTTP status was measured. The ICO\nsource explicitly reports that its guidance is under review. Read the complete\nholds in spec.yaml before adoption. Local generation does not establish remote\navailability or authority to determine eligibility or execute benefits.\n'
    agents.write_text(content,encoding='utf-8')

queue=HERE/'source-verification.csv'
with queue.open(encoding='utf-8',newline='') as h:
    reader=csv.DictReader(h); fields=reader.fieldnames; rows=list(reader)
for row in rows:
    row['live_status']='unverified'
    row['version_status']='unverified'
    row['claim_support_status']='selected-sections-reviewed-by-codex'
    row['notes']='Browser text reviewed for selected support; see source-review.md. Direct HTTP not attempted under owner-reported sandbox block; no response code measured. Coordinator checker supplied. '
    if row['source_id']=='SRC-007':
        row['notes']+='Official page under review after legal changes; current automated-decision rules not verified.'
    elif row['source_id']=='SRC-001':
        row['notes']+='Official reproduced R202 annex read; NORMLEX route failed browser retrieval.'
    else:
        row['notes']+='Current version and adoption applicability remain open.'
with queue.open('w',encoding='utf-8',newline='') as h:
    writer=csv.DictWriter(h,fieldnames=fields,lineterminator='\n'); writer.writeheader(); writer.writerows(rows)

result=read(HERE/'synthesis.result.json')
validation=read(HERE/'synthesis.validation.json')
adjudication=read(HERE/'adjudication.json')
manifest=read(PACKAGE/'publication.json')
spec=json.loads((PACKAGE/'spec.yaml').read_text(encoding='utf-8').split('\n',1)[1])
assert validation['valid'] and not adjudication['critical_conflicts']
assert manifest['model_id']==spec['metaModel']['id']=='WM-POL-012'
assert manifest['synthesis_sha256']==spec['publication']['synthesisSha256']==digest(HERE/'synthesis.result.json')
assert manifest['review_state']=='reviewable-draft' and not manifest['canonical_publishable']
assert manifest['statistics']==validation['counts']
assert spec['structure']==result['structure'] and spec['serviceLayers']==result['service_layers']
assert spec['functions']==result['functions'] and spec['composition']==result['composition']
assert manifest['publication_holds']==spec['researchAdjudication']['publicationHolds']
assert manifest['providers']==['codex'] and set(manifest['waived_providers'])=={'claude','grok'}
freeze=read(HERE/'audit-freeze.json')
for name,expected in freeze['sha256'].items():
    assert digest(HERE/name)==expected,name
audit=read(HERE/'adjudication-run.manifest.json')
assert audit['output_sha256']==digest(HERE/'synthesis-plan.json')
assert audit['audit_memo_sha256']==digest(HERE/'no-tools-audit.md')
checker=(ROOT/'research/runs/wm-pol-017/check_sources.py').read_text(encoding='utf-8').replace('WM-POL-017','WM-POL-012')
assert (HERE/'check_sources.py').read_text(encoding='utf-8')==checker
for folder in (HERE,PACKAGE):
    for path in folder.iterdir():
        if path.is_file():
            text=path.read_text(encoding='utf-8')
            assert not re.search('[\u2010-\u2015\u2018-\u201f\u00ab\u00bb]',text),str(path)
for path in PACKAGE.iterdir():
    assert path.read_text(encoding='utf-8').isascii(),str(path)
report=dict(model_id='WM-POL-012',checked_at=datetime.now(timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ'),valid=True,critical_conflicts=0,counts=validation['counts'],synthesis_sha256=digest(HERE/'synthesis.result.json'),package_files={p.name:digest(p) for p in PACKAGE.iterdir() if p.is_file()},checks=['Repository schema and semantic validation','Frozen evidence and audit plan digests','Identity, counts and synthesis digest','Exact structure, functions, composition and service projections','Reviewable noncanonical state and visible holds','Checker equals prior example except model ID','Plain punctuation and ASCII package'],direct_http_attempts=0,http_200_count=0,http_limitation='No HTTP status measured; owner reports sandbox blocking.')
(HERE/'local-package.validation.json').write_text(json.dumps(report,indent=2)+'\n',encoding='utf-8')
print(json.dumps(report,indent=2))
