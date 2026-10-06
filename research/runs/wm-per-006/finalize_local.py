"""Verify and finish only the WM-PER-006 run and its local package."""
import csv
import hashlib
import json
import re
from datetime import datetime, timezone
from pathlib import Path
HERE=Path(__file__).resolve().parent
ROOT=HERE.parents[2]
PACKAGE=ROOT/'publications/wm-per-006-life-event-civil-status'
def read(path): return json.loads(path.read_text(encoding='utf-8'))
def digest(path): return hashlib.sha256(path.read_bytes()).hexdigest()
def write(name,value): (HERE/name).write_text(json.dumps(value,ensure_ascii=True,indent=2)+'\n',encoding='utf-8')

# Repository renderer display punctuation must obey this run's owner override.
page=PACKAGE/'index.html'
text=page.read_text(encoding='utf-8')
for old,new in [('\u00b7','-'),('\u2026','...'),('\u2190','&lt;-'),('\u2013','-'),('\u2014','-'),('\u2018',"'"),('\u2019',"'"),('\u201c','"'),('\u201d','"')]:
    text=text.replace(old,new)
page.write_text(text,encoding='utf-8')
agents=PACKAGE/'AGENTS.md'
text=agents.read_text(encoding='utf-8')
if '## Local package assurance' not in text:
    text+='\n## Local package assurance\n\nThis is a locally generated, noncanonical reviewable draft. Codex is the sole\nactive provider. Claude and Grok were skipped with zero attempts under the\nowner-authorized waiver; the separate local self-audit is not independent review.\nIndependent review, source/version verification, qualified legal profiles and\nexecutable conformance remain holds. Direct HTTP checks were not attempted under\nthe owner-reported sandbox restriction; no HTTP status was measured. Seven\nsources had substantive browser content and two had indexed evidence only.\nPreserve the full holds in spec.yaml. Local generation does not establish remote\navailability. Follow the scoped retention rules rather than interpreting history\npreservation as permission to retain personal payload indefinitely.\n'
    agents.write_text(text,encoding='utf-8')

queue=HERE/'source-verification.csv'
with queue.open(encoding='utf-8',newline='') as f:
    reader=csv.DictReader(f); fields=reader.fieldnames; rows=list(reader)
for row in rows:
    row['notes']='No direct HTTP attempt or measured status; coordinator checker ready. Selected claim support reviewed by Codex only; see source-review.md. '+('Official indexed evidence only; full/current text unresolved.' if row['source_id'] in ['SRC-004','SRC-007'] else 'Substantive browser document available; selected passages reviewed, version/applicability verification pending.')
with queue.open('w',encoding='utf-8',newline='') as f:
    writer=csv.DictWriter(f,fieldnames=fields,lineterminator='\n');writer.writeheader();writer.writerows(rows)

result=read(HERE/'synthesis.result.json')
validation=read(HERE/'synthesis.validation.json')
adjudication=read(HERE/'adjudication.json')
manifest=read(PACKAGE/'publication.json')
spec=json.loads((PACKAGE/'spec.yaml').read_text(encoding='utf-8').split('\n',1)[1])
freeze=read(HERE/'audit-freeze.json')
for name,expected in freeze['sha256'].items(): assert digest(HERE/name)==expected,name
audit=read(HERE/'adjudication-run.manifest.json')
assert audit['output_sha256']==digest(HERE/'synthesis-plan.json')
assert audit['audit_memo_sha256']==digest(HERE/'no-tools-audit.md')
assert validation['valid'] and not adjudication['critical_conflicts']
assert manifest['review_state']=='reviewable-draft' and not manifest['canonical_publishable']
assert manifest['statistics']==validation['counts']==spec['statistics']
assert manifest['synthesis_sha256']==spec['publication']['synthesisSha256']==digest(HERE/'synthesis.result.json')
assert spec['model']==result['model'] and spec['model']['model_id']=='WM-PER-006'
for sk,rk in [('structure','structure'),('serviceLayers','service_layers'),('functions','functions'),('composition','composition'),('sources','sources')]: assert spec[sk]==result[rk],sk
assert manifest['providers']==['codex'] and set(manifest['waived_providers'])=={'claude','grok'}
for hold in manifest['publication_holds']:
    assert hold in spec['researchAdjudication']['publicationHolds']
    assert hold in (PACKAGE/'index.html').read_text(encoding='utf-8')
assert (HERE/'check_sources.py').read_text(encoding='utf-8')==(ROOT/'research/runs/wm-pol-017/check_sources.py').read_text(encoding='utf-8').replace('WM-POL-017','WM-PER-006')
for folder in [HERE,PACKAGE]:
    for file in folder.iterdir():
        if file.is_file():
            content=file.read_text(encoding='utf-8')
            assert not re.search('[\u2010-\u2015\u2018-\u201f\u00ab\u00bb]',content),file
            assert content.isascii(),file
report=dict(model_id='WM-PER-006',sequence=261,checked_at=datetime.now(timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ'),valid=True,critical_conflicts=0,counts=validation['counts'],synthesis_sha256=digest(HERE/'synthesis.result.json'),package_files={f.name:digest(f) for f in PACKAGE.iterdir() if f.is_file()},checks=['Repository schema and semantic validation','Frozen audit input and plan/memo digests intact','Publication identity, counts, digest and exact projections','Reviewable noncanonical state and visible holds','ASCII punctuation in run and publication files','Coordinator checker matches example apart from model ID'],direct_http_attempt_count=0,http_200_count=0,limitations=['No HTTP status measured; coordinator verification pending','No runtime conformance or qualified legal applicability certification'])
write('local-package.validation.json',report)
print(json.dumps(report,indent=2))
