"""Finalize and verify only WM-PLC-007 research and its local publication package."""
import csv
import hashlib
import html
import json
import re
import sys
from datetime import datetime, timezone
from pathlib import Path

HERE=Path(__file__).resolve().parent
ROOT=HERE.parents[2]
PACKAGE=ROOT/'publications/wm-plc-007-maritime-zone'
sys.path.insert(0,str(ROOT/'tools'))
from validate_model_research import validate

def read(path):
    return json.loads(path.read_text(encoding='utf-8'))
def write(path,value):
    path.write_text(json.dumps(value,ensure_ascii=True,indent=2)+'\n',encoding='utf-8')
def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()

result=read(HERE/'synthesis.result.json')
validation=validate(result,'WM-PLC-007')
assert validation['valid'],validation
assert validation==read(HERE/'synthesis.validation.json')
adjudication=read(HERE/'adjudication.json')
assert not adjudication['critical_conflicts'] and adjudication['reviewable']
assert not adjudication['publishable']
for name,expected in read(HERE/'audit-freeze.json')['sha256'].items():
    assert digest(HERE/name)==expected,name
audit=read(HERE/'adjudication-run.manifest.json')
assert audit['output_sha256']==digest(HERE/'synthesis-plan.json')
assert audit['audit_memo_sha256']==digest(HERE/'no-tools-audit.md')
assert audit['tools_enabled']==[] and not audit['independent_external_review']
assert (HERE/'check_sources.py').read_bytes()==(ROOT/'research/runs/wm-pol-017/check_sources.py').read_bytes().replace(b'WM-POL-017',b'WM-PLC-007')

page=PACKAGE/'index.html'
text=page.read_text(encoding='utf-8')
for old,new in [('\u00b7','-'),('\u2026','...'),('\u2190','&lt;-'),('\u2013','-'),('\u2014','-'),('\u2018',"'"),('\u2019',"'"),('\u201c','"'),('\u201d','"')]:
    text=text.replace(old,new)
page.write_text(text,encoding='utf-8')
agents=PACKAGE/'AGENTS.md'
text=agents.read_text(encoding='utf-8')
if '## Local package assurance' not in text:
    text+='''
## Local package assurance

This is a locally generated, noncanonical reviewable draft. Catalogue links are
publication metadata; remote availability was not checked by this run. Codex is
the sole research provider. Claude and Grok were skipped with zero attempts
under the owner-authorized waiver. The separate no-tools Codex self-audit is not
independent external review.

Owner: owner designated by the adopting Dimension. Source publishers and legal
claimants do not become model owners by being cited.

- Specification URL: ./spec.yaml
- Storage type URL: unresolved; the adopting Dimension must supply a reviewed binding
- Interface URL: unresolved; the adopting Dimension must supply a reviewed binding
- Processes URL: unresolved; the adopting Dimension must supply a reviewed binding

Independent review, source/version verification, jurisdiction-specific legal
profiles and executable conformance remain holds. Five sources were readable
through the browser and two through indexed excerpts only. Direct HTTP checks
were not attempted; no response status was measured. The coordinator checker is
in research/runs/wm-plc-007/check_sources.py.

Preserve competing claims and segment-level qualifications. Do not infer legal
recognition from publication or permission from geometric inclusion. Proposed
functions require separately validated bindings before operational use.
'''
    agents.write_text(text,encoding='utf-8')

queue=HERE/'source-verification.csv'
with queue.open(encoding='utf-8',newline='') as f:
    reader=csv.DictReader(f); fields=reader.fieldnames; rows=list(reader)
for row in rows:
    excerpt=row['source_id'] in ('SRC-002','SRC-007')
    row['live_status']='unverified-direct-http-not-attempted'
    row['version_status']='unverified-current-applicability'
    row['claim_support_status']='selected-indexed-excerpt-reviewed' if excerpt else 'selected-browser-content-reviewed'
    row['notes']='Codex local review only; no independent verification. '+('Full page retrieval failed; official indexed excerpts only.' if excerpt else 'Selected content reviewed; see source-review.md for exact scope and limitations.')+' Direct HTTP pending coordinator check; no status measured.'
with queue.open('w',encoding='utf-8',newline='') as f:
    writer=csv.DictWriter(f,fieldnames=fields,lineterminator='\n');writer.writeheader();writer.writerows(rows)

manifest=read(PACKAGE/'publication.json')
spec=json.loads((PACKAGE/'spec.yaml').read_text(encoding='utf-8').split('\n',1)[1])
sha=digest(HERE/'synthesis.result.json')
assert manifest['synthesis_sha256']==spec['publication']['synthesisSha256']==sha
assert manifest['model_id']=='WM-PLC-007' and manifest['slug']=='wm-plc-007-maritime-zone'
assert manifest['review_state']=='reviewable-draft' and not manifest['canonical_publishable']
assert manifest['statistics']==validation['counts']==spec['statistics']
for target,source in [('model','model'),('sources','sources'),('structure','structure'),('functions','functions'),('composition','composition'),('serviceLayers','service_layers'),('coverage','coverage')]:
    assert spec[target]==result[source],target
