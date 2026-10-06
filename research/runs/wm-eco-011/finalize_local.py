"""Verify and hand off only WM-ECO-011; never write shared bookkeeping."""
import csv
import hashlib
import json
import re
import sys
from datetime import datetime, timezone
from pathlib import Path

HERE=Path(__file__).resolve().parent
ROOT=HERE.parents[2]
PACKAGE=ROOT/'publications/wm-eco-011-economic-asset-view'
NOW=datetime.now(timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ')
sys.path.insert(0,str(ROOT/'tools'))
from validate_model_research import validate
from adjudicate_model_research import PLAN_SCHEMA
from jsonschema import Draft202012Validator

def read(path):
    return json.loads(path.read_text(encoding='utf-8'))
def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()
def write(path,value):
    path.write_text(json.dumps(value,ensure_ascii=True,indent=2)+'\n',encoding='utf-8')

# Normalize generated display punctuation, leaving frozen synthesis untouched.
page=PACKAGE/'index.html'
content=page.read_text(encoding='utf-8')
for old,new in [('\u00b7','-'),('\u2026','...'),('\u2190','&lt;-'),('\u2013','-'),('\u2014','-'),('\u2018',"'"),('\u2019',"'"),('\u201c','"'),('\u201d','"')]:
    content=content.replace(old,new)
page.write_text(content,encoding='utf-8')
agents=PACKAGE/'AGENTS.md'
content=agents.read_text(encoding='utf-8')
if '## Local package assurance' not in content:
    content+='\n## Local package assurance\n\nThis is a local noncanonical reviewable draft. Codex is the sole research\nprovider. Claude and Grok were skipped with zero attempts under the owner\nwaiver. The separate local no-tools self-audit is not independent review.\nIndependent review, source/version checks, qualified jurisdiction and asset\nprofiles, and executable conformance remain holds. Direct HTTP was not attempted\nunder the reported sandbox restriction; no direct status was measured.\nSee spec.yaml for full holds. Generated publication lifecycle metadata describes\nthis local package and does not establish remote availability.\n'
    agents.write_text(content,encoding='utf-8')

queue=HERE/'source-verification.csv'
with queue.open(encoding='utf-8',newline='') as handle:
    reader=csv.DictReader(handle); fields=reader.fieldnames; rows=list(reader)
for row in rows:
    row['live_status']='unverified'
    row['version_status']='unverified'
    row['claim_support_status']='partial-indexed-excerpt' if row['source_id']=='SRC-006' else 'selected-sections-reviewed-by-codex'
    row['notes']='No direct HTTP attempted under owner-reported sandbox block. Coordinator checker pending; see source-review.md. '+('Official indexed excerpts only; full browser opens returned challenge, current consolidation unverified.' if row['source_id']=='SRC-006' else 'Browser text available; selected content reviewed, not entire source or present-version certification.')
with queue.open('w',encoding='utf-8',newline='') as handle:
    writer=csv.DictWriter(handle,fieldnames=fields,lineterminator='\n');writer.writeheader();writer.writerows(rows)

result=read(HERE/'synthesis.result.json')
validation=validate(result,'WM-ECO-011')
assert validation==read(HERE/'synthesis.validation.json') and validation['valid']
adjudication=read(HERE/'adjudication.json')
assert adjudication['reviewable'] and not adjudication['critical_conflicts']
plan=read(HERE/'synthesis-plan.json')
Draft202012Validator(PLAN_SCHEMA).validate(plan)
assert plan['base_provider']=='codex' and plan['confidence']!='high'
assert not plan['add_findings'] and not plan['add_functions']
freeze=read(HERE/'audit-freeze.json')
for name,expected in freeze['sha256'].items():
    assert digest(HERE/name)==expected, name
audit=read(HERE/'adjudication-run.manifest.json')
assert audit['output_sha256']==digest(HERE/'synthesis-plan.json')
assert audit['audit_memo_sha256']==digest(HERE/'no-tools-audit.md')
assert audit['input_sha256']==digest(HERE/'audit-evidence-pack.json')
manifest=read(PACKAGE/'publication.json')
spec=json.loads((PACKAGE/'spec.yaml').read_text(encoding='utf-8').split('\n',1)[1])
synthesis_digest=digest(HERE/'synthesis.result.json')
assert manifest['synthesis_sha256']==spec['publication']['synthesisSha256']==synthesis_digest
assert manifest['model_id']=='WM-ECO-011' and manifest['slug']==PACKAGE.name
assert manifest['review_state']=='reviewable-draft' and not manifest['canonical_publishable']
assert manifest['providers']==['codex'] and set(manifest['waived_providers'])=={'claude','grok'}
assert manifest['statistics']==validation['counts']==spec['statistics']
for section,projected in [('model','model'),('sources','sources'),('structure','structure'),('functions','functions'),('composition','composition'),('service_layers','serviceLayers'),('coverage','coverage')]:
    assert spec[projected]==result[section],section
assert manifest['publication_holds']==spec['researchAdjudication']['publicationHolds']==adjudication['publication_holds']
assert all(hold in page.read_text(encoding='utf-8') for hold in manifest['publication_holds'])
checker=(HERE/'check_sources.py').read_text(encoding='utf-8')
expected=(ROOT/'research/runs/wm-pol-017/check_sources.py').read_text(encoding='utf-8').replace('WM-POL-017','WM-ECO-011')
assert checker==expected
assert read(HERE/'source-http-checks.json')['attempt_count']==0
for file in PACKAGE.iterdir():
    text=file.read_text(encoding='utf-8')
    assert text.isascii(),file.name
    assert not re.search('[\u2010-\u2015\u2018-\u201f\u00ab\u00bb]',text),file.name

report=dict(model_id='WM-ECO-011',sequence=247,checked_at=NOW,valid=True,critical_conflicts=0,counts=validation['counts'],synthesis_sha256=synthesis_digest,package_files={f.name:digest(f) for f in PACKAGE.iterdir()},checks=['Repository schema and semantic validation','PLAN_SCHEMA and frozen evidence digests','Audit manifest input, plan and memo digests','Publication identity, counts and complete projected content','Visible provider waiver and identical holds in manifest, spec and page','Generated package English ASCII punctuation','Coordinator checker equals completed example except model ID'],direct_http_attempts=0,http_200_count=0,http_limitation='No direct HTTP attempted; owner-reported sandbox restriction. Browser evidence documented separately.',shared_file_updates='None by this run; coordinator integration required')
write(HERE/'local-package.validation.json',report)
(HERE/'HANDOFF.md').write_text('''# WM-ECO-011 local publication handoff

Sequence 247 is complete through local package generation only.
Validation: valid. Critical conflicts: 0.
Counts: 8 sources, 6 bundles, 12 layers, 12 findings, 36 questions,
12 artifacts and 6 proposed local functions.

Package: publications/wm-eco-011-economic-asset-view/.
Required spec.yaml, publication.json and AGENTS.md plus index.html are present.
Research state: reviewable-draft, noncanonical. Publication lifecycle metadata
is local package metadata; no remote availability was checked or claimed.
See local-package.validation.json for final assurance and file digests.

The root is a person-side inventory aggregate of assertions and references,
not an asset, right, account or position master. Legacy B11 and its unreviewed
supplement were reconciled without editing either. No existing registry relation
rows name this model; the composition references are proposed semantic links.

Claude and Grok were skipped with zero attempts under the owner override and
research/provider-policy.json. Codex source-grounded research, separate frozen
no-tools self-audit, PLAN_SCHEMA validation, comparison and synthesis completed.
The external-provider-launching adjudication CLI was not invoked; its helpers
and schema were used locally as in wm-pol-017.

Holds remain: independent external review, live source/version verification,
qualified jurisdiction and asset-class profiles, and executable conformance.
The synthesis tool also adds a redundant provider-waiver hold, so the manifest
contains five hold strings covering these four categories.

Direct HTTP checks: zero attempts and zero measured HTTP 200 responses. No
request failure or status was fabricated. The owner reported the sandbox block.
The coordinator should run check_sources.py outside the sandbox and then review
source-verification.csv and source-review.md. The checker is identical to the
wm-pol-017 implementation except model report ID. Browser text was available
for seven sources; selected sections were reviewed. GDPR support is restricted
to official indexed excerpts because full browser opens returned a challenge.
Source editions, full claim coverage and legal applicability remain unverified.

Only this run and its publication folder were written. Shared STATE.json,
LOG.md, status.csv, registry and card supplements were not edited. No git,
deployment, server, remote application or sibling model actions were performed.
LOG-ROW.md contains one row for coordinator integration. Stop after this model.

Validation used the bundled Python interpreter:
C:/Users/archi/.cache/codex-runtimes/codex-primary-runtime/dependencies/python/python.exe
with PYTHONPATH set to the existing read-only dependency directory:
R:/02_PROJECTS/02_Meta_Models_Platforms/Ver.cy/current/archives/codex-sessions/enterprise-vercy-apple-google-openai-2026-09-21/work/pydeps
No repository tools were modified and no dependencies were installed.
''',encoding='utf-8')
(HERE/'LOG-ROW.md').write_text('| 2026-10-06 | WM-ECO-011 local publication | complete | Sequence 247 Economic Asset view written to publications/wm-eco-011-economic-asset-view as a noncanonical reviewable draft. Codex source-grounded research and separate frozen no-tools self-audit completed; validation valid, zero critical conflicts. 8 sources, 6 bundles, 12 layers, 12 findings, 36 questions, 12 artifacts and 6 proposed local functions. Claude and Grok skipped with zero attempts under the owner-authorized single-provider waiver. Person-side inventory aggregate separates holding assertions, source evidence, partial changes, value observations and obligation references from external masters; legacy automatic estate disclosure and universal register identity rejected. Direct HTTP unattempted under the reported sandbox restriction; coordinator checker prepared. Independent-review, source/version, qualified-profile and executable-conformance holds remain. Shared bookkeeping deferred to the coordinator. |\n',encoding='utf-8')
print(json.dumps(dict(valid=True,model_id='WM-ECO-011',critical_conflicts=0,counts=validation['counts'],publication=str(PACKAGE.relative_to(ROOT)),hold_count=len(manifest['publication_holds']))))
