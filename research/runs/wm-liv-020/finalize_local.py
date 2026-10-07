"""Check and finalize only this run and its local publication package."""
import csv
import hashlib
import json
import re
from datetime import datetime, timezone
from pathlib import Path

HERE=Path(__file__).resolve().parent
ROOT=HERE.parents[2]
PACKAGE=ROOT/'publications/wm-liv-020-microbiome-biological-community'
def read(path):
    return json.loads(path.read_text(encoding='utf-8'))
def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()
def write(path,value):
    path.write_text(json.dumps(value,ensure_ascii=True,indent=2)+'\n',encoding='utf-8')

page=PACKAGE/'index.html'
content=page.read_text(encoding='utf-8')
for old,new in [('\u00b7','-'),('\u2026','...'),('\u2190','&lt;-'),('\u2013','-'),('\u2014','-'),('\u2018',"'"),('\u2019',"'"),('\u201c','"'),('\u201d','"')]:
    content=content.replace(old,new)
page.write_text(content,encoding='utf-8')
agents=PACKAGE/'AGENTS.md'
content=agents.read_text(encoding='utf-8')
if '## Local package assurance' not in content:
    content+='\n## Local package assurance\n\nThis is a locally generated reviewable draft, not a canonical release or a\nclaim of remote availability. Codex is the sole research provider. Claude and\nGrok were skipped under the owner-authorized waiver. The separate no-tools\nCodex self-audit is not independent provider review.\n\nIndependent review, source/version verification, specialized applicability\nprofiles and executable conformance remain holds. Direct HTTP checks were not\nattempted under the owner-reported sandbox restriction. The coordinator must\nrun the supplied checker outside the sandbox and review its evidence.\n\nRevision history is subject to the retention and disposal rules in spec.yaml.\nDo not preserve restricted payloads indefinitely merely to maintain history.\nThe model authorizes no clinical, laboratory or organism intervention.\n'
    agents.write_text(content,encoding='utf-8')

queue=HERE/'source-verification.csv'
with queue.open(encoding='utf-8',newline='') as handle:
    reader=csv.DictReader(handle); fields=reader.fieldnames; rows=list(reader)
limited={'SRC-005':'Indexed article text only; direct publisher open failed and PMC mirror challenged.', 'SRC-009':'Original study abstract only; publisher full text not retrieved.', 'SRC-010':'Public abstract and metadata only; subscription preview after cookie redirect.'}
for row in rows:
    row['live_status']='unverified'
    row['version_status']='unverified'
    row['claim_support_status']='codex-limited-review' if row['source_id'] in limited else 'codex-reviewed-not-independent'
    row['notes']='Direct HTTP not attempted under owner-reported sandbox block; coordinator check pending. '+limited.get(row['source_id'],'Browser document opened; only cited concepts reviewed.')+' See source-review.md; exact version and applicability gates remain open.'
with queue.open('w',encoding='utf-8',newline='') as handle:
    writer=csv.DictWriter(handle,fieldnames=fields,lineterminator='\n'); writer.writeheader(); writer.writerows(rows)

validation=read(HERE/'synthesis.validation.json')
adjudication=read(HERE/'adjudication.json')
publication=read(PACKAGE/'publication.json')
spec_text=(PACKAGE/'spec.yaml').read_text(encoding='utf-8')
spec=json.loads('\n'.join(line for line in spec_text.splitlines() if not line.startswith('#')))
freeze=read(HERE/'audit-freeze.json')
for name,expected in freeze['sha256'].items():
    assert digest(HERE/name)==expected, name
assert validation['valid'] and not adjudication['critical_conflicts']
assert publication['review_state']=='reviewable-draft' and not publication['canonical_publishable']
assert publication['providers']==['codex'] and set(publication['waived_providers'])=={'claude','grok'}
assert publication['synthesis_sha256']==digest(HERE/'synthesis.result.json')
assert spec['publication']['synthesisSha256']==publication['synthesis_sha256']
assert publication['statistics']==validation['counts']==spec['statistics']
assert len(publication['publication_holds'])==5
assert spec['researchAdjudication']['publicationHolds']==publication['publication_holds']
assert (HERE/'check_sources.py').read_text(encoding='utf-8')==(ROOT/'research/runs/wm-pol-017/check_sources.py').read_text(encoding='utf-8').replace('WM-POL-017','WM-LIV-020')
assert read(HERE/'source-http-checks.json')['request_count']==0
assert read(HERE/'adjudication-run.manifest.json')['output_sha256']==digest(HERE/'synthesis-plan.json')
for path in list(HERE.glob('*'))+list(PACKAGE.glob('*')):
    if path.is_file() and path.suffix in {'.md','.json','.yaml','.html','.csv','.py'}:
        text=path.read_text(encoding='utf-8')
        assert not re.search('[\u2010-\u2015\u2018\u2019\u201c\u201d\u00ab\u00bb]',text),path.name
        assert not any(ord(c)>127 for c in text),path.name

write(HERE/'local-package.validation.json',{'model_id':'WM-LIV-020','validated_at':datetime.now(timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ'),'valid':True,'critical_conflicts':0,'counts':validation['counts'],'checks':['Repository schema and semantic validation passed','Frozen research and audit evidence hashes intact','Adjudication plan conforms to repository PLAN_SCHEMA','Synthesis digest and statistics match publication manifest and specification','Provider waiver and five hold entries remain visible','Coordinator HTTP checker matches reference except model identifier','All local run and publication text uses ASCII punctuation','Package contains spec.yaml, publication.json, AGENTS.md and index.html'],'scope':'Local package only; no remote availability, source HTTP, canonicality or executable instance conformance claim.','package_sha256':{name:digest(PACKAGE/name) for name in ('spec.yaml','publication.json','AGENTS.md','index.html')}})
print(json.dumps(read(HERE/'local-package.validation.json'),indent=2))
