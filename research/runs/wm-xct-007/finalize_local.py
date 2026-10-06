"""Verify and finish only the WM-XCT-007 run and publication package."""
import csv
import hashlib
import json
import re
from datetime import datetime, timezone
from pathlib import Path
HERE=Path(__file__).resolve().parent
ROOT=HERE.parents[2]
PACKAGE=ROOT/'publications/wm-xct-007-access-breach-enforcement'
NOW=datetime.now(timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ')
def read(p): return json.loads(p.read_text(encoding='utf-8'))
def sha(p): return hashlib.sha256(p.read_bytes()).hexdigest()
def write(n,v): (HERE/n).write_text(json.dumps(v,ensure_ascii=True,indent=2)+'\n',encoding='utf-8')
result=read(HERE/'synthesis.result.json')
validation=read(HERE/'synthesis.validation.json')
adjudication=read(HERE/'adjudication.json')
assert validation['valid'] and not adjudication['critical_conflicts']
freeze=read(HERE/'audit-freeze.json')
for name,digest in freeze['sha256'].items(): assert sha(HERE/name)==digest,name
page=PACKAGE/'index.html'
content=page.read_text(encoding='utf-8')
for old,new in [('\u00b7','-'),('\u2026','...'),('\u2190','&lt;-'),('\u2013','-'),('\u2014','-'),('\u2018',"'"),('\u2019',"'"),('\u201c','"'),('\u201d','"')]: content=content.replace(old,new)
page.write_text(content,encoding='utf-8')
agents=PACKAGE/'AGENTS.md'
content=agents.read_text(encoding='utf-8')
if '## Local package assurance' not in content:
    content+='\n## Local package assurance\n\nThis is a locally generated, noncanonical reviewable draft. Codex is the sole\nactive provider; Claude and Grok were skipped under the owner waiver. The\nseparate local no-tools self-audit is not independent external review.\n\nIndependent review, source/version verification, qualified adoption profiles\nand executable conformance remain holds. Direct HTTP checks were not attempted\nunder the owner-reported sandbox restriction; no status was measured. See\n`spec.yaml` for the complete holds. Local generation does not establish remote\navailability. The proposed functions do not perform external enforcement.\n'
agents.write_text(content,encoding='utf-8')
queue=HERE/'source-verification.csv'
with queue.open(encoding='utf-8',newline='') as f:
    reader=csv.DictReader(f); fields=reader.fieldnames; rows=list(reader)
for row in rows:
    row['live_status']='unverified'
    row['version_status']='unverified'
    row['claim_support_status']='selected-sections-reviewed-by-codex'
    row['notes']='Selected browser evidence only; see source-review.md. Direct HTTP not attempted under owner-reported sandbox block; coordinator checker pending. Current-version and qualified applicability review remain open.'
    if row['source_id']=='SRC-004': row['notes']+=' Release 5.2.0 is unreconciled with the selected 2020 PDF.'
with queue.open('w',encoding='utf-8',newline='') as f:
    writer=csv.DictWriter(f,fieldnames=fields,lineterminator='\n');writer.writeheader();writer.writerows(rows)
manifest=read(PACKAGE/'publication.json')
spec=json.loads((PACKAGE/'spec.yaml').read_text(encoding='utf-8').split('\n',1)[1])
digest=sha(HERE/'synthesis.result.json')
assert manifest['model_id']==spec['metaModel']['id']=='WM-XCT-007'
assert manifest['synthesis_sha256']==spec['publication']['synthesisSha256']==digest
assert manifest['statistics']==validation['counts']==spec['statistics']
assert manifest['review_state']=='reviewable-draft' and not manifest['canonical_publishable']
assert manifest['providers']==['codex'] and set(manifest['waived_providers'])=={'claude','grok'}
assert spec['structure']==result['structure'] and spec['serviceLayers']==result['service_layers']
assert spec['composition']==result['composition'] and spec['functions']==result['functions']
assert spec['researchAdjudication']['publicationHolds']==manifest['publication_holds']==adjudication['publication_holds']
assert all(h in page.read_text(encoding='utf-8') for h in adjudication['publication_holds'])
for file in PACKAGE.iterdir():
    text=file.read_text(encoding='utf-8')
    assert text.isascii(),f'Non-ASCII package text: {file}'
    assert not re.search('[\u2010-\u2015\u2018-\u201f\u00ab\u00bb]',text),file
expected=(ROOT/'research/runs/wm-pol-017/check_sources.py').read_text(encoding='utf-8').replace('WM-POL-017','WM-XCT-007')
assert (HERE/'check_sources.py').read_text(encoding='utf-8')==expected
report=dict(model_id='WM-XCT-007',sequence=222,checked_at=NOW,valid=True,critical_conflicts=0,counts=validation['counts'],synthesis_sha256=digest,package_files={f.name:sha(f) for f in PACKAGE.iterdir()},checks=['Repository research schema and semantic validation','Frozen audit evidence and validated PLAN_SCHEMA','Publication identity, synthesis hash, counts and content projections','Visible waiver, noncanonical state and all publication holds','ASCII publication punctuation and restricted content scan','Coordinator source checker equivalent to completed example'],http_attempt_count=0,http_200_count=0,http_status='unmeasured',source_check_note='Owner-reported direct HTTP sandbox restriction; browser evidence separate',write_scope='Only this model run and publication folders')
write('local-package.validation.json',report)
(HERE/'LOG-ROW.md').write_text('| 2026-10-06 | WM-XCT-007 local publication | complete | Sequence 222 Access Breach / Enforcement written to publications/wm-xct-007-access-breach-enforcement as a noncanonical reviewable draft. Codex source-grounded research, separate frozen no-tools self-audit, local adjudication and synthesis completed; validation valid, zero critical conflicts. 8 primary sources, 6 bundles, 12 layers, 12 findings, 36 questions, 12 artifacts and 6 proposed local functions. Claude and Grok skipped with zero attempts under the owner-authorized single-provider waiver. Host-attached mixin separates allegations, determinations, authorization, execution evidence, remedies and scoped standing; legacy S7 is reconciled without inheriting conformance claims. Independent-review, source/version, qualified-profile and executable-conformance holds remain. Direct HTTP checks not attempted under owner-reported sandbox restriction; no status measured, coordinator checker prepared. Shared bookkeeping is deferred to the coordinator. |\n',encoding='utf-8')
(HERE/'HANDOFF.md').write_text('''# WM-XCT-007 local publication handoff

Exactly sequence 222 is complete through local package generation. Validation
is valid with zero critical conflicts: 8 primary sources, 6 bundles, 12 layers,
12 findings, 36 questions, 12 artifacts and 6 proposed local functions.

Package: `publications/wm-xct-007-access-breach-enforcement/`.
Version: `0.1.0-reviewable-draft`. The package contains spec.yaml,
publication.json, AGENTS.md and index.html. It is noncanonical and local only.
See local-package.validation.json for projection, digest and content checks.

Claude and Grok were skipped with zero attempts under the existing waiver.
The frozen Codex result received a separate local no-tools self-audit, not an
independent provider review. The adjudication tool's PLAN_SCHEMA and helpers
were used; its external-provider CLI was not invoked. The expected supplement
was absent. Legacy S7 was read and reconciled in boundary-design.md.

The attachment references host, policy, evidence, case, forum, grant and rights
masters. Allegation and actual violation, interim restriction and sanction,
request and effect, remedy and exoneration, standing and access grant remain
distinct. Mixed outcomes and corrections are supported at allegation level.

Holds: independent external review; source/version verification; qualified
legal and adoption profiles; executable instance schemas, mappings and tests.
SP 800-53 release 5.2.0 remains unreconciled with the selected historical PDF.
Current consolidated legal texts and applicability remain unverified.

Direct HTTP checks were not attempted because the owner reported the sandbox
block. No HTTP status was measured. check_sources.py is the completed example's
checker with only the model ID changed. The coordinator can run it outside the
sandbox; it writes source-http-checks.json. Preserve the frozen precheck report
inside audit-evidence-pack.json and its audit-freeze.json hashes as history.
Any later live report does not retroactively change the audit evidence or close
claim-support, version or applicability holds merely through HTTP success.

LOG-ROW.md contains the coordinator-ready row. Shared checkpoint, log, status,
registry and supplement files were not edited. No git commands, deployment,
server actions or external provider passes were performed. Branch identity is
owner-supplied and was not checked through git. No other model was processed.

Validation used the bundled Python interpreter and the existing read-only
dependency copy through PYTHONPATH:
`R:/02_PROJECTS/02_Meta_Models_Platforms/Ver.cy/current/archives/codex-sessions/enterprise-vercy-apple-google-openai-2026-09-21/work/pydeps`.
PYTHONDONTWRITEBYTECODE=1 prevented imported tools from creating shared cache
files. No dependency was installed and no repository tool was modified.
''',encoding='utf-8')
print(json.dumps(report,indent=2))
