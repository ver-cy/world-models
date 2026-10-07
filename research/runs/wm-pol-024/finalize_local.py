"""Verify and finalize only the WM-POL-024 run and local publication."""
import csv
import hashlib
import json
import re
from datetime import datetime, timezone
from pathlib import Path

HERE=Path(__file__).resolve().parent
ROOT=HERE.parents[2]
PACKAGE=ROOT/'publications/wm-pol-024-detention-custody'
NOW=datetime.now(timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ')
def read(path):
    return json.loads(path.read_text(encoding='utf-8'))
def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()
def write(name,value):
    (HERE/name).write_text(json.dumps(value,ensure_ascii=True,indent=2)+'\n',encoding='utf-8')

# Generated display punctuation only; never change frozen synthesis bytes.
page=PACKAGE/'index.html'
content=page.read_text(encoding='utf-8')
for old,new in [('\u00b7','-'),('\u2026','...'),('\u2190','&lt;-'),('\u2013','-'),('\u2014','-'),('\u2018',"'"),('\u2019',"'"),('\u201c','"'),('\u201d','"')]:
    content=content.replace(old,new)
page.write_text(content,encoding='utf-8')
agents=PACKAGE/'AGENTS.md'
content=agents.read_text(encoding='utf-8')
if '## Local package assurance' not in content:
    content+='\n## Local package assurance\n\nLocal generation only; remote availability is unverified. The package is a\nnoncanonical reviewable draft. Codex is the sole active provider; Claude and\nGrok were skipped with zero attempts under the owner-authorized waiver. The\nseparate local no-tools self-audit is not independent external review.\n\nIndependent review, live source/version verification, jurisdiction and\nspecialist profiles, and executable conformance remain holds. Six source\ndocuments were browser-readable; one directive has only selected official\nindexed excerpts. Direct HTTP checks were not attempted under the reported\nsandbox restriction, and no direct response status was measured.\n\n## Custody-specific limits\n\nUse policy-level evidence only. Do not execute detention, extension, transfer,\nrelease, restraint, interrogation or clinical decisions. Unknown or contested\nauthority must not prevent recording reported deprivation. Local record\nprocessing authority never supplies legal power over a person.\n\nPreserving history means preserving accountable corrections within applicable\nretention law, not keeping personal payloads forever. Apply the specified\nrestriction, preservation-hold and lawful-disposal rules. Protect clinical,\nprivileged and confidential complaint content. Do not expose custody instances\nthrough the public package or treat a complete record as proof of lawfulness.\n'
    agents.write_text(content,encoding='utf-8')

queue=HERE/'source-verification.csv'
with queue.open(encoding='utf-8',newline='') as f:
    reader=csv.DictReader(f); fields=reader.fieldnames; rows=list(reader)
for row in rows:
    row['live_status']='unverified'
    row['version_status']='unverified'
    row['claim_support_status']='selected-excerpts-reviewed' if row['source_id']=='SRC-007' else 'selected-passages-reviewed'
    row['notes']='Codex review only; see source-review.md. Direct HTTP not attempted under owner-reported sandbox restriction; status unmeasured. '+('Full text and current consolidation unresolved after browser challenge.' if row['source_id']=='SRC-007' else 'Browser-readable document; selected support reviewed, current version and local applicability unresolved.')
with queue.open('w',encoding='utf-8',newline='') as f:
    writer=csv.DictWriter(f,fieldnames=fields,lineterminator='\n');writer.writeheader();writer.writerows(rows)

result=read(HERE/'synthesis.result.json')
validation=read(HERE/'synthesis.validation.json')
adjudication=read(HERE/'adjudication.json')
manifest=read(PACKAGE/'publication.json')
spec=json.loads((PACKAGE/'spec.yaml').read_text(encoding='utf-8').split('\n',1)[1])
sha=digest(HERE/'synthesis.result.json')
assert validation['valid'] and not adjudication['critical_conflicts']
assert manifest['model_id']==spec['metaModel']['id']=='WM-POL-024'
assert manifest['synthesis_sha256']==spec['publication']['synthesisSha256']==sha
assert manifest['review_state']=='reviewable-draft' and not manifest['canonical_publishable']
assert spec['publication']['adjudicationStatus']=='reviewable-draft' and not spec['publication']['publishableCanonical']
assert manifest['providers']==['codex'] and manifest['waived_providers']==['claude','grok']
assert manifest['statistics']==validation['counts']==spec['statistics']
for key,target in [('model','model'),('structure','structure'),('functions','functions'),('composition','composition'),('service_layers','serviceLayers'),('coverage','coverage'),('sources','sources')]:
    assert result[key]==spec[target],key
assert manifest['publication_holds']==spec['researchAdjudication']['publicationHolds']==adjudication['publication_holds']
for hold in manifest['publication_holds']:
    assert hold in content or hold in page.read_text(encoding='utf-8')
for name,expected in read(HERE/'audit-freeze.json')['sha256'].items():
    assert digest(HERE/name)==expected,name
for file in PACKAGE.iterdir():
    text=file.read_text(encoding='utf-8')
    assert text.isascii(),file
    assert not re.search('[\u2010-\u2015\u2018-\u201f\u00ab\u00bb]',text),file
for file in HERE.iterdir():
    if file.is_file():
        assert file.read_text(encoding='utf-8').isascii(),file
assert (HERE/'check_sources.py').read_text(encoding='utf-8')==(ROOT/'research/runs/wm-pol-017/check_sources.py').read_text(encoding='utf-8').replace('WM-POL-017','WM-POL-024')
write('local-package.validation.json',{'model_id':'WM-POL-024','checked_at':NOW,'valid':True,'critical_conflicts':0,'counts':validation['counts'],'synthesis_sha256':sha,'package_files':{p.name:digest(p) for p in PACKAGE.iterdir()},'checks':['Research schema and semantic validation','Frozen evidence digests and separately validated adjudication plan','Publication identity, provider waiver, counts and synthesis digest','All source and semantic projections equal synthesis','Reviewable state, noncanonical flags and holds in machine and human artifacts','ASCII punctuation in run and package','Coordinator checker identical to WM-POL-017 except model ID'],'direct_http_attempt_count':0,'http_200_count':0,'http_limitation':'No direct response status measured; coordinator checker awaits execution outside sandbox','shared_files_modified':False,'deployment_performed':False,'git_commands_executed':False})
print(json.dumps({'valid':True,'counts':validation['counts'],'publication':str(PACKAGE),'critical_conflicts':0}))
