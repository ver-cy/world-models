"""Verify and annotate this run and its package without shared-file writes."""
import csv
import hashlib
import html
import json
import re
from datetime import datetime, timezone
from pathlib import Path
HERE=Path(__file__).resolve().parent
ROOT=HERE.parents[2]
PACKAGE=ROOT/'publications/wm-sft-003-api-interface-contract'
NOW=datetime.now(timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ')

def read(path):
    return json.loads(path.read_text(encoding='utf-8'))
def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()

# The repository page template uses non-ASCII display punctuation. Normalize
# only the generated page, preserving all frozen research and semantic fields.
page=PACKAGE/'index.html'
content=page.read_text(encoding='utf-8')
for old,new in [('\u00b7','-'),('\u2026','...'),('\u2190','&lt;-'),('\u2013','-'),('\u2014','-'),('\u2018',"'"),('\u2019',"'"),('\u201c','"'),('\u201d','"')]:
    content=content.replace(old,new)
page.write_text(content,encoding='utf-8')
agents=PACKAGE/'AGENTS.md'
text=agents.read_text(encoding='utf-8')
if '## Local package assurance' not in text:
    text+='\n## Local package assurance\n\nThis is a locally generated, noncanonical reviewable draft. Codex was the sole\nresearch provider. Claude and Grok were skipped with zero attempts under the\nowner-authorized waiver. The separate local no-tools self-audit is not an\nindependent second-provider review.\n\nIndependent review, source/version verification, adoption profiles and executable\nconformance remain holds. Direct HTTP was not attempted under the owner-reported\nsandbox block; all source statuses are unmeasured. Browser-selected text review\nis recorded separately in the run evidence. See spec.yaml for complete holds.\nLocal package generation does not establish remote availability.\n'
    agents.write_text(text,encoding='utf-8')

queue=HERE/'source-verification.csv'
with queue.open(encoding='utf-8',newline='') as f:
    reader=csv.DictReader(f); fields=reader.fieldnames; rows=list(reader)
for row in rows:
    row['notes']='Selected official browser text reviewed by Codex; see source-review.md. Direct HTTP not attempted under owner-reported sandbox block; status unmeasured. Coordinator check_sources.py prepared. Version currency, errata and full claim support unverified.'
with queue.open('w',encoding='utf-8',newline='') as f:
    writer=csv.DictWriter(f,fieldnames=fields,lineterminator='\n'); writer.writeheader(); writer.writerows(rows)

result=read(HERE/'synthesis.result.json')
validation=read(HERE/'synthesis.validation.json')
adjudication=read(HERE/'adjudication.json')
manifest=read(PACKAGE/'publication.json')
spec=json.loads((PACKAGE/'spec.yaml').read_text(encoding='utf-8').split('\n',1)[1])
assert validation['valid'] and not adjudication['critical_conflicts']
assert manifest['model_id']==spec['metaModel']['id']=='WM-SFT-003'
assert manifest['synthesis_sha256']==spec['publication']['synthesisSha256']==digest(HERE/'synthesis.result.json')
assert manifest['review_state']=='reviewable-draft' and not manifest['canonical_publishable']
assert manifest['statistics']==spec['statistics']==validation['counts']
for key, projection in [('model','model'),('sources','sources'),('structure','structure'),('functions','functions'),('composition','composition'),('service_layers','serviceLayers'),('coverage','coverage')]:
    assert result[key]==spec[projection], key
assert manifest['providers']==['codex'] and set(manifest['waived_providers'])=={'claude','grok'}
for hold in manifest['publication_holds']:
    assert hold in spec['researchAdjudication']['publicationHolds']
    assert hold in html.unescape(content), 'Hold missing from human page'
for name,expected in read(HERE/'audit-freeze.json')['sha256'].items():
    assert digest(HERE/name)==expected, name
assert digest(HERE/'synthesis-plan.json')==read(HERE/'adjudication-run.manifest.json')['output_sha256']
checker=(ROOT/'research/runs/wm-pol-017/check_sources.py').read_text(encoding='utf-8').replace('WM-POL-017','WM-SFT-003')
assert (HERE/'check_sources.py').read_text(encoding='utf-8')==checker
for file in list(HERE.iterdir())+list(PACKAGE.iterdir()):
    if file.is_file():
        value=file.read_text(encoding='utf-8')
        assert not re.search('[\u2010-\u2015\u2018-\u201f\u00ab\u00bb]',value),file
        assert value.isascii(),file
report=dict(model_id='WM-SFT-003',sequence=278,checked_at=NOW,valid=True,critical_conflicts=0,counts=validation['counts'],synthesis_sha256=digest(HERE/'synthesis.result.json'),package_files={file.name:digest(file) for file in PACKAGE.iterdir() if file.is_file()},checks=['Research schema and semantic validation','Frozen evidence and adjudication plan hashes intact','Publication identity, counts and synthesis digest','All semantic projections equal synthesis','Provider waiver and all holds visible in specification, manifest and human card','Local assurance explicit in AGENTS.md','ASCII content and plain punctuation','Coordinator source checker matches precedent except model ID'],source_http_attempts=0,http_200_count=0,source_http_status='unmeasured; not attempted',shared_files_written=False,git_invoked=False,deployment_performed=False)
(HERE/'local-package.validation.json').write_text(json.dumps(report,indent=2)+'\n',encoding='utf-8')
print(json.dumps(report,indent=2))
