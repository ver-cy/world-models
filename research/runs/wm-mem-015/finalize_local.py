"""Verify and finalize only the authorized run and publication package."""
import csv
import hashlib
import json
import re
from datetime import datetime, timezone
from pathlib import Path

HERE=Path(__file__).resolve().parent
ROOT=HERE.parents[2]
PACKAGE=ROOT/'publications/wm-mem-015-retrieval-passage'
def read(path):
    return json.loads(path.read_text(encoding='utf-8'))
def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()
def write(name,value):
    (HERE/name).write_text(json.dumps(value,ensure_ascii=True,indent=2)+'\n',encoding='utf-8')

assert PACKAGE.resolve().parent == (ROOT/'publications').resolve()
freeze=read(HERE/'audit-freeze.json')
for name,expected in freeze['sha256'].items():
    assert digest(HERE/name)==expected, name
assert (HERE/'check_sources.py').read_bytes()==(ROOT/'research/runs/wm-pol-017/check_sources.py').read_bytes().replace(b'WM-POL-017',b'WM-MEM-015')
validation=read(HERE/'synthesis.validation.json')
result=read(HERE/'synthesis.result.json')
adjudication=read(HERE/'adjudication.json')
manifest=read(PACKAGE/'publication.json')
spec=json.loads((PACKAGE/'spec.yaml').read_text(encoding='utf-8').split('\n',1)[1])
assert validation['valid'] and not adjudication['critical_conflicts']
assert manifest['model_id']=='WM-MEM-015'
assert manifest['review_state']=='reviewable-draft' and not manifest['canonical_publishable']
assert manifest['synthesis_sha256']==spec['publication']['synthesisSha256']==digest(HERE/'synthesis.result.json')
assert manifest['statistics']==validation['counts']
for projection,field in [('structure','structure'),('serviceLayers','service_layers'),('model','model'),('sources','sources'),('functions','functions'),('composition','composition'),('coverage','coverage')]:
    assert spec[projection]==result[field],projection
assert manifest['publication_holds']==spec['researchAdjudication']['publicationHolds']==adjudication['publication_holds']
assert manifest['providers']==['codex'] and manifest['waived_providers']==['claude','grok']

# The shared publisher contains display punctuation; normalize this package only.
page=PACKAGE/'index.html'
content=page.read_text(encoding='utf-8')
for old,new in [('\u00b7','-'),('\u2026','...'),('\u2190','&lt;-'),('\u2013','-'),('\u2014','-'),('\u2018',"'"),('\u2019',"'"),('\u201c','"'),('\u201d','"')]:
    content=content.replace(old,new)
page.write_text(content,encoding='utf-8')
agents=PACKAGE/'AGENTS.md'
text=agents.read_text(encoding='utf-8')
if '## Local package assurance' not in text:
    text+='\n## Local package assurance\n\nCodex is the sole active research provider. Claude and Grok were skipped with\nzero attempts under the owner-authorized waiver. The separate local no-tools\nself-audit is not independent external review. This package is a noncanonical\nreviewable draft generated locally; it makes no remote availability claim.\n\nIndependent review, live source/version verification, adoption profiles and\nexecutable conformance remain holds. Eight primary pages supplied selected\nweb-service content. Direct HTTP was not attempted; all origin statuses remain\nunmeasured. See spec.yaml for every publication hold.\n\nHistory preservation is subject to the explicit retention and disposal policy\nin spec.yaml. It never requires perpetual payload retention or overrides a\nvalid disposal duty. Referenced custodians own external deletion execution.\n'
    agents.write_text(text,encoding='utf-8')

queue=HERE/'source-verification.csv'
with queue.open(encoding='utf-8',newline='') as handle:
    reader=csv.DictReader(handle); fields=reader.fieldnames; rows=list(reader)
for row in rows:
    row['live_status']='unverified'
    row['version_status']='unverified'
    row['claim_support_status']='selected-sections-reviewed-by-codex'
    row['notes']='Selected primary web-service content reviewed; see source-review.md. Direct HTTP unattempted under owner-reported sandbox restriction; no measured origin status or body hash. Version/errata and independent claim-support review pending.'
with queue.open('w',encoding='utf-8',newline='') as handle:
    writer=csv.DictWriter(handle,fieldnames=fields,lineterminator='\n');writer.writeheader();writer.writerows(rows)

