"""Check and document this local package without shared bookkeeping writes."""
import csv
import hashlib
import html
import json
import re
from datetime import datetime, timezone
from pathlib import Path
HERE=Path(__file__).resolve().parent
ROOT=HERE.parents[2]
PACKAGE=ROOT/'publications/wm-vrt-001-digital-twin'
def read(path): return json.loads(path.read_text(encoding='utf-8'))
def digest(path): return hashlib.sha256(path.read_bytes()).hexdigest()
def write(path,value): path.write_text(json.dumps(value,ensure_ascii=True,indent=2)+'\n',encoding='utf-8')

# Normalize generated display punctuation only. Frozen synthesis stays intact.
page=PACKAGE/'index.html'
content=page.read_text(encoding='utf-8')
for old,new in [('\u00b7','-'),('\u2026','...'),('\u2190','&lt;-'),('\u2013','-'),('\u2014','-'),('\u2018',"'"),('\u2019',"'"),('\u201c','"'),('\u201d','"')]:
    content=content.replace(old,new)
page.write_text(content,encoding='utf-8')
agents=PACKAGE/'AGENTS.md'
text=agents.read_text(encoding='utf-8')
if '## Local package assurance' not in text:
    text+='\n## Local package assurance\n\nThis is a locally generated noncanonical reviewable draft. Codex is the sole\nactive provider. Claude and Grok were skipped with zero attempts under the\nowner waiver; the separate no-tools local self-audit is not independent review.\nIndependent review, source/version verification, adoption profiles and executable\nconformance remain holds. Direct HTTP checks were not attempted under the\nowner-reported sandbox restriction; no source response status was measured.\nRead all holds in spec.yaml. Package generation does not establish remote\navailability, deployment, implemented operations or operational certification.\n'
    agents.write_text(text,encoding='utf-8')

queue=HERE/'source-verification.csv'
with queue.open(encoding='utf-8',newline='') as handle:
    reader=csv.DictReader(handle);fields=reader.fieldnames;rows=list(reader)
for row in rows:
    row['live_status']='unverified'
    row['version_status']='unverified'
    row['claim_support_status']='selected-support-reviewed-by-codex'
    scope='Selected document sections reviewed through web service.'
    if row['source_id']=='SRC-008': scope='Official abstract only; paper body unreviewed.'
    if row['source_id']=='SRC-009': scope='Catalogue and abstract only; paid normative clauses unreviewed.'
    row['notes']='Direct HTTP not attempted; coordinator checker pending. '+scope+' See source-review.md for exact limits; independent claim and edition review remains open.'
with queue.open('w',encoding='utf-8',newline='') as handle:
    writer=csv.DictWriter(handle,fieldnames=fields,lineterminator='\n');writer.writeheader();writer.writerows(rows)

validation=read(HERE/'synthesis.validation.json')
result=read(HERE/'synthesis.result.json')
adjudication=read(HERE/'adjudication.json')
manifest=read(PACKAGE/'publication.json')
spec=json.loads((PACKAGE/'spec.yaml').read_text(encoding='utf-8').split('\n',1)[1])
sha=digest(HERE/'synthesis.result.json')
assert validation['valid'] and not adjudication['critical_conflicts']
assert manifest['model_id']==spec['metaModel']['id']=='WM-VRT-001'
assert manifest['synthesis_sha256']==spec['publication']['synthesisSha256']==sha
assert manifest['review_state']=='reviewable-draft' and not manifest['canonical_publishable']
assert not spec['publication']['publishableCanonical']
assert manifest['statistics']==spec['statistics']==validation['counts']
assert manifest['providers']==['codex'] and manifest['waived_providers']==['claude','grok']
assert spec['model']['entry_kind']=='relationship'
for k in ['model','sources','structure','functions','composition','coverage']:
    assert spec[k]==result[k],k
assert spec['serviceLayers']==result['service_layers']
assert manifest['publication_holds']==spec['researchAdjudication']['publicationHolds']==adjudication['publication_holds']
for hold in manifest['publication_holds']:
    assert html.escape(hold) in content
for name,expected in read(HERE/'audit-freeze.json')['sha256'].items():
    assert digest(HERE/name)==expected,name
audit=read(HERE/'adjudication-run.manifest.json')
assert audit['output_sha256']==digest(HERE/'synthesis-plan.json')
assert audit['audit_memo_sha256']==digest(HERE/'no-tools-audit.md')
assert not audit['independent_external_review'] and audit['tools_enabled']==[]
assert (HERE/'check_sources.py').read_text(encoding='utf-8')==(ROOT/'research/runs/wm-pol-017/check_sources.py').read_text(encoding='utf-8').replace('WM-POL-017','WM-VRT-001')
assert all(x['attempt_count']==0 and x['status']=='skipped' for x in read(HERE/'provider-attempts.json')['providers'])
for folder in [HERE,PACKAGE]:
    for file in folder.iterdir():
        if file.is_file():
            value=file.read_text(encoding='utf-8')
            assert value.isascii(),file
            assert not re.search('[\u2010-\u2015\u2018-\u201f\u00ab\u00bb]',value),file
report=dict(model_id='WM-VRT-001',checked_at=datetime.now(timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ'),valid=True,critical_conflicts=0,counts=validation['counts'],synthesis_sha256=sha,package_files={f.name:digest(f) for f in PACKAGE.iterdir() if f.is_file()},checks=['Repository schema and semantic validation','Frozen evidence and audit output hashes','Publication identity, exact research projections and counts','Noncanonical reviewable status and visible holds in specification, manifest and page','Provider skips and separate local audit manifest','Source checker identical to precedent except model id','ASCII punctuation across both authorized folders'],source_http_attempt_count=0,source_http_200_count=0,source_http_status='unmeasured; coordinator action pending')
write(HERE/'local-package.validation.json',report)
print(json.dumps(dict(valid=True,critical_conflicts=0,counts=validation['counts'],publication=str(PACKAGE))))
