"""Verify and document only the authorized Emission run and local package."""
import csv
import hashlib
import json
import re
from datetime import datetime, timezone
from pathlib import Path
HERE=Path(__file__).resolve().parent
ROOT=HERE.parents[2]
PACKAGE=ROOT/'publications/wm-flw-006-emission'
NOW=datetime.now(timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ')
def read(path): return json.loads(path.read_text(encoding='utf-8'))
def digest(path): return hashlib.sha256(path.read_bytes()).hexdigest()
def write(path,value): path.write_text(json.dumps(value,ensure_ascii=True,indent=2)+'\n',encoding='utf-8')

# Normalize generated display punctuation only; no research evidence changes.
page=PACKAGE/'index.html'
text=page.read_text(encoding='utf-8')
for old,new in [('\u00b7','-'),('\u2026','...'),('\u2190','&lt;-'),('\u2192','-&gt;'),('\u2013','-'),('\u2014','-'),('\u2018',"'"),('\u2019',"'"),('\u201c','"'),('\u201d','"')]:
    text=text.replace(old,new)
page.write_text(text,encoding='utf-8')
agents=PACKAGE/'AGENTS.md'
text=agents.read_text(encoding='utf-8')
if '## Local package assurance' not in text:
    text+='\n## Local package assurance\n\nThis is a locally generated noncanonical reviewable draft. Codex is the sole\nactive provider. Claude and Grok were skipped with zero attempts under the\nowner-authorized waiver. The separate local no-tools audit is a self-audit,\nnot independent external review.\n\nIndependent review, source/version verification, adoption profiles and\nexecutable conformance remain holds. Direct source HTTP checks were not\nattempted under the owner-reported sandbox block; their status is unmeasured.\nSeven admitted documents were browser-accessible; the UNECE overview was\nindexed only. See spec.yaml for complete holds. Local package generation does\nnot establish remote availability.\n'
    agents.write_text(text,encoding='utf-8')

queue=HERE/'source-verification.csv'
with queue.open(encoding='utf-8',newline='') as h:
    reader=csv.DictReader(h); fields=reader.fieldnames; rows=list(reader)
for row in rows:
    row['live_status']='unverified'
    row['version_status']='unverified'
    row['claim_support_status']='partial-codex-review'
    row['notes']='Direct HTTP unattempted under owner-reported sandbox block; status unmeasured. '+('Official indexed overview only; browser open returned 403.' if row['source_id']=='SRC-001' else 'Browser-extracted document accessible; only selected passages reviewed.')+' See source-review.md. Edition, applicability and independent verification remain open.'
with queue.open('w',encoding='utf-8',newline='') as h:
    writer=csv.DictWriter(h,fieldnames=fields,lineterminator='\n'); writer.writeheader(); writer.writerows(rows)

result=read(HERE/'synthesis.result.json')
validation=read(HERE/'synthesis.validation.json')
adjudication=read(HERE/'adjudication.json')
manifest=read(PACKAGE/'publication.json')
spec=json.loads((PACKAGE/'spec.yaml').read_text(encoding='utf-8').split('\n',1)[1])
assert validation['valid'] and not adjudication['critical_conflicts']
assert manifest['model_id']==spec['model']['model_id']=='WM-FLW-006'
assert manifest['synthesis_sha256']==spec['publication']['synthesisSha256']==digest(HERE/'synthesis.result.json')
assert manifest['review_state']=='reviewable-draft' and not manifest['canonical_publishable']
assert manifest['providers']==['codex'] and set(manifest['waived_providers'])=={'claude','grok'}
assert manifest['statistics']==validation['counts']
assert spec['structure']==result['structure'] and spec['serviceLayers']==result['service_layers']
assert spec['functions']==result['functions'] and spec['composition']==result['composition']
assert all(h in spec['researchAdjudication']['publicationHolds'] for h in manifest['publication_holds'])
assert all(h in (PACKAGE/'index.html').read_text(encoding='utf-8') for h in manifest['publication_holds'])
freeze=read(HERE/'audit-freeze.json')
for name,expected in freeze['sha256'].items(): assert digest(HERE/name)==expected,name
expected=(ROOT/'research/runs/wm-pol-017/check_sources.py').read_text(encoding='utf-8').replace('WM-POL-017','WM-FLW-006')
assert (HERE/'check_sources.py').read_text(encoding='utf-8')==expected
for file in PACKAGE.iterdir():
    content=file.read_text(encoding='utf-8')
    assert content.isascii(),file
    assert not re.search('[\u2010-\u2015\u2018-\u201f\u00ab\u00bb]',content),file
report=dict(model_id='WM-FLW-006',sequence=303,checked_at=NOW,valid=True,critical_conflicts=0,counts=validation['counts'],synthesis_sha256=digest(HERE/'synthesis.result.json'),package_files={f.name:digest(f) for f in PACKAGE.iterdir()},checks=['Research schema and semantic validation','Frozen audit evidence and repository plan schema','Publication identity, statistics and synthesis digest','Projected structure, service rules, functions and composition match synthesis','Reviewable state, noncanonical flag and visible holds','Generated package ASCII punctuation','Coordinator checker matches completed example except model ID'],http_attempted_count=0,http_200_count=None,http_limitation='Direct HTTP not attempted under owner-reported sandbox block; statuses unmeasured.')
write(HERE/'local-package.validation.json',report)

(HERE/'HANDOFF.md').write_text('''# WM-FLW-006 local publication handoff

Sequence 303, Emission, is complete through local package generation only.
Validation is valid with zero critical conflicts: 8 sources, 6 bundles,
12 layers, 12 findings, 36 questions, 12 artifacts and 6 proposed functions.
Package: publications/wm-flw-006-emission/ with spec.yaml, publication.json,
AGENTS.md and index.html. Review state: reviewable-draft, noncanonical.
See local-package.validation.json for hashes and package checks.

Codex performed source-grounded research followed by a separate frozen no-tools
self-audit. The adjudication tool's PLAN_SCHEMA and helpers were used locally;
its external-provider CLI was not invoked. Claude and Grok were skipped with
zero attempts and no admitted outputs under the owner override and waiver.

The legacy F6 specification and its unreviewed alias supplement were reconciled
as leads only. The persistent release assertion owns evidence and revisions;
source operations, ambient modelling, inventory consolidation and sustainability
claims remain separately governed. Mandatory factors and mandatory attestation
were rejected. Heat, noise, radiation, natural fluxes and removals remain gaps.

Holds: independent external review; live source/version verification; adoption
profiles and current legal/sector applicability; executable schemas, calculations
and mappings. Seven admitted documents were browser-accessible and selected
passages reviewed. The UNECE overview was indexed only; its browser open was
403. Direct HTTP checks were not attempted, so success counts are unmeasured,
not zero measured successes or confirmed failures. The coordinator can run
check_sources.py outside the sandbox; it is identical to the completed example
apart from the model ID. Preserve the frozen source-http-checks.json evidence
before replacing it with coordinator measurements, or rerun the checker from a
copy of this run, because the local audit records the current file's digest.

Only this run and the publication folder were written. Shared status, state,
log, registry and supplements remain coordinator responsibilities. LOG-ROW.md
contains the proposed single row. No Git command, deployment, server access,
remote publication or subsequent model work was performed.

Validation used the bundled Python executable and the existing read-only
dependency copy through PYTHONPATH:
R:/02_PROJECTS/02_Meta_Models_Platforms/Ver.cy/current/archives/codex-sessions/enterprise-vercy-apple-google-openai-2026-09-21/work/pydeps
PYTHONDONTWRITEBYTECODE=1 prevented dependency or tool cache writes. No repository
tool was edited and no dependency was installed.
''',encoding='utf-8')
(HERE/'LOG-ROW.md').write_text('| 2026-10-06 | WM-FLW-006 local publication | complete | Sequence 303 Emission written to publications/wm-flw-006-emission as a noncanonical reviewable draft. Codex source-grounded research, separate frozen no-tools self-audit, local adjudication and synthesis completed; validation valid, zero critical conflicts. 8 sources, 6 bundles, 12 layers, 12 findings, 36 questions, 12 artifacts and 6 proposed local functions. Claude and Grok skipped with zero attempts under the owner-authorized single-provider waiver. Persistent release assertions separate physical occurrence, evidence, inventory use and review scope. Legacy and supplement reconciled as untrusted leads. Independent review, source/version, adoption-profile and executable-conformance holds remain. Direct HTTP unattempted under owner-reported sandbox block; status unmeasured and coordinator checker prepared. Shared bookkeeping deferred to coordinator. |\n',encoding='utf-8')
print(json.dumps(dict(valid=True,critical_conflicts=0,counts=validation['counts'],publication=str(PACKAGE),holds=len(manifest['publication_holds']))))
