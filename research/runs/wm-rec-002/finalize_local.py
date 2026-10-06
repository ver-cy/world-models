"""Verify and finish only the WM-REC-002 run and local publication package."""
import csv
import hashlib
import json
import re
from datetime import datetime, timezone
from pathlib import Path

HERE=Path(__file__).resolve().parent
ROOT=HERE.parents[2]
PACKAGE=ROOT/'publications/wm-rec-002-report-statement'
NOW=datetime.now(timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ')
def read(path):
    return json.loads(path.read_text(encoding='utf-8'))
def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()
def write(path,value):
    path.write_text(json.dumps(value,ensure_ascii=True,indent=2)+'\n',encoding='utf-8')

# Repository renderer uses decorative punctuation. Normalize only this model's
# generated display text; retain frozen research and synthesis bytes.
page=PACKAGE/'index.html'
content=page.read_text(encoding='utf-8')
for old,new in [('\u00b7','-'),('\u2026','...'),('\u2190','&lt;-'),('\u2013','-'),('\u2014','-'),('\u2018',"'"),('\u2019',"'"),('\u201c','"'),('\u201d','"')]:
    content=content.replace(old,new)
page.write_text(content,encoding='utf-8')
agents=PACKAGE/'AGENTS.md'
text=agents.read_text(encoding='utf-8')
if '## Local package assurance' not in text:
    text+='\n## Local package assurance\n\nThis package was generated locally as a noncanonical reviewable draft. Codex is\nthe sole active provider; Claude and Grok were skipped under the owner waiver.\nThe separate no-tools phase is a local self-audit, not independent review.\nIndependent review, source/version checks, qualified adoption and executable\nconformance remain holds. Direct HTTP checks were not attempted in the blocked\nsandbox: no HTTP statuses were measured. The coordinator checker is in the run\nfolder. Local package generation does not establish remote availability.\n'
    agents.write_text(text,encoding='utf-8')

queue=HERE/'source-verification.csv'
with queue.open(encoding='utf-8',newline='') as f:
    reader=csv.DictReader(f); fields=reader.fieldnames; rows=list(reader)
for row in rows:
    row['live_status']='unverified-direct-http-not-attempted'
    row['version_status']='pending-independent-version-check'
    row['claim_support_status']='selected-browser-content-reviewed-by-codex'
    row['notes']='See source-review.md. Browser access does not establish measured HTTP status, current version or independent review.'
    if row['source_id']=='SRC-005': row['notes']+=' Dated DQV release pin remains open; Working Group Note.'
    if row['source_id']=='SRC-008': row['notes']+=' SDMX landing page only; linked technical packages unverified.'
with queue.open('w',encoding='utf-8',newline='') as f:
    writer=csv.DictWriter(f,fieldnames=fields,lineterminator='\n'); writer.writeheader(); writer.writerows(rows)

result=read(HERE/'synthesis.result.json')
validation=read(HERE/'synthesis.validation.json')
adjudication=read(HERE/'adjudication.json')
manifest=read(PACKAGE/'publication.json')
spec=json.loads((PACKAGE/'spec.yaml').read_text(encoding='utf-8').split('\n',1)[1])
sha=digest(HERE/'synthesis.result.json')
assert validation['valid'] and not adjudication['critical_conflicts']
assert manifest['model_id']==spec['metaModel']['id']=='WM-REC-002'
assert manifest['synthesis_sha256']==spec['publication']['synthesisSha256']==sha
assert manifest['review_state']=='reviewable-draft' and not manifest['canonical_publishable']
assert spec['structure']==result['structure'] and spec['serviceLayers']==result['service_layers']
assert spec['functions']==result['functions'] and spec['composition']==result['composition']
assert manifest['statistics']==validation['counts']
assert manifest['providers']==['codex'] and set(manifest['waived_providers'])=={'claude','grok'}
assert manifest['publication_holds']==spec['researchAdjudication']['publicationHolds']==adjudication['publication_holds']
assert set(manifest['runtime_requires'])=={'WM-ACT-053','WM-XCT-003','WM-XCT-009'}
freeze=read(HERE/'audit-freeze.json')
for name,expected in freeze['sha256'].items():
    assert digest(HERE/name)==expected, name
audit=read(HERE/'adjudication-run.manifest.json')
assert audit['output_sha256']==digest(HERE/'synthesis-plan.json')
assert audit['audit_memo_sha256']==digest(HERE/'no-tools-audit.md')
original_checker=(ROOT/'research/runs/wm-pol-017/check_sources.py').read_text(encoding='utf-8').replace('WM-POL-017','WM-REC-002')
assert (HERE/'check_sources.py').read_text(encoding='utf-8')==original_checker
for file in PACKAGE.iterdir():
    if file.is_file():
        content=file.read_text(encoding='utf-8')
        assert content.isascii(),file
        assert not re.search('[\u2010-\u2015\u2018-\u201f\u00ab\u00bb]',content),file
assert all((PACKAGE/name).is_file() for name in ('spec.yaml','publication.json','AGENTS.md','index.html'))
write(HERE/'local-package.validation.json',{'model_id':'WM-REC-002','sequence':273,'checked_at':NOW,'valid':True,'critical_conflicts':0,'counts':validation['counts'],'synthesis_sha256':sha,'package_files':{p.name:digest(p) for p in PACKAGE.iterdir() if p.is_file()},'checks':['Repository research schema and semantic validation','Frozen no-tools evidence and adjudication plan digests','Publication identity, statistics and synthesis digest','Structure, services, functions and composition equal synthesis','Provider waiver, noncanonical reviewable state and visible holds','All six outgoing master boundaries and three required readiness bindings','Generated package ASCII and plain punctuation','Coordinator checker matches reference except model ID'],'direct_http_attempt_count':0,'http_200_count':0,'http_status_measured':False})
(HERE/'HANDOFF.md').write_text('''# WM-REC-002 local publication handoff

Sequence 273, Report / Statement, is complete through local package generation.
Validation is valid with zero critical conflicts. Counts: 8 sources from five
organizations, 7 bundles, 14 layers, 14 findings, 42 questions, 14 artifacts and
6 proposed local functions.

Package: publications/wm-rec-002-report-statement/.
Version: 0.3.0, with the legacy N2 v0.2.0 source linked as previous material.
Research state: reviewable-draft, noncanonical. See local-package.validation.json.

Claude and Grok were skipped with zero attempts under the owner override and
existing single-provider waiver. The separate frozen no-tools audit is a local
Codex self-audit. Its plan uses tools/adjudicate_model_research.py helpers and
PLAN_SCHEMA; the Claude-launching CLI was not invoked. Repository validation,
comparison, synthesis and publication tools completed successfully.

The root is a report issue entity. Run, calendar, disclosure policy, publication,
edition and record-master boundaries are preserved. Legacy mandatory filing,
numeric content, attestation, exclusive ownership and wildcard conformance were
not inherited. The unreviewed supplement was read only and reconciled as a lead.

Independent review, source/version verification, qualified adoption profiles and
executable conformance remain holds. Eight source pages were browser-accessible;
direct HTTP was not attempted under the owner-reported sandbox restriction.
Zero measured HTTP 200 responses means unmeasured, not failed or unavailable.
The coordinator can run check_sources.py outside the sandbox. It matches the
WM-POL-017 checker except for model identity. Even HTTP success does not close
claim, version, licensing or profile-applicability holds. Preserve the frozen
audit evidence if later network results supersede source-http-checks.json.

Only this run and its publication folder were written. Shared queue, state,
log, registry and supplement integration belongs to the coordinator. LOG-ROW.md
contains the standalone row. No Git command, server operation or deployment
was performed. The next model was not started.

Python 3.12.14 used the same read-only jsonschema dependency copy as WM-POL-017,
through PYTHONPATH:
R:/02_PROJECTS/02_Meta_Models_Platforms/Ver.cy/current/archives/codex-sessions/enterprise-vercy-apple-google-openai-2026-09-21/work/pydeps

No unresolved execution problem remains. Review and source holds remain open.
''',encoding='utf-8')
(HERE/'LOG-ROW.md').write_text('| 2026-10-06 | WM-REC-002 local publication | complete | Sequence 273 Report / Statement packaged at publications/wm-rec-002-report-statement as a noncanonical reviewable draft. Validation valid; zero critical conflicts. 8 primary sources from five organizations, 7 bundles, 14 layers, 14 findings, 42 questions, 14 artifacts and 6 proposed local functions. Codex source-grounded research and separate frozen no-tools self-audit completed; Claude and Grok skipped with zero attempts under the owner-authorized waiver. Report issue identity and all six outgoing master boundaries reconciled with legacy N2 and the unreviewed supplement. Direct HTTP unattempted under the sandbox restriction, with no measured status; coordinator checker supplied. Independent-review, source/version, qualified-adoption and executable-conformance holds remain. Shared bookkeeping reserved for the coordinator. |\n',encoding='utf-8')
print(json.dumps({'model_id':'WM-REC-002','valid':True,'critical_conflicts':0,'counts':validation['counts'],'publication_folder':str(PACKAGE),'holds':len(manifest['publication_holds'])}))
