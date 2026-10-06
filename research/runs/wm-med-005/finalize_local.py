"""Finalize and verify only WM-MED-005 research and its local package."""
import csv
import hashlib
import json
import re
from datetime import datetime, timezone
from pathlib import Path

HERE=Path(__file__).resolve().parent
ROOT=HERE.parents[2]
PACKAGE=ROOT/'publications/wm-med-005-image-graphic'

def read(path):
    return json.loads(path.read_text(encoding='utf-8'))

def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()

page=PACKAGE/'index.html'
content=page.read_text(encoding='utf-8')
for old,new in [('\u00b7','-'),('\u2026','...'),('\u2190','&lt;-'),('\u2013','-'),('\u2014','-'),('\u2018',"'"),('\u2019',"'"),('\u201c','"'),('\u201d','"')]:
    content=content.replace(old,new)
page.write_text(content,encoding='utf-8')
agents=PACKAGE/'AGENTS.md'
content=agents.read_text(encoding='utf-8')
if '## Local package assurance' not in content:
    content+='\n## Local package assurance\n\nThis is a locally generated, noncanonical reviewable draft. Codex was the sole\nactive provider; Claude and Grok were skipped under the owner-authorized waiver.\nThe separate frozen local no-tools self-audit is not independent external review.\n\nIndependent review, source/version verification, qualified adoption profiles,\nnested schemas, pinned model bindings and executable conformance remain holds.\nDirect HTTP checks were not attempted under the sandbox restriction: 0 attempts\nand 0 measured HTTP 200 responses; all source statuses remain unmeasured.\nSelected browser-mediated readings are documented in the research evidence.\nSee spec.yaml for every publication hold. Local generation does not establish\nremote availability or a canonical release.\n'
    agents.write_text(content,encoding='utf-8')

queue=HERE/'source-verification.csv'
with queue.open(encoding='utf-8',newline='') as handle:
    reader=csv.DictReader(handle)
    fields=reader.fieldnames
    rows=list(reader)
for row in rows:
    row['live_status']='unverified'
    row['version_status']='unverified'
    row['claim_support_status']='partially-reviewed-by-codex'
    row['notes']='Selected official browser-mediated content reviewed; see source-review.md. Direct HTTP not attempted under sandbox restriction; status unmeasured. Full claim support, version currency, errata and independent verification remain open.'
with queue.open('w',encoding='utf-8',newline='') as handle:
    writer=csv.DictWriter(handle,fieldnames=fields,lineterminator='\n')
    writer.writeheader()
    writer.writerows(rows)

result=read(HERE/'synthesis.result.json')
validation=read(HERE/'synthesis.validation.json')
adjudication=read(HERE/'adjudication.json')
manifest=read(PACKAGE/'publication.json')
spec=json.loads((PACKAGE/'spec.yaml').read_text(encoding='utf-8').split('\n',1)[1])
freeze=read(HERE/'audit-freeze.json')
audit=read(HERE/'adjudication-run.manifest.json')
for name,expected in freeze['sha256'].items():
    assert digest(HERE/name)==expected, name
assert audit['output_sha256']==digest(HERE/'synthesis-plan.json')
assert audit['audit_memo_sha256']==digest(HERE/'no-tools-audit.md')
assert validation['valid'] and not adjudication['critical_conflicts']
assert manifest['synthesis_sha256']==spec['publication']['synthesisSha256']==digest(HERE/'synthesis.result.json')
assert manifest['model_id']==spec['metaModel']['id']=='WM-MED-005'
assert manifest['review_state']=='reviewable-draft' and not manifest['canonical_publishable']
assert spec['structure']==result['structure'] and spec['serviceLayers']==result['service_layers']
assert spec['functions']==result['functions'] and spec['composition']==result['composition']
assert manifest['statistics']==validation['counts']==spec['statistics']
assert manifest['publication_holds']==spec['researchAdjudication']['publicationHolds']
assert manifest['providers']==['codex'] and manifest['waived_providers']==['claude','grok']
assert len(rows)==8 and all(r['accepted_in_synthesis']=='true' for r in rows)
assert (HERE/'check_sources.py').read_text(encoding='utf-8')==(ROOT/'research/runs/wm-pol-017/check_sources.py').read_text(encoding='utf-8').replace('WM-POL-017','WM-MED-005')
for folder in [HERE,PACKAGE]:
    for path in folder.iterdir():
        if path.is_file():
            text=path.read_text(encoding='utf-8')
            assert not re.search('[\u2010-\u2015\u2018-\u201f\u00ab\u00bb]',text),path
            assert text.isascii(),path
for hold in manifest['publication_holds']:
    import html
    assert html.escape(hold) in page.read_text(encoding='utf-8')
report=dict(model_id='WM-MED-005',checked_at=datetime.now(timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ'),valid=True,critical_conflicts=0,counts=validation['counts'],synthesis_sha256=digest(HERE/'synthesis.result.json'),package_files={p.name:digest(p) for p in PACKAGE.iterdir() if p.is_file()},checks=['Repository schema and semantic validation','Frozen audit inputs and plan/memo digests intact','Publication model, statistics and synthesis digest match','Projected structure, functions, composition and service rules equal synthesis','Noncanonical review state, provider waiver and all holds visible','ASCII punctuation throughout run and package','Coordinator HTTP checker matches reference except model ID'],direct_http_attempt_count=0,http_200_count=0,http_limitation='Not attempted under owner-stated sandbox restriction; all statuses unmeasured')
(HERE/'local-package.validation.json').write_text(json.dumps(report,indent=2)+'\n',encoding='utf-8')
print(json.dumps(report,indent=2))
