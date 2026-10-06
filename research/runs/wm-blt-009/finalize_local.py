"""Verify this local package and write its handoff; never edit shared bookkeeping."""
import csv
import hashlib
import json
import re
from datetime import datetime, timezone
from pathlib import Path

HERE=Path(__file__).resolve().parent
ROOT=HERE.parents[2]
PACKAGE=ROOT/'publications/wm-blt-009-linear-infrastructure-asset'
def read(path):
    return json.loads(path.read_text(encoding='utf-8'))
def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()
def write(name,value):
    (HERE/name).write_text(json.dumps(value,ensure_ascii=True,indent=2)+'\n',encoding='utf-8')

# Repository publisher emits decorative punctuation. Normalize only the display
# artifact; the source-grounded result, synthesis and audit hashes remain intact.
page=PACKAGE/'index.html'
content=page.read_text(encoding='utf-8')
for old,new in [('\u00b7','-'),('\u2026','...'),('\u2190','&lt;-'),('\u2013','-'),('\u2014','-'),('\u2018',"'"),('\u2019',"'"),('\u201c','"'),('\u201d','"')]:
    content=content.replace(old,new)
page.write_text(content,encoding='utf-8')
agents=PACKAGE/'AGENTS.md'
content=agents.read_text(encoding='utf-8')
if '## Local package assurance' not in content:
    content+='\n## Local package assurance\n\nThis is a locally generated, noncanonical reviewable draft. Codex is the sole\nactive provider. Claude and Grok were skipped under the owner-authorized waiver;\nthe separate no-tools Codex self-audit is not independent external review.\nIndependent review, source/version verification, specialist profiles and\nexecutable conformance remain holds. Direct HTTP checks were not attempted under\nthe owner-reported sandbox restriction; all seven statuses are unmeasured.\nSee spec.yaml for the complete holds. Package generation does not establish\nremote availability.\n'
    agents.write_text(content,encoding='utf-8')

queue=HERE/'source-verification.csv'
with queue.open(encoding='utf-8',newline='') as handle:
    reader=csv.DictReader(handle)
    fields=reader.fieldnames
    rows=list(reader)
for row in rows:
    row['live_status']='unverified'
    row['version_status']='unverified'
    row['claim_support_status']='selected-primary-content-reviewed-by-codex'
    row['notes']='Direct HTTP unattempted under owner-reported sandbox restriction; status and body hash unmeasured. Browser selected-content support and limits in source-review.md; independent, complete version and conformance review remain open.'
with queue.open('w',encoding='utf-8',newline='') as handle:
    writer=csv.DictWriter(handle,fieldnames=fields,lineterminator='\n')
    writer.writeheader()
    writer.writerows(rows)

result=read(HERE/'synthesis.result.json')
validation=read(HERE/'synthesis.validation.json')
adjudication=read(HERE/'adjudication.json')
manifest=read(PACKAGE/'publication.json')
spec=json.loads((PACKAGE/'spec.yaml').read_text(encoding='utf-8').split('\n',1)[1])
synthesis_digest=digest(HERE/'synthesis.result.json')
freeze=read(HERE/'audit-freeze.json')
for name,expected in freeze['sha256'].items():
    assert digest(HERE/name)==expected, name
assert validation['valid'] and not adjudication['critical_conflicts']
assert manifest['model_id']==spec['metaModel']['id']=='WM-BLT-009'
assert manifest['synthesis_sha256']==spec['publication']['synthesisSha256']==synthesis_digest
assert manifest['review_state']=='reviewable-draft' and not manifest['canonical_publishable']
assert not spec['publication']['publishableCanonical']
assert spec['structure']==result['structure'] and spec['serviceLayers']==result['service_layers']
assert spec['functions']==result['functions'] and spec['composition']==result['composition']
assert manifest['statistics']==validation['counts']==spec['statistics']
assert manifest['publication_holds']==spec['researchAdjudication']['publicationHolds']==adjudication['publication_holds']
assert manifest['providers']==['codex'] and set(manifest['waived_providers'])=={'claude','grok'}
assert (HERE/'check_sources.py').read_text(encoding='utf-8')==(ROOT/'research/runs/wm-pol-017/check_sources.py').read_text(encoding='utf-8').replace('WM-POL-017','WM-BLT-009')
for file in [*PACKAGE.iterdir(),*HERE.iterdir()]:
    if file.is_file() and file.suffix in ('.json','.yaml','.md','.html','.py','.csv'):
        content=file.read_text(encoding='utf-8')
        assert content.isascii(),str(file)
        assert not re.search('[\u2010-\u2015\u2018-\u201f\u00ab\u00bb]',content),str(file)
