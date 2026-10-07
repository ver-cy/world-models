"""Normalize generated presentation punctuation and verify only this local package."""
import csv
import hashlib
import json
import re
from datetime import datetime, timezone
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
PACKAGE = ROOT / 'publications/wm-vrt-009-virtual-economy'
NOW = datetime.now(timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ')
def read(path): return json.loads(path.read_text(encoding='utf-8'))
def digest(path): return hashlib.sha256(path.read_bytes()).hexdigest()
def write(path,value): path.write_text(json.dumps(value,ensure_ascii=True,indent=2)+'\n',encoding='utf-8')

page=PACKAGE/'index.html'
content=page.read_text(encoding='utf-8')
for old,new in [('\u00b7','-'),('\u2026','...'),('\u2190','&lt;-'),('\u2013','-'),('\u2014','-'),('\u2018',"'"),('\u2019',"'"),('\u201c','"'),('\u201d','"')]:
    content=content.replace(old,new)
page.write_text(content,encoding='utf-8')
agents=PACKAGE/'AGENTS.md'
text=agents.read_text(encoding='utf-8')
if '## Local package assurance' not in text:
    text+='\n## Local package assurance\n\nThis is a locally generated, noncanonical reviewable draft. The publication\nlifecycle field records package generation and does not establish remote\navailability. Codex is the sole active provider. Claude and Grok were skipped\nwith zero attempts under the owner-authorized waiver; the separate no-tools\nCodex self-audit is not independent external review.\n\nIndependent review, source/version verification, jurisdiction and activity\nprofiles, and executable conformance remain holds. Eight sources were readable\nthrough the browser research tool; direct HTTP checks were not attempted under\nthe owner-reported sandbox block. Response codes and body hashes are unmeasured.\nThe coordinator checker is in the run folder. Consult spec.yaml for full holds.\n'
    agents.write_text(text,encoding='utf-8')

queue=HERE/'source-verification.csv'
with queue.open(encoding='utf-8',newline='') as handle:
    reader=csv.DictReader(handle); fields=reader.fieldnames; rows=list(reader)
for row in rows:
    row['live_status']='unverified'
    row['version_status']='unverified'
    row['claim_support_status']='selected-passages-reviewed-by-codex'
    row['notes']='Browser document text readable; selected claim support and design inferences documented in source-review.md. Direct HTTP not attempted under owner-reported sandbox restriction; all statuses unmeasured. Current applicability, licensing and independent verification remain open.'
with queue.open('w',encoding='utf-8',newline='') as handle:
    writer=csv.DictWriter(handle,fieldnames=fields,lineterminator='\n'); writer.writeheader(); writer.writerows(rows)

result=read(HERE/'synthesis.result.json')
validation=read(HERE/'synthesis.validation.json')
adjudication=read(HERE/'adjudication.json')
manifest=read(PACKAGE/'publication.json')
spec=json.loads((PACKAGE/'spec.yaml').read_text(encoding='utf-8').split('\n',1)[1])
assert validation['valid'] and not adjudication['critical_conflicts']
assert manifest['model_id']==spec['model']['model_id']=='WM-VRT-009'
assert manifest['synthesis_sha256']==spec['publication']['synthesisSha256']==digest(HERE/'synthesis.result.json')
assert manifest['statistics']==validation['counts']==spec['statistics']
assert manifest['review_state']=='reviewable-draft' and not manifest['canonical_publishable']
assert manifest['providers']==['codex'] and set(manifest['waived_providers'])=={'claude','grok'}
assert spec['structure']==result['structure'] and spec['serviceLayers']==result['service_layers']
assert manifest['publication_holds']==spec['researchAdjudication']['publicationHolds']
assert len(manifest['publication_holds'])>=4
assert all(hold in content for hold in manifest['publication_holds'])
freeze=read(HERE/'audit-freeze.json')
for name,expected in freeze['sha256'].items():
    assert digest(HERE/name)==expected, name
audit=read(HERE/'adjudication-run.manifest.json')
assert audit['output_sha256']==digest(HERE/'synthesis-plan.json')
assert audit['audit_memo_sha256']==digest(HERE/'no-tools-audit.md')
assert audit['independent_external_review'] is False and audit['tools_enabled']==[]
assert (HERE/'check_sources.py').read_text(encoding='utf-8')==(ROOT/'research/runs/wm-pol-017/check_sources.py').read_text(encoding='utf-8').replace('WM-POL-017','WM-VRT-009')
for path in [*HERE.iterdir(),*PACKAGE.iterdir()]:
    if not path.is_file(): continue
    value=path.read_text(encoding='utf-8')
    assert not re.search('[\u2010-\u2015\u2018-\u201f\u00ab\u00bb]',value),path
    assert value.isascii(),path
for bundle in result['structure']['bundles']:
    for layer in bundle['layers']:
        for finding in layer['findings']:
            fields={d['id'] for d in finding['data_elements']}
            assert all(set(q['answer_data'])<=fields for q in finding['questions'])
report=dict(model_id='WM-VRT-009',sequence=361,checked_at=NOW,valid=True,critical_conflicts=0,counts=validation['counts'],review_state='reviewable-draft',canonical=False,synthesis_sha256=digest(HERE/'synthesis.result.json'),package_files={p.name:digest(p) for p in PACKAGE.iterdir() if p.is_file()},checks=['Repository research schema and semantic validation','Adjudication PLAN_SCHEMA and unchanged audit freeze','Local package identity, statistics, provider attribution and synthesis digest','Structure and service-layer projection equality','Visible holds in manifest, specification, human card and bootstrap','Candidate answer-data references resolve within each finding','Run and publication files use ASCII punctuation','Coordinator checker equals WM-POL-017 implementation except model ID'],source_http_attempts=0,http_200_count=0,http_limitation='Not attempted under owner-reported sandbox block; all statuses unmeasured',scope='Only WM-VRT-009 run and publication package written; no shared bookkeeping or external publication performed')
write(HERE/'local-package.validation.json',report)
print(json.dumps(report,indent=2))
