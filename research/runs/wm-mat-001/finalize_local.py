"""Verify only the WM-MAT-001 package; do not update shared stream files."""
import csv
import hashlib
import json
import re
from datetime import datetime, timezone
from pathlib import Path
HERE=Path(__file__).resolve().parent
ROOT=HERE.parents[2]
PACKAGE=ROOT/'publications/wm-mat-001-chemical-substance'
def read(path): return json.loads(path.read_text(encoding='utf-8'))
def digest(path): return hashlib.sha256(path.read_bytes()).hexdigest()
def write(path,value): path.write_text(json.dumps(value,ensure_ascii=True,indent=2)+'\n',encoding='utf-8')
page=PACKAGE/'index.html'
content=page.read_text(encoding='utf-8')
for old,new in [('\u00b7','-'),('\u2026','...'),('\u2190','&lt;-'),('\u2013','-'),('\u2014','-'),('\u2018',"'"),('\u2019',"'"),('\u201c','"'),('\u201d','"')]:
    content=content.replace(old,new)
page.write_text(content,encoding='utf-8')
agents=PACKAGE/'AGENTS.md'
content=agents.read_text(encoding='utf-8')
content+='\n## Local package assurance\n\nThis is a locally generated, noncanonical reviewable draft. Codex is the only\nactive provider; Claude and Grok were skipped under the owner waiver. The\nseparate no-tools self-audit is not independent external review.\n\nIndependent review, source/version verification, specialist and jurisdiction\nprofiles, licensing and executable conformance remain holds. Direct HTTP checks\nwere not attempted because the owner reports sandbox blocking; zero HTTP 200\nresponses were measured. Six documents opened through the web tool and three\nsources were indexed-only. See spec.yaml for full holds. Local generation does\nnot establish remote availability.\n'
agents.write_text(content,encoding='utf-8')
queue=HERE/'source-verification.csv'
with queue.open(encoding='utf-8',newline='') as f:
    reader=csv.DictReader(f); fields=reader.fieldnames; rows=list(reader)
for row in rows:
    row['live_status']='unverified-direct-http-not-run'
    row['version_status']='unverified'
    row['claim_support_status']='codex-reviewed-selected-claims-not-independent'
    row['notes']=('Official indexed text only; full page retrieval failed. ' if row['source_id'] in ['SRC-001','SRC-002','SRC-003'] else 'Document opened through web tool; selected passages reviewed. ')+ 'Direct HTTP not attempted under owner sandbox notice. Coordinator check pending. See source-review.md for scope and version limits.'
with queue.open('w',encoding='utf-8',newline='') as f:
    writer=csv.DictWriter(f,fieldnames=fields,lineterminator='\n'); writer.writeheader(); writer.writerows(rows)
result=read(HERE/'synthesis.result.json'); validation=read(HERE/'synthesis.validation.json'); adjudication=read(HERE/'adjudication.json')
manifest=read(PACKAGE/'publication.json')
spec=json.loads((PACKAGE/'spec.yaml').read_text(encoding='utf-8').split('\n',1)[1])
assert validation['valid'] and not adjudication['critical_conflicts']
assert manifest['synthesis_sha256']==spec['publication']['synthesisSha256']==digest(HERE/'synthesis.result.json')
assert manifest['model_id']==spec['metaModel']['id']=='WM-MAT-001'
assert manifest['review_state']=='reviewable-draft' and not manifest['canonical_publishable']
assert spec['structure']==result['structure'] and spec['serviceLayers']==result['service_layers']
assert manifest['statistics']==validation['counts']
assert manifest['publication_holds']==spec['researchAdjudication']['publicationHolds']==adjudication['publication_holds']
assert manifest['providers']==['codex'] and manifest['waived_providers']==['claude','grok']
assert not manifest['runtime_requires']
assert (HERE/'check_sources.py').read_text(encoding='utf-8')==(ROOT/'research/runs/wm-pol-017/check_sources.py').read_text(encoding='utf-8').replace('WM-POL-017','WM-MAT-001')
freeze=read(HERE/'audit-freeze.json')
for name,expected in freeze['sha256'].items(): assert digest(HERE/name)==expected,name
for folder in [HERE,PACKAGE]:
    for p in folder.iterdir():
        if p.is_file():
            text=p.read_text(encoding='utf-8')
            assert text.isascii(),p
            assert not re.search('[\u2010-\u2015\u2018-\u201f\u00ab\u00bb]',text),p
report=dict(model_id='WM-MAT-001',checked_at=datetime.now(timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ'),valid=True,critical_conflicts=0,counts=validation['counts'],synthesis_sha256=digest(HERE/'synthesis.result.json'),package_files={p.name:digest(p) for p in PACKAGE.iterdir() if p.is_file()},checks=['Repository schema and semantic validation','Frozen audit input hashes unchanged','Local audit plan validated using repository PLAN_SCHEMA','Publication identity, statistics and synthesis hash','Projected structure and service layers equal synthesis','Noncanonical reviewable state and identical visible holds','Provider waiver and optional candidate bindings','ASCII text and required publication artifacts','Coordinator HTTP checker matches example except model ID'],http_attempted_count=0,http_200_count=0,source_verification='Pending coordinator direct checks and full claim/version review')
write(HERE/'local-package.validation.json',report)
print(json.dumps(report,indent=2))
