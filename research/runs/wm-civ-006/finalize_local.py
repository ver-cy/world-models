"""Check and finish only the WM-CIV-006 run and local publication package."""
import csv
import hashlib
import html
import json
import re
from datetime import datetime, timezone
from pathlib import Path
HERE=Path(__file__).resolve().parent
ROOT=HERE.parents[2]
PACKAGE=ROOT/'publications/wm-civ-006-science-system'
def read(path): return json.loads(path.read_text(encoding='utf-8'))
def digest(path): return hashlib.sha256(path.read_bytes()).hexdigest()
def write(path,value): path.write_text(json.dumps(value,ensure_ascii=True,indent=2)+'\n',encoding='utf-8')

# Repository publisher display punctuation is normalized locally only.
page=PACKAGE/'index.html'
content=page.read_text(encoding='utf-8')
for old,new in [('\u00b7','-'),('\u2026','...'),('\u2190','&lt;-'),('\u2013','-'),('\u2014','-'),('\u2018',"'"),('\u2019',"'"),('\u201c','"'),('\u201d','"')]:
    content=content.replace(old,new)
page.write_text(content,encoding='utf-8')
agents=PACKAGE/'AGENTS.md'
content=agents.read_text(encoding='utf-8')
if '## Local package assurance' not in content:
    content+='\n## Local package assurance\n\nThis is a locally generated noncanonical reviewable draft. Codex is the sole\nactive research provider; Claude and Grok were skipped with zero attempts under\nthe owner-authorized waiver. The separate local no-tools self-audit is not\nindependent external review.\n\nIndependent review, live source/version verification, adopting-profile review\nand executable conformance remain holds. Direct HTTP checks were not attempted\nunder the owner-reported sandbox restriction; no status or response hash was\nmeasured. See `spec.yaml` for all holds. Local generation does not establish\nremote availability. The package owner is the role designated by the adopting\nDimension.\n'
    agents.write_text(content,encoding='utf-8')

queue=HERE/'source-verification.csv'
with queue.open(encoding='utf-8',newline='') as f:
    reader=csv.DictReader(f); fields=reader.fieldnames; rows=list(reader)
for row in rows:
    row['live_status']='unverified'
    row['version_status']='unverified'
    row['claim_support_status']='selected-passages-reviewed-by-codex'
    row['notes']='Browser content exposed at admitted URL; selected passages reviewed, not full-document verification. Direct HTTP not attempted under owner-reported sandbox restriction; coordinator checker pending. See source-review.md. '
    if row['source_id']=='SRC-004': row['notes']+='Unversioned CERIF overview; implementation release not pinned.'
    if row['source_id']=='SRC-005': row['notes']+='DataCite 4.6 selected deliberately; no latest-version claim.'
with queue.open('w',encoding='utf-8',newline='') as f:
    writer=csv.DictWriter(f,fieldnames=fields,lineterminator='\n');writer.writeheader();writer.writerows(rows)

result=read(HERE/'synthesis.result.json')
validation=read(HERE/'synthesis.validation.json')
adjudication=read(HERE/'adjudication.json')
manifest=read(PACKAGE/'publication.json')
spec=json.loads((PACKAGE/'spec.yaml').read_text(encoding='utf-8').split('\n',1)[1])
freeze=read(HERE/'audit-freeze.json')
for name,expected in freeze['sha256'].items(): assert digest(HERE/name)==expected,name
audit=read(HERE/'adjudication-run.manifest.json')
assert audit['output_sha256']==digest(HERE/'synthesis-plan.json')
assert audit['audit_memo_sha256']==digest(HERE/'no-tools-audit.md')
assert audit['independent_external_review'] is False
assert validation['valid'] and not adjudication['critical_conflicts']
assert manifest['model_id']==spec['model']['model_id']=='WM-CIV-006'
assert manifest['synthesis_sha256']==spec['publication']['synthesisSha256']==digest(HERE/'synthesis.result.json')
assert manifest['review_state']=='reviewable-draft' and not manifest['canonical_publishable']
assert not spec['publication']['publishableCanonical']
for key in ('model','sources','structure','functions','composition','coverage'):
    assert spec[key]==result[key],key
assert spec['serviceLayers']==result['service_layers']
assert manifest['statistics']==spec['statistics']==validation['counts']
assert manifest['providers']==['codex'] and manifest['waived_providers']==['claude','grok']
assert manifest['publication_holds']==adjudication['publication_holds']==spec['researchAdjudication']['publicationHolds']
for hold in manifest['publication_holds']: assert html.escape(hold) in page.read_text(encoding='utf-8')
assert (HERE/'check_sources.py').read_text(encoding='utf-8')==(ROOT/'research/runs/wm-pol-017/check_sources.py').read_text(encoding='utf-8').replace('WM-POL-017','WM-CIV-006')
for folder in (HERE,PACKAGE):
    for file in folder.iterdir():
        if file.is_file():
            body=file.read_text(encoding='utf-8')
            assert body.isascii(),file
            assert not re.search('[\u2010-\u2015\u2018-\u201f\u00ab\u00bb]',body),file
