"""Verify and document only WM-ACT-013 and its local publication folder."""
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
PACKAGE=ROOT/'publications/wm-act-013-maintenance'
sys.path.insert(0,str(ROOT/'tools'))
from validate_model_research import validate
def read(path):
    return json.loads(path.read_text(encoding='utf-8'))
def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()
def write(name,value):
    (HERE/name).write_text(json.dumps(value,ensure_ascii=True,indent=2)+'\n',encoding='utf-8')

# Generated display punctuation is normalized without changing synthesis bytes.
page=PACKAGE/'index.html'
text=page.read_text(encoding='utf-8')
for old,new in [('\u00b7','-'),('\u2026','...'),('\u2190','&lt;-'),('\u2013','-'),('\u2014','-'),('\u2018',"'"),('\u2019',"'"),('\u201c','"'),('\u201d','"')]:
    text=text.replace(old,new)
text=text.replace('<strong>Published.</strong>','<strong>Local publication package.</strong>')
page.write_text(text,encoding='utf-8')
agents=PACKAGE/'AGENTS.md'
text=agents.read_text(encoding='utf-8')
text=text.replace('Preserve\n   immutable history and resolvable references.','Preserve\n   required history and resolvable references subject to lawful retention and disposal.')
if '## Local package assurance' not in text:
    text+='\n## Local package assurance\n\nThis is a locally generated, noncanonical reviewable draft. Publication status\nis the package lifecycle, not a claim of remote availability. Codex is the sole\nactive provider. Claude and Grok were skipped with zero attempts under the\nowner-authorized waiver. The separate no-tools self-audit is not independent\nexternal review.\n\nIndependent review, source/version verification, qualified asset and jurisdiction\nprofiles, and executable schemas and mappings remain holds. Direct HTTP was\nnot attempted under the owner-reported sandbox restriction; all seven source\nstatuses are unmeasured. The coordinator checker is in the model run directory.\nSee spec.yaml for complete holds and the protected maintenance boundaries.\n'
agents.write_text(text,encoding='utf-8')

queue=HERE/'source-verification.csv'
with queue.open(encoding='utf-8',newline='') as handle:
    reader=csv.DictReader(handle); fields=reader.fieldnames; rows=list(reader)
for row in rows:
    row['notes']='Selected official browser evidence reviewed by Codex only; see source-review.md. Direct HTTP not attempted: status unmeasured under owner-reported sandbox restriction. Current version, complete claim support and independent verification remain open.'
with queue.open('w',encoding='utf-8',newline='') as handle:
    writer=csv.DictWriter(handle,fieldnames=fields,lineterminator='\n');writer.writeheader();writer.writerows(rows)

result=read(HERE/'synthesis.result.json')
validation=validate(result,'WM-ACT-013')
assert validation==read(HERE/'synthesis.validation.json') and validation['valid']
adjudication=read(HERE/'adjudication.json')
assert not adjudication['critical_conflicts'] and adjudication['reviewable']
manifest=read(PACKAGE/'publication.json')
spec=json.loads((PACKAGE/'spec.yaml').read_text(encoding='utf-8').split('\n',1)[1])
sha=digest(HERE/'synthesis.result.json')
assert manifest['synthesis_sha256']==spec['publication']['synthesisSha256']==sha
assert manifest['statistics']==validation['counts']
assert manifest['model_id']=='WM-ACT-013' and manifest['slug']==PACKAGE.name
assert manifest['review_state']=='reviewable-draft' and not manifest['canonical_publishable']
assert spec['structure']==result['structure'] and spec['serviceLayers']==result['service_layers']
assert all(h in spec['researchAdjudication']['publicationHolds'] for h in manifest['publication_holds'])
assert all(h in html.unescape(page.read_text(encoding='utf-8')) for h in manifest['publication_holds'])
freeze=read(HERE/'audit-freeze.json')
for name,expected in freeze['sha256'].items():
    assert digest(HERE/name)==expected,name
audit=read(HERE/'adjudication-run.manifest.json')
assert audit['output_sha256']==digest(HERE/'synthesis-plan.json')
assert audit['audit_memo_sha256']==digest(HERE/'no-tools-audit.md')
expected_checker=(ROOT/'research/runs/wm-pol-017/check_sources.py').read_text(encoding='utf-8').replace('WM-POL-017','WM-ACT-013')
assert (HERE/'check_sources.py').read_text(encoding='utf-8')==expected_checker
for folder in (HERE,PACKAGE):
    for file in folder.iterdir():
        if file.is_file():
            content=file.read_text(encoding='utf-8')
            assert not re.search('[\u2010-\u2015\u2018-\u201f\u00ab\u00bb]',content),file
            assert content.isascii(),file
write('local-package.validation.json',{'model_id':'WM-ACT-013','checked_at':datetime.now(timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ'),'valid':True,'critical_conflicts':0,'counts':validation['counts'],'synthesis_sha256':sha,'package_files':{f.name:digest(f) for f in PACKAGE.iterdir() if f.is_file()},'checks':['Repository research schema and semantic validation','Frozen audit evidence and plan/memo digests','Publication identity, statistics and synthesis digest','Exact structure and service-layer projection','All holds visible in specification and human card','Noncanonical reviewable state and local-only assurance','ASCII punctuation across run and package','Coordinator checker matches reference except model ID'],'direct_http_attempt_count':0,'http_200_count':0,'source_status':'unmeasured'})
print(json.dumps({'valid':True,'critical_conflicts':0,'counts':validation['counts'],'publication_folder':str(PACKAGE.relative_to(ROOT))},indent=2))
