"""Check and finalize only this run and its model publication package."""
import csv
import hashlib
import json
import re
import sys
from datetime import datetime, timezone
from pathlib import Path
HERE=Path(__file__).resolve().parent
ROOT=HERE.parents[2]
PACKAGE=ROOT/'publications/wm-eco-010-clearing-settlement'
sys.path.insert(0,str(ROOT/'tools'))
from validate_model_research import validate

def read(path): return json.loads(path.read_text(encoding='utf-8'))
def digest(path): return hashlib.sha256(path.read_bytes()).hexdigest()
def write(path,value): path.write_text(json.dumps(value,ensure_ascii=True,indent=2)+'\n',encoding='utf-8')

# Repository renderer punctuation is normalized only in this generated package.
page=PACKAGE/'index.html'
content=page.read_text(encoding='utf-8')
for old,new in [('\u00b7','-'),('\u2026','...'),('\u2190','&lt;-'),('\u2013','-'),('\u2014','-'),('\u2018',"'"),('\u2019',"'"),('\u201c','"'),('\u201d','"')]: content=content.replace(old,new)
page.write_text(content,encoding='utf-8')
agents=PACKAGE/'AGENTS.md'
text=agents.read_text(encoding='utf-8')
if '## Local package assurance' not in text:
    text+='\n## Local package assurance\n\nThis is a locally generated, noncanonical reviewable draft. Codex is the sole\nactive provider. Claude and Grok were skipped with zero attempts under the\nowner-authorized waiver. A separate local no-tools self-audit is not independent\nexternal review.\n\nIndependent review, live source/version verification, adopting legal and\noperating profiles, and executable conformance remain open holds. Direct HTTP\nwas not attempted in the restricted sandbox: zero attempts and zero measured\nHTTP 200 responses. The coordinator checker is in the research run folder.\nLocal package generation does not establish remote availability. Read all\nresearchAdjudication.publicationHolds in spec.yaml before use.\n'
    agents.write_text(text,encoding='utf-8')

queue=HERE/'source-verification.csv'
with queue.open(encoding='utf-8',newline='') as h:
    reader=csv.DictReader(h); fields=reader.fieldnames; rows=list(reader)
for row in rows:
    row['live_status']='unverified'
    row['version_status']='unverified'
    row['claim_support_status']='selected-claims-reviewed-by-codex'
    row['notes']='Substantive web-tool content read within source-review.md limits; no independent verification. Direct HTTP not attempted in sandbox; status unmeasured. Coordinator checker pending. '
    row['notes']+=('Original 1998 act only; full 2024 consolidation and current applicability unverified.' if row['source_id']=='SRC-004' else 'Current edition, operational profile and applicability still require verification.')
with queue.open('w',encoding='utf-8',newline='') as h:
    writer=csv.DictWriter(h,fieldnames=fields,lineterminator='\n'); writer.writeheader(); writer.writerows(rows)

result=read(HERE/'synthesis.result.json')
validation=validate(result,'WM-ECO-010')
write(HERE/'synthesis.validation.json',validation)
adjudication=read(HERE/'adjudication.json')
manifest=read(PACKAGE/'publication.json')
spec=json.loads((PACKAGE/'spec.yaml').read_text(encoding='utf-8').split('\n',1)[1])
assert validation['valid'] and not adjudication['critical_conflicts']
assert manifest['model_id']=='WM-ECO-010' and manifest['slug']==PACKAGE.name
assert manifest['review_state']=='reviewable-draft' and not manifest['canonical_publishable']
assert manifest['synthesis_sha256']==spec['publication']['synthesisSha256']==digest(HERE/'synthesis.result.json')
assert manifest['statistics']==validation['counts']
assert spec['structure']==result['structure'] and spec['serviceLayers']==result['service_layers']
assert spec['functions']==result['functions'] and spec['composition']==result['composition']
assert spec['sources']==result['sources'] and not spec['metaModel']['previousVersions']
assert manifest['providers']==['codex'] and manifest['waived_providers']==['claude','grok']
assert manifest['publication_holds']==spec['researchAdjudication']['publicationHolds']==adjudication['publication_holds']
import html
assert all(html.escape(hold) in content for hold in manifest['publication_holds'])
for name,expected in read(HERE/'audit-freeze.json')['sha256'].items():
    assert digest(HERE/name)==expected, 'Frozen input changed: '+name
assert (HERE/'check_sources.py').read_text(encoding='utf-8')==(ROOT/'research/runs/wm-pol-017/check_sources.py').read_text(encoding='utf-8').replace('WM-POL-017','WM-ECO-010')
for directory in (HERE,PACKAGE):
    for file in directory.iterdir():
        if not file.is_file(): continue
        text=file.read_text(encoding='utf-8')
        assert not re.search('[\u2010-\u2015\u2018-\u201f\u00ab\u00bb]',text),str(file)
        assert text.isascii(),str(file)
report={'model_id':'WM-ECO-010','checked_at':datetime.now(timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ'),'valid':True,'critical_conflicts':0,'counts':validation['counts'],'synthesis_sha256':digest(HERE/'synthesis.result.json'),'package_files':{p.name:digest(p) for p in PACKAGE.iterdir() if p.is_file()},'checks':['Repository schema and semantic validation','Frozen no-tools audit inputs unchanged','Publication model identity, counts and synthesis digest','Projected structure, functions, composition, sources and service rules equal synthesis','Noncanonical review state, provider waiver and holds present in manifest, specification and human card','No inherited ledger publication version','Checker identical to WM-POL-017 except model ID','ASCII punctuation throughout authored run and package'],'http_attempt_count':0,'http_200_count':0,'http_limitation':'Direct HTTP not attempted in sandbox; coordinator checker pending','write_scope':['research/runs/wm-eco-010/','publications/wm-eco-010-clearing-settlement/']}
write(HERE/'local-package.validation.json',report)
print(json.dumps({'valid':True,'counts':validation['counts'],'critical_conflicts':0,'publication':str(PACKAGE)},indent=2))