assert manifest['providers']==['codex'] and manifest['waived_providers']==['claude','grok']
for hold in manifest['publication_holds']:
    assert hold in spec['researchAdjudication']['publicationHolds']
    assert hold in html.unescape(page.read_text(encoding='utf-8'))
for file in list(PACKAGE.iterdir())+list(HERE.iterdir()):
    if file.is_file():
        content=file.read_text(encoding='utf-8')
        assert content.isascii(),file
        assert not re.search('[\u2010-\u2015\u2018-\u201f\u00ab\u00bb]',content),file

report=dict(model_id='WM-PLC-007', checked_at=datetime.now(timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ'),valid=True,critical_conflicts=0,counts=validation['counts'],synthesis_sha256=sha,
    package_files={f.name:digest(f) for f in PACKAGE.iterdir() if f.is_file()},
    checks=['Repository schema and semantic validation','Frozen evidence and audit plan/memo digests','Checker byte equivalence except model ID','Package model identity, statistics and synthesis hash','All projected research sections equal synthesis','Noncanonical reviewable state and source/provider holds visible','ASCII punctuation in model-local artifacts'],
    http_attempt_count=0,http_200_count=0,http_status_measured=False,
    limitations=['No operational instance schema, geometry engine or standard mapping was tested','Remote package availability and direct source HTTP status were not checked'])
write(HERE/'local-package.validation.json',report)

(HERE/'HANDOFF.md').write_text('''# WM-PLC-007 local publication handoff

Sequence 350, Maritime Zone, is complete through local package generation.
Validation is valid with zero critical conflicts: 7 sources, 6 bundles,
12 layers, 12 findings, 48 questions, 12 artifacts and 6 proposed local functions.

Package: `publications/wm-plc-007-maritime-zone/`.
Research state: `reviewable-draft`, noncanonical. The publisher's `published`
lifecycle denotes package generation, not remote deployment or canonicality.
See `local-package.validation.json` for package consistency checks.

Claude and Grok were skipped with zero attempts under the existing waiver and
owner override. Codex performed the source-grounded research, then a separate
frozen no-tools semantic self-audit. The repository adjudication PLAN_SCHEMA and
helpers were used locally; its provider-launching CLI was not invoked. Frozen
inputs and plan/memo hashes are recorded. No independent-provider agreement is
claimed.

Five sources were readable through the browser; two official collection pages
were reviewed through indexed excerpts only. Direct HTTP was not attempted under
the owner-reported sandbox block, so no status was measured. `check_sources.py`
matches the completed example except for this model ID. The coordinator can run
it outside the sandbox; source currency and substantive review remain separate
from HTTP success. See `source-review.md` and `source-verification.csv`.

Holds: independent external review; source/version verification including treaty
OCR and individual deposits; jurisdiction-specific legal and reuse profiles;
nested schemas, pinned bindings, geometry and exchange conformance. The
adjudication includes four substantive holds plus the synthesizer's explicit
single-provider waiver reminder. These do not block local reviewable packaging.

The registry has no legacy alias or registered prior specification. The
unreviewed supplement was reconciled as leads only and was not edited. There are
no relation-ledger rows for this model; proposed neighbor references remain
candidates. The branch was supplied by the owner and not independently checked.

Only this model's run and publication folder were written. No shared state,
queue, log, registry or supplement was edited. No Git command, external provider
pass, server access or deployment was performed. The coordinator owns shared
bookkeeping and later repository operations. `LOG-ROW.md` contains the requested
single table row without those claims. No other model was started.

Validation used the bundled Python interpreter with the existing read-only
jsonschema dependency directory via PYTHONPATH:
`R:/02_PROJECTS/02_Meta_Models_Platforms/Ver.cy/current/archives/codex-sessions/enterprise-vercy-apple-google-openai-2026-09-21/work/pydeps`.
Python bytecode writing was disabled. No repository tool or dependency was
modified. No blocking problem remains for this local reviewable package.
''',encoding='utf-8')
(HERE/'LOG-ROW.md').write_text('| 2026-10-07 | WM-PLC-007 local publication | complete | Sequence 350 Maritime Zone packaged in publications/wm-plc-007-maritime-zone as a noncanonical reviewable draft. Codex source-grounded research, separate frozen no-tools self-audit, local adjudication and synthesis completed; validation valid, zero critical conflicts. 7 sources, 6 bundles, 12 layers, 12 findings, 48 questions, 12 artifacts and 6 proposed local functions. Claude and Grok skipped with zero attempts under the owner-authorized single-provider waiver. Stable zone identity, attributed claims, domain-qualified rights, segment-level delimitation, source geometry and temporal revisions preserve external masters. Five readable sources and two indexed-excerpt sources; direct HTTP unattempted under the owner-reported sandbox block, no status measured, coordinator checker prepared. Independent-review, source/version, legal-profile and executable-conformance holds remain. Shared bookkeeping reserved for the coordinator; stopped after this model. |\n',encoding='utf-8')
print(json.dumps(report,indent=2))
