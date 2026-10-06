"""Verify and hand off exactly this local package; never update shared state."""
import csv
import hashlib
import json
import re
import sys
from datetime import datetime, timezone
from pathlib import Path

HERE=Path(__file__).resolve().parent
ROOT=HERE.parents[2]
PACKAGE=ROOT/'publications/wm-pol-018-public-service-government-service'
sys.path.insert(0,str(ROOT/'tools'))
from validate_model_research import validate

def read(path):
    return json.loads(path.read_text(encoding='utf-8'))
def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()
def write(path,value):
    path.write_text(json.dumps(value,ensure_ascii=True,indent=2)+'\n',encoding='utf-8')

# Generated display punctuation only. Frozen research and machine content remain intact.
page=PACKAGE/'index.html'
text=page.read_text(encoding='utf-8')
for old,new in [('\u00b7','-'),('\u2026','...'),('\u2190','&lt;-'),('\u2013','-'),('\u2014','-'),('\u2018',"'"),('\u2019',"'"),('\u201c','"'),('\u201d','"')]:
    text=text.replace(old,new)
page.write_text(text,encoding='utf-8')
agents=PACKAGE/'AGENTS.md'
text=agents.read_text(encoding='utf-8')
if '## Local package assurance' not in text:
    text+='\n## Local package assurance\n\nThis is a locally generated reviewable draft, not a verified live deployment.\nCodex is the sole active provider. Claude and Grok were skipped under the owner\nwaiver; the separate local no-tools self-audit is not independent review.\nSource/version, jurisdiction-profile, independent-review and conformance holds\nremain visible in spec.yaml and publication.json. No direct HTTP requests were\nattempted in this run; source status is unmeasured.\n'
    agents.write_text(text,encoding='utf-8')

queue=HERE/'source-verification.csv'
with queue.open(encoding='utf-8',newline='') as handle:
    reader=csv.DictReader(handle); fields=reader.fieldnames; rows=list(reader)
for row in rows:
    partial=row['source_id'] in ('SRC-005','SRC-008')
    row['live_status']='unverified'
    row['version_status']='unverified'
    row['claim_support_status']='partial-indexed-review' if partial else 'selected-sections-reviewed-by-codex'
    row['notes']='Direct HTTP not run under sandbox restriction; coordinator checker supplied. '+('Selected official indexed excerpts only; full text/current consolidation unresolved.' if partial else 'Browser document readable; only selected stated concepts assessed, not independent review or current-version certification.')+' See source-review.md.'
with queue.open('w',encoding='utf-8',newline='') as handle:
    writer=csv.DictWriter(handle,fieldnames=fields,lineterminator='\n'); writer.writeheader(); writer.writerows(rows)

result=read(HERE/'synthesis.result.json')
validation=validate(result,'WM-POL-018')
assert validation==read(HERE/'synthesis.validation.json') and validation['valid']
adj=read(HERE/'adjudication.json')
assert not adj['critical_conflicts'] and adj['reviewable'] and not adj['publishable']
manifest=read(PACKAGE/'publication.json')
spec=json.loads((PACKAGE/'spec.yaml').read_text(encoding='utf-8').split('\n',1)[1])
synthesis_hash=digest(HERE/'synthesis.result.json')
assert manifest['synthesis_sha256']==spec['publication']['synthesisSha256']==synthesis_hash
assert manifest['review_state']=='reviewable-draft' and not manifest['canonical_publishable']
assert manifest['statistics']==validation['counts']
assert spec['structure']==result['structure'] and spec['serviceLayers']==result['service_layers']
assert spec['model']==result['model'] and spec['sources']==result['sources']
assert spec['functions']==result['functions'] and spec['composition']==result['composition']
assert manifest['providers']==['codex'] and manifest['waived_providers']==['claude','grok']
assert manifest['publication_holds']==spec['researchAdjudication']['publicationHolds']==adj['publication_holds']
freeze=read(HERE/'audit-freeze.json')
for name,expected in freeze['sha256'].items():
    assert digest(HERE/name)==expected,name
for file in PACKAGE.iterdir():
    content=file.read_text(encoding='utf-8')
    assert not re.search('[\u2010-\u2015\u2018-\u201f\u00ab\u00bb]',content),file
    assert content.isascii(),file
for file in HERE.iterdir():
    if file.is_file():
        assert file.read_text(encoding='utf-8').isascii(),file
