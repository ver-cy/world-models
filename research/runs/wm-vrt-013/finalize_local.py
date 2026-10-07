"""Verify and finish only the WM-VRT-013 run and its local publication."""
import csv
import hashlib
import json
from datetime import datetime, timezone
from pathlib import Path

HERE=Path(__file__).resolve().parent
ROOT=HERE.parents[2]
PACKAGE=ROOT/'publications/wm-vrt-013-digital-thread'

def read(path):
    return json.loads(path.read_text(encoding='utf-8'))
def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()
def write(path,value):
    path.write_text(json.dumps(value,ensure_ascii=True,indent=2)+'\n',encoding='utf-8')

# The repository page template uses typographic punctuation. Normalize only the
# generated human page; frozen evidence and synthesized specification stay intact.
page=PACKAGE/'index.html'
content=page.read_text(encoding='utf-8')
for old,new in [('\u00b7','-'),('\u2026','...'),('\u2190','&lt;-'),('\u2010','-'),('\u2011','-'),('\u2012','-'),('\u2013','-'),('\u2014','-'),('\u2018',"'"),('\u2019',"'"),('\u201c','"'),('\u201d','"'),('\u00ab','"'),('\u00bb','"')]:
    content=content.replace(old,new)
page.write_text(content,encoding='utf-8')
agents=PACKAGE/'AGENTS.md'
agent_text=agents.read_text(encoding='utf-8')
assurance='''
## Local package assurance

This is a locally generated, noncanonical reviewable draft. Codex is the sole
research provider. Claude and Grok were skipped with zero attempts under the
owner-authorized single-provider waiver. The separate no-tools Codex self-audit
is not independent external review.

Independent-review, source/version, adopting-sector policy and executable-
conformance holds remain. Direct HTTP checks were not attempted in the sandbox;
all statuses are unmeasured. Six official documents received selected browser
review and two ISO sources only catalog-abstract review. Full normative ISO text
and operational conformance are not verified. See spec.yaml for every hold.
Local package generation does not establish remote availability.

The pattern governs local trace claims and selected views. External design,
physical-item, operations and twin records retain their own authority. Proposed
functions do not authorize external master writes or physical actions.
'''
if '## Local package assurance' not in agent_text:
    agents.write_text(agent_text+assurance,encoding='utf-8')

queue=HERE/'source-verification.csv'
with queue.open(encoding='utf-8',newline='') as h:
    reader=csv.DictReader(h); fields=reader.fieldnames; rows=list(reader)
for row in rows:
    row['live_status']='unverified'
    row['version_status']='unverified'
    row['claim_support_status']='partially-reviewed-by-codex'
    row['notes']='Direct HTTP not attempted: owner-reported sandbox restriction; response status unmeasured. '+('Official catalog abstract only; full ISO text unavailable.' if row['source_id'] in ('SRC-007','SRC-008') else 'Selected sections of official web document reviewed.')+' See source-review.md. No independent review, latest-version guarantee or executable conformance.'
with queue.open('w',encoding='utf-8',newline='') as h:
    writer=csv.DictWriter(h,fieldnames=fields,lineterminator='\n'); writer.writeheader(); writer.writerows(rows)

result=read(HERE/'synthesis.result.json')
validation=read(HERE/'synthesis.validation.json')
adjudication=read(HERE/'adjudication.json')
manifest=read(PACKAGE/'publication.json')
spec=json.loads((PACKAGE/'spec.yaml').read_text(encoding='utf-8').split('\n',1)[1])
freeze=read(HERE/'audit-freeze.json')
for name,expected in freeze['sha256'].items():
    assert digest(HERE/name)==expected, 'Frozen input changed: '+name
assert validation['valid'] and not adjudication['critical_conflicts']
assert manifest['review_state']=='reviewable-draft' and not manifest['canonical_publishable']
assert manifest['synthesis_sha256']==spec['publication']['synthesisSha256']==digest(HERE/'synthesis.result.json')
assert manifest['statistics']==validation['counts']
for key in ('model','sources','structure','functions','composition','coverage'):
    assert spec[key]==result[key], 'Projection mismatch: '+key
assert spec['serviceLayers']==result['service_layers']
assert manifest['publication_holds']==spec['researchAdjudication']['publicationHolds']==adjudication['publication_holds']
assert manifest['providers']==['codex'] and set(manifest['waived_providers'])=={'claude','grok'}
assert spec['metaModel']['entryKind']=='pattern'
assert all(not c['required'] for c in result['composition'])
findings=[f for b in result['structure']['bundles'] for l in b['layers'] for f in l['findings']]
for finding in findings:
    data_ids={d['id'] for d in finding['data_elements']}
    assert all(set(q['answer_data'])<=data_ids for q in finding['questions'])
assert len(result['service_layers'])==8
assert (HERE/'check_sources.py').read_text(encoding='utf-8')==(ROOT/'research/runs/wm-pol-017/check_sources.py').read_text(encoding='utf-8').replace('WM-POL-017','WM-VRT-013')
assert read(HERE/'source-http-checks.json')['attempt_count']==0
assert all(p['attempt_count']==0 and p['status']=='skipped' for p in read(HERE/'provider-attempts.json')['attempts'])
for path in PACKAGE.iterdir():
    if path.is_file():
        text=path.read_text(encoding='utf-8')
        assert not any(c in text for c in '\u2010\u2011\u2012\u2013\u2014\u2018\u2019\u201c\u201d\u00ab\u00bb'), 'Disallowed punctuation: '+path.name
