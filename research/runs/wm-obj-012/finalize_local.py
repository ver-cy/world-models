"""Verify and finalize only WM-OBJ-012 research and its local publication."""
import csv
import hashlib
import json
import re
import sys
from datetime import datetime, timezone
from pathlib import Path

HERE=Path(__file__).resolve().parent
ROOT=HERE.parents[2]
PACKAGE=ROOT/'publications/wm-obj-012-assembly-instance-as-built-bom'
sys.path.insert(0,str(ROOT/'tools'))
from validate_model_research import validate
def read(path):
    return json.loads(path.read_text(encoding='utf-8'))
def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()
def write(name,value):
    (HERE/name).write_text(json.dumps(value,ensure_ascii=True,indent=2)+'\n',encoding='utf-8')

result=read(HERE/'synthesis.result.json')
validation=validate(result,'WM-OBJ-012')
assert validation['valid']
assert validation==read(HERE/'synthesis.validation.json')
adjudication=read(HERE/'adjudication.json')
assert not adjudication['critical_conflicts'] and adjudication['reviewable']
assert not adjudication['publishable']
manifest=read(PACKAGE/'publication.json')
spec=json.loads((PACKAGE/'spec.yaml').read_text(encoding='utf-8').split('\n',1)[1])
assert manifest['synthesis_sha256']==spec['publication']['synthesisSha256']==digest(HERE/'synthesis.result.json')
assert manifest['review_state']=='reviewable-draft' and not manifest['canonical_publishable']
assert manifest['providers']==['codex'] and set(manifest['waived_providers'])=={'claude','grok'}
assert manifest['statistics']==validation['counts']
assert spec['structure']==result['structure'] and spec['serviceLayers']==result['service_layers']
assert manifest['publication_holds']==spec['researchAdjudication']['publicationHolds']==adjudication['publication_holds']
for bundle in result['structure']['bundles']:
    for layer in bundle['layers']:
        for finding in layer['findings']:
            fields={item['id'] for item in finding['data_elements']}
            assert all(set(q['answer_data'])<=fields for q in finding['questions'])
freeze=read(HERE/'audit-freeze.json')
assert all(digest(HERE/name)==expected for name,expected in freeze['sha256'].items())
checker=(ROOT/'research/runs/wm-pol-017/check_sources.py').read_text(encoding='utf-8').replace('WM-POL-017','WM-OBJ-012')
assert (HERE/'check_sources.py').read_text(encoding='utf-8')==checker

# Repository publisher emits typographic display punctuation. Normalize only this local page.
page=PACKAGE/'index.html'
content=page.read_text(encoding='utf-8')
for old,new in [('\u00b7','-'),('\u2026','...'),('\u2190','&lt;-'),('\u2192','-&gt;'),('\u2013','-'),('\u2014','-'),('\u2018',"'"),('\u2019',"'"),('\u201c','"'),('\u201d','"')]:
    content=content.replace(old,new)
page.write_text(content,encoding='utf-8')
agents=PACKAGE/'AGENTS.md'
body=agents.read_text(encoding='utf-8')
if '## Local package assurance' not in body:
    body+='\n## Local package assurance\n\nLocal package only, noncanonical reviewable draft. Codex was the sole research\nprovider. Claude and Grok were skipped with zero attempts under the owner\nwaiver; the separate local no-tools self-audit is not independent review.\nIndependent review, source/version verification, adopting-profile review and\nexecutable conformance remain holds. Direct HTTP was not attempted under the\nowner-reported sandbox restriction; no source HTTP status was measured. Six\nsource documents were browser-accessible and one had selected indexed support\nonly. See spec.yaml for full holds. Generated distribution URLs do not prove\nremote availability. The publication status describes local package lifecycle.\n'
    agents.write_text(body,encoding='utf-8')

with (HERE/'source-verification.csv').open('w',encoding='utf-8',newline='') as handle:
    writer=csv.DictWriter(handle,fieldnames=['model_id','source_id','url','browser_evidence','http_status','verification_status','notes'],lineterminator='\n')
    writer.writeheader()
    for source in result['sources']:
        partial=source['id']=='SRC-007'
        writer.writerow(dict(model_id='WM-OBJ-012',source_id=source['id'],url=source['url'],browser_evidence='selected indexed excerpt only' if partial else 'document text accessible; selected sections reviewed',http_status='',verification_status='pending-coordinator',notes='Direct HTTP not attempted. Version/applicability and full substantive verification remain open. '+('Full page exceeded browser retrieval size limit.' if partial else 'See source-review.md.')))

