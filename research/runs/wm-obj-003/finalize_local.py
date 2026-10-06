"""Publish and verify only this model's local package; no shared bookkeeping."""
import csv
import hashlib
import json
import re
import subprocess
import sys
from datetime import datetime, timezone
from pathlib import Path

HERE=Path(__file__).resolve().parent
ROOT=HERE.parents[2]
PACKAGE=ROOT/'publications/wm-obj-003-tradable-offer-commodity-view'
NOW=datetime.now(timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ')
def read(path):
    return json.loads(path.read_text(encoding='utf-8'))
def write(path,value):
    path.write_text(json.dumps(value,ensure_ascii=True,indent=2)+'\n',encoding='utf-8')
def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()
def run(tool,*args):
    subprocess.run([sys.executable,str(ROOT/'tools'/tool),*map(str,args)],cwd=ROOT,check=True)

run('validate_model_research.py',HERE/'synthesis.result.json','--model-id','WM-OBJ-003','--report',HERE/'synthesis.validation.json')
validation=read(HERE/'synthesis.validation.json')
adjudication=read(HERE/'adjudication.json')
assert validation['valid'] and not adjudication['critical_conflicts']
assert adjudication['status']=='reviewable-draft' and not adjudication['publishable']
for name,sha in read(HERE/'audit-freeze.json')['sha256'].items():
    assert digest(HERE/name)==sha, name
manifest=read(HERE/'adjudication-run.manifest.json')
assert manifest['output_sha256']==digest(HERE/'synthesis-plan.json')
assert manifest['audit_memo_sha256']==digest(HERE/'no-tools-audit.md')
assert manifest['input_sha256']==digest(HERE/'audit-evidence-pack.json')
run('build_source_verification_queue.py','--model-id','WM-OBJ-003')
queue=HERE/'source-verification.csv'
with queue.open(encoding='utf-8',newline='') as handle:
    reader=csv.DictReader(handle); fields=reader.fieldnames; rows=list(reader)
for row in rows:
    row['live_status']='unverified'
    row['version_status']='unverified'
    row['claim_support_status']='reviewed-selected-evidence-not-independent'
    row['notes']='Direct HTTP unattempted under owner-reported sandbox restriction; status unmeasured. See source-review.md for selected browser evidence and limits. '
    if row['source_id'] in ['SRC-007','SRC-008']:
        row['notes']+='Official indexed excerpt only; full retrieval and edition verification pending.'
    elif row['source_id']=='SRC-006':
        row['notes']+='Dynamic overview only; term definitions and release not rendered.'
    elif row['source_id']=='SRC-004':
        row['notes']+='URL says 2.0.1 but retrieved PDF says 2.0; mismatch unresolved.'
    else:
        row['notes']+='Selected document content reviewed; release/current applicability not independently verified.'
with queue.open('w',encoding='utf-8',newline='') as handle:
    writer=csv.DictWriter(handle,fieldnames=fields,lineterminator='\n'); writer.writeheader(); writer.writerows(rows)

run('publish_model_research.py','--model-id','WM-OBJ-003','--version','0.3.0','--previous-version','0.2.0-legacy','--previous-url','https://github.com/ver-cy/world-models/blob/feat/mega-model-registry/models/matter-artifacts/M3-tradable-good.md')
# The shared renderer contains display punctuation; normalize only this package.
page=PACKAGE/'index.html'
content=page.read_text(encoding='utf-8')
for old,new in [('\u00b7','-'),('\u2026','...'),('\u2190','&lt;-'),('\u2013','-'),('\u2014','-'),('\u2018',"'"),('\u2019',"'"),('\u201c','"'),('\u201d','"')]:
    content=content.replace(old,new)
page.write_text(content,encoding='utf-8')
agents=PACKAGE/'AGENTS.md'
content=agents.read_text(encoding='utf-8')
content+='\n## Local package assurance\n\nThis is a locally generated, noncanonical reviewable draft. Codex is the sole\nactive provider. Claude and Grok were skipped with zero attempts under the\nowner-authorized waiver. The separate local no-tools self-audit is not\nindependent external review. Local package generation establishes no remote\navailability.\n\nIndependent review, source/version verification, qualified adoption profiles and\nexecutable conformance remain holds. Direct HTTP checks were not attempted;\nall eight statuses are unmeasured. Two sources have indexed evidence only, one\nis a partial vocabulary overview, and the EPCIS URL/document version mismatch\nremains unresolved. See spec.yaml for the complete holds.\n'
agents.write_text(content,encoding='utf-8')
result=read(HERE/'synthesis.result.json')
publication=read(PACKAGE/'publication.json')
spec=json.loads((PACKAGE/'spec.yaml').read_text(encoding='utf-8').split('\n',1)[1])
sha=digest(HERE/'synthesis.result.json')
assert publication['model_id']==spec['model']['model_id']=='WM-OBJ-003'
assert publication['slug']==PACKAGE.name
assert publication['synthesis_sha256']==spec['publication']['synthesisSha256']==sha
assert publication['statistics']==spec['statistics']==validation['counts']
assert publication['review_state']=='reviewable-draft' and not publication['canonical_publishable']
assert not spec['publication']['publishableCanonical']
assert publication['providers']==['codex'] and publication['waived_providers']==['claude','grok']
for key in ['model','sources','structure','functions','composition','coverage']:
    assert spec[key]==result[key],key
assert spec['serviceLayers']==result['service_layers']
assert publication['publication_holds']==spec['researchAdjudication']['publicationHolds']==adjudication['publication_holds']
assert 'reviewable-draft' in page.read_text() and 'skipped' in agents.read_text()
assert (HERE/'check_sources.py').read_text()==(ROOT/'research/runs/wm-pol-017/check_sources.py').read_text().replace('WM-POL-017','WM-OBJ-003')
for folder in [HERE,PACKAGE]:
    for file in folder.iterdir():
        if file.is_file():
            body=file.read_text(encoding='utf-8')
            assert body.isascii(),file
            assert not re.search('[\u2010-\u2015\u2018-\u201f\u00ab\u00bb]',body),file
write(HERE/'local-package.validation.json',dict(model_id='WM-OBJ-003',sequence=327,checked_at=NOW,valid=True,critical_conflicts=0,counts=validation['counts'],synthesis_sha256=sha,package_files={file.name:digest(file) for file in PACKAGE.iterdir() if file.is_file()},checks=['Repository schema and semantic validation','Frozen evidence and adjudication plan hashes','Publication identity, statistics, synthesis digest and all projected research fields','Reviewable draft, noncanonical flag, provider waiver and visible holds','English authored text and ASCII punctuation','Coordinator checker identical to precedent except model ID'],source_http=dict(attempted=0,measured_statuses=0,counted_http_200=0,limitation='Not attempted under owner-reported sandbox restriction'),scope='Only research/runs/wm-obj-003/ and publications/wm-obj-003-tradable-offer-commodity-view/ written by this run.'))
(HERE/'HANDOFF.md').write_text('''# WM-OBJ-003 local publication handoff

Sequence 327 is complete through local package generation only. The repository
validator reports valid with zero critical conflicts: 8 primary sources from
4 organizations, 6 bundles, 12 layers, 12 findings, 36 questions, 12 artifacts
and 6 proposed local functions.

Package: publications/wm-obj-003-tradable-offer-commodity-view/
Version: 0.3.0, with the 0.2.0 legacy M3 input linked as a previous version.
Assurance: noncanonical reviewable-draft. See local-package.validation.json.

The subject kind is pattern, resolving the registry view-candidate as a governed
market projection. Product type, physical item, lot, stock and commercial offer
masters remain external. The incoming WM-ECO-021 parent candidate is rejected as
inheritance in the research decision only. Legacy M3 and its unreviewed
supplement were reconciled, not treated as source authority or modified.

Claude and Grok were skipped with zero attempts under the existing waiver.
Codex source-grounded research, separate frozen no-tools self-audit, repository
plan-schema validation, comparison, synthesis and publication tools completed.
Independent review, source/version verification, qualified adoption profiles
and executable conformance remain holds.

Direct HTTP checks were not attempted because the owner reports sandbox
blocking. All eight statuses remain unmeasured. Six admitted URLs returned web
content, including a partial dynamic vocabulary overview; two sources have only
official indexed evidence. The EPCIS URL says 2.0.1 but the returned PDF labels
itself 2.0. The source-review memo and CSV preserve these limits. The coordinator
can run check_sources.py outside the sandbox; it matches the WM-POL-017 checker
except for model ID. HTTP success alone does not resolve edition or claim gaps.

Shared state, log, status, registry, supplement and all other model folders were
left untouched. LOG-ROW.md contains the proposed single row for coordinator
integration. No git command, external provider pass or deployment was run. No
server, SSH, site-runtime or external application was touched. Processing stops
after this model; the coordinator owns bookkeeping and any later publication.

Validation used the bundled Python interpreter and the existing read-only
dependency copy via PYTHONPATH:
R:/02_PROJECTS/02_Meta_Models_Platforms/Ver.cy/current/archives/codex-sessions/enterprise-vercy-apple-google-openai-2026-09-21/work/pydeps
No dependency was installed and no repository tool was modified.
''',encoding='utf-8')
(HERE/'LOG-ROW.md').write_text('| 2026-10-07 | WM-OBJ-003 local publication | complete | Sequence 327 Tradable Offer / Commodity view packaged at publications/wm-obj-003-tradable-offer-commodity-view as a noncanonical reviewable draft. Validation valid; zero critical conflicts. 8 primary sources from 4 organizations, 6 bundles, 12 layers, 12 findings, 36 questions, 12 artifacts and 6 proposed local functions. Codex source-grounded research, separate frozen no-tools self-audit, local adjudication and synthesis completed. Claude and Grok skipped with zero attempts under the owner-authorized waiver. Projection pattern reconciles legacy M3 while product, item, lot, stock and commercial-offer masters remain external. Independent-review, source/version, qualified-adoption and executable-conformance holds remain. Direct HTTP unattempted under owner-reported sandbox restriction; statuses unmeasured; coordinator checker prepared. Shared bookkeeping deferred to the coordinator. |\n',encoding='utf-8')
print(json.dumps(dict(valid=True,critical_conflicts=0,counts=validation['counts'],package=str(PACKAGE),review_state='reviewable-draft')))