report={'model_id':'WM-CIV-006','checked_at':datetime.now(timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ'),
 'valid':True,'critical_conflicts':0,'counts':validation['counts'],'review_state':'reviewable-draft',
 'synthesis_sha256':digest(HERE/'synthesis.result.json'),
 'package_files':{file.name:digest(file) for file in PACKAGE.iterdir() if file.is_file()},
 'checks':['Repository research schema and semantic validation','Frozen audit evidence and plan/memo digests intact','Publication identity, provider waiver, counts and synthesis digest','All semantic projections equal synthesis','Full holds visible in spec, manifest and human page; bootstrap assurance explicit','ASCII text in run and package','Coordinator source checker equivalent to reference except model ID'],
 'source_http_status':'not-attempted; no response status measured','remote_actions':False,'shared_bookkeeping_written':False}
write(HERE/'local-package.validation.json',report)
(HERE/'HANDOFF.md').write_text('''# WM-CIV-006 local publication handoff

Sequence 372 Science System is complete through local publication. Validation is
valid with zero critical conflicts: 8 primary sources from 7 organizations,
6 bundles, 12 layers, 12 findings, 48 questions, 12 artifacts and 6 proposed local
functions. See local-package.validation.json.

Package: `publications/wm-civ-006-science-system/` with spec.yaml,
publication.json, AGENTS.md and index.html. Research assurance is reviewable-draft,
noncanonical. Publication lifecycle in generated metadata describes the package;
no remote availability is asserted.

Claude and Grok were skipped with zero attempts under the existing waiver.
Codex performed source-grounded research, a separate frozen no-tools self-audit,
local plan validation using the adjudication helpers, deterministic synthesis
and repository validation. The provider-launching adjudication CLI was not run.

The persistent system aggregate owns descriptions and evidence views, with
external actor, study, award and publication masters. Reporting periods do not
identify systems. Registry legacy_alias is empty and there are no declared
relation-ledger rows. The supplement was read as an untrusted lead and was not
edited; reconciliation is in boundary-design.md.

Holds: independent external review; live source/version verification; adopting
jurisdiction and discipline profiles; executable nested schemas and conformance.
Eight admitted URLs exposed browser content for selected inspection. No direct
HTTP check was attempted under the owner-reported sandbox restriction, and zero
responses were measured. The coordinator should run check_sources.py outside the
sandbox and perform substantive source review. DataCite 4.6 is selected rather
than asserted latest; CERIF implementation release selection remains open.

Only this run and its publication directory were written. Shared state, queue,
log, registry and supplement files were not updated. LOG-ROW.md supplies one row
for the coordinator. No git command or deployment was run. No server systems
were accessed. Stop after this model; shared bookkeeping belongs to coordinator.

Python validation used the bundled interpreter at
`C:/Users/archi/.cache/codex-runtimes/codex-primary-runtime/dependencies/python/python.exe`
and the same read-only jsonschema dependency copy as WM-POL-017 via PYTHONPATH:
`R:/02_PROJECTS/02_Meta_Models_Platforms/Ver.cy/current/archives/codex-sessions/enterprise-vercy-apple-google-openai-2026-09-21/work/pydeps`.
PYTHONDONTWRITEBYTECODE=1 prevented tool imports from writing shared bytecode.
No dependency was installed and no repository tool was modified.
''',encoding='utf-8')
(HERE/'LOG-ROW.md').write_text('| 2026-10-07 | WM-CIV-006 local publication | complete | Sequence 372 Science System packaged in publications/wm-civ-006-science-system/ as a noncanonical reviewable draft. Codex source-grounded research, separate frozen no-tools self-audit, local adjudication and synthesis completed; validation valid, zero critical conflicts. 8 sources, 6 bundles, 12 layers, 12 findings, 48 questions, 12 artifacts and 6 proposed local functions. Claude and Grok skipped with zero attempts under the single-provider waiver. Persistent system identity and qualified evidence views preserve external actor, study, award and publication masters. Direct HTTP not attempted under owner-reported sandbox restriction; no status measured, coordinator checker prepared. Independent-review, source/version, adopting-profile and executable-conformance holds remain. Shared bookkeeping reserved for coordinator; stopped after this model. |\n',encoding='utf-8')
print(json.dumps({'valid':True,'critical_conflicts':0,'counts':validation['counts'],'publication':str(PACKAGE),'holds':len(adjudication['publication_holds'])}))