handoff='''# WM-OBJ-012 local publication handoff

Sequence 335 is complete through local package generation only. Research and
synthesis validation are valid with zero critical conflicts. Counts: 7 primary
sources from 4 organizations, 6 bundles, 12 layers, 12 findings, 36 questions,
12 artifacts and 6 proposed local functions. Review state: reviewable-draft,
noncanonical. Package: publications/wm-obj-012-assembly-instance-as-built-bom/.

Codex performed source-grounded research, a separate frozen no-tools local
self-audit, schema-validated adjudication and deterministic synthesis. Claude
and Grok were skipped with zero attempts under the owner override and existing
single-provider waiver. No provider agreement or independent review is claimed.

The root is one persistent assembly identity. Local installation occurrences,
lot quantities and original as-built snapshots preserve external component,
design, work and software masters. Later maintenance assertions retain history
and effective/knowledge times. Exactness remains an objective with explicit
unknowns. No physical work, release, deviation approval or recall is authorized.
The unreviewed supplement was reconciled as a lead and was not edited. There is
no legacy alias or legacy specification reference on the registry row.

Holds: independent review; source/version verification; adopting sector/profile
review; executable instance schemas, pinned bindings and conformance fixtures.
Six documents were accessible through browser text and one source has selected
official indexed support only. Direct HTTP was not attempted under the
owner-reported sandbox block. Zero measured HTTP 200 responses means no
measurements, not failed sources. Run check_sources.py outside the sandbox;
it matches the WM-POL-017 checker except for model ID. HTTP success alone does
not close the substantive verification hold. source-verification.csv records
the outstanding source work.

Only this run and its publication folder were written. Shared state, log,
status, registry, supplements and all other models were not edited. No Git
command, deployment, server access or external-provider pass was run. The
coordinator can consume LOG-ROW.md and handle shared bookkeeping separately.
Generated publication URLs and status do not establish a remote deployment.

Validation used the bundled Python executable with PYTHONDONTWRITEBYTECODE=1
and the existing read-only dependency copy through PYTHONPATH:
R:/02_PROJECTS/02_Meta_Models_Platforms/Ver.cy/current/archives/codex-sessions/enterprise-vercy-apple-google-openai-2026-09-21/work/pydeps
No dependency was installed and no repository tool was modified.

See local-package.validation.json for package and frozen-evidence checks.
'''
(HERE/'HANDOFF.md').write_text(handoff,encoding='utf-8')
row='| 2026-10-07 | WM-OBJ-012 local publication | complete | Sequence 335 Assembly Instance / As-built BOM written to publications/wm-obj-012-assembly-instance-as-built-bom as a noncanonical reviewable draft. Codex source-grounded research, separate frozen no-tools self-audit, adjudication and synthesis completed; validation valid, zero critical conflicts. 7 sources, 6 bundles, 12 layers, 12 findings, 36 questions, 12 artifacts and 6 proposed local functions. Claude and Grok skipped with zero attempts under the single-provider waiver. Persistent unit identity, time-qualified installation occurrences, lot quantities, original as-built snapshots and later configuration history preserve external masters. Independent-review, source/version, adopting-profile and executable-conformance holds remain. Direct HTTP not attempted under owner-reported sandbox restriction; statuses unmeasured, coordinator checker prepared. Six browser-accessible documents and one selected indexed source. Shared bookkeeping deferred to the coordinator. |\n'
(HERE/'LOG-ROW.md').write_text(row,encoding='utf-8')

for folder in (HERE,PACKAGE):
    for path in folder.iterdir():
        if path.is_file():
            content=path.read_text(encoding='utf-8')
            assert not re.search('[\u2010-\u2015\u2018-\u201f\u00ab\u00bb]',content),path
            assert content.isascii(),path
report=dict(model_id='WM-OBJ-012',checked_at=datetime.now(timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ'),valid=True,critical_conflicts=0,counts=validation['counts'],synthesis_sha256=digest(HERE/'synthesis.result.json'),package_files={p.name:digest(p) for p in PACKAGE.iterdir() if p.is_file()},checks=['Repository schema and semantic validation','Question answer-data references resolve','Frozen audit inputs unchanged','Adjudication PLAN_SCHEMA valid and digest-bound','Publication identity, source digest and counts','Projected structure and service layers equal synthesis','Reviewable state, waiver and holds visible','ASCII English content and plain punctuation','Coordinator checker equals example with model ID substitution'],http_status_measured=False,http_attempted_count=0,http_200_count=0,review_state='reviewable-draft')
write('local-package.validation.json',report)
print(json.dumps({'valid':True,'critical_conflicts':0,'counts':validation['counts'],'publication_folder':str(PACKAGE),'http_status_measured':False},indent=2))
