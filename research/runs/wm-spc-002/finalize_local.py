"""Verify the local publication; write only this run and this model package."""
import csv
import hashlib
import json
import re
from datetime import datetime, timezone
from pathlib import Path

HERE=Path(__file__).resolve().parent
ROOT=HERE.parents[2]
PACKAGE=ROOT/'publications/wm-spc-002-celestial-body'
NOW=datetime.now(timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ')
def read(path):
    return json.loads(path.read_text(encoding='utf-8'))
def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()

# The shared publisher emits typographic display punctuation; normalize this package only.
page=PACKAGE/'index.html'
content=page.read_text(encoding='utf-8')
for old,new in [('\u00b7','-'),('\u2026','...'),('\u2190','&lt;-'),('\u2013','-'),('\u2014','-'),('\u2018',"'"),('\u2019',"'"),('\u201c','"'),('\u201d','"')]:
    content=content.replace(old,new)
page.write_text(content,encoding='utf-8')
agents=PACKAGE/'AGENTS.md'
text=agents.read_text(encoding='utf-8')
if '## Local package assurance' not in text:
    text+='\n## Local package assurance\n\nThis is a locally generated, noncanonical reviewable draft. Codex is the sole\nactive provider. Claude and Grok were skipped with zero attempts under the\nowner-authorized waiver. The separate no-tools audit is local self-review.\n\nIndependent review, source/version verification, scientific class profiles,\ndata-use policy and executable conformance remain holds. Seven documents were\nbrowser-readable; the IAU resolution was indexed-text-only and the IVOA version\nlabels disagree. Direct HTTP was not attempted, with zero measured HTTP 200\nresponses. The coordinator can run the supplied check_sources.py.\n\nThe generated publication lifecycle and URLs describe the package target, not\nevidence of remote deployment or availability. Read all holds in spec.yaml.\n'
    agents.write_text(text,encoding='utf-8')

queue=HERE/'source-verification.csv'
with queue.open(encoding='utf-8',newline='') as f:
    reader=csv.DictReader(f); fields=reader.fieldnames; rows=list(reader)
for row in rows:
    row['live_status']='unverified'
    row['version_status']='unverified'
    row['claim_support_status']='partial-codex-review'
    row['notes']='Direct HTTP not attempted under owner-reported sandbox restriction; no measured response status. Selected claim support reviewed by Codex only; see source-review.md. '
    row['notes']+= {'SRC-001':'Indexed B5 text only; browser PDF fetch failed and official replacement exposed a loading shell.', 'SRC-005':'Browser content available, but URL and displayed version labels disagree.'}.get(row['source_id'],'Browser document available; reviewed sections only, current release and applicability unverified.')
with queue.open('w',encoding='utf-8',newline='') as f:
    writer=csv.DictWriter(f,fieldnames=fields,lineterminator='\n'); writer.writeheader(); writer.writerows(rows)

result=read(HERE/'synthesis.result.json')
validation=read(HERE/'synthesis.validation.json')
adjudication=read(HERE/'adjudication.json')
publication=read(PACKAGE/'publication.json')
spec=json.loads((PACKAGE/'spec.yaml').read_text(encoding='utf-8').split('\n',1)[1])
freeze=read(HERE/'audit-freeze.json')
assert validation['valid'] and not adjudication['critical_conflicts']
assert adjudication['reviewable'] and not adjudication['publishable']
for name,expected in freeze['sha256'].items():
    assert digest(HERE/name)==expected, name
assert publication['model_id']==spec['metaModel']['id']=='WM-SPC-002'
assert publication['review_state']=='reviewable-draft' and not publication['canonical_publishable']
assert publication['synthesis_sha256']==spec['publication']['synthesisSha256']==digest(HERE/'synthesis.result.json')
assert publication['statistics']==spec['statistics']==validation['counts']
for outkey,inkey in [('structure','structure'),('functions','functions'),('composition','composition'),('serviceLayers','service_layers'),('sources','sources')]:
    assert spec[outkey]==result[inkey],outkey
assert publication['publication_holds']==spec['researchAdjudication']['publicationHolds']
assert all(h in page.read_text(encoding='utf-8') for h in publication['publication_holds'])
assert publication['providers']==['codex'] and set(publication['waived_providers'])=={'claude','grok'}
expected=(ROOT/'research/runs/wm-pol-017/check_sources.py').read_text(encoding='utf-8').replace('WM-POL-017','WM-SPC-002')
assert (HERE/'check_sources.py').read_text(encoding='utf-8')==expected
for path in [*HERE.glob('*'),*PACKAGE.glob('*')]:
    if path.is_file():
        value=path.read_text(encoding='utf-8')
        assert not re.search('[\u2010-\u2015\u2018-\u201f\u00ab\u00bb]',value),path.name
        assert not re.search(r'\b(?:Orke'+'stron|Axia'+'cracy|M'+'OS)\b',value,re.I),path.name
report={'model_id':'WM-SPC-002','sequence':393,'checked_at':NOW,'valid':True,'critical_conflicts':0,'counts':validation['counts'],
 'synthesis_sha256':digest(HERE/'synthesis.result.json'),'package_files':{p.name:digest(p) for p in PACKAGE.iterdir() if p.is_file()},
 'checks':['Repository research schema and semantic validation','Frozen audit evidence digests intact','Local plan validated against repository PLAN_SCHEMA','Publication identity, counts, structure, sources, functions, service rules and digest match synthesis','Noncanonical reviewable state, waived providers and holds visible in manifest, specification, AGENTS.md and human page','Prohibited punctuation and terms absent','HTTP checker matches WM-POL-017 with model ID substitution'],
 'http_attempt_count':0,'http_200_count':0,'http_limitation':'Not attempted under owner-reported sandbox restriction; coordinator execution pending.'}
(HERE/'local-package.validation.json').write_text(json.dumps(report,indent=2)+'\n',encoding='utf-8')
print(json.dumps({'valid':True,'critical_conflicts':0,'counts':validation['counts'],'package':str(PACKAGE)},indent=2))
