"""Verify and finish only the WM-SFT-005 local publication and run artifacts."""
import csv
import hashlib
import json
import re
import sys
from datetime import datetime, timezone
from pathlib import Path

HERE=Path(__file__).resolve().parent
ROOT=HERE.parents[2]
PACKAGE=ROOT/'publications/wm-sft-005-source-repository'
sys.path.insert(0,str(ROOT/'tools'))
from validate_model_research import validate

def read(path):
    return json.loads(path.read_text(encoding='utf-8'))

def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()

def write(name,value):
    (HERE/name).write_text(json.dumps(value,ensure_ascii=True,indent=2)+'\n',encoding='utf-8')

# Display-only punctuation normalization, matching the completed example.
page=PACKAGE/'index.html'
content=page.read_text(encoding='utf-8')
for old,new in [('\u00b7','-'),('\u2026','...'),('\u2190','&lt;-'),('\u2013','-'),('\u2014','-'),('\u2018',"'"),('\u2019',"'"),('\u201c','"'),('\u201d','"')]:
    content=content.replace(old,new)
page.write_text(content,encoding='utf-8')
agents=PACKAGE/'AGENTS.md'
text=agents.read_text(encoding='utf-8')
if '## Local package assurance' not in text:
    text+='\n## Local package assurance\n\nThis local package is a noncanonical reviewable draft. Codex is the sole active\nprovider. Claude and Grok were skipped with zero attempts under the explicit\nowner waiver. The separate frozen local no-tools self-audit is not independent\nexternal review.\n\nIndependent review, direct source/version verification, adopting-profile review\nand executable conformance remain holds. Direct HTTP checks were not attempted\nunder the owner-reported sandbox restriction; statuses and body hashes are\nunmeasured. Browser source review is separate evidence. See spec.yaml for full\nholds and research/runs/wm-sft-005/HANDOFF.md for coordinator actions. The\npublication lifecycle label does not establish remote availability.\n'
    agents.write_text(text,encoding='utf-8')

queue=HERE/'source-verification.csv'
with queue.open(encoding='utf-8',newline='') as h:
    reader=csv.DictReader(h);fields=reader.fieldnames;rows=list(reader)
for row in rows:
    row['notes']='Selected primary sections reviewed by Codex through browser research; not independent verification. Direct HTTP unattempted under owner-reported sandbox block; status and hash unmeasured. Coordinator must run check_sources.py and inspect redirects, content, editions and claim support. See source-review.md.'
with queue.open('w',encoding='utf-8',newline='') as h:
    writer=csv.DictWriter(h,fieldnames=fields,lineterminator='\n');writer.writeheader();writer.writerows(rows)

result=read(HERE/'synthesis.result.json')
validation=validate(result,'WM-SFT-005')
stored_validation=read(HERE/'synthesis.validation.json')
adjudication=read(HERE/'adjudication.json')
manifest=read(PACKAGE/'publication.json')
spec=json.loads((PACKAGE/'spec.yaml').read_text(encoding='utf-8').split('\n',1)[1])
assert validation==stored_validation and validation['valid']
assert not adjudication['critical_conflicts'] and adjudication['reviewable']
assert manifest['synthesis_sha256']==spec['publication']['synthesisSha256']==digest(HERE/'synthesis.result.json')
assert manifest['review_state']=='reviewable-draft' and not manifest['canonical_publishable']
assert manifest['providers']==['codex'] and set(manifest['waived_providers'])=={'claude','grok'}
assert spec['structure']==result['structure'] and spec['serviceLayers']==result['service_layers']
assert spec['functions']==result['functions'] and spec['composition']==result['composition']
assert manifest['statistics']==validation['counts']
assert manifest['publication_holds']==spec['researchAdjudication']['publicationHolds']
for hold in manifest['publication_holds']:
    assert hold in page.read_text(encoding='utf-8')
assert (HERE/'check_sources.py').read_text(encoding='utf-8')==(ROOT/'research/runs/wm-pol-017/check_sources.py').read_text(encoding='utf-8').replace('WM-POL-017','WM-SFT-005')
freeze=read(HERE/'audit-freeze.json')
for name,expected in freeze['sha256'].items():
    assert digest(HERE/name)==expected, 'Frozen file changed: '+name
audit=read(HERE/'adjudication-run.manifest.json')
assert audit['output_sha256']==digest(HERE/'synthesis-plan.json')
assert audit['audit_memo_sha256']==digest(HERE/'no-tools-audit.md')
for folder in (HERE,PACKAGE):
    for file in folder.iterdir():
        if file.is_file():
            body=file.read_text(encoding='utf-8')
            assert not re.search('[\u2010-\u2015\u2018-\u201f\u00ab\u00bb]',body),str(file)
            assert body.isascii(),str(file)
report={'model_id':'WM-SFT-005','sequence':279,'checked_at':datetime.now(timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ'),
        'valid':True,'critical_conflicts':0,'counts':validation['counts'],
        'publication_folder':'publications/wm-sft-005-source-repository',
        'review_state':'reviewable-draft','canonical_publishable':False,
        'synthesis_sha256':digest(HERE/'synthesis.result.json'),
        'package_files':{f.name:digest(f) for f in PACKAGE.iterdir() if f.is_file()},
        'checks':['Repository research schema and semantic validation','Frozen audit input and output hashes','Publication identity, provider state and counts','Projected structure, functions, composition and service rules equal synthesis','Visible holds in specification, manifest, human card and agent instructions','ASCII content and plain punctuation','Source checker matches completed example except model ID'],
        'http_attempted_count':0,'http_200_count':0,'http_status':'unmeasured - owner-reported sandbox restriction',
        'scope_note':'Only this run and its publication directory were written; no Git commands or shared bookkeeping operations were performed.'}
write('local-package.validation.json',report)
print(json.dumps(report,indent=2))
