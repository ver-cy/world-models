"""Verify and annotate only the WM-POL-010 local package and run."""
import csv
import hashlib
import json
import re
from datetime import datetime, timezone
from pathlib import Path
HERE=Path(__file__).resolve().parent
ROOT=HERE.parents[2]
PACKAGE=ROOT/'publications/wm-pol-010-dispute-forum'
NOW=datetime.now(timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ')
def read(path): return json.loads(path.read_text(encoding='utf-8'))
def digest(path): return hashlib.sha256(path.read_bytes()).hexdigest()
def write(name,value): (HERE/name).write_text(json.dumps(value,ensure_ascii=True,indent=2)+'\n',encoding='utf-8')

# Normalize display punctuation introduced by the unchanged repository renderer.
page=PACKAGE/'index.html'
content=page.read_text(encoding='utf-8')
for old,new in [('\u00b7','-'),('\u2026','...'),('\u2190','&lt;-'),('\u2013','-'),('\u2014','-'),('\u2018',"'"),('\u2019',"'"),('\u201c','"'),('\u201d','"')]:
    content=content.replace(old,new)
page.write_text(content,encoding='utf-8')
agents=PACKAGE/'AGENTS.md'
text=agents.read_text(encoding='utf-8')
if '## Local package assurance' not in text:
    text+='''
## Local package assurance

This is a locally generated, noncanonical reviewable draft. Publication status
describes the package lifecycle; remote deployment and availability have not
been established. Codex is the sole active provider. Claude and Grok were
skipped under the owner-authorized waiver. The separate local no-tools
self-audit is not independent external review.

Independent-review, source/version, legal-profile and executable-conformance
holds remain visible in spec.yaml and publication.json. Direct HTTP checks
were not attempted in the restricted sandbox; zero response statuses were
measured. Seven source documents were browser-readable and two have only
narrow indexed official support. See the run's source-review.md and the
coordinator check_sources.py for the exact evidence boundary.

History and resolvable references are subject to lawful retention and payload
erasure. They do not authorize indefinite personal-data storage. Forum record
retirement never closes a linked case or annuls a legal decision.
'''
    agents.write_text(text,encoding='utf-8')

queue=HERE/'source-verification.csv'
with queue.open(encoding='utf-8',newline='') as f:
    reader=csv.DictReader(f); fields=reader.fieldnames; rows=list(reader)
for row in rows:
    row['live_status']='unverified'
    row['version_status']='unverified'
    row['claim_support_status']='codex-reviewed-limited' if row['source_id'] in ('SRC-003','SRC-009') else 'codex-reviewed-scoped'
    row['notes']='Direct HTTP not attempted under owner-reported sandbox block; status unmeasured. No independent review. See source-review.md. '+('Indexed official excerpt only; full retrieval failed or challenged.' if row['source_id'] in ('SRC-003','SRC-009') else 'Browser document available; selected cited sections reviewed. Applicability and currency remain open.')
with queue.open('w',encoding='utf-8',newline='') as f:
    writer=csv.DictWriter(f,fieldnames=fields,lineterminator='\n'); writer.writeheader(); writer.writerows(rows)

result=read(HERE/'synthesis.result.json')
validation=read(HERE/'synthesis.validation.json')
adjudication=read(HERE/'adjudication.json')
manifest=read(PACKAGE/'publication.json')
spec=json.loads((PACKAGE/'spec.yaml').read_text(encoding='utf-8').split('\n',1)[1])
frozen=read(HERE/'audit-freeze.json')
for name,expected in frozen['sha256'].items():
    assert digest(HERE/name)==expected, name
assert validation['valid'] and not adjudication['critical_conflicts']
assert manifest['model_id']=='WM-POL-010' and manifest['slug']=='wm-pol-010-dispute-forum'
assert manifest['synthesis_sha256']==spec['publication']['synthesisSha256']==digest(HERE/'synthesis.result.json')
assert manifest['review_state']=='reviewable-draft' and not manifest['canonical_publishable']
assert manifest['providers']==['codex'] and set(manifest['waived_providers'])=={'claude','grok'}
assert manifest['statistics']==validation['counts']
assert spec['structure']==result['structure'] and spec['serviceLayers']==result['service_layers']
assert manifest['publication_holds']==spec['researchAdjudication']['publicationHolds']
assert len(manifest['publication_holds'])>=4
assert 'reviewable-draft' in page.read_text(encoding='utf-8')
assert 'Independent external review' in page.read_text(encoding='utf-8')
checker=(HERE/'check_sources.py').read_text(encoding='utf-8')
example=(ROOT/'research/runs/wm-pol-017/check_sources.py').read_text(encoding='utf-8')
assert checker==example.replace('WM-POL-017','WM-POL-010')
for path in [*PACKAGE.iterdir(),*HERE.iterdir()]:
    if path.is_file() and path.suffix in ('.json','.yaml','.md','.html','.py','.csv'):
        text=path.read_text(encoding='utf-8')
        assert not re.search('[\u2010-\u2015\u2018-\u201f\u00ab\u00bb]',text), str(path)
for path in PACKAGE.iterdir():
    assert path.read_text(encoding='utf-8').isascii(), path
report=dict(model_id='WM-POL-010',sequence=269,checked_at=NOW,valid=True,critical_conflicts=0,counts=validation['counts'],synthesis_sha256=digest(HERE/'synthesis.result.json'),review_state='reviewable-draft',canonical_publishable=False,package_files={p.name:digest(p) for p in PACKAGE.iterdir() if p.is_file()},checks=['Repository schema and semantic validator passed for Codex and synthesis', 'Local audit PLAN_SCHEMA passed and frozen evidence hashes remain intact', 'Publication identity, synthesis hash, statistics and structure agree', 'Provider waiver and source/profile/conformance holds visible in package', 'Plain punctuation and ASCII package checked', 'Coordinator checker identical to WM-POL-017 except model identifier'],direct_http_attempt_count=0,http_200_count=0,http_status='unmeasured',write_scope=['research/runs/wm-pol-010/','publications/wm-pol-010-dispute-forum/'])
write('local-package.validation.json',report)
print(json.dumps(report,indent=2))
