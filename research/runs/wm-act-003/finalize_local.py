"""Verify only the WM-ACT-003 research and publication package."""
import csv
import hashlib
import json
import re
import sys
from datetime import datetime, timezone
from pathlib import Path

HERE=Path(__file__).resolve().parent
ROOT=HERE.parents[2]
PACKAGE=ROOT/'publications/wm-act-003-process-workflow'
sys.path.insert(0,str(ROOT/'tools'))
from validate_model_research import validate
def read(path):
    return json.loads(path.read_text(encoding='utf-8'))
def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()
def write(path,obj):
    path.write_text(json.dumps(obj,ensure_ascii=True,indent=2)+'\n',encoding='utf-8')

# Normalize publisher display punctuation inside the authorized package only.
page=PACKAGE/'index.html'
content=page.read_text(encoding='utf-8')
for old,new in [('\u00b7','-'),('\u2026','...'),('\u2190','&lt;-'),('\u2013','-'),('\u2014','-'),('\u2018',"'"),('\u2019',"'"),('\u201c','"'),('\u201d','"')]:
    content=content.replace(old,new)
page.write_text(content,encoding='utf-8')
agents=PACKAGE/'AGENTS.md'
text=agents.read_text(encoding='utf-8')
if '## Local package assurance' not in text:
    text+='\n## Local package assurance\n\nThis package was generated locally as a noncanonical reviewable draft. Codex\nwas the sole active research provider. Claude and Grok were skipped with zero\nattempts under the owner-authorized waiver. The separate local no-tools audit\nis a self-audit, not independent external review.\n\nIndependent review, source/version verification, qualified adoption profiles\nand executable conformance remain holds. Direct HTTP checks were not attempted\nunder the owner-reported sandbox restriction; no HTTP status was measured.\nThe coordinator can run the source checker in the research folder. See\n`spec.yaml` for full holds. Local generation does not establish remote availability.\n'
    agents.write_text(text,encoding='utf-8')
queue=HERE/'source-verification.csv'
with queue.open(encoding='utf-8',newline='') as handle:
    reader=csv.DictReader(handle); fields=reader.fieldnames; rows=list(reader)
for row in rows:
    row['notes']='Selected official content reviewed locally by Codex, not independently; see source-review.md. Direct HTTP not attempted under owner-reported sandbox restriction. Version, errata, licensing and complete claim-support checks remain open.'
with queue.open('w',encoding='utf-8',newline='') as handle:
    writer=csv.DictWriter(handle,fieldnames=fields,lineterminator='\n');writer.writeheader();writer.writerows(rows)

result=read(HERE/'synthesis.result.json')
validation=validate(result,'WM-ACT-003')
adjudication=read(HERE/'adjudication.json')
manifest=read(PACKAGE/'publication.json')
spec=json.loads((PACKAGE/'spec.yaml').read_text(encoding='utf-8').split('\n',1)[1])
assert validation['valid'] and not adjudication['critical_conflicts']
assert validation==read(HERE/'synthesis.validation.json')
assert manifest['synthesis_sha256']==spec['publication']['synthesisSha256']==digest(HERE/'synthesis.result.json')
assert manifest['model_id']==spec['metaModel']['id']=='WM-ACT-003'
assert manifest['statistics']==validation['counts']==spec['statistics']
assert manifest['review_state']=='reviewable-draft' and not manifest['canonical_publishable']
assert manifest['providers']==['codex'] and set(manifest['waived_providers'])=={'claude','grok'}
assert manifest['publication_holds']==spec['researchAdjudication']['publicationHolds']==adjudication['publication_holds']
for sk,rk in [('structure','structure'),('functions','functions'),('composition','composition'),('serviceLayers','service_layers'),('sources','sources')]:
    assert spec[sk]==result[rk],sk
freeze=read(HERE/'audit-freeze.json')
for name,expected in freeze['sha256'].items():
    assert digest(HERE/name)==expected,name
audit=read(HERE/'adjudication-run.manifest.json')
assert audit['output_sha256']==digest(HERE/'synthesis-plan.json')
assert audit['audit_memo_sha256']==digest(HERE/'no-tools-audit.md')
assert not audit['independent_external_review']
assert (HERE/'check_sources.py').read_text(encoding='utf-8')==(ROOT/'research/runs/wm-pol-017/check_sources.py').read_text(encoding='utf-8').replace('WM-POL-017','WM-ACT-003')
for file in PACKAGE.iterdir():
    content=file.read_text(encoding='utf-8')
    assert content.isascii(),file
    assert not re.search('[\u2010-\u2015\u2018-\u201f\u00ab\u00bb]',content),file
for file in HERE.iterdir():
    if file.suffix in {'.json','.md','.csv','.py'}:
        assert file.read_text(encoding='utf-8').isascii(),file
report=dict(model_id='WM-ACT-003',checked_at=datetime.now(timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ'),valid=True,critical_conflicts=0,counts=validation['counts'],package_files={f.name:digest(f) for f in PACKAGE.iterdir()},synthesis_sha256=digest(HERE/'synthesis.result.json'),checks=['Repository schema and semantic validation','Frozen evidence and audit manifest digests intact','Publication identity, counts, evidence and synthesis digest match','Research holds visible in manifest and AI specification','Structure, functions, composition, service rules and sources projected faithfully','ASCII punctuation in authored files and package','Source checker matches reference except model ID'],http_attempt_count=0,http_200_count=0,http_limitation='No origin response measured; coordinator verification pending',shared_integration='Deferred to coordinator; no shared file writes and no Git or remote operations performed')
write(HERE/'local-package.validation.json',report)
print(json.dumps(dict(valid=True,critical_conflicts=0,counts=validation['counts'],package=str(PACKAGE)),indent=2))
