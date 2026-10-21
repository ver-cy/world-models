"""Verify this local package and record handoff; never update shared state."""
import csv
import hashlib
import json
import re
import sys
from datetime import datetime, timezone
from pathlib import Path

HERE=Path(__file__).resolve().parent
ROOT=HERE.parents[2]
PACKAGE=ROOT/'publications/wm-mem-018-memory-trust-assessment'
sys.dont_write_bytecode=True
sys.path.insert(0,str(ROOT/'tools'))
from validate_model_research import validate

def read(path):
    return json.loads(path.read_text(encoding='utf-8'))
def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()
def write(name,value):
    (HERE/name).write_text(json.dumps(value,ensure_ascii=True,indent=2)+'\n',encoding='utf-8')

# Only normalize the generated human page's display punctuation.
page=PACKAGE/'index.html'
content=page.read_text(encoding='utf-8')
for old,new in [('\u00b7','-'),('\u2026','...'),('\u2190','&lt;-'),('\u2013','-'),('\u2014','-'),('\u2018',"'"),('\u2019',"'"),('\u201c','"'),('\u201d','"')]:
    content=content.replace(old,new)
page.write_text(content,encoding='utf-8')
agents=PACKAGE/'AGENTS.md'
text=agents.read_text(encoding='utf-8')
if '## Local package assurance' not in text:
    text+='\n## Local package assurance\n\nThis package was generated locally as a noncanonical reviewable draft. Codex\nis the sole active provider. Claude and Grok were skipped under the owner\noverride; the separate frozen no-tools audit is local self-review. Independent\nreview, live source/version verification, instance conformance and calibrated\nadopting profiles remain holds. Six sources were accessible as selected browser\ntext. Direct HTTP checks were not attempted in this sandbox. Package generation\ndoes not establish remote availability.\n\nPreserving history means preserving permitted revision relationships, not\nretaining sensitive payloads indefinitely. Apply the specification retention\nand lawful disposal rules, including minimal permitted tombstones.\n'
    agents.write_text(text,encoding='utf-8')

queue=HERE/'source-verification.csv'
with queue.open(encoding='utf-8',newline='') as f:
    reader=csv.DictReader(f);fields=reader.fieldnames;rows=list(reader)
for row in rows:
    row['live_status']='unverified-direct-http'
    row['version_status']='unverified'
    row['claim_support_status']='selected-passages-reviewed-by-codex'
    row['notes']='Browser text accessed 2026-10-21; selected claims only, not independent review. Direct HTTP not attempted due to owner-reported sandbox restriction. See source-review.md; coordinator to run check_sources.py and verify versions and applicability.'
with queue.open('w',encoding='utf-8',newline='') as f:
    writer=csv.DictWriter(f,fieldnames=fields,lineterminator='\n');writer.writeheader();writer.writerows(rows)

result=read(HERE/'synthesis.result.json')
validation=validate(result,'WM-MEM-018')
assert validation==read(HERE/'synthesis.validation.json') and validation['valid']
adjudication=read(HERE/'adjudication.json')
assert not adjudication['critical_conflicts']
manifest=read(PACKAGE/'publication.json')
spec=json.loads((PACKAGE/'spec.yaml').read_text(encoding='utf-8').split('\n',1)[1])
synthesis_digest=digest(HERE/'synthesis.result.json')
assert manifest['synthesis_sha256']==spec['publication']['synthesisSha256']==synthesis_digest
assert manifest['model_id']==spec['model']['model_id']=='WM-MEM-018'
assert manifest['review_state']=='reviewable-draft' and not manifest['canonical_publishable']
assert spec['publication']['publishableCanonical'] is False
assert manifest['providers']==['codex'] and set(manifest['waived_providers'])=={'claude','grok'}
assert manifest['statistics']==spec['statistics']==validation['counts']
for key,source_key in [('structure','structure'),('serviceLayers','service_layers'),('functions','functions'),('composition','composition'),('sources','sources')]:
    assert spec[key]==result[source_key],key
assert manifest['publication_holds']==spec['researchAdjudication']['publicationHolds']==adjudication['publication_holds']
freeze=read(HERE/'audit-freeze.json')
for name,sha in freeze['sha256'].items():
    assert digest(HERE/name)==sha,name
audit=read(HERE/'adjudication-run.manifest.json')
assert audit['output_sha256']==digest(HERE/'synthesis-plan.json')
assert audit['audit_memo_sha256']==digest(HERE/'no-tools-audit.md')
expected=(ROOT/'research/runs/wm-pol-017/check_sources.py').read_text(encoding='utf-8').replace('WM-POL-017','WM-MEM-018')
assert (HERE/'check_sources.py').read_text(encoding='utf-8')==expected
for path in PACKAGE.iterdir():
    text=path.read_text(encoding='utf-8')
    assert text.isascii(),path
    assert not re.search('[\u2010-\u2015\u2018-\u201f\u00ab\u00bb]',text),path
    assert not re.search(r'\b(?:Orkestron|Axiacracy|MOS)\b',text,re.I),path
assert 'reviewable-draft' in content and 'Publication holds' in content
write('local-package.validation.json',dict(model_id='WM-MEM-018',sequence=212,checked_at=datetime.now(timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ'),valid=True,critical_conflicts=0,counts=validation['counts'],synthesis_sha256=synthesis_digest,package_files={p.name:digest(p) for p in PACKAGE.iterdir()},checks=['Repository schema and semantic validation','Frozen evidence and audit-plan digest integrity','Publication identity, statistics and synthesis digest','Exact projection of structure, services, functions, references and sources','Visible waiver, holds and noncanonical reviewable state','ASCII package punctuation and prohibited-term check','Coordinator HTTP checker matches example except model ID'],direct_http_attempt_count=0,http_200_count=0,source_verification_complete=False,independent_external_review=False))
print(json.dumps({'valid':True,'critical_conflicts':0,'counts':validation['counts'],'publication':str(PACKAGE)}))