report=dict(model_id='WM-BLT-009',checked_at=datetime.now(timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ'),valid=True,critical_conflicts=0,counts=validation['counts'],synthesis_sha256=synthesis_digest,package_files={file.name:digest(file) for file in PACKAGE.iterdir() if file.is_file()},checks=['Repository schema and semantic validation','Frozen evidence and no-tools plan integrity','Publication identity, digest, counts and complete projections','Visible waiver and holds in noncanonical reviewable package','ASCII punctuation in local research and publication files','Coordinator checker matches completed example except model ID'],source_http_attempted_count=0,source_http_measured_status_count=0,scope='Only this model run and publication folder written; shared integration deferred to coordinator.')
write('local-package.validation.json',report)
(HERE/'HANDOFF.md').write_text('''# WM-BLT-009 local publication handoff

Sequence 292, Linear Infrastructure Asset, completed through local package
generation on 2026-10-06. Validation is valid with zero critical conflicts.
Counts: 7 primary sources from 5 organizations, 6 bundles, 12 layers,
12 findings, 48 questions, 24 candidate data elements, 12 artifacts,
6 proposed local functions and 9 optional composition/alignment links.

Package: publications/wm-blt-009-linear-infrastructure-asset/
Version: 0.1.0. Research state: reviewable-draft, noncanonical.
Files: spec.yaml, publication.json, AGENTS.md and index.html.
See local-package.validation.json for hashes and package checks.
The publication manifest lifecycle describes the generated distribution;
it does not establish remote availability.

Claude and Grok were skipped with zero attempts under the owner override and
existing single-provider waiver. Codex performed source-grounded research,
then a separate no-tools self-audit of the frozen evidence. The repository
adjudication PLAN_SCHEMA and compact_result/frozen_context helpers were used;
the provider-launching adjudication CLI was not invoked. Deterministic comparison,
synthesis, research validation and publication tools completed successfully.

The physical asset retains identity under an explicit continuity policy.
Alignment, graph, land-rights, observation and work masters remain separate.
The registry has no legacy alias or previous specification. Its network parent
is candidate context, not inheritance. The unreviewed supplement was checked
as a lead, qualified and left unchanged.

Holds remain: independent external review; source/version, normative access and
licensing verification; sector and jurisdiction profiles; executable instance
schemas, transformations, neighbor bindings and conformance fixtures.

Direct HTTP was not attempted under the owner-reported sandbox restriction.
All 7 statuses and body hashes are unmeasured. Selected official web content
was reviewed and documented in source-review.md. Run check_sources.py outside
the sandbox to produce actual HTTP evidence. It matches the completed example
with only the model ID changed. HTTP success alone does not close source holds.

Only research/runs/wm-blt-009/ and this publication folder were written.
No shared checkpoint, log, status, registry or supplement was edited. No Git,
server, deployment or external provider operations were performed.
LOG-ROW.md contains the single row for coordinator integration.

Validation used the bundled Python interpreter and the same read-only dependency
copy as the completed example, supplied via PYTHONPATH:
R:/02_PROJECTS/02_Meta_Models_Platforms/Ver.cy/current/archives/codex-sessions/enterprise-vercy-apple-google-openai-2026-09-21/work/pydeps
PYTHONDONTWRITEBYTECODE=1 prevented helper imports from writing shared bytecode.
No repository tool or installed dependency was changed.
''',encoding='utf-8')
(HERE/'LOG-ROW.md').write_text('| 2026-10-06 | WM-BLT-009 local publication | complete | Sequence 292 Linear Infrastructure Asset written to publications/wm-blt-009-linear-infrastructure-asset as a noncanonical reviewable draft. Codex source-grounded research, separate frozen no-tools self-audit, local adjudication and synthesis completed; validation valid, zero critical conflicts. 7 primary sources from 5 organizations, 6 bundles, 12 layers, 12 findings, 48 questions, 12 artifacts and 6 proposed local functions. Claude and Grok skipped with zero attempts under the owner-authorized waiver. Physical asset identity, versioned segmentation and location, scoped condition evidence and external topology, rights and work masters remain distinct. Independent-review, source/version, specialist-profile and executable-conformance holds remain. Direct HTTP unattempted under owner-reported sandbox restriction; statuses unmeasured and coordinator checker prepared. Shared bookkeeping deferred to coordinator. |\n',encoding='utf-8')
print(json.dumps(dict(valid=True,critical_conflicts=0,counts=validation['counts'],publication=str(PACKAGE))))