handoff='''# WM-MEM-015 local publication handoff

Sequence 253 only is complete through local package generation.
Validation: valid, zero schema or semantic errors, zero critical conflicts.
Counts: 8 primary sources, 6 bundles, 12 layers, 12 findings, 36 questions,
12 artifacts and 6 proposed local functions.

Package: publications/wm-mem-015-retrieval-passage/.
Files include spec.yaml, publication.json, AGENTS.md and index.html.
Research assurance is reviewable-draft and noncanonical. The publication lifecycle
value published records local package generation, not deployment or live status.

Claude and Grok were skipped with zero attempts under the existing waiver.
Codex source-grounded research, separate frozen no-tools self-audit, local plan
validation, deterministic synthesis and package verification are complete.
The adjudication CLI was not invoked because it launches an external provider;
its PLAN_SCHEMA, compact_result and frozen_context helpers were used locally.

Independent review, source/version verification, adoption profiles and executable
conformance remain holds. Eight selected primary pages supplied readable content
through the web service. Direct HTTP was not attempted under the owner-reported
sandbox restriction. Zero HTTP 200 responses were measured; all statuses are
unknown. check_sources.py matches the completed example except for the model ID.
The coordinator can run it outside the sandbox and then separately review claim
support, current versions, updates, errata and applicability.

The root is a passage entity, with source revision, selector and derivation
evidence. Index membership and embeddings are optional references. Query score,
answer grounding, context-policy enforcement and external deletion remain outside
its ownership. Registry parent metadata was reconciled as an optional index
reference. No explicit relation rows, legacy alias or card supplement existed.

Only this run and its publication folder were written. Shared state, log, status,
registry and supplement files were not edited. No git command, deployment or
server operation was run. LOG-ROW.md is ready for coordinator integration.

Validation used the bundled Python interpreter with the same existing read-only
dependency directory as the completed example, through PYTHONPATH:
R:/02_PROJECTS/02_Meta_Models_Platforms/Ver.cy/current/archives/codex-sessions/enterprise-vercy-apple-google-openai-2026-09-21/work/pydeps
Python was run with -B to avoid bytecode writes outside this model. No repository
tool was modified and no dependency was installed. See local-package.validation.json.

No blocking problem remains for this reviewable package. Stop after this model.
'''
(HERE/'HANDOFF.md').write_text(handoff,encoding='utf-8')
(HERE/'LOG-ROW.md').write_text('| 2026-10-21 | WM-MEM-015 local publication | complete | Sequence 253 Retrieval Passage packaged in publications/wm-mem-015-retrieval-passage as a noncanonical reviewable draft. Validation valid; zero critical conflicts. 8 primary sources, 6 bundles, 12 layers, 12 findings, 36 questions, 12 artifacts and 6 proposed local functions. Codex source-grounded research and separate frozen no-tools self-audit completed; Claude and Grok skipped with zero attempts under the owner-authorized waiver. Passage identity, source state, selector, index binding and retrieval occurrence remain distinct. Eight selected primary web-service readings; direct HTTP unattempted with statuses unmeasured and coordinator checker prepared. Independent-review, source/version, adoption-profile and executable-conformance holds remain. Shared bookkeeping reserved for the coordinator; stopped after this model. |\n',encoding='utf-8')

for folder in [HERE,PACKAGE]:
    for file in folder.rglob('*'):
        if not file.is_file(): continue
        body=file.read_text(encoding='utf-8')
        assert not re.search('[\u2010-\u2015\u2018-\u201f\u00ab\u00bb]',body),file
        assert body.isascii(),file
        for forbidden in ['Ork'+'estron','Axia'+'cracy']:
            assert forbidden.casefold() not in body.casefold(),file
        assert not re.search(r'\bM'+'OS'+r'\b',body),file
for hold in manifest['publication_holds']:
    import html
    assert html.escape(hold) in content, 'Hold absent from human page'
write('local-package.validation.json',dict(model_id='WM-MEM-015',checked_at=datetime.now(timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ'),valid=True,critical_conflicts=0,counts=validation['counts'],synthesis_sha256=digest(HERE/'synthesis.result.json'),package_files={p.name:digest(p) for p in PACKAGE.iterdir() if p.is_file()},checks=['Repository schema and semantic validation','Frozen evidence digests and no-tools PLAN_SCHEMA validation','Publication identity, counts and complete synthesis projection','Visible waiver, noncanonical state and holds in specification and human page','ASCII punctuation and prohibited-name scan in both authorized folders','Coordinator checker equals example except for model ID'],direct_http_attempts=0,http_200_count=0,source_status='Origin responses unmeasured; selected web-service content reviewed'))
print(json.dumps(dict(valid=True,critical_conflicts=0,counts=validation['counts'],publication_folder=str(PACKAGE))))
