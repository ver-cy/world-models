"""Check and finalize only the WM-FLW-007 run and publication package."""
import csv
import hashlib
import json
import re
from datetime import datetime, timezone
from pathlib import Path

HERE=Path(__file__).resolve().parent
ROOT=HERE.parents[2]
PACKAGE=ROOT/'publications/wm-flw-007-passenger-mobility'
NOW=datetime.now(timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ')

def read(path):
    return json.loads(path.read_text(encoding='utf-8'))
def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()
def write(path,value):
    path.write_text(json.dumps(value,ensure_ascii=True,indent=2)+'\n',encoding='utf-8')

# The publisher's display template uses punctuation outside this task's style.
page=PACKAGE/'index.html'
text=page.read_text(encoding='utf-8')
for old,new in [('\u00b7','-'),('\u2026','...'),('\u2190','&lt;-'),('\u2192','-&gt;'),('\u2013','-'),('\u2014','-'),('\u2018',"'"),('\u2019',"'"),('\u201c','"'),('\u201d','"')]:
    text=text.replace(old,new)
page.write_text(text,encoding='utf-8')
agents=PACKAGE/'AGENTS.md'
text=agents.read_text(encoding='utf-8')
if '## Local package assurance' not in text:
    text+='\n## Local package assurance\n\nThis local package is a noncanonical reviewable draft. Codex is the sole active\nprovider. Claude and Grok were skipped with zero attempts under the owner waiver.\nThe separate local no-tools self-audit is not independent external review.\n\nIndependent review, source/version checks, adoption profiles and executable\nconformance remain holds. Selected source content was read through the web\nresearch tool; direct HTTP was not attempted under the owner-reported sandbox\nrestriction and all ten statuses remain unmeasured. See spec.yaml for full holds.\nLocal package generation does not establish remote availability.\n'
    agents.write_text(text,encoding='utf-8')

queue=HERE/'source-verification.csv'
with queue.open(encoding='utf-8',newline='') as f:
    reader=csv.DictReader(f)
    fields=reader.fieldnames
    rows=list(reader)
for row in rows:
    row['notes']='Selected official content read by Codex; see source-review.md. Direct HTTP unattempted under owner-reported sandbox block; status unmeasured. check_sources.py is supplied for coordinator execution. Immutable version, licensing, applicability and independent claim verification remain open.'
with queue.open('w',encoding='utf-8',newline='') as f:
    writer=csv.DictWriter(f,fieldnames=fields,lineterminator='\n')
    writer.writeheader()
    writer.writerows(rows)

result=read(HERE/'synthesis.result.json')
validation=read(HERE/'synthesis.validation.json')
adjudication=read(HERE/'adjudication.json')
manifest=read(PACKAGE/'publication.json')
spec=json.loads((PACKAGE/'spec.yaml').read_text(encoding='utf-8').split('\n',1)[1])
assert validation['valid'] and not adjudication['critical_conflicts']
assert manifest['model_id']==spec['model']['model_id']=='WM-FLW-007'
assert manifest['synthesis_sha256']==spec['publication']['synthesisSha256']==digest(HERE/'synthesis.result.json')
assert manifest['statistics']==validation['counts']==spec['statistics']
assert manifest['review_state']=='reviewable-draft' and not manifest['canonical_publishable']
assert manifest['providers']==['codex'] and set(manifest['waived_providers'])=={'claude','grok'}
assert spec['structure']==result['structure'] and spec['serviceLayers']==result['service_layers']
assert spec['functions']==result['functions'] and spec['composition']==result['composition']
assert manifest['publication_holds']==spec['researchAdjudication']['publicationHolds']
assert all(h in (PACKAGE/'index.html').read_text(encoding='utf-8') for h in manifest['publication_holds'])
freeze=read(HERE/'audit-freeze.json')
for name,expected in freeze['sha256'].items():
    assert digest(HERE/name)==expected, name
audit=read(HERE/'adjudication-run.manifest.json')
assert audit['output_sha256']==digest(HERE/'synthesis-plan.json')
assert audit['audit_memo_sha256']==digest(HERE/'no-tools-audit.md')
assert not audit['independent_external_review'] and not audit['tools_enabled']
reference=(ROOT/'research/runs/wm-pol-017/check_sources.py').read_text(encoding='utf-8').replace('WM-POL-017','WM-FLW-007')
assert (HERE/'check_sources.py').read_text(encoding='utf-8')==reference
for file in list(HERE.glob('*.json'))+list(HERE.glob('*.md'))+list(PACKAGE.glob('*')):
    if not file.is_file():
        continue
    text=file.read_text(encoding='utf-8')
    assert not re.search('[\u2010-\u2015\u2018-\u201f\u00ab\u00bb]',text),file
    assert text.isascii(),file

write(HERE/'local-package.validation.json',dict(model_id='WM-FLW-007',sequence=304,checked_at=NOW,valid=True,critical_conflicts=0,counts=validation['counts'],review_state='reviewable-draft',canonical=False,synthesis_sha256=digest(HERE/'synthesis.result.json'),package_files={p.name:digest(p) for p in PACKAGE.iterdir() if p.is_file()},checks=['Repository schema and semantic validation','Frozen audit evidence and plan/memo hashes','Publication identity, counts and synthesis digest','Structure, functions, composition and service projections equal synthesis','Visible holds and noncanonical provider waiver','ASCII punctuation in run and package documents','Coordinator source checker matches the reference except model ID'],source_http=dict(attempted=False,status_measured=False,source_count=10,http_200_count=0)))
line='| 2026-10-06 | WM-FLW-007 local publication | complete | Sequence 304 Passenger Mobility written to publications/wm-flw-007-passenger-mobility as a noncanonical reviewable draft. Codex source-grounded research, separate frozen no-tools self-audit, local adjudication and synthesis completed; validation valid, zero critical conflicts. 10 primary sources from 6 organizations, 7 bundles, 14 layers, 14 findings, 42 questions, 14 artifacts and 7 proposed local functions. Claude and Grok skipped with zero attempts under the single-provider waiver. Legacy F7 reconciled to a governed passenger service aggregate; journey, itinerary, person, asset and financial masters stay external. Service-day timing, predictions versus observations, accessibility uncertainty and qualified ridership disclosure are explicit. Independent-review, source/version, adoption-profile and executable-conformance holds remain. Direct HTTP unattempted under owner-reported sandbox restriction; all statuses unmeasured and coordinator checker prepared. Shared bookkeeping deferred to the coordinator. |\n'
(HERE/'LOG-ROW.md').write_text(line,encoding='utf-8')
print(json.dumps(dict(valid=True,critical_conflicts=0,counts=validation['counts'],publication=str(PACKAGE)),indent=2))
