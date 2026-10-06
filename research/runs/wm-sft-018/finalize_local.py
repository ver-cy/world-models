"""Verify and document only WM-SFT-018 and its generated package."""
import csv
import hashlib
import json
import re
import sys
from datetime import datetime, timezone
from pathlib import Path

HERE=Path(__file__).resolve().parent
ROOT=HERE.parents[2]
PACKAGE=ROOT/'publications/wm-sft-018-network-endpoint'
sys.path.insert(0,str(ROOT/'tools'))
from validate_model_research import validate

def read(path):
    text=path.read_text(encoding='utf-8')
    return json.loads('\n'.join(line for line in text.splitlines() if not line.startswith('#')))

def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()

def write(path,value):
    path.write_text(json.dumps(value,ensure_ascii=True,indent=2)+'\n',encoding='utf-8')

# The repository page renderer includes display punctuation. Normalize only
# generated presentation text, leaving the frozen synthesis unchanged.
page=PACKAGE/'index.html'
content=page.read_text(encoding='utf-8')
for old,new in [('\u00b7','-'),('\u2026','...'),('\u2190','&lt;-'),('\u2013','-'),('\u2014','-'),('\u2018',"'"),('\u2019',"'"),('\u201c','"'),('\u201d','"')]:
    content=content.replace(old,new)
page.write_text(content,encoding='utf-8')
agents=PACKAGE/'AGENTS.md'
content=agents.read_text(encoding='utf-8')
if '## Local package assurance' not in content:
    content+='\n## Local package assurance\n\nThis locally generated package is a noncanonical reviewable draft. Codex is\nthe sole active provider; Claude and Grok were skipped under the owner waiver.\nThe separate local no-tools self-audit is not independent external review.\n\nIndependent review, source/version verification, specialist profiles and\nexecutable conformance remain holds. Direct HTTP requests were not attempted\nin the restricted sandbox; no response statuses were measured. Read the full\nholds in spec.yaml. Local generation does not establish remote availability.\n'
    agents.write_text(content,encoding='utf-8')

result=read(HERE/'synthesis.result.json')
report=validate(result,'WM-SFT-018')
assert report['valid'], report
adjudication=read(HERE/'adjudication.json')
assert not adjudication['critical_conflicts']
assert adjudication['reviewable'] and not adjudication['publishable']
spec=read(PACKAGE/'spec.yaml')
publication=read(PACKAGE/'publication.json')
assert publication['model_id']=='WM-SFT-018' and publication['slug']==PACKAGE.name
assert spec['metaModel']['id']=='WM-SFT-018'
assert publication['review_state']=='reviewable-draft' and not publication['canonical_publishable']
assert spec['publication']['adjudicationStatus']=='reviewable-draft' and not spec['publication']['publishableCanonical']
assert publication['providers']==['codex'] and set(publication['waived_providers'])=={'claude','grok'}
assert publication['statistics']==report['counts']==spec['statistics']
assert publication['publication_holds']==spec['researchAdjudication']['publicationHolds']==adjudication['publication_holds']
for key in ('model','sources','structure','functions','composition','coverage'):
    assert spec[key]==result[key],key
assert spec['serviceLayers']==result['service_layers']
synthesis_digest=digest(HERE/'synthesis.result.json')
assert publication['synthesis_sha256']==spec['publication']['synthesisSha256']==synthesis_digest
freeze=read(HERE/'audit-freeze.json')
for name,expected in freeze['sha256'].items():
    assert digest(HERE/name)==expected,name
manifest=read(HERE/'adjudication-run.manifest.json')
assert manifest['output_sha256']==digest(HERE/'synthesis-plan.json')
assert manifest['audit_memo_sha256']==digest(HERE/'no-tools-audit.md')
assert (HERE/'check_sources.py').read_bytes()==(ROOT/'research/runs/wm-pol-017/check_sources.py').read_bytes().replace(b'WM-POL-017',b'WM-SFT-018')
for path in [*PACKAGE.glob('*'),*HERE.glob('*')]:
    if path.is_file() and path.suffix in ('.json','.yaml','.md','.html','.csv','.py'):
        text=path.read_text(encoding='utf-8')
        assert not re.search('[\u2010-\u2015\u2018-\u201f\u00ab\u00bb]',text),str(path)
        prohibited=[''.join(map(chr,codes)) for codes in ((79,114,107,101,115,116,114,111,110),(65,120,105,97,99,114,97,99,121),(77,79,83))]
        assert not re.search(r'\b(?:'+'|'.join(prohibited)+r')\b',text,re.I),str(path)

queue=HERE/'source-verification.csv'
with queue.open(encoding='utf-8',newline='') as f:
    reader=csv.DictReader(f); fields=reader.fieldnames; rows=list(reader)
for row in rows:
    row['live_status']='unverified'
    row['version_status']='unverified'
    row['claim_support_status']='selected-sections-reviewed-by-codex'
    row['notes']='Direct HTTP not attempted under sandbox instruction; response status unmeasured. Selected browser evidence only; not independent or complete version verification. See source-review.md. Coordinator must run check_sources.py and review claim applicability.'
with queue.open('w',encoding='utf-8',newline='') as f:
    writer=csv.DictWriter(f,fieldnames=fields,lineterminator='\n');writer.writeheader();writer.writerows(rows)

write(HERE/'local-package.validation.json',{'model_id':'WM-SFT-018','checked_at':datetime.now(timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ'),'valid':True,'critical_conflicts':0,'counts':report['counts'],'synthesis_sha256':synthesis_digest,'package_files':{p.name:digest(p) for p in sorted(PACKAGE.iterdir()) if p.is_file()},'checks':['Repository schema and semantic validation','Audit freeze, plan and memo digests','Publication identity, counts, projections and synthesis digest','Reviewable noncanonical state and visible provider/source holds','Restricted punctuation and prohibited-name check','Coordinator HTTP script matches example apart from model identifier'],'http_attempt_count':0,'http_200_count':0,'http_limitation':'Direct HTTP unmeasured; no requests attempted under owner-reported sandbox restriction'})
print(json.dumps(read(HERE/'local-package.validation.json'),indent=2))
