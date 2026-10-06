"""Verify the generated package and write only this model's handoff records."""
import csv
import hashlib
import json
import re
import sys
from datetime import datetime, timezone
from pathlib import Path
sys.dont_write_bytecode=True
HERE=Path(__file__).resolve().parent
ROOT=HERE.parents[2]
PACKAGE=ROOT/'publications/wm-flw-001-energy'
NOW=datetime.now(timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ')
def read(path):
    return json.loads(path.read_text(encoding='utf-8'))
def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()
def write(path,value):
    path.write_text(json.dumps(value,ensure_ascii=True,indent=2)+'\n',encoding='utf-8')

# Generated display punctuation is normalized without altering frozen research.
page=PACKAGE/'index.html'
content=page.read_text(encoding='utf-8')
for old,new in [('\u00b7','-'),('\u2026','...'),('\u2190','&lt;-'),('\u2013','-'),('\u2014','-'),('\u2018',"'"),('\u2019',"'"),('\u201c','"'),('\u201d','"')]:
    content=content.replace(old,new)
page.write_text(content,encoding='utf-8')
agents=PACKAGE/'AGENTS.md'
content=agents.read_text(encoding='utf-8')
if '## Local package assurance' not in content:
    content+='\n## Local package assurance\n\nThis is a locally generated, noncanonical reviewable draft. Codex is the sole\nactive provider. Claude and Grok were skipped with zero attempts under the\nowner-authorized waiver. The separate frozen no-tools self-audit is not an\nindependent second-provider review.\n\nIndependent review, live source/version verification, adoption-specific\naccounting profiles and executable schemas/mappings remain open holds.\nDirect HTTP checks were not attempted under the owner-reported sandbox block;\nno response status was measured. Public abstracts alone were reviewed for IEC\nand the cybersecurity reference. See spec.yaml for every publication hold.\n\nThe energy account is an information aggregate. Local closure does not establish\nphysical safety or financial settlement. Proposed functions do not control\nassets. Package lifecycle metadata does not prove deployment or remote URL\navailability.\n'
    agents.write_text(content,encoding='utf-8')

queue=HERE/'source-verification.csv'
with queue.open(encoding='utf-8',newline='') as f:
    reader=csv.DictReader(f); fields=reader.fieldnames; rows=list(reader)
for row in rows:
    row['live_status']='unverified'
    row['version_status']='unverified'
    row['claim_support_status']='locally-reviewed-limited'
    row['notes']='Direct HTTP not attempted; status unmeasured. Selected browser evidence reviewed by Codex, not independently. See source-review.md for exact scope. '+('Public abstract only; full text not reviewed.' if row['source_id'] in ['SRC-004','SRC-006'] else 'Selected text only; current revision and profile applicability remain open.')
with queue.open('w',encoding='utf-8',newline='') as f:
    writer=csv.DictWriter(f,fieldnames=fields,lineterminator='\n');writer.writeheader();writer.writerows(rows)

result=read(HERE/'synthesis.result.json')
validation=read(HERE/'synthesis.validation.json')
adjudication=read(HERE/'adjudication.json')
manifest=read(PACKAGE/'publication.json')
spec=json.loads((PACKAGE/'spec.yaml').read_text(encoding='utf-8').split('\n',1)[1])
assert validation['valid'] and not adjudication['critical_conflicts']
assert manifest['synthesis_sha256']==spec['publication']['synthesisSha256']==digest(HERE/'synthesis.result.json')
assert manifest['model_id']=='WM-FLW-001' and manifest['slug']=='wm-flw-001-energy'
assert manifest['statistics']==validation['counts']
assert manifest['review_state']=='reviewable-draft' and not manifest['canonical_publishable']
assert manifest['providers']==['codex'] and set(manifest['waived_providers'])=={'claude','grok'}
assert manifest['publication_holds']==adjudication['publication_holds']==spec['researchAdjudication']['publicationHolds']
assert spec['model']==result['model'] and spec['structure']==result['structure']
assert spec['serviceLayers']==result['service_layers'] and spec['sources']==result['sources']
assert spec['functions']==result['functions'] and spec['composition']==result['composition']
for name,expected in read(HERE/'audit-freeze.json')['sha256'].items():
    assert digest(HERE/name)==expected, 'Frozen evidence changed: '+name
assert (HERE/'check_sources.py').read_text(encoding='utf-8')==(ROOT/'research/runs/wm-pol-017/check_sources.py').read_text(encoding='utf-8').replace('WM-POL-017','WM-FLW-001')
assert read(HERE/'source-http-checks.json')['attempt_count']==0
assert read(HERE/'source-http-checks.json')['statuses_measured'] is False
for file in PACKAGE.iterdir():
    if file.is_file():
        value=file.read_text(encoding='utf-8')
        assert value.isascii(), 'Non-ASCII generated package content: '+str(file)
        assert not re.search('[\u2010-\u2015\u2018-\u201f\u00ab\u00bb]',value)
html=(PACKAGE/'index.html').read_text(encoding='utf-8')
assert 'reviewable-draft' in html and 'Independent external review' in html
assert all(token in html for token in ['Direct HTTP','EIA-930','executable conformance'])

write(HERE/'local-package.validation.json',dict(model_id='WM-FLW-001',sequence=299,checked_at=NOW,valid=True,critical_conflicts=0,counts=validation['counts'],review_state='reviewable-draft',canonical_publishable=False,synthesis_sha256=digest(HERE/'synthesis.result.json'),package_files={p.name:digest(p) for p in PACKAGE.iterdir() if p.is_file()},checks=['Repository research schema and semantic validation','Frozen audit input and adjudication PLAN_SCHEMA validation','Package identity, counts and synthesis digest','Projected structure, source, function, composition and service equality','Visible provider waiver and all publication holds','Generated package ASCII punctuation','Coordinator checker matches example except model ID','Honest unattempted direct HTTP state'],http_attempt_count=0,http_statuses_measured=False,scope_note='Only research/runs/wm-flw-001 and publications/wm-flw-001-energy were written by this work. No git command, shared bookkeeping, server access or deployment.'))

(HERE/'HANDOFF.md').write_text('''# WM-FLW-001 local publication handoff

Exactly one model completed: Energy, queue sequence 299. Validation is valid
with zero critical conflicts. Counts: 8 primary sources from 5 organizations,
6 bundles, 12 layers, 12 findings, 48 questions, 12 artifacts and 6 proposed
local functions.

Package: `publications/wm-flw-001-energy/` contains `spec.yaml`,
`publication.json`, `AGENTS.md` and `index.html`. Review state is
`reviewable-draft`, noncanonical. The generated lifecycle value `published`
describes the distribution package; it is not a deployment claim.
See `local-package.validation.json` for package consistency checks.

Claude and Grok were skipped with zero attempts under the explicit owner
override and existing single-provider waiver. Codex performed primary-source
research, a separate frozen no-tools self-audit, local adjudication and
deterministic synthesis. The audit is not independent external review.
Repository adjudication helpers and PLAN_SCHEMA were used; the CLI that would
launch Claude was not called.

The account aggregate owns bounded quantity assertions and reconciliation
revisions. It preserves profile-specific boundaries, signs, time semantics,
calorific bases and storage treatments. Asset, meter, organization, location,
emission and settlement masters remain outside. No registry relation rows
exist for this model; named composition targets remain unpinned candidates.
The legacy F1 specification and unreviewed supplement were reconciled as leads,
not authorities. No supplement was modified.

Open holds: independent external review; live source/version verification;
adoption-specific accounting, authority and disclosure profiles; executable
nested schemas, pinned mappings and conformance. IEC and cybersecurity evidence
was limited to public abstracts. The EIA-930 unit representation needs explicit
review before implementation. Proposed acceptance cases are not runtime tests.

Direct HTTP was not attempted under the owner-reported sandbox restriction:
zero requests, no measured responses, null source statuses. Browser evidence
and its limits are documented in `source-review.md`. `check_sources.py` is the
wm-pol-017 checker with only the model ID changed, prepared for the coordinator
to run outside the sandbox. HTTP success alone does not close substantive
claim, version or applicability review.

Only the authorized run and publication directories were written. Shared
STATE.json, LOG.md, status.csv, registry, card supplements and all other shared
files were left to the coordinator. No git command was run. No deployment,
server, SSH or external operational action was performed. `LOG-ROW.md` contains
the standalone row for later coordinator integration. No next model started.

Validation used the bundled Python interpreter and the same read-only local
jsonschema dependency copy as wm-pol-017 via PYTHONPATH:
`R:/02_PROJECTS/02_Meta_Models_Platforms/Ver.cy/current/archives/codex-sessions/enterprise-vercy-apple-google-openai-2026-09-21/work/pydeps`.
PYTHONDONTWRITEBYTECODE=1 prevented shared tool bytecode writes. No dependency
was installed and no repository tool was modified.
''',encoding='utf-8')
(HERE/'LOG-ROW.md').write_text('| 2026-10-06 | WM-FLW-001 local publication | complete | Sequence 299 Energy written to publications/wm-flw-001-energy as a noncanonical reviewable draft. Codex source-grounded research, separate frozen no-tools self-audit, local adjudication and synthesis completed; validation valid, zero critical conflicts. 8 primary sources, 6 bundles, 12 layers, 12 findings, 48 questions, 12 artifacts and 6 proposed local functions. Claude and Grok skipped with zero attempts under the owner-authorized single-provider waiver. Energy-account boundary, quantity basis, storage signs and profile-bound reconciliation preserve external asset, meter, organization, emission and settlement masters. Independent-review, source/version, adoption-profile and executable-conformance holds remain. Direct HTTP unattempted under the owner-reported sandbox block; no status measured, coordinator checker prepared. Shared bookkeeping deferred to the coordinator. |\n',encoding='utf-8')
print(json.dumps(dict(valid=True,critical_conflicts=0,counts=validation['counts'],publication=str(PACKAGE),holds=len(manifest['publication_holds'])),indent=2))
