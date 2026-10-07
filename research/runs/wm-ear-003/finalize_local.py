"""Check and finalize only WM-EAR-003 research and its local package."""
import csv
import hashlib
import json
import re
from datetime import datetime, timezone
from pathlib import Path
HERE=Path(__file__).resolve().parent
ROOT=HERE.parents[2]
PACKAGE=ROOT/'publications/wm-ear-003-soil'
def read(path):
    return json.loads(path.read_text(encoding='utf-8'))
def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()

# Repository page renderer has typographic separators; normalize only display.
page=PACKAGE/'index.html'
content=page.read_text(encoding='utf-8')
for old,new in [('\u00b7','-'),('\u2026','...'),('\u2190','&lt;-'),('\u2013','-'),('\u2014','-'),('\u2018',"'"),('\u2019',"'"),('\u201c','"'),('\u201d','"')]:
    content=content.replace(old,new)
page.write_text(content,encoding='utf-8')
agents=PACKAGE/'AGENTS.md'
text=agents.read_text(encoding='utf-8')
if '## Local package assurance' not in text:
    text+='\n## Local package assurance\n\nThis is a locally generated reviewable draft, not evidence of a deployed page.\nCodex is the sole active provider. Claude and Grok were skipped under the\nowner-authorized waiver. The separate no-tools self-audit is not independent\nexternal review. Source/version verification, use-profile review and executable\nconformance remain holds. Direct HTTP checks were not attempted in the sandbox;\nzero HTTP 200 responses were measured. Preserve every hold in spec.yaml.\n'
    agents.write_text(text,encoding='utf-8')
queue=HERE/'source-verification.csv'
with queue.open(encoding='utf-8',newline='') as f:
    reader=csv.DictReader(f); fields=reader.fieldnames; rows=list(reader)
for row in rows:
    row['notes']='Browser content inspected at the level documented in source-review.md. Direct HTTP not attempted under owner-reported sandbox constraint; coordinator check pending. Independent substantive/version verification remains open.'
with queue.open('w',encoding='utf-8',newline='') as f:
    writer=csv.DictWriter(f,fieldnames=fields,lineterminator='\n');writer.writeheader();writer.writerows(rows)

result=read(HERE/'synthesis.result.json')
validation=read(HERE/'synthesis.validation.json')
adj=read(HERE/'adjudication.json')
pub=read(PACKAGE/'publication.json')
spec=json.loads((PACKAGE/'spec.yaml').read_text(encoding='utf-8').split('\n',1)[1])
assert validation['valid'] and not adj['critical_conflicts']
assert pub['model_id']=='WM-EAR-003' and pub['slug']=='wm-ear-003-soil'
assert pub['review_state']=='reviewable-draft' and not pub['canonical_publishable']
assert pub['providers']==['codex'] and set(pub['waived_providers'])=={'claude','grok'}
assert pub['statistics']==validation['counts']==spec['statistics']
assert pub['synthesis_sha256']==spec['publication']['synthesisSha256']==digest(HERE/'synthesis.result.json')
for outkey,inkey in [('structure','structure'),('serviceLayers','service_layers'),('functions','functions'),('composition','composition'),('model','model'),('sources','sources')]:
    assert spec[outkey]==result[inkey],outkey
assert pub['publication_holds']==spec['researchAdjudication']['publicationHolds']==adj['publication_holds']
for hold in pub['publication_holds']:
    assert hold in content, 'Hold missing from human page'
for name,expected in read(HERE/'audit-freeze.json')['sha256'].items():
    assert digest(HERE/name)==expected, name
manifest=read(HERE/'adjudication-run.manifest.json')
assert manifest['output_sha256']==digest(HERE/'synthesis-plan.json')
assert manifest['audit_memo_sha256']==digest(HERE/'no-tools-audit.md')
original=(ROOT/'research/runs/wm-pol-017/check_sources.py').read_text(encoding='utf-8')
assert (HERE/'check_sources.py').read_text(encoding='utf-8')==original.replace('WM-POL-017','WM-EAR-003')
for file in PACKAGE.iterdir():
    if file.is_file():
        value=file.read_text(encoding='utf-8')
        assert value.isascii(), file
        assert not re.search('[\u2010-\u2015\u2018-\u201f\u00ab\u00bb]',value),file
assert not any(item['required'] for item in result['composition'])
report=dict(model_id='WM-EAR-003',checked_at=datetime.now(timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ'),valid=True,critical_conflicts=0,counts=validation['counts'],synthesis_sha256=digest(HERE/'synthesis.result.json'),package_files={file.name:digest(file) for file in PACKAGE.iterdir() if file.is_file()},checks=['Repository schema and semantic gates passed','Frozen audit evidence and plan digests intact','Publication projections and statistics match synthesis','Provider waiver and all holds visible in manifest, specification, page and bootstrap','Source checker matches reference logic with only model ID substitution','Package ASCII punctuation and optional candidate bindings'],http_attempted_count=0,http_200_count=0,http_limitation='Direct HTTP not attempted; coordinator verification pending',remote_availability_verified=False)
(HERE/'local-package.validation.json').write_text(json.dumps(report,indent=2)+'\n',encoding='utf-8')
print(json.dumps(report,indent=2))
