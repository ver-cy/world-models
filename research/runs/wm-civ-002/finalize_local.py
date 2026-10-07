"""Check and document only this local package. No shared state writes."""
import csv
import hashlib
import json
import re
import sys
from datetime import datetime, timezone
from pathlib import Path
HERE=Path(__file__).resolve().parent
ROOT=HERE.parents[2]
PACKAGE=ROOT/'publications/wm-civ-002-religion-institution'
sys.path.insert(0,str(ROOT/'tools'))
from validate_model_research import validate
def read(p): return json.loads(p.read_text(encoding='utf-8'))
def digest(p): return hashlib.sha256(p.read_bytes()).hexdigest()
def write(p,v): p.write_text(json.dumps(v,ensure_ascii=True,indent=2)+'\n',encoding='utf-8')
NOW=datetime.now(timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ')
page=PACKAGE/'index.html'
content=page.read_text(encoding='utf-8')
for old,new in [('\u00b7','-'),('\u2026','...'),('\u2190','&lt;-'),('\u2013','-'),('\u2014','-'),('\u2018',"'"),('\u2019',"'"),('\u201c','"'),('\u201d','"')]:
    content=content.replace(old,new)
page.write_text(content,encoding='utf-8')
agents=PACKAGE/'AGENTS.md'
body=agents.read_text(encoding='utf-8')
if '## Local package assurance' not in body:
    body+='\n## Local package assurance\n\nThis is a locally generated noncanonical reviewable draft. Codex is the sole\nactive provider; Claude and Grok were skipped with zero attempts under the\nowner-authorized waiver. The separate local no-tools self-audit is not\nindependent external review. No deployment or remote availability is claimed.\n\nIndependent review, source/version verification, legal and community profile\nreview, and executable conformance remain holds. Seven documents were\nbrowser-accessible for selected-section review. Direct HTTP checks were not\nattempted under the owner-reported sandbox restriction; no response status was\nmeasured. The coordinator can run the research folder check_sources.py.\n\nHistory preservation is subject to the explicit retention and erasure rules\nin spec.yaml. Do not retain personal payloads indefinitely in the name of\nimmutability; retain only justified metadata or lawful minimal tombstones.\n'
    agents.write_text(body,encoding='utf-8')
result=read(HERE/'synthesis.result.json')
validation=validate(result,'WM-CIV-002')
write(HERE/'synthesis.validation.json',validation)
adj=read(HERE/'adjudication.json')
manifest=read(PACKAGE/'publication.json')
spec=json.loads((PACKAGE/'spec.yaml').read_text(encoding='utf-8').split('\n',1)[1])
assert validation['valid'] and not adj['critical_conflicts']
assert adj['validation']['valid'] and adj['status']=='reviewable-draft'
assert manifest['model_id']==spec['metaModel']['id']=='WM-CIV-002'
assert manifest['slug']=='wm-civ-002-religion-institution'
assert manifest['synthesis_sha256']==spec['publication']['synthesisSha256']==digest(HERE/'synthesis.result.json')
assert manifest['review_state']=='reviewable-draft' and not manifest['canonical_publishable']
assert manifest['providers']==['codex'] and set(manifest['waived_providers'])=={'claude','grok'}
assert manifest['statistics']==validation['counts']
for source_key,target_key in [('structure','structure'),('model','model'),('sources','sources'),('functions','functions'),('composition','composition'),('service_layers','serviceLayers'),('coverage','coverage')]:
    assert result[source_key]==spec[target_key],source_key
assert manifest['publication_holds']==spec['researchAdjudication']['publicationHolds']==adj['publication_holds']
for hold in manifest['publication_holds']:
    import html
    assert html.escape(hold) in page.read_text(encoding='utf-8')
for p in PACKAGE.iterdir():
    if p.is_file():
        text=p.read_text(encoding='utf-8')
        assert text.isascii(),p.name
        assert not re.search('[\u2010-\u2015\u2018-\u201f\u00ab\u00bb]',text),p.name
freeze=read(HERE/'audit-freeze.json')
for name,expected in freeze['sha256'].items(): assert digest(HERE/name)==expected,name
audit=read(HERE/'adjudication-run.manifest.json')
assert audit['output_sha256']==digest(HERE/'synthesis-plan.json')
assert audit['audit_memo_sha256']==digest(HERE/'no-tools-audit.md')
reference=(ROOT/'research/runs/wm-pol-017/check_sources.py').read_text(encoding='utf-8').replace('WM-POL-017','WM-CIV-002')
assert (HERE/'check_sources.py').read_text(encoding='utf-8')==reference
with (HERE/'source-verification.csv').open('w',encoding='utf-8',newline='') as f:
    writer=csv.DictWriter(f,fieldnames=['source_id','url','browser_review','direct_http_status','verification_status','notes'],lineterminator='\n')
    writer.writeheader()
    for s in result['sources']:
        writer.writerow(dict(source_id=s['id'],url=s['url'],browser_review='selected-sections-accessible',direct_http_status='unmeasured',verification_status='hold',notes='No direct request attempted under owner-reported sandbox restriction. Coordinator checker pending. Current version, applicability and independent review remain unverified. See source-review.md.'))
report=dict(model_id='WM-CIV-002',checked_at=NOW,valid=True,critical_conflicts=0,counts=validation['counts'],synthesis_sha256=digest(HERE/'synthesis.result.json'),package_files={p.name:digest(p) for p in PACKAGE.iterdir() if p.is_file()},checks=['Repository schema and semantic validation','Frozen audit digests and PLAN_SCHEMA validated','Publication identity, review state, provider waiver and counts','All semantic package sections equal synthesis','Holds visible in manifest, specification and human page','ASCII package punctuation','Coordinator checker matches reference implementation except model ID'],direct_http_attempt_count=0,http_200_count=0)
write(HERE/'local-package.validation.json',report)
(HERE/'HANDOFF.md').write_text('''# WM-CIV-002 local publication handoff

Exactly one model, Religion Institution, queue sequence 368, completed through
local package generation. Validation is valid with zero critical conflicts.
Counts: 7 sources, 7 bundles, 14 layers, 14 findings, 42 questions, 14 artifacts
and 6 proposed local functions. See local-package.validation.json.

Package: publications/wm-civ-002-religion-institution/.
Review state: reviewable-draft, noncanonical. Version: 0.1.0-reviewable-draft.
The package contains spec.yaml, publication.json, AGENTS.md and index.html.
The publisher's published lifecycle marks a generated distribution; no remote
availability or deployment was checked or claimed.

Claude and Grok were skipped with zero attempts under the existing waiver.
Codex performed source-grounded research and a separate frozen no-tools local
self-audit. The audit is not independent external review. The repository
adjudication module supplied compact_result, frozen_context and PLAN_SCHEMA;
its provider-launching CLI was not invoked. Repository validation, comparison,
synthesis and publication tools were used without modification.

Legacy D6 and the unreviewed supplement were reconciled as leads. No legacy
conformance, single-confession cardinality or universal consent-only law claim
was inherited. One institution is the root; other domains stay referenced.

Holds: independent external review; live source/version verification; qualified
legal and community profile review; nested schemas, pinned mappings and
executable conformance. Seven documents were browser-accessible for selected
review. Direct HTTP checks were unattempted under the owner-reported sandbox
restriction: zero attempts, zero measured HTTP 200 responses, no failed status
claim. The coordinator should run check_sources.py outside the sandbox and
review content, currency and applicability independently of HTTP success.

Only this research folder and the named publication folder were written.
Shared state, logs, status, registry and supplements were not edited. LOG-ROW.md
is supplied for coordinator integration. No git command, deployment, server,
SSH, Bitrix or live-site operation was run. Stop after this model.

Validation used the bundled Python interpreter and the same existing read-only
jsonschema dependency directory used for wm-pol-017, through PYTHONPATH:
R:/02_PROJECTS/02_Meta_Models_Platforms/Ver.cy/current/archives/codex-sessions/enterprise-vercy-apple-google-openai-2026-09-21/work/pydeps.
Bytecode writing was disabled; no dependency was installed.
''',encoding='utf-8')
(HERE/'LOG-ROW.md').write_text('| 2026-10-07 | WM-CIV-002 local publication | complete | Sequence 368 Religion Institution packaged in publications/wm-civ-002-religion-institution as a noncanonical reviewable draft. Codex source-grounded research, separate frozen no-tools self-audit, adjudication and synthesis completed; validation valid, zero critical conflicts. 7 sources, 7 bundles, 14 layers, 14 findings, 42 questions, 14 artifacts and 6 proposed local functions. Claude and Grok skipped with zero attempts under the owner-authorized waiver. One persistent institution with qualified tradition, legal-body, role, practice, calendar and site references; personal affiliation remains restricted. Legacy D6 and the supplement reconciled as untrusted leads. Seven browser-accessible documents; direct HTTP checks unattempted under the reported sandbox restriction, all statuses unmeasured, coordinator checker supplied. Independent-review, source/version, legal/community-profile and executable-conformance holds remain. Shared bookkeeping reserved for the coordinator; stopped after this model. |\n',encoding='utf-8')
print(json.dumps(report,indent=2))
