"""Normalize and verify only this publication and its per-model handoff."""
import csv
import hashlib
import json
import re
from datetime import datetime, timezone
from pathlib import Path

HERE=Path(__file__).resolve().parent
ROOT=HERE.parents[2]
PACKAGE=ROOT/'publications/wm-pol-003-election'
def read(p): return json.loads(p.read_text(encoding='utf-8'))
def digest(p): return hashlib.sha256(p.read_bytes()).hexdigest()
def write(n,v): (HERE/n).write_text(json.dumps(v,ensure_ascii=True,indent=2)+'\n',encoding='utf-8')
def normalize(t):
    for a,b in [('\u00b7','-'),('\u2026','...'),('\u2190','&lt;-'),('\u2013','-'),('\u2014','-'),('\u2018',"'"),('\u2019',"'"),('\u201c','"'),('\u201d','"'),('\u00ab','"'),('\u00bb','"')]: t=t.replace(a,b)
    return t

page=PACKAGE/'index.html'
page.write_text(normalize(page.read_text(encoding='utf-8')),encoding='utf-8')
agents=PACKAGE/'AGENTS.md'
agents.write_text(normalize(agents.read_text(encoding='utf-8'))+'''
## Local package assurance

This is a locally generated, noncanonical reviewable draft. Remote availability
has not been checked. Codex is the sole active research provider; Claude and
Grok were skipped under the owner-authorized waiver. The separate local
no-tools self-audit is not independent external review.

Independent review, source/version verification, qualified jurisdiction-profile
review and executable conformance remain holds. Direct HTTP was not attempted
under the owner-reported sandbox restriction. Source status is unmeasured.
Consult the full holds in spec.yaml and the per-model research handoff.

All listed functions are proposed local evidence operations. They cannot
register or exclude voters, adjudicate ballots, certify results, exercise
electoral authority or seat officeholders. Operational instance use requires
typed schemas, verified rule profiles and explicit responsible authority.
''',encoding='utf-8')

queue=HERE/'source-verification.csv'
with queue.open(encoding='utf-8',newline='') as f:
    reader=csv.DictReader(f); fields=reader.fieldnames; rows=list(reader)
for row in rows:
    row['notes']='Browser text accessible; selected cited concepts reviewed by Codex only. Direct HTTP not attempted under owner-reported sandbox restriction; status, redirects and body hash unmeasured. Current version, legal applicability and independent verification remain open. See source-review.md.'
with queue.open('w',encoding='utf-8',newline='') as f:
    writer=csv.DictWriter(f,fieldnames=fields,lineterminator='\n'); writer.writeheader(); writer.writerows(rows)

result=read(HERE/'synthesis.result.json')
validation=read(HERE/'synthesis.validation.json')
adjudication=read(HERE/'adjudication.json')
publication=read(PACKAGE/'publication.json')
spec=json.loads((PACKAGE/'spec.yaml').read_text(encoding='utf-8').split('\n',1)[1])
freeze=read(HERE/'audit-freeze.json')
errors=[]
def check(ok,msg):
    if not ok: errors.append(msg)
check(validation['valid'],'Invalid synthesis')
check(not adjudication['critical_conflicts'],'Critical conflicts exist')
check(publication['model_id']=='WM-POL-003','Wrong model')
check(publication['slug']=='wm-pol-003-election','Wrong slug')
check(publication['review_state']=='reviewable-draft' and not publication['canonical_publishable'],'Incorrect assurance')
check(publication['providers']==['codex'] and set(publication['waived_providers'])=={'claude','grok'},'Wrong provider contract')
check(publication['synthesis_sha256']==digest(HERE/'synthesis.result.json'),'Wrong synthesis digest')
check(publication['publication_holds']==adjudication['publication_holds']==spec['researchAdjudication']['publicationHolds'],'Hold propagation mismatch')
check(publication['statistics']==validation['counts']==spec['statistics'],'Count mismatch')
for k in ['model','sources','structure','functions','composition','coverage']:
    check(spec[k]==result[k],'Projection mismatch: '+k)
check(spec['serviceLayers']==result['service_layers'],'Service layer mismatch')
for n,h in freeze['sha256'].items(): check(digest(HERE/n)==h,'Frozen evidence changed: '+n)
checker=(ROOT/'research/runs/wm-pol-017/check_sources.py').read_text(encoding='utf-8').replace('WM-POL-017','WM-POL-003')
check((HERE/'check_sources.py').read_text(encoding='utf-8')==checker,'Coordinator checker differs from precedent')
for folder in [HERE,PACKAGE]:
    for p in folder.rglob('*'):
        if p.is_file() and p.suffix in ['.md','.json','.yaml','.html','.csv','.py']:
            content=p.read_text(encoding='utf-8')
            check(not any(c in content for c in '\u2010\u2011\u2012\u2013\u2014\u2015\u2018\u2019\u201c\u201d\u00ab\u00bb'),'Non-plain punctuation: '+p.name)
for hold in ['Independent external review','Live source and version','Qualified jurisdiction-profile','Nested instance schemas']:
    check(hold in page.read_text(encoding='utf-8'),'Missing visible hold: '+hold)
write('local-package.validation.json',dict(model_id='WM-POL-003',checked_at=datetime.now(timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ'),valid=not errors,errors=errors,critical_conflicts=len(adjudication['critical_conflicts']),counts=validation['counts'],review_state=publication['review_state'],canonical_publishable=publication['canonical_publishable'],checks=['Research schema and semantic validation','Frozen evidence hashes','Publication digest and complete projection equivalence','Provider waiver and holds in manifest, AI spec and human page','Counts and plain punctuation','Coordinator checker matches precedent except model ID'],direct_http_status='unmeasured; zero attempts',files={p.name:digest(p) for p in PACKAGE.iterdir() if p.is_file()}))
if errors: raise SystemExit('\n'.join(errors))
print(json.dumps(dict(valid=True,counts=validation['counts'],critical_conflicts=0,package=str(PACKAGE))))
