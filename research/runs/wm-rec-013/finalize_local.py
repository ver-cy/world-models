"""Verify only this run and its local publication; do not update shared state."""
import csv
import hashlib
import json
import re
import sys
from datetime import datetime, timezone
from pathlib import Path
HERE=Path(__file__).resolve().parent
ROOT=HERE.parents[2]
PACKAGE=ROOT/'publications/wm-rec-013-operational-log-trace'
sys.path.insert(0,str(ROOT/'tools'))
from validate_model_research import validate
def read(path):
    return json.loads(path.read_text(encoding='utf-8'))
def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()
def write(name,value):
    (HERE/name).write_text(json.dumps(value,ensure_ascii=True,indent=2)+'\n',encoding='utf-8')

# The renderer supplies display punctuation. Normalize only generated artifacts.
for path in PACKAGE.iterdir():
    if path.is_file():
        content=path.read_text(encoding='utf-8')
        for old,new in [('\u00b7','-'),('\u2026','...'),('\u2190','&lt;-'),('\u2010','-'),('\u2011','-'),('\u2012','-'),('\u2013','-'),('\u2014','-'),('\u2015','-'),('\u2018',"'"),('\u2019',"'"),('\u201c','"'),('\u201d','"'),('\u00ab','"'),('\u00bb','"')]:
            content=content.replace(old,new)
        path.write_text(content,encoding='utf-8')
agents=PACKAGE/'AGENTS.md'
agents.write_text(agents.read_text(encoding='utf-8')+'\n## Local package assurance\n\nThis is a locally generated reviewable draft, not a canonical release. Codex is\nthe sole active provider. Claude and Grok were skipped under the owner waiver.\nThe separate local no-tools self-audit is not independent external review.\nIndependent review, source/version verification, qualified policy profiles and\nexecutable conformance remain holds. Direct HTTP checks were not run in the\nblocked sandbox; no HTTP status was measured. See spec.yaml and the run handoff.\nThe generated catalogue URLs do not establish remote availability.\n',encoding='utf-8')

result=read(HERE/'synthesis.result.json')
validation=validate(result,'WM-REC-013')
assert validation['valid'],validation
write('synthesis.validation.json',validation)
adj=read(HERE/'adjudication.json')
manifest=read(PACKAGE/'publication.json')
spec=json.loads((PACKAGE/'spec.yaml').read_text(encoding='utf-8').split('\n',1)[1])
assert not adj['critical_conflicts']
assert manifest['model_id']=='WM-REC-013'
assert manifest['synthesis_sha256']==spec['publication']['synthesisSha256']==digest(HERE/'synthesis.result.json')
assert spec['structure']==result['structure'] and spec['serviceLayers']==result['service_layers']
assert spec['functions']==result['functions'] and spec['composition']==result['composition']
assert manifest['statistics']==validation['counts']
assert manifest['review_state']=='reviewable-draft' and not manifest['canonical_publishable']
assert manifest['providers']==['codex'] and manifest['waived_providers']==['claude','grok']
assert all(h in spec['researchAdjudication']['publicationHolds'] for h in adj['publication_holds'])
assert all(h in (PACKAGE/'index.html').read_text(encoding='utf-8') for h in adj['publication_holds'])
freeze=read(HERE/'audit-freeze.json')
for name,expected in freeze['sha256'].items():
    assert digest(HERE/name)==expected,name
reference=(ROOT/'research/runs/wm-pol-017/check_sources.py').read_text(encoding='utf-8').replace('WM-POL-017','WM-REC-013')
assert (HERE/'check_sources.py').read_text(encoding='utf-8')==reference
with (HERE/'source-verification.csv').open(encoding='utf-8',newline='') as handle:
    reader=csv.DictReader(handle); fields=reader.fieldnames; rows=list(reader)
for row in rows:
    row['live_status']='unverified'
    row['version_status']='unverified'
    row['claim_support_status']='selected-sections-reviewed-by-codex'
    row['notes']='Selected primary content read through web tool; see source-review.md. Direct HTTP not attempted due to owner-reported sandbox block. Version pins, errata and independent verification remain open.'
with (HERE/'source-verification.csv').open('w',encoding='utf-8',newline='') as handle:
    writer=csv.DictWriter(handle,fieldnames=fields,lineterminator='\n');writer.writeheader();writer.writerows(rows)

