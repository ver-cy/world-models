"""Verify and finalize only this model's run and local publication package."""
import csv
import hashlib
import html
import json
import re
from datetime import datetime, timezone
from pathlib import Path

HERE=Path(__file__).resolve().parent
ROOT=HERE.parents[2]
PACKAGE=ROOT/'publications/wm-xct-004-access-audit'
NOW=datetime.now(timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ')

def read(path):
    return json.loads(path.read_text(encoding='utf-8'))

def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()

def write(path,value):
    path.write_text(json.dumps(value,ensure_ascii=True,indent=2)+'\n',encoding='utf-8')

result=read(HERE/'synthesis.result.json')
validation=read(HERE/'synthesis.validation.json')
adjudication=read(HERE/'adjudication.json')
assert validation['valid'] and not adjudication['critical_conflicts']
assert adjudication['status']=='reviewable-draft' and not adjudication['publishable']
freeze=read(HERE/'audit-freeze.json')
for name,expected in freeze['sha256'].items():
    assert digest(HERE/name)==expected, f'Frozen evidence changed: {name}'
audit=read(HERE/'adjudication-run.manifest.json')
assert audit['output_sha256']==digest(HERE/'synthesis-plan.json')
assert audit['audit_memo_sha256']==digest(HERE/'no-tools-audit.md')
assert audit['tools_enabled']==[] and not audit['independent_external_review']

# The repository renderer contains display punctuation outside the owner rule.
# Normalize the local human page only; the synthesis bytes remain frozen.
page=PACKAGE/'index.html'
content=page.read_text(encoding='utf-8')
for old,new in [('\u00b7','-'),('\u2026','...'),('\u2190','&lt;-'),('\u2013','-'),('\u2014','-'),('\u2018',"'"),('\u2019',"'"),('\u201c','"'),('\u201d','"')]:
    content=content.replace(old,new)
page.write_text(content,encoding='utf-8')
agents=PACKAGE/'AGENTS.md'
body=agents.read_text(encoding='utf-8')
if '## Local package assurance' not in body:
    body+='\n## Local package assurance\n\nThis is a locally generated, noncanonical reviewable draft. Codex is the sole\nactive provider. Claude and Grok were skipped with zero attempts under the\nowner-authorized waiver. The separate frozen local no-tools self-audit is not\nindependent external review.\n\nIndependent-review, source/version, qualified legal/sector adoption and\nexecutable-conformance holds remain. Direct HTTP checks were not attempted\nunder the owner-reported sandbox restriction; no status was measured. Browser\nselected-claim review is documented in the research run. The pinned NIST PDF\npredates its noted newer release. Preserve all spec.yaml publication holds.\nLocal package generation does not establish remote availability or deployment.\n'
    agents.write_text(body,encoding='utf-8')

queue=HERE/'source-verification.csv'
with queue.open(encoding='utf-8',newline='') as handle:
    reader=csv.DictReader(handle)
    fields=reader.fieldnames
    rows=list(reader)
for row in rows:
    row['live_status']='unverified-direct-http-not-run'
    row['version_status']='pinned-current-version-review-incomplete'
    row['claim_support_status']='selected-claims-reviewed-by-codex'
    row['notes']='Browser selected-section review only; not independent. No direct HTTP request attempted and no HTTP status measured. See source-review.md. '+('Newer NIST Release 5.2.0 noted but unaudited; selected PDF is the 2020 update.' if row['source_id']=='SRC-001' else 'Full errata, current applicability and executable mapping remain open.')
with queue.open('w',encoding='utf-8',newline='') as handle:
    writer=csv.DictWriter(handle,fieldnames=fields,lineterminator='\n')
    writer.writeheader()
    writer.writerows(rows)

manifest=read(PACKAGE/'publication.json')
spec=json.loads((PACKAGE/'spec.yaml').read_text(encoding='utf-8').split('\n',1)[1])
synthesis_digest=digest(HERE/'synthesis.result.json')
assert manifest['model_id']==spec['metaModel']['id']=='WM-XCT-004'
assert spec['metaModel']['entryKind']=='mixin'
assert manifest['synthesis_sha256']==spec['publication']['synthesisSha256']==synthesis_digest
assert manifest['statistics']==spec['statistics']==validation['counts']
assert manifest['review_state']=='reviewable-draft' and not manifest['canonical_publishable']
assert manifest['providers']==['codex'] and manifest['waived_providers']==['claude','grok']
assert spec['structure']==result['structure']
assert spec['serviceLayers']==result['service_layers']
assert spec['functions']==result['functions'] and spec['composition']==result['composition']
assert spec['sources']==result['sources']
assert manifest['publication_holds']==spec['researchAdjudication']['publicationHolds']==adjudication['publication_holds']
human_text=html.unescape(content)
for hold in manifest['publication_holds']:
    assert hold in human_text, 'Human page omitted a hold'
assert 'reviewable-draft' in human_text and 'Codex' in human_text
assert (HERE/'check_sources.py').read_text(encoding='utf-8')==(ROOT/'research/runs/wm-pol-017/check_sources.py').read_text(encoding='utf-8').replace('WM-POL-017','WM-XCT-004')
assert read(HERE/'source-http-checks.json')['attempt_count']==0
for item in PACKAGE.iterdir():
    if item.is_file():
        text=item.read_text(encoding='utf-8')
        assert text.isascii(), f'Non-ASCII package text: {item.name}'
        assert not re.search('[\u2010-\u2015\u2018-\u201f\u00ab\u00bb]',text), item.name

report=dict(model_id='WM-XCT-004',sequence=220,checked_at=NOW,valid=True,critical_conflicts=0,counts=validation['counts'],primary_source_organizations=len({s['organization'] for s in result['sources'] if s['primary_source']}),review_state=manifest['review_state'],canonical_publishable=False,synthesis_sha256=synthesis_digest,package_files={p.name:digest(p) for p in PACKAGE.iterdir() if p.is_file()},checks=['Repository schema and semantic validation','Frozen evidence hashes and local audit plan binding','Publication identity, statistics and synthesis digest','Structure, functions, composition, services and sources preserved','Holds visible in specification, manifest, bootstrap and human page','ASCII publication punctuation','Coordinator checker matches reference except model ID'],http_attempt_count=0,http_status_measured=False,scope='Only this model run and publication folder; shared bookkeeping deferred to coordinator')
write(HERE/'local-package.validation.json',report)
handoff='''# WM-XCT-004 local publication handoff

Exactly sequence 220 is complete through local package generation.
Validation: valid. Critical conflicts: 0.
Counts: 8 primary sources from 4 organizations, 6 bundles, 12 layers,
12 findings, 48 questions, 12 artifacts and 6 proposed local functions.
Package: publications/wm-xct-004-access-audit/ (version 0.1.0).
Research state: reviewable-draft, noncanonical. The generated publication
lifecycle value published describes this local distribution, not deployment.

Claude and Grok were skipped with zero attempts under the owner override and
existing single-provider waiver. Codex research passed repository validation,
then underwent a separate frozen no-tools self-audit. Adjudication used the
repository helpers and PLAN_SCHEMA without the default Claude-launching CLI.
The unmodified synthesis, validation, source-queue and publication tools ran.
See local-package.validation.json for package projection and integrity checks.

The registry mixin boundary and both incoming candidate relations were
reconciled. Legacy S4 and the unreviewed supplement were read as leads, not
sources of truth. Unconditional owner feeds, permanent retention, ownerless
accountability, mandatory public Merkle anchors and old conformance labels were
not admitted. Projection and grant evaluation, registry lifecycle, enforcement
and disposition execution remain external. Missing evidence for a served
disclosure is incomplete capture, not satisfaction of its relation contract.

Holds: independent external review; live source/version verification; qualified
legal and sector adoption; executable schemas, bindings and conformance.
The NIST PDF is explicitly pinned to its 2020 update, with newer Release 5.2.0
noted but unaudited. FHIR R4 is a sector example, RFC 9162 an experimental
pattern. Inaccessible GDPR material and unread ISO material were not admitted.

Direct HTTP checks were not attempted under the owner-reported sandbox block.
No HTTP status was measured. check_sources.py matches the WM-POL-017 checker
with only the model ID changed. The coordinator can run it outside the sandbox.
Browser selected-claim evidence and limits are in source-review.md; HTTP success
alone cannot close substantive source or profile holds. The not-run HTTP report
is frozen audit input. If the coordinator checker overwrites that report, retain
the audit-evidence-pack.json snapshot and treat the new report as later evidence.

Only research/runs/wm-xct-004/ and its publication folder were written.
No shared state, log, status, registry or supplement was edited. No git command,
external provider pass, deployment or server operation was run. LOG-ROW.md is
ready for coordinator integration without a commit or deployment claim.

Bundled interpreter:
C:/Users/archi/.cache/codex-runtimes/codex-primary-runtime/dependencies/python/python.exe
The same read-only jsonschema dependency copy used by WM-POL-017 was supplied
through PYTHONPATH:
R:/02_PROJECTS/02_Meta_Models_Platforms/Ver.cy/current/archives/codex-sessions/enterprise-vercy-apple-google-openai-2026-09-21/work/pydeps
All Python calls used -B to avoid imported-module cache writes. No tool was
modified and no dependency installed. No blocking problem remains for this local
reviewable package. Stop here; no next model was started.
'''
(HERE/'HANDOFF.md').write_text(handoff,encoding='utf-8')
log='| 2026-10-06 | WM-XCT-004 local publication | complete | Sequence 220 Access Audit written to publications/wm-xct-004-access-audit as a noncanonical reviewable draft. Codex source-grounded research and separate frozen no-tools self-audit completed; validation valid, zero critical conflicts. 8 primary sources from 4 organizations, 6 bundles, 12 layers, 12 findings, 48 questions, 12 artifacts and 6 proposed local functions. Claude and Grok skipped with zero attempts under the owner-authorized waiver. Host-attached mixin, both incoming candidate relations and legacy S4 reconciled; bounded capture, attribution, scoped integrity proofs, authorized views and lawful disposition evidence preserve external authority and execution masters. Direct HTTP not attempted under owner-reported sandbox block; no HTTP status measured and coordinator checker prepared. Independent-review, source/version, qualified-adoption and executable-conformance holds remain visible. Shared bookkeeping deferred to coordinator; stopped after this model. |\n'
(HERE/'LOG-ROW.md').write_text(log,encoding='utf-8')
print(json.dumps(dict(valid=True,model_id='WM-XCT-004',critical_conflicts=0,counts=validation['counts'],package=str(PACKAGE),holds=len(manifest['publication_holds']))))