assert (HERE/'check_sources.py').read_text(encoding='utf-8')==(ROOT/'research/runs/wm-pol-017/check_sources.py').read_text(encoding='utf-8').replace('WM-POL-017','WM-POL-018')
write(HERE/'local-package.validation.json',dict(model_id='WM-POL-018',sequence=199,checked_at=datetime.now(timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ'),valid=True,critical_conflicts=0,counts=validation['counts'],synthesis_sha256=synthesis_hash,package_files={f.name:digest(f) for f in PACKAGE.iterdir()},checks=['Repository schema and semantic validation','Frozen audit inputs intact and adjudication plan schema validated','Publication counts, source content, model, structure, functions, composition, service rules and synthesis digest agree','Reviewable state, single provider, waived providers and visible holds','ASCII-only package and run text','Coordinator checker matches WM-POL-017 with model identifier substitution'],source_http_attempted_count=0,source_http_200_count=0,source_http_note='Not measured locally; sandbox restriction.'))
(HERE/'HANDOFF.md').write_text('''# WM-POL-018 local publication handoff

Exactly queue sequence 199 completed through local package generation.
Validation is valid with zero critical conflicts: 8 sources, 6 bundles,
12 layers, 12 findings, 36 questions, 12 artifacts and 6 proposed functions.

Package: `publications/wm-pol-018-public-service-government-service/`.
Contains spec.yaml, publication.json, AGENTS.md and the human-facing index.html.
Research assurance is reviewable-draft and noncanonical. The package manifest's
published lifecycle describes local distribution, not verified remote presence.
See local-package.validation.json for content equality and digest checks.

Claude and Grok were skipped with zero attempts under the owner override and
existing single-provider waiver. Codex source-grounded research, comparison,
frozen no-tools self-audit, PLAN_SCHEMA validation and synthesis are complete.
The Claude-launching adjudication CLI was not used; its schema and helpers were.

The root is one persistent public service offering. Entitlement and delivery
rules remain service-level descriptions; personal applications, cases and
decisions are external optional references. No legacy alias exists. The
unreviewed supplement was reconciled as a lead and was not edited.

Holds: independent review, source/version verification, jurisdiction-profile
review and executable conformance. Six browser documents were readable; two
legal sources were available only as selected official indexed excerpts.
Direct HTTP is blocked by the sandbox instruction: zero requests attempted,
zero measured HTTP 200 responses, and no source declared unavailable on that
basis. Run check_sources.py outside the sandbox. It matches WM-POL-017 except
for the model identifier. Preserve the frozen precheck report before replacing
it with coordinator observations; the original is also in the audit pack.
HTTP success alone does not close substantive or current-version review.

Only this model's run and publication folder were written. Shared state, logs,
status, registry, supplements and deployment targets were not changed. No git
command, external provider pass or deployment was run. LOG-ROW.md is ready for
the coordinator to incorporate. No other model was researched.

Validation used the bundled interpreter:
`C:/Users/archi/.cache/codex-runtimes/codex-primary-runtime/dependencies/python/python.exe`
with PYTHONDONTWRITEBYTECODE=1 and the same read-only jsonschema dependency copy
used for WM-POL-017 through PYTHONPATH:
`R:/02_PROJECTS/02_Meta_Models_Platforms/Ver.cy/current/archives/codex-sessions/enterprise-vercy-apple-google-openai-2026-09-21/work/pydeps`.
No dependency installation or repository-tool change was needed.
''',encoding='utf-8')
(HERE/'LOG-ROW.md').write_text('| 2026-10-06 | WM-POL-018 local publication | complete | Public Service / Government Service written to publications/wm-pol-018-public-service-government-service as a noncanonical reviewable draft. Codex source-grounded research and separate frozen no-tools self-audit completed; validation valid, zero critical conflicts. 8 sources, 6 bundles, 12 layers, 12 findings, 36 questions, 12 artifacts and 6 proposed local functions. Claude and Grok skipped under the owner-authorized single-provider waiver. Persistent offering boundary, external case records, qualified authority, inclusive channels, fees, time, redress and controlled metadata. Direct HTTP not run under sandbox restriction: zero attempted requests and zero measured HTTP 200 responses; coordinator checker supplied. Independent-review, source/version, jurisdiction-profile and conformance holds remain. Exactly sequence 199; shared checkpoint updates deferred to coordinator. |\n',encoding='utf-8')
print(json.dumps(dict(valid=True,critical_conflicts=0,counts=validation['counts'],folder=str(PACKAGE))))
