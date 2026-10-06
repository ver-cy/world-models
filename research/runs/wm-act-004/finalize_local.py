"""Verify and document only the WM-ACT-004 local package."""
import csv
import hashlib
import html
import json
import re
from datetime import datetime, timezone
from pathlib import Path

HERE=Path(__file__).resolve().parent
ROOT=HERE.parents[2]
PACKAGE=ROOT/'publications/wm-act-004-service-definition'
NOW=datetime.now(timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ')

def read(path):
    return json.loads(path.read_text(encoding='utf-8'))
def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()
def write(path,value):
    path.write_text(json.dumps(value,ensure_ascii=True,indent=2)+'\n',encoding='utf-8')

# Normalize presentation punctuation introduced by the repository renderer.
page=PACKAGE/'index.html'
content=page.read_text(encoding='utf-8')
for a,b in [('\u00b7','-'),('\u2026','...'),('\u2190','&lt;-'),('\u2013','-'),('\u2014','-'),('\u2018',"'"),('\u2019',"'"),('\u201c','"'),('\u201d','"')]:
    content=content.replace(a,b)
page.write_text(content,encoding='utf-8')
agents=PACKAGE/'AGENTS.md'
text=agents.read_text(encoding='utf-8')
if '## Local package assurance' not in text:
    text+='\n## Local package assurance\n\nThis is a local, noncanonical reviewable draft. The generated publication\nstatus describes the distribution package, not deployment or remote availability.\nCodex is the sole research provider. Claude and Grok were skipped with zero\nattempts under the owner-authorized waiver. The separate frozen local no-tools\nself-audit is not independent external review.\n\nIndependent review, source/version verification, specialist adoption and\nexecutable conformance remain holds. Direct HTTP was not attempted under the\nowner-reported sandbox restriction; zero HTTP 200 responses were measured.\nSelected browser source readings are documented in the research dossier.\nRead every hold in spec.yaml before using this model.\n'
    agents.write_text(text,encoding='utf-8')

queue=HERE/'source-verification.csv'
with queue.open(encoding='utf-8',newline='') as handle:
    reader=csv.DictReader(handle);fields=reader.fieldnames;rows=list(reader)
for row in rows:
    row['live_status']='unverified'
    row['version_status']='unverified'
    row['claim_support_status']='selected-sections-reviewed-by-codex'
    row['notes']='Browser content accessible; selected concerns reviewed locally, not independently. Direct HTTP not attempted under owner-reported sandbox restriction; status and hashes unmeasured. See source-review.md. Coordinator checker prepared; HTTP success alone cannot close version, claim or applicability review.'
with queue.open('w',encoding='utf-8',newline='') as handle:
    writer=csv.DictWriter(handle,fieldnames=fields,lineterminator='\n');writer.writeheader();writer.writerows(rows)

validation=read(HERE/'synthesis.validation.json')
adjudication=read(HERE/'adjudication.json')
result=read(HERE/'synthesis.result.json')
manifest=read(PACKAGE/'publication.json')
spec=json.loads((PACKAGE/'spec.yaml').read_text(encoding='utf-8').split('\n',1)[1])
freeze=read(HERE/'audit-freeze.json')
audit=read(HERE/'adjudication-run.manifest.json')
for name,expected in freeze['sha256'].items():
    assert digest(HERE/name)==expected, name
assert audit['output_sha256']==digest(HERE/'synthesis-plan.json')
assert audit['audit_memo_sha256']==digest(HERE/'no-tools-audit.md')
assert validation['valid'] and not adjudication['critical_conflicts']
assert manifest['model_id']==spec['model']['model_id']=='WM-ACT-004'
assert manifest['slug']=='wm-act-004-service-definition'
assert manifest['statistics']==spec['statistics']==validation['counts']
assert manifest['synthesis_sha256']==spec['publication']['synthesisSha256']==digest(HERE/'synthesis.result.json')
assert manifest['review_state']=='reviewable-draft' and not manifest['canonical_publishable']
assert manifest['providers']==['codex'] and set(manifest['waived_providers'])=={'claude','grok'}
assert spec['structure']==result['structure'] and spec['serviceLayers']==result['service_layers']
assert spec['functions']==result['functions'] and spec['composition']==result['composition']
assert manifest['publication_holds']==spec['researchAdjudication']['publicationHolds']
for hold in manifest['publication_holds']:
    assert hold in html.unescape(content), 'Human page omits hold'
outgoing=[r for r in read(HERE/'boundary-inputs.json')['relations'] if r['source_model_id']=='WM-ACT-004']
for row in outgoing:
    assert any(c['target']==row['target_model_id'] and c['relation']=='REFERENCE' for c in result['composition'])
assert (HERE/'check_sources.py').read_text(encoding='utf-8')==(ROOT/'research/runs/wm-pol-017/check_sources.py').read_text(encoding='utf-8').replace('WM-POL-017','WM-ACT-004')
for folder in (HERE,PACKAGE):
    for file in folder.iterdir():
        if file.is_file():
            body=file.read_text(encoding='utf-8')
            assert not re.search('[\u2010-\u2015\u2018-\u201f\u00ab\u00bb]',body),file
            assert not re.search(r'\b(?:Orkes'+'tron|Axia'+'cracy|M'+'OS)\b',body,re.I),file
for file in PACKAGE.iterdir():
    assert file.read_text(encoding='utf-8').isascii(),file
report=dict(model_id='WM-ACT-004',sequence=230,checked_at=NOW,valid=True,critical_conflicts=0,counts=validation['counts'],synthesis_sha256=digest(HERE/'synthesis.result.json'),package_files={f.name:digest(f) for f in PACKAGE.iterdir() if f.is_file()},checks=['Repository schema and semantic validation','Frozen evidence digests and local PLAN_SCHEMA audit','All six outgoing relation targets retained as references','Package identity, statistics and synthesis digest','Structure, functions and service layers equal synthesis','Reviewable status and holds visible in machine and human artifacts','Coordinator checker matches example apart from model ID','Plain punctuation and content exclusions'],http_attempt_count=0,http_200_count=0,http_note='Direct status unmeasured; coordinator verification pending',shared_bookkeeping='Deferred to coordinator; no shared file was intentionally written by this workflow')
write(HERE/'local-package.validation.json',report)
print(json.dumps(report,indent=2))
