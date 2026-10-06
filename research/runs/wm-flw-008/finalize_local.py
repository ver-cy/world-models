"""Check and finalize only the authorized run and publication folders."""
import csv
import hashlib
import html
import json
from datetime import datetime, timezone
from pathlib import Path

HERE=Path(__file__).resolve().parent
ROOT=HERE.parents[2]
PACKAGE=ROOT/'publications/wm-flw-008-mass-balance-material-flow'
NOW=datetime.now(timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ')
def read(path):
    return json.loads(path.read_text(encoding='utf-8'))
def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()
def write(path,value):
    path.write_text(json.dumps(value,ensure_ascii=True,indent=2)+'\n',encoding='utf-8')

# Repository publisher includes display punctuation; normalize this package only.
page=PACKAGE/'index.html'
text=page.read_text(encoding='utf-8')
for old,new in [('\u00b7','-'),('\u2026','...'),('\u2190','&lt;-'),('\u2013','-'),('\u2014','-'),('\u2018',"'"),('\u2019',"'"),('\u201c','"'),('\u201d','"'),('\u00ab','"'),('\u00bb','"')]:
    text=text.replace(old,new)
page.write_text(text,encoding='utf-8')
agents=PACKAGE/'AGENTS.md'
text=agents.read_text(encoding='utf-8')
text=text.split('\n## Local package assurance')[0]
text+='\n## Local package assurance\n\nThis is a locally generated, noncanonical reviewable draft. Codex is the sole\nactive provider. Claude and Grok were skipped with zero attempts under the\nowner-authorized waiver. The separate local no-tools self-audit is not\nindependent external review.\n\nIndependent review, source/version verification, qualified adoption profiles\nand executable conformance remain holds. Direct HTTP was not attempted under\nthe owner-reported sandbox block; all eight origin statuses remain unmeasured.\nTwo sources were indexed-only. Full holds are in spec.yaml. Local package\ngeneration does not establish remote availability or canonical status.\n'
agents.write_text(text,encoding='utf-8')

queue=HERE/'source-verification.csv'
with queue.open(encoding='utf-8',newline='') as handle:
    reader=csv.DictReader(handle);fields=reader.fieldnames;rows=list(reader)
for row in rows:
    row['notes']='Direct HTTP unattempted under owner-reported sandbox restriction; all statuses unmeasured. Selected claim support reviewed by Codex only; see source-review.md. '+('Official indexed text only; full retrieval unresolved.' if row['source_id'] in ('SRC-005','SRC-008') else 'Browser text available; selected scope only, not independent verification.')
with queue.open('w',encoding='utf-8',newline='') as handle:
    writer=csv.DictWriter(handle,fieldnames=fields,lineterminator='\n');writer.writeheader();writer.writerows(rows)

result=read(HERE/'synthesis.result.json')
validation=read(HERE/'synthesis.validation.json')
adjudication=read(HERE/'adjudication.json')
manifest=read(PACKAGE/'publication.json')
spec=json.loads((PACKAGE/'spec.yaml').read_text(encoding='utf-8').split('\n',1)[1])
assert validation['valid'] and not adjudication['critical_conflicts']
assert manifest['model_id']==spec['model']['model_id']=='WM-FLW-008'
assert manifest['synthesis_sha256']==spec['publication']['synthesisSha256']==digest(HERE/'synthesis.result.json')
assert manifest['review_state']=='reviewable-draft' and not manifest['canonical_publishable']
assert manifest['providers']==['codex'] and manifest['waived_providers']==['claude','grok']
assert manifest['statistics']==validation['counts']
for key in ('model','sources','structure','functions','composition','coverage'):
    assert spec[key]==result[key],key
assert spec['serviceLayers']==result['service_layers']
assert manifest['publication_holds']==spec['researchAdjudication']['publicationHolds']==adjudication['publication_holds']
assert all(hold in html.unescape(page.read_text(encoding='utf-8')) for hold in manifest['publication_holds'])
freeze=read(HERE/'audit-freeze.json')
assert all(digest(HERE/name)==expected for name,expected in freeze['sha256'].items())
assert (HERE/'check_sources.py').read_bytes()==(ROOT/'research/runs/wm-pol-017/check_sources.py').read_bytes().replace(b'WM-POL-017',b'WM-FLW-008')
for file in PACKAGE.iterdir():
    assert file.read_text(encoding='utf-8').isascii(),file
checks=['Repository schema and semantic validation','Frozen audit digests unchanged','PLAN_SCHEMA adjudication validated without external CLI','Publication identity, counts and synthesis digest','All research projections match synthesis','Noncanonical review state and all holds visible in spec, manifest and page','Generated package ASCII punctuation','Coordinator checker matches example with model ID substitution']
write(HERE/'local-package.validation.json',dict(model_id='WM-FLW-008',checked_at=NOW,valid=True,critical_conflicts=0,counts=validation['counts'],synthesis_sha256=digest(HERE/'synthesis.result.json'),package_files={file.name:digest(file) for file in PACKAGE.iterdir()},checks=checks,direct_http_attempted=False,direct_http_statuses_measured=False))
(HERE/'HANDOFF.md').write_text('''# WM-FLW-008 local package handoff

Exactly sequence 305 is complete through local package generation.
Validation is valid with zero critical conflicts: 8 primary sources from six
organizations, 7 bundles, 14 layers, 14 findings, 42 questions, 14 artifacts
and 6 proposed local functions.

Package: publications/wm-flw-008-mass-balance-material-flow/.
Required spec.yaml, publication.json and AGENTS.md are present with index.html.
Review state is reviewable-draft, noncanonical. See local-package.validation.json.
The publication lifecycle label in the package does not mean it was deployed.

Claude and Grok were skipped with zero attempts under the existing waiver.
Codex research was frozen, separately assessed without tools, recorded through
the repository adjudication PLAN_SCHEMA and helpers, synthesized and validated.
The external-provider-launching adjudication CLI was not invoked.

The subject is an account aggregate, not a physical system or custody credit
ledger. No registry legacy alias or registered relationships were present.
The unreviewed supplement was reconciled and left untouched. Candidate links
remain optional; physical and statistical boundaries remain separate profiles.

Holds: independent external review; source/version verification; qualified
adoption profiles; executable schemas, numerical methods and conformance.
All eight direct HTTP statuses are unmeasured. No requests were attempted
under the owner-reported sandbox restriction. Six sources had browser text
available, including a public abstract; two were indexed-only. Normative ISO
text and listed ISO/JCGM 2026 amendments remain unreviewed.

Coordinator: run check_sources.py outside the sandbox. It is identical to the
wm-pol-017 checker except for model ID. Preserve the original unattempted
report in this handoff and audit evidence when replacing source-http-checks.json
with measured results. Complete source-verification.csv with substantive checks;
an HTTP 200 alone does not verify claims, currency or conformance.

Only this run and its publication folder were written. Shared stream state,
log, status, registry and supplement files were not edited. LOG-ROW.md is the
single proposed shared-log row for coordinator integration. No git command,
deployment, server access or work on another model was performed.

Validation used the bundled Python interpreter with the same existing
read-only jsonschema dependency copy used by wm-pol-017:
R:/02_PROJECTS/02_Meta_Models_Platforms/Ver.cy/current/archives/codex-sessions/enterprise-vercy-apple-google-openai-2026-09-21/work/pydeps.
PYTHONDONTWRITEBYTECODE and -B prevented shared bytecode writes.
No dependency installation or repository tool modification was required.
''',encoding='utf-8')
(HERE/'LOG-ROW.md').write_text('| 2026-10-06 | WM-FLW-008 local publication | complete | Sequence 305 Mass-balance / Material Flow packaged at publications/wm-flw-008-mass-balance-material-flow as a noncanonical reviewable draft. Codex source-grounded research, separate frozen no-tools self-audit, local adjudication and synthesis completed; validation valid, zero critical conflicts. 8 primary sources, 7 bundles, 14 layers, 14 findings, 42 questions, 14 artifacts and 6 proposed local functions. Claude and Grok skipped with zero attempts under the owner-authorized waiver. Physical and statistical profiles, stock independence, species transformations, internal transfers and covariance are explicit; custody credits and external master lifecycles remain outside the account. Independent-review, source/version, adoption-profile and executable-conformance holds remain. Direct HTTP unattempted under owner-reported sandbox restriction; all statuses unmeasured and coordinator checker prepared. Shared bookkeeping deferred to the coordinator. |\n',encoding='utf-8')
print(json.dumps(dict(valid=True,critical_conflicts=0,counts=validation['counts'],package=str(PACKAGE))))
