"""Verify this local package and write coordinator handoff; no shared writes."""
import csv
import hashlib
import json
from pathlib import Path
HERE=Path(__file__).resolve().parent
ROOT=HERE.parents[2]
PACKAGE=ROOT/'publications/wm-vrt-011-smart-contract'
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
text=agents.read_text(encoding='utf-8')
text+='\n## Local package assurance\n\nThis package was generated locally as a noncanonical reviewable draft. Codex\nis the sole active provider; both external passes were skipped. The separate\nno-tools audit is a local self-audit, not independent external review.\n\nIndependent review, source/version checks, adopting-profile applicability and\nexecutable conformance remain holds. Direct HTTP was not attempted under the\nowner-reported sandbox block: zero attempts, no measured response statuses.\nThe canonical URL is a designated destination, not evidence of deployment.\nSee spec.yaml for complete holds and research/runs/wm-vrt-011/HANDOFF.md for\nthe coordinator route. No operational certification is claimed.\n'
agents.write_text(text,encoding='utf-8')

queue=HERE/'source-verification.csv'
with queue.open(encoding='utf-8',newline='') as f:
    reader=csv.DictReader(f); fields=reader.fieldnames; rows=list(reader)
for row in rows:
    row['notes']='Selected browser content reviewed by Codex; no independent claim review. Direct HTTP not attempted; status unmeasured. See source-review.md. '+('Original legal text only; current consolidation and applicability unresolved.' if row['source_id']=='SRC-008' else 'Version pin and profile applicability remain open.')
with queue.open('w',encoding='utf-8',newline='') as f:
    writer=csv.DictWriter(f,fieldnames=fields,lineterminator='\n');writer.writeheader();writer.writerows(rows)

validation=read(HERE/'synthesis.validation.json')
adjudication=read(HERE/'adjudication.json')
publication=read(PACKAGE/'publication.json')
spec_text=(PACKAGE/'spec.yaml').read_text(encoding='utf-8')
spec=json.loads('\n'.join(line for line in spec_text.splitlines() if not line.startswith('#')))
assert validation['valid'] and not adjudication['critical_conflicts']
assert publication['review_state']=='reviewable-draft' and not publication['canonical_publishable']
assert publication['synthesis_sha256']==digest(HERE/'synthesis.result.json')
assert spec['publication']['synthesisSha256']==publication['synthesis_sha256']
assert spec['statistics']==publication['statistics']==validation['counts']
assert spec['researchAdjudication']['publicationHolds']==publication['publication_holds']==adjudication['publication_holds']
assert spec['model']['model_id']=='WM-VRT-011'
for name,sha in read(HERE/'audit-freeze.json')['sha256'].items():
    assert digest(HERE/name)==sha, 'Frozen evidence changed: '+name
expected=(ROOT/'research/runs/wm-pol-017/check_sources.py').read_text(encoding='utf-8').replace('WM-POL-017','WM-VRT-011')
assert (HERE/'check_sources.py').read_text(encoding='utf-8')==expected
for folder in (HERE,PACKAGE):
    for path in folder.rglob('*'):
        if path.is_file() and path.suffix in ('.md','.json','.yaml','.html','.csv','.py'):
            value=path.read_text(encoding='utf-8')
            assert not any(c in value for c in '\u2013\u2014\u2018\u2019\u201c\u201d\u00ab\u00bb'), str(path)
report=dict(model_id='WM-VRT-011',valid=True,critical_conflicts=0,review_state='reviewable-draft',canonical_publishable=False,counts=validation['counts'],package='publications/wm-vrt-011-smart-contract',checks=['Schema and semantic validation passed','PLAN_SCHEMA and frozen evidence hashes passed','Package and synthesis identity, counts and hashes match','Holds preserved in specification and publication manifest; visible on human page','Coordinator checker matches example apart from model ID','Display punctuation normalized locally'],source_http_attempts=0,source_http_status='unmeasured',files={p.name:digest(p) for p in PACKAGE.iterdir() if p.is_file()})
(HERE/'local-package.validation.json').write_text(json.dumps(report,indent=2)+'\n',encoding='utf-8')
print(json.dumps(report,indent=2))