assert 'reviewable-draft' in content and 'Claude' in content and 'Grok' in content
assert 'Independent external review' in content and 'Direct HTTP checks were not attempted' in content
write(HERE/'local-package.validation.json',{'model_id':'WM-VRT-013','sequence':364,'checked_at':datetime.now(timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ'),'valid':True,'critical_conflicts':0,'review_state':'reviewable-draft','canonical':False,'counts':validation['counts'],'checks':['Frozen inputs intact','Plan validated using repository adjudication schema','Schema and semantic synthesis validation passed','Publication and synthesis hashes match','All projected content and holds match','All question answer references resolve','Eight service layers present','Provider waiver visible in spec, manifest, AGENTS and human page','Checker matches completed example except model ID','Direct HTTP remains unattempted and unmeasured','Plain punctuation in generated package'],'files':{p.name:digest(p) for p in PACKAGE.iterdir() if p.is_file()}})
(HERE/'HANDOFF.md').write_text('''# WM-VRT-013 local publication handoff

Sequence 364, Digital Thread, is complete through local package generation on
2026-10-07. Review state is reviewable-draft and noncanonical. Validation is
valid with zero critical conflicts: 8 sources, 6 bundles, 12 layers, 12 findings,
48 questions, 12 artifacts and 6 proposed local functions.

Package: publications/wm-vrt-013-digital-thread/ with spec.yaml,
publication.json, AGENTS.md and index.html. See local-package.validation.json.
The repository publisher labels distribution lifecycle as published; this run
only generated local files and does not establish availability on a server.

The pattern boundary is preserved. The registry's Digital Twin parent remains
an optional candidate alignment. Thread application identity, claim authority,
version resolution, representation integrity and physical configuration are
separate. The unreviewed supplement was reconciled as a lead and not edited.
There is no legacy_alias or existing_spec_ref to reconcile.

Claude and Grok were skipped with zero attempts under the existing waiver.
Codex completed source-grounded research and a separate frozen no-tools local
self-audit. Repository adjudication helpers and PLAN_SCHEMA were used without
invoking the CLI that launches Claude. Independent review remains absent.

Four hold areas remain: independent review, source/version verification,
adopting-sector policy, and executable conformance. The synthesizer adds its
standard independent-review reminder, yielding five hold strings. Six official
documents received selected-section browser review and two ISO sources only
catalog-abstract review. No full normative ISO text or operational certification
is claimed. Direct HTTP was not attempted under the owner-reported sandbox
restriction; all eight response statuses are unmeasured. The zero measured
HTTP 200 count has zero attempts and must not be read as eight failures.

Coordinator action: run check_sources.py outside the sandbox, review the
resulting status and hashes along with source-review.md, and close claims or
version holds only with supporting evidence. The checker matches the WM-POL-017
implementation except for this model ID. LOG-ROW.md is ready for coordinator
bookkeeping. Do not rerun skipped providers as part of this handoff.

No Git command, server operation or deployment was run. No shared registry,
queue, state, log, supplement, site or other model file was edited. Branch state
was not checked because the owner explicitly prohibited Git. The requested
branch is treated as supplied context. The coordinator handles shared updates.

Validation used the bundled Python interpreter with -B and the same existing
read-only jsonschema dependency copy as WM-POL-017 through PYTHONPATH:
R:/02_PROJECTS/02_Meta_Models_Platforms/Ver.cy/current/archives/codex-sessions/enterprise-vercy-apple-google-openai-2026-09-21/work/pydeps
No dependency installation or repository-tool modification was needed.
Stopped after this one model. No blocking problem remains for the local draft.
''',encoding='utf-8')
(HERE/'LOG-ROW.md').write_text('| 2026-10-07 | WM-VRT-013 local publication | complete | Sequence 364 Digital Thread packaged in publications/wm-vrt-013-digital-thread/ as a noncanonical reviewable draft. Codex source-grounded research, separate frozen no-tools self-audit, local adjudication and synthesis completed; validation valid, zero critical conflicts. 8 sources, 6 bundles, 12 layers, 12 findings, 48 questions, 12 artifacts and 6 proposed local functions. Claude and Grok skipped with zero attempts under the owner-authorized single-provider waiver. Pattern boundary preserves external masters and treats the Digital Twin parent as optional alignment. Six selected browser documents and two ISO catalog abstracts reviewed; direct HTTP unattempted and statuses unmeasured, coordinator checker prepared. Independent-review, source/version, adopting-sector policy and executable-conformance holds remain. Shared bookkeeping reserved for the coordinator; stopped after this model. |\n',encoding='utf-8')
print(json.dumps({'valid':True,'counts':validation['counts'],'publication':str(PACKAGE),'holds':len(adjudication['publication_holds']),'critical_conflicts':0},indent=2))
