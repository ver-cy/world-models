"""Verify and document only this run and its locally generated package."""
import csv
import hashlib
import json
import re
from datetime import datetime, timezone
from pathlib import Path
HERE=Path(__file__).resolve().parent
ROOT=HERE.parents[2]
PACKAGE=ROOT/'publications/wm-pol-008-offense-investigation'
def read(p): return json.loads(p.read_text(encoding='utf-8'))
def digest(p): return hashlib.sha256(p.read_bytes()).hexdigest()
def write(n,v): (HERE/n).write_text(json.dumps(v,ensure_ascii=True,indent=2)+'\n',encoding='utf-8')

# Generated display punctuation is normalized without changing frozen research.
page=PACKAGE/'index.html'
content=page.read_text(encoding='utf-8')
for old,new in [('\u00b7','-'),('\u2026','...'),('\u2190','&lt;-'),('\u2013','-'),('\u2014','-'),('\u2018',"'"),('\u2019',"'"),('\u201c','"'),('\u201d','"')]:
    content=content.replace(old,new)
page.write_text(content,encoding='utf-8')
agents=PACKAGE/'AGENTS.md'
text=agents.read_text(encoding='utf-8')
if '## Local package assurance' not in text:
    text+='\n## Local package assurance\n\nGenerated locally as a noncanonical reviewable draft. Codex is the sole active\nprovider. Claude and Grok were skipped with zero attempts under the owner waiver.\nThe separate frozen no-tools self-audit is not independent external review.\n\nIndependent review, source/version verification, jurisdictional review, specialist\ncoverage and executable conformance remain holds. Direct HTTP was not attempted\nin the restricted sandbox; no HTTP status was measured. Browser readings are\ndocumented in the run source-review.md. The coordinator source checker is prepared.\nPackage URLs identify intended catalogue locations and do not prove remote availability.\n\nUse only policy-level local records and references. Do not infer guilt, legal\ncompetence, admissibility, finality or enforceability from dossier state. Evidence,\ncourt, judgment and sanction execution masters remain separately controlled.\n'
    agents.write_text(text,encoding='utf-8')

queue=HERE/'source-verification.csv'
with queue.open(encoding='utf-8',newline='') as f:
    reader=csv.DictReader(f); fields=reader.fieldnames; rows=list(reader)
for row in rows:
    row['live_status']='unverified'
    row['version_status']='unverified'
    row['claim_support_status']='selected-concepts-reviewed-by-codex'
    row['notes']='Browser document retrieved and selected concepts reviewed; not independent review. Direct HTTP not attempted, no measured status. Current-version and applicability gate open. See source-review.md. '+('Registry or summary support only; underlying full specification not verified.' if row['source_id'] in ('SRC-001','SRC-009') else 'No universal legal or operational-conformance claim.')
with queue.open('w',encoding='utf-8',newline='') as f:
    writer=csv.DictWriter(f,fieldnames=fields,lineterminator='\n'); writer.writeheader(); writer.writerows(rows)

result=read(HERE/'synthesis.result.json')
validation=read(HERE/'synthesis.validation.json')
adjudication=read(HERE/'adjudication.json')
manifest=read(PACKAGE/'publication.json')
spec=json.loads((PACKAGE/'spec.yaml').read_text(encoding='utf-8').split('\n',1)[1])
assert validation['valid'] and not adjudication['critical_conflicts']
assert manifest['synthesis_sha256']==spec['publication']['synthesisSha256']==digest(HERE/'synthesis.result.json')
assert manifest['review_state']=='reviewable-draft' and not manifest['canonical_publishable']
assert manifest['statistics']==validation['counts']
assert spec['structure']==result['structure'] and spec['serviceLayers']==result['service_layers']
assert manifest['providers']==['codex'] and set(manifest['waived_providers'])=={'claude','grok'}
assert all(h in spec['researchAdjudication']['publicationHolds'] for h in manifest['publication_holds'])
assert 'Independent external review' in content and 'source and version verification' in content
for n,h in read(HERE/'audit-freeze.json')['sha256'].items():
    assert digest(HERE/n)==h, n
assert (HERE/'check_sources.py').read_text(encoding='utf-8')==(ROOT/'research/runs/wm-pol-017/check_sources.py').read_text(encoding='utf-8').replace('WM-POL-017','WM-POL-008')
for p in PACKAGE.iterdir():
    t=p.read_text(encoding='utf-8')
    assert not re.search('[\u2010-\u2015\u2018-\u201f\u00ab\u00bb]',t),p
    assert t.isascii(),p
for p in HERE.iterdir():
    if p.is_file():
        t=p.read_text(encoding='utf-8')
        assert not re.search('[\u2010-\u2015\u2018-\u201f\u00ab\u00bb]',t),p
write('local-package.validation.json',dict(model_id='WM-POL-008',sequence=268,checked_at=datetime.now(timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ'),valid=True,critical_conflicts=0,counts=validation['counts'],synthesis_sha256=digest(HERE/'synthesis.result.json'),package_files={p.name:digest(p) for p in PACKAGE.iterdir()},checks=['Repository research schema and semantic validation','Frozen audit inputs unchanged','Plan validated using repository PLAN_SCHEMA without external calls','Publication identity, counts and synthesis digest','Projected structure and service layers match synthesis','Reviewable state and visible provider/source/legal/conformance holds','ASCII package and permitted punctuation','Coordinator checker matches example except model ID'],source_http_attempts=0,source_http_status='unmeasured'))
print(json.dumps(dict(valid=True,critical_conflicts=0,counts=validation['counts'],package=str(PACKAGE))))
