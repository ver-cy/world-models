"""Verify only the Encounter package and write its coordinator handoff."""
import csv
import hashlib
import json
import re
from datetime import datetime, timezone
from pathlib import Path
HERE=Path(__file__).resolve().parent
ROOT=HERE.parents[2]
PACKAGE=ROOT/'publications/wm-act-018-encounter'
def read(path):
    return json.loads(path.read_text(encoding='utf-8'))
def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()
def write(name,value):
    (HERE/name).write_text(json.dumps(value,ensure_ascii=True,indent=2)+'\n',encoding='utf-8')

# Generated display punctuation only; frozen research bytes are unchanged.
page=PACKAGE/'index.html'
body=page.read_text(encoding='utf-8')
for old,new in [('\u00b7','-'),('\u2026','...'),('\u2190','&lt;-'),('\u2013','-'),('\u2014','-'),('\u2018',"'"),('\u2019',"'"),('\u201c','"'),('\u201d','"')]:
    body=body.replace(old,new)
page.write_text(body,encoding='utf-8')
agents=PACKAGE/'AGENTS.md'
body=agents.read_text(encoding='utf-8')
body+='\n## Local package assurance\n\nThis is a locally generated noncanonical reviewable draft. Codex is the sole\nactive research provider. Claude and Grok were skipped under the owner waiver.\nThe separate no-tools self-audit is not independent external review.\n\nIndependent review, source/version verification, qualified specialist profiles\nand executable conformance remain holds. Direct HTTP was not attempted under\nthe owner-reported sandbox restriction; no HTTP status or source response hash\nwas measured. See spec.yaml and the run source-review.md for full limits.\nLocal package generation does not establish remote availability.\n'
agents.write_text(body,encoding='utf-8')
queue=HERE/'source-verification.csv'
with queue.open(encoding='utf-8',newline='') as f:
    reader=csv.DictReader(f); fields=reader.fieldnames; rows=list(reader)
for row in rows:
    row['notes']='Selected official sections reviewed through web text by Codex; not independent review. Direct HTTP not attempted under owner-reported sandbox restriction; status and response hash unmeasured. Version, errata, licensing and applicability remain open. See source-review.md; coordinator can run check_sources.py.'
with queue.open('w',encoding='utf-8',newline='') as f:
    writer=csv.DictWriter(f,fieldnames=fields,lineterminator='\n'); writer.writeheader(); writer.writerows(rows)

result=read(HERE/'synthesis.result.json')
validation=read(HERE/'synthesis.validation.json')
adj=read(HERE/'adjudication.json')
manifest=read(PACKAGE/'publication.json')
spec=json.loads((PACKAGE/'spec.yaml').read_text(encoding='utf-8').split('\n',1)[1])
freeze=read(HERE/'audit-freeze.json')
for name,expected in freeze['sha256'].items():
    assert digest(HERE/name)==expected, name
assert validation['valid'] and not adj['critical_conflicts']
assert manifest['model_id']==spec['metaModel']['id']=='WM-ACT-018'
assert manifest['synthesis_sha256']==spec['publication']['synthesisSha256']==digest(HERE/'synthesis.result.json')
assert manifest['review_state']=='reviewable-draft' and not manifest['canonical_publishable']
assert manifest['providers']==['codex'] and set(manifest['waived_providers'])=={'claude','grok'}
assert manifest['statistics']==spec['statistics']==validation['counts']
assert spec['structure']==result['structure'] and spec['serviceLayers']==result['service_layers']
assert manifest['publication_holds']==spec['researchAdjudication']['publicationHolds']==adj['publication_holds']
assert all(h in (PACKAGE/'index.html').read_text(encoding='utf-8') for h in adj['publication_holds'])
assert (HERE/'check_sources.py').read_text(encoding='utf-8')==(ROOT/'research/runs/wm-pol-017/check_sources.py').read_text(encoding='utf-8').replace('WM-POL-017','WM-ACT-018')
for file in PACKAGE.iterdir():
    content=file.read_text(encoding='utf-8')
    assert content.isascii() and not re.search('[\u2010-\u2015\u2018-\u201f\u00ab\u00bb]',content), file
