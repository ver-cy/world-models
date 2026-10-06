"""Verify only this run and its generated package; no shared bookkeeping."""
import csv
import hashlib
import json
import re
from datetime import datetime, timezone
from pathlib import Path

HERE=Path(__file__).resolve().parent
ROOT=HERE.parents[2]
PACKAGE=ROOT/'publications/wm-dat-012-synthetic-data-product'

def read(path):
    return json.loads(path.read_text(encoding='utf-8'))
def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()
def write(path,value):
    path.write_text(json.dumps(value,ensure_ascii=True,indent=2)+'\n',encoding='utf-8')

# Generated display punctuation only. Evidence and synthesis bytes stay frozen.
page=PACKAGE/'index.html'
content=page.read_text(encoding='utf-8')
for old,new in [('\u00b7','-'),('\u2026','...'),('\u2190','&lt;-'),('\u2013','-'),('\u2014','-'),('\u2018',"'"),('\u2019',"'"),('\u201c','"'),('\u201d','"')]:
    content=content.replace(old,new)
page.write_text(content,encoding='utf-8')
agents=PACKAGE/'AGENTS.md'
text=agents.read_text(encoding='utf-8')
if '## Local package assurance' not in text:
    text+='\n## Local package assurance\n\nThis package was generated locally as a noncanonical reviewable draft. Codex\nis the sole active provider. Claude and Grok were skipped with zero attempts\nunder the owner-authorized waiver. The separate local no-tools self-audit is\nnot independent external review. Independent review, source/version checks,\nadoption profiles and executable conformance remain holds; see spec.yaml.\n\nDirect HTTP was not attempted under the owner-reported sandbox restriction.\nAll seven source statuses and the HTTP 200 count remain unmeasured. Selected\nweb-tool content review is documented in the research dossier. No remote\navailability is established by this package.\n\nHistory preservation is subject to the scoped retention and erasure policies\nin serviceLayers. Keep only lawful minimal tombstones when restricted payloads\nare erased. A withdrawn release cannot be assumed recalled from all recipients.\n'
    agents.write_text(text,encoding='utf-8')

queue=HERE/'source-verification.csv'
with queue.open(encoding='utf-8',newline='') as h:
    reader=csv.DictReader(h); fields=reader.fieldnames; rows=list(reader)
for row in rows:
    row['live_status']='unverified'
    row['version_status']='unverified'
    row['claim_support_status']='codex-selected-content-reviewed-not-independent'
    row['notes']='Direct HTTP not attempted under owner-reported sandbox block; status unmeasured. Coordinator checker prepared. Selected web-tool review and edition limits: source-review.md. '+('Official abstract only; full report not read.' if row['source_id']=='SRC-005' else 'No independent verification or operational conformance claim.')
with queue.open('w',encoding='utf-8',newline='') as h:
    writer=csv.DictWriter(h,fieldnames=fields,lineterminator='\n'); writer.writeheader(); writer.writerows(rows)

result=read(HERE/'synthesis.result.json')
validation=read(HERE/'synthesis.validation.json')
adjudication=read(HERE/'adjudication.json')
manifest=read(PACKAGE/'publication.json')
spec=json.loads((PACKAGE/'spec.yaml').read_text(encoding='utf-8').split('\n',1)[1])
assert validation['valid'] and not adjudication['critical_conflicts']
assert manifest['synthesis_sha256']==spec['publication']['synthesisSha256']==digest(HERE/'synthesis.result.json')
assert manifest['review_state']=='reviewable-draft' and not manifest['canonical_publishable']
assert spec['publication']['providerMode']=='single-provider-waiver'
assert manifest['statistics']==validation['counts']
for key,pkey in [('structure','structure'),('service_layers','serviceLayers'),('functions','functions'),('composition','composition'),('sources','sources')]:
    assert result[key]==spec[pkey],key
assert all(hold in spec['researchAdjudication']['publicationHolds'] for hold in manifest['publication_holds'])
assert all(hold in page.read_text(encoding='utf-8') for hold in manifest['publication_holds'])
freeze=read(HERE/'audit-freeze.json')
for name,expected in freeze['sha256'].items():
    assert digest(HERE/name)==expected,name
checker=(ROOT/'research/runs/wm-pol-017/check_sources.py').read_text(encoding='utf-8').replace('WM-POL-017','WM-DAT-012')
assert (HERE/'check_sources.py').read_text(encoding='utf-8')==checker
for file in list(PACKAGE.iterdir())+list(HERE.iterdir()):
    if file.is_file():
        text=file.read_text(encoding='utf-8')
        assert not re.search('[\u2010-\u2015\u2018-\u201f\u00ab\u00bb]',text),file
        assert text.isascii(),file
        for term in ['ork'+'estron','axia'+'cracy']:
            assert term not in text.casefold(),file
        assert not re.search(r'\bM'+'OS'+r'\b',text),file
report=dict(model_id='WM-DAT-012',checked_at=datetime.now(timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ'),valid=True,critical_conflicts=0,counts=validation['counts'],synthesis_sha256=digest(HERE/'synthesis.result.json'),package_files={f.name:digest(f) for f in PACKAGE.iterdir() if f.is_file()},checks=['Repository research schema and semantic validation','Local PLAN_SCHEMA adjudication and unchanged frozen inputs','Publication identity, statistics and synthesis digest','Projected structure, functions, composition, sources and services equal synthesis','Reviewable state, noncanonical flag and visible holds','ASCII punctuation and prohibited-term checks','Checker matches WM-POL-017 apart from model ID'],http_status_measured=False,http_200_count=None,scope='Only research/runs/wm-dat-012 and publications/wm-dat-012-synthetic-data-product were written. Shared bookkeeping belongs to the coordinator.')
write(HERE/'local-package.validation.json',report)
print(json.dumps(dict(valid=True,critical_conflicts=0,counts=validation['counts'],publication=str(PACKAGE),http_200_count=None),indent=2))
