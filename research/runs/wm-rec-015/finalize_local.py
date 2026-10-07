"""Verify and finalize only WM-REC-015 run and local publication artifacts."""
import csv
import hashlib
import html
import json
import re
from datetime import datetime, timezone
from pathlib import Path

HERE=Path(__file__).resolve().parent
ROOT=HERE.parents[2]
PACKAGE=ROOT/'publications/wm-rec-015-archival-fonds-collection'
NOW=datetime.now(timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ')

def read(path):
    return json.loads(path.read_text(encoding='utf-8'))

def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()

def write(path,value):
    path.write_text(json.dumps(value,ensure_ascii=True,indent=2)+'\n',encoding='utf-8')

# The shared publisher includes typographic separators. Normalize only this
# model's display projection to the owner's plain-punctuation requirement.
page=PACKAGE/'index.html'
text=page.read_text(encoding='utf-8')
for old,new in [('\u00b7','-'),('\u2026','...'),('\u2190','&lt;-'),('\u2013','-'),('\u2014','-'),('\u2018',"'"),('\u2019',"'"),('\u201c','"'),('\u201d','"')]:
    text=text.replace(old,new)
page.write_text(text,encoding='utf-8')
agents=PACKAGE/'AGENTS.md'
text=agents.read_text(encoding='utf-8')
if '## Local package assurance' not in text:
    text+='\n## Local package assurance\n\nThis is a locally generated reviewable draft, not a canonical release. Codex\nis the sole active provider. Claude and Grok were skipped under the owner\nwaiver, and the separate no-tools self-audit is not independent review.\n\nHolds remain for independent review, source transport and version verification,\nqualified archival and jurisdiction profiles, and executable schemas and\nconformance. No direct HTTP checks were attempted in the sandbox; zero HTTP\n200 responses were measured. Browser readings are documented in the run.\nThe coordinator can run check_sources.py outside the sandbox.\n\nThe generated published status describes the package lifecycle only; it does\nnot establish remote availability. Refer to spec.yaml for every detailed hold.\n'
    agents.write_text(text,encoding='utf-8')

queue=HERE/'source-verification.csv'
with queue.open(encoding='utf-8',newline='') as handle:
    reader=csv.DictReader(handle);fields=reader.fieldnames;rows=list(reader)
for row in rows:
    row['live_status']='unverified'
    row['version_status']='unverified'
    row['claim_support_status']='selected-sections-reviewed-by-codex'
    row['notes']='Browser text retrieved; selected claim review only, not independent verification. No direct HTTP attempt or body hash; coordinator checker pending. See source-review.md. Exact version/current applicability remains open.'
with queue.open('w',encoding='utf-8',newline='') as handle:
    writer=csv.DictWriter(handle,fieldnames=fields,lineterminator='\n');writer.writeheader();writer.writerows(rows)

result=read(HERE/'synthesis.result.json')
validation=read(HERE/'synthesis.validation.json')
adjudication=read(HERE/'adjudication.json')
manifest=read(PACKAGE/'publication.json')
spec=json.loads((PACKAGE/'spec.yaml').read_text(encoding='utf-8').split('\n',1)[1])
freeze=read(HERE/'audit-freeze.json')
for name,expected in freeze['sha256'].items():
    assert digest(HERE/name)==expected, name
audit=read(HERE/'adjudication-run.manifest.json')
assert audit['output_sha256']==digest(HERE/'synthesis-plan.json')
assert audit['audit_memo_sha256']==digest(HERE/'no-tools-audit.md')
assert validation['valid'] and not adjudication['critical_conflicts']
assert manifest['model_id']==spec['metaModel']['id']=='WM-REC-015'
assert manifest['review_state']=='reviewable-draft' and not manifest['canonical_publishable']
assert manifest['providers']==['codex'] and set(manifest['waived_providers'])=={'claude','grok'}
assert manifest['synthesis_sha256']==spec['publication']['synthesisSha256']==digest(HERE/'synthesis.result.json')
assert manifest['statistics']==validation['counts']==spec['statistics']
for key in ['model','sources','structure','functions','composition','coverage']:
    assert spec[key]==result[key], key
assert spec['serviceLayers']==result['service_layers']
assert spec['researchAdjudication']['publicationHolds']==manifest['publication_holds']
page_text=html.unescape(page.read_text(encoding='utf-8'))
for hold in manifest['publication_holds']:
    assert hold in page_text, hold
checker=(ROOT/'research/runs/wm-pol-017/check_sources.py').read_text(encoding='utf-8').replace('WM-POL-017','WM-REC-015')
assert (HERE/'check_sources.py').read_text(encoding='utf-8')==checker
assert len(rows)==11
for folder in [HERE,PACKAGE]:
    for file in folder.iterdir():
        if file.is_file():
            content=file.read_text(encoding='utf-8')
            assert not re.search('[\u2010-\u2015\u2018-\u201f\u00ab\u00bb]',content),file
            assert content.isascii(),file

write(HERE/'local-package.validation.json',dict(model_id='WM-REC-015',checked_at=NOW,valid=True,critical_conflicts=0,counts=validation['counts'],synthesis_sha256=digest(HERE/'synthesis.result.json'),package_files={f.name:digest(f) for f in PACKAGE.iterdir() if f.is_file()},checks=['Repository schema and semantic validation','Frozen evidence and audit plan/memo hashes','Package identity, source refs, all projected structures, service rules and counts','Reviewable noncanonical state, waived providers and all detailed holds in spec, manifest and human card','Plain ASCII punctuation in run and package','Coordinator checker matches completed example with only model ID changed'],direct_http_attempt_count=0,http_200_count=0,source_transport_status='unverified; sandbox-restricted; coordinator checker pending'))
print(json.dumps(dict(valid=True,critical_conflicts=0,counts=validation['counts'],publication_folder=str(PACKAGE))))