report=dict(model_id='WM-ACT-018',sequence=238,checked_at=datetime.now(timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ'),valid=True,critical_conflicts=0,counts=validation['counts'],review_state='reviewable-draft',canonical=False,synthesis_sha256=digest(HERE/'synthesis.result.json'),package_files={p.name:digest(p) for p in PACKAGE.iterdir()},checks=['Repository research schema and semantic validation','Frozen evidence digests intact','Adjudication plan schema and manifest binding','Publication identity, statistics and synthesis digest','Structure and service projection equality','Visible provider waiver and all source/profile/conformance holds','ASCII package punctuation','Coordinator checker equal to precedent except model ID'],direct_http_attempts=0,http_status_measured=False)
write('local-package.validation.json',report)
(HERE/'HANDOFF.md').write_text('''# WM-ACT-018 local publication handoff

Sequence 238 only is complete through local package generation on 2026-10-06.
Validation is valid with zero critical conflicts: 8 primary sources from four
organizations, 7 bundles, 14 layers, 14 findings, 42 questions, 14 candidate
artifacts and 7 proposed local functions.

Package: `publications/wm-act-018-encounter/`.
Version: 1.0.0. Review state: reviewable-draft, noncanonical.
See `local-package.validation.json` for package and frozen-evidence checks.

Codex source-grounded research, separate no-tools self-audit, adjudication and
synthesis are complete. Claude and Grok were skipped with zero attempts under
the explicit owner override and provider waiver. The default external
adjudication CLI was not invoked: its compact_result, frozen_context and
PLAN_SCHEMA were used locally. The self-audit is not independent review.

The root is an event with separate persistent records. Planned or attempted
records do not prove occurrence. Party perspectives, multiple channels, scoped
acknowledgements and disputed or absent outcomes are preserved. WM-ACT-015 is
a conceptual extension; clinical care and observation links are conditional
external references. Legacy X5 and the unreviewed supplement were reconciled,
not treated as evidence or edited. No legacy conformance claim was inherited.

Independent-review, source/version, jurisdiction/sector-profile and executable
conformance holds remain. Selected web-readable primary sections support the
draft; direct HTTP was not attempted under the owner-reported sandbox block.
No HTTP status or response-body hash was measured. The coordinator can run
`check_sources.py` outside the sandbox, then update the source gate honestly.
HTTP success alone does not settle claim support, version or applicability.

Only this run folder and the Encounter publication folder were written. Shared
state, log, status, registry and card supplements were not edited. No git
command, external provider pass, deployment or server operation was run.
LOG-ROW.md is prepared for coordinator integration. Shared bookkeeping remains
the coordinator's responsibility. No next model was started.

Validation used the bundled Python interpreter with -B to prevent imported
module caches outside this run and the existing read-only jsonschema copy:
`R:/02_PROJECTS/02_Meta_Models_Platforms/Ver.cy/current/archives/codex-sessions/enterprise-vercy-apple-google-openai-2026-09-21/work/pydeps`.
No dependency was installed and no repository tool was modified. A serializer
syntax error was corrected before result generation and validation; no blocking
problem remains for this local reviewable package. Stop here.
''',encoding='utf-8')
(HERE/'LOG-ROW.md').write_text('| 2026-10-06 | WM-ACT-018 local publication | complete | Sequence 238 Encounter written to publications/wm-act-018-encounter as a noncanonical reviewable draft. Codex source-grounded research, separate frozen no-tools self-audit, local adjudication and synthesis completed; validation valid, zero critical conflicts. 8 primary sources from 4 organizations, 7 bundles, 14 layers, 14 findings, 42 questions, 14 candidate artifacts and 7 proposed local functions. Claude and Grok skipped with zero attempts under the owner-authorized single-provider waiver. Event and record, intended and actual participation, private and shared accounts, scoped acknowledgement and operative outcomes remain distinct; clinical links are conditional external references. Legacy X5 and unreviewed supplement reconciled. Direct HTTP not attempted under the owner-reported sandbox restriction; no HTTP status measured, coordinator checker prepared. Independent-review, source/version, specialist-profile and executable-conformance holds remain. Shared bookkeeping deferred to the coordinator. |\n',encoding='utf-8')
print(json.dumps(report,indent=2))
