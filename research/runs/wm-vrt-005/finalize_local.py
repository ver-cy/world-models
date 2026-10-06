"""Verify this local package and write only model-specific handoff files."""
import csv
import hashlib
import json
import re
import sys
from datetime import datetime, timezone
from pathlib import Path
HERE=Path(__file__).resolve().parent
ROOT=HERE.parents[2]
PACKAGE=ROOT/'publications/wm-vrt-005-online-account'
sys.path.insert(0,str(ROOT/'tools'))
from validate_model_research import validate
def read(path): return json.loads(path.read_text(encoding='utf-8'))
def digest(path): return hashlib.sha256(path.read_bytes()).hexdigest()
def write(path,value): path.write_text(json.dumps(value,ensure_ascii=True,indent=2)+'\n',encoding='utf-8')
NOW=datetime.now(timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ')

# Publisher display punctuation is normalized without changing frozen evidence.
page=PACKAGE/'index.html'
content=page.read_text(encoding='utf-8')
for old,new in [('\u00b7','-'),('\u2026','...'),('\u2190','&lt;-'),('\u2013','-'),('\u2014','-'),('\u2018',"'"),('\u2019',"'"),('\u201c','"'),('\u201d','"')]:
    content=content.replace(old,new)
page.write_text(content,encoding='utf-8')
agents=PACKAGE/'AGENTS.md'
content=agents.read_text(encoding='utf-8')
if '## Local package assurance' not in content:
    content+='\n## Local package assurance\n\nThis package was generated locally as a noncanonical reviewable draft. Codex\nis the sole active provider; Claude and Grok were skipped with zero attempts\nunder the owner-authorized waiver. The separate local no-tools self-audit is\nnot independent external review.\n\nIndependent review, source/version verification, adoption-profile review and\nexecutable conformance remain holds. Direct HTTP was not attempted under the\nowner-reported sandbox restriction. All source statuses and response hashes\nare unmeasured. Browser access supports selected passages only. See spec.yaml\nfor the complete holds and research/runs/wm-vrt-005/check_sources.py for the\ncoordinator checker. Local package generation does not establish remote\navailability. Candidate fields and functions are not an authentication or\nauthorization implementation. Never store secrets in account artifacts.\n'
    agents.write_text(content,encoding='utf-8')

result=read(HERE/'synthesis.result.json')
validation=validate(result,'WM-VRT-005')
assert validation['valid'],validation
assert validation==read(HERE/'synthesis.validation.json')
adjudication=read(HERE/'adjudication.json')
assert not adjudication['critical_conflicts'] and adjudication['reviewable']
assert adjudication['status']=='reviewable-draft' and not adjudication['publishable']
for name,expected in read(HERE/'audit-freeze.json')['sha256'].items():
    assert digest(HERE/name)==expected,name
audit=read(HERE/'adjudication-run.manifest.json')
assert audit['output_sha256']==digest(HERE/'synthesis-plan.json')
assert audit['audit_memo_sha256']==digest(HERE/'no-tools-audit.md')
spec=json.loads('\n'.join(line for line in (PACKAGE/'spec.yaml').read_text(encoding='utf-8').splitlines() if not line.startswith('#')))
manifest=read(PACKAGE/'publication.json')
assert spec['metaModel']['id']==manifest['model_id']=='WM-VRT-005'
assert spec['publication']['synthesisSha256']==manifest['synthesis_sha256']==digest(HERE/'synthesis.result.json')
assert manifest['review_state']=='reviewable-draft' and not manifest['canonical_publishable']
assert spec['publication']['providerMode']=='single-provider-waiver'
assert manifest['providers']==['codex'] and set(manifest['waived_providers'])=={'claude','grok'}
for spec_key,result_key in [('model','model'),('sources','sources'),('structure','structure'),('functions','functions'),('composition','composition'),('serviceLayers','service_layers'),('coverage','coverage')]:
    assert spec[spec_key]==result[result_key],spec_key
assert manifest['statistics']==validation['counts']
assert spec['researchAdjudication']['publicationHolds']==manifest['publication_holds']==adjudication['publication_holds']
assert len(manifest['publication_holds'])>=4
for path in PACKAGE.iterdir():
    if path.is_file():
        value=path.read_text(encoding='utf-8')
        assert value.isascii(),path
        assert not re.search('[\u2010-\u2015\u2018-\u201f\u00ab\u00bb]',value),path
assert (HERE/'check_sources.py').read_text(encoding='utf-8')==(ROOT/'research/runs/wm-pol-017/check_sources.py').read_text(encoding='utf-8').replace('WM-POL-017','WM-VRT-005')
with (HERE/'source-verification.csv').open('w',encoding='utf-8',newline='') as f:
    writer=csv.DictWriter(f,fieldnames=['model_id','source_id','url','selected_version','browser_review','direct_http_status','verification_status','notes'])
    writer.writeheader()
    for source in result['sources']:
        writer.writerow(dict(model_id='WM-VRT-005',source_id=source['id'],url=source['url'],selected_version=source['version_or_date'],browser_review='selected-passages-reviewed',direct_http_status='unmeasured',verification_status='hold',notes='Zero direct attempts under owner-reported sandbox block. Coordinator checker prepared. Current edition, errata, update effects and applicability remain open; see source-review.md.'))
write(HERE/'local-package.validation.json',dict(model_id='WM-VRT-005',checked_at=NOW,valid=True,critical_conflicts=0,counts=validation['counts'],synthesis_sha256=digest(HERE/'synthesis.result.json'),package_files={p.name:digest(p) for p in PACKAGE.iterdir() if p.is_file()},checks=['Repository schema and semantic validation','Frozen evidence and audit digests','Publication identity, counts, projections and digest','Reviewable noncanonical state and visible provider and source holds','ASCII package punctuation','Coordinator source checker matches reference except model ID'],source_http_attempt_count=0,source_http_200_count=0,source_http_status='unmeasured'))
(HERE/'HANDOFF.md').write_text('''# WM-VRT-005 local package handoff

Sequence 282 Online Account is complete through local publication generation.
Validation is valid with zero critical conflicts: 8 primary sources from 4
organizations, 6 bundles, 12 layers, 12 findings, 36 questions, 12 artifacts and
6 proposed local functions. See local-package.validation.json.

Package: publications/wm-vrt-005-online-account/ with spec.yaml,
publication.json, AGENTS.md and index.html. Research assurance is
reviewable-draft and canonical_publishable is false. Package lifecycle
published describes the generated distribution, not a deployment assertion.

Claude and Grok were skipped with zero attempts under the owner override and
existing waiver. Codex source-grounded research, separate frozen no-tools
self-audit, schema-bound local adjudication and repository synthesis completed.
The adjudication tool's external-provider CLI was not invoked; its PLAN_SCHEMA,
compact_result and frozen_context helpers were used locally.

Independent review, source/version verification, adoption profiles and
executable conformance remain holds. All eight sources were browser-accessible
for selected passages; direct HTTP was not attempted under the owner-reported
sandbox block. All HTTP statuses and response hashes remain unmeasured.
check_sources.py matches the WM-POL-017 checker except for this model ID and is
ready for the coordinator to run outside the sandbox. Successful HTTP alone
will not close current-version, applicability or conformance holds.

The registry declares no legacy alias. The unreviewed supplement was treated
as a lead, reconciled in source-review.md and left unchanged. Account identity,
holder, federated subject, authenticator, grant and session remain separate.
Direct properties are included; secret values and remote account operations
are excluded. Candidate data fields and functions are not executable schemas
or protocol implementations.

Only this research run and publication folder were written. Shared stream
state, log, status, registry and supplements are left to the coordinator.
LOG-ROW.md contains the integration row. No git command or deployment was run.
No server, external application or site-runtime file was touched.

Validation used the bundled Python interpreter with the existing read-only
jsonschema copy through PYTHONPATH:
R:/02_PROJECTS/02_Meta_Models_Platforms/Ver.cy/current/archives/codex-sessions/enterprise-vercy-apple-google-openai-2026-09-21/work/pydeps
Bytecode writing was disabled. No dependency installation or tool edit occurred.
''',encoding='utf-8')
(HERE/'LOG-ROW.md').write_text('| 2026-10-06 | WM-VRT-005 local publication | complete | Sequence 282 Online Account written to publications/wm-vrt-005-online-account as a noncanonical reviewable draft. Codex source-grounded research, separate frozen no-tools self-audit, local adjudication and synthesis completed; validation valid, zero critical conflicts. 8 primary sources from 4 organizations, 6 bundles, 12 layers, 12 findings, 36 questions, 12 artifacts and 6 proposed local functions. Claude and Grok skipped with zero attempts under the owner-authorized waiver. Service and tenant identity, holder authority, federation links, credentials, grants, sessions and disposition remain distinct. Independent-review, source/version, adoption-profile and executable-conformance holds remain. Direct HTTP unattempted under the owner-reported sandbox block; statuses unmeasured and coordinator checker prepared. Shared bookkeeping deferred to the coordinator. |\n',encoding='utf-8')
print(json.dumps(dict(valid=True,critical_conflicts=0,counts=validation['counts'],package=str(PACKAGE)),indent=2))