(HERE/'LOG-ROW.md').write_text('| 2026-10-06 | WM-REC-013 local publication | complete | Sequence 209 Operational Log / Trace written to publications/wm-rec-013-operational-log-trace as a noncanonical reviewable draft. Codex source-grounded research, separate frozen no-tools self-audit, adjudication and synthesis completed; validation valid, zero critical conflicts. 8 primary sources, 6 bundles, 12 layers, 12 findings, 36 questions, 12 artifacts and 6 proposed local functions. Claude and Grok skipped under the owner-authorized single-provider waiver. Retained aggregate boundary, uncertain ordering, partial trace graphs, sampling and loss, scoped integrity evidence, controlled access and policy-bound disposition. Direct HTTP checks not attempted in the blocked sandbox; zero measured HTTP 200 responses. Independent-review, source/version, qualified-profile and executable-conformance holds remain. Coordinator owns shared checkpoint updates. |\n',encoding='utf-8')
(HERE/'HANDOFF.md').write_text('''# WM-REC-013 local publication handoff

Sequence 209 is complete through local package generation. Validation is valid
with zero critical conflicts. Counts: 8 primary sources, 6 bundles, 12 layers,
12 findings, 36 questions, 12 artifacts and 6 proposed local functions.

Package: publications/wm-rec-013-operational-log-trace/ with spec.yaml,
publication.json, AGENTS.md and index.html. Assurance is reviewable-draft and
noncanonical. See local-package.validation.json for projection and digest checks.

Claude and Grok were skipped under the owner override and existing single-provider
waiver. A separate frozen local no-tools self-audit was serialized against the
repository adjudication plan schema; the external-provider CLI was not invoked.
The registry has no legacy alias or previous specification. The unreviewed card
supplement was reconciled as a lead and was not edited.

Holds remain: independent external review; direct source/version and errata
verification; qualified authority, privacy, retention and integrity profiles;
executable nested schemas, adapters, neighbor bindings and adverse-case fixtures.
Eight primary documents were accessed with the web tool for selected claims.
No direct HTTP request was attempted in this sandbox. Zero HTTP 200 responses
were measured, which must not be described as eight failed requests.

Coordinator action: run research/runs/wm-rec-013/check_sources.py outside the
sandbox. It is the wm-pol-017 checker with only the model identifier adapted.
HTTP success alone does not close substantive source or version verification.
The resulting source-http-checks.json will supersede the frozen not-run report;
retain the audit-evidence-pack.json as the historical audit input and do not
misrepresent a later HTTP result as evidence available during this audit.

Only this run and its publication folder were written. No shared status, registry,
supplement or stream checkpoint was changed. LOG-ROW.md is ready for coordinator
integration. No Git command, server operation or deployment was performed.

Repository validation, comparison, synthesis, source queue and publication tools
were used without modification. Python dependencies came from the same read-only
copy as wm-pol-017 via PYTHONPATH:
R:/02_PROJECTS/02_Meta_Models_Platforms/Ver.cy/current/archives/codex-sessions/enterprise-vercy-apple-google-openai-2026-09-21/work/pydeps
PYTHONDONTWRITEBYTECODE=1 prevented tool imports writing outside the allowed run.
The bundled interpreter is C:/Users/archi/.cache/codex-runtimes/codex-primary-runtime/dependencies/python/python.exe.
''',encoding='utf-8')
for folder in (HERE,PACKAGE):
    for path in folder.iterdir():
        if path.is_file():
            content=path.read_text(encoding='utf-8')
            assert not re.search('[\u2010-\u2015\u2018-\u201f\u00ab\u00bb]',content),path
            assert content.isascii(),path
write('local-package.validation.json',dict(model_id='WM-REC-013',checked_at=datetime.now(timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ'),valid=True,critical_conflicts=0,counts=validation['counts'],synthesis_sha256=digest(HERE/'synthesis.result.json'),package_files={p.name:digest(p) for p in PACKAGE.iterdir() if p.is_file()},checks=['Repository schema and semantic validation','Frozen evidence and audit hashes','Publication identity and counts','Projected structure, services, functions and composition','Reviewable noncanonical state and visible holds','Source checker matches reference except model ID','ASCII content and punctuation'],direct_http_attempted_count=0,http_200_count=0))
print(json.dumps({'valid':True,'critical_conflicts':0,'counts':validation['counts'],'package':str(PACKAGE)}))
