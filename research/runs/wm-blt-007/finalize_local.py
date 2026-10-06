"""Check and finish only the WM-BLT-007 local package and handoff."""
import csv
import hashlib
import json
import re
from datetime import datetime, timezone
from pathlib import Path

HERE=Path(__file__).resolve().parent
ROOT=HERE.parents[2]
PACKAGE=ROOT/'publications/wm-blt-007-construction-work'
NOW=datetime.now(timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ')
def read(path):
    return json.loads(path.read_text(encoding='utf-8'))
def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()
def write(path,data):
    path.write_text(json.dumps(data,ensure_ascii=True,indent=2)+'\n',encoding='utf-8')

result=read(HERE/'synthesis.result.json')
validation=read(HERE/'synthesis.validation.json')
adjudication=read(HERE/'adjudication.json')
manifest=read(PACKAGE/'publication.json')
spec=read(PACKAGE/'publication.json')  # Load spec separately after its comment header.
spec=json.loads((PACKAGE/'spec.yaml').read_text(encoding='utf-8').split('\n',1)[1])
assert validation['valid'] and not adjudication['critical_conflicts']
assert manifest['model_id']==result['model']['model_id']=='WM-BLT-007'
assert manifest['synthesis_sha256']==spec['publication']['synthesisSha256']==digest(HERE/'synthesis.result.json')
assert manifest['review_state']=='reviewable-draft' and not manifest['canonical_publishable']
assert manifest['providers']==['codex'] and set(manifest['waived_providers'])=={'claude','grok'}
assert manifest['statistics']==validation['counts']
assert spec['structure']==result['structure'] and spec['serviceLayers']==result['service_layers']
assert set(manifest['publication_holds'])==set(spec['researchAdjudication']['publicationHolds'])
freeze=read(HERE/'audit-freeze.json')
for name, expected in freeze['sha256'].items():
    assert digest(HERE/name)==expected, name
audit=read(HERE/'adjudication-run.manifest.json')
assert audit['output_sha256']==digest(HERE/'synthesis-plan.json')
assert audit['audit_memo_sha256']==digest(HERE/'no-tools-audit.md')
for bundle in result['structure']['bundles']:
    for layer in bundle['layers']:
        for finding in layer['findings']:
            field_ids={f['id'] for f in finding['data_elements']}
            assert all(set(q['answer_data']) <= field_ids for q in finding['questions'])
assert (HERE/'check_sources.py').read_text(encoding='utf-8')==(ROOT/'research/runs/wm-pol-017/check_sources.py').read_text(encoding='utf-8').replace('WM-POL-017','WM-BLT-007')

# Normalize generated page punctuation only; source result and audit remain frozen.
page=PACKAGE/'index.html'
page_text=page.read_text(encoding='utf-8')
for old,new in [('\u00b7','-'),('\u2026','...'),('\u2190','&lt;-'),('\u2013','-'),('\u2014','-'),('\u2018',"'"),('\u2019',"'"),('\u201c','"'),('\u201d','"')]:
    page_text=page_text.replace(old,new)
page.write_text(page_text,encoding='utf-8')
agents=PACKAGE/'AGENTS.md'
agent_text=agents.read_text(encoding='utf-8')
agent_text+='\n## Local package assurance\n\nGenerated locally as a noncanonical reviewable draft. Codex is the sole active\nprovider. Claude and Grok were skipped with zero attempts under the owner waiver.\nThe separate frozen no-tools self-audit is not independent external review.\nLocal package generation establishes no remote availability.\n\n'
agent_text+='\n'.join('- '+hold for hold in manifest['publication_holds'])+'\n'
agents.write_text(agent_text,encoding='utf-8')

queue=HERE/'source-verification.csv'
with queue.open(encoding='utf-8',newline='') as handle:
    reader=csv.DictReader(handle);fields=reader.fieldnames;rows=list(reader)
for row in rows:
    row['live_status']='unverified'
    row['version_status']='unverified'
    row['claim_support_status']='reviewed-locally-not-independently'
    row['notes']='Selected sections read through research browser; see source-review.md. Direct HTTP not attempted under owner-reported sandbox restriction; status unmeasured. Displayed version recorded, current applicability and durable version verification open.'
with queue.open('w',encoding='utf-8',newline='') as handle:
    writer=csv.DictWriter(handle,fieldnames=fields,lineterminator='\n');writer.writeheader();writer.writerows(rows)

(HERE/'HANDOFF.md').write_text('''# WM-BLT-007 local publication handoff

Exactly sequence 291 Construction Work is complete through local package
generation. Validation is valid with zero critical conflicts: 8 sources,
7 bundles, 14 layers, 14 findings, 42 questions, 14 artifacts and 6 proposed
local functions. Package: `publications/wm-blt-007-construction-work/`.
Version: 0.3.0. State: noncanonical `reviewable-draft`.

Codex source-grounded research, frozen separate no-tools self-audit, plan-schema
adjudication, deterministic synthesis and repository validation completed.
The Claude-launching adjudication CLI was not invoked. Its PLAN_SCHEMA,
compact_result and frozen_context helpers were used locally. Claude and Grok
were skipped with zero attempts under the owner instruction and existing waiver.

Legacy U6 and its unreviewed supplement were reconciled, not treated as
authority. Key corrections preserve undertaking identity after asset handover,
allow multiple partial acceptance records, separate inspection from acceptance,
permit reporting of unauthorized work, and reject permit presence as a universal
construction-versus-maintenance classifier. Wildcard imports and legacy
conformance claims were not carried forward.

Independent-review, source/version, qualified adoption-profile and executable
conformance holds remain visible in the package. Eight admitted pages were
browser-readable. Direct HTTP was not attempted because the owner reports the
sandbox blocks it; no direct status was measured and zero HTTP 200 responses
were measured. The coordinator can run `check_sources.py` outside the sandbox.
Its logic exactly matches wm-pol-017 with only the model ID changed. A successful
HTTP check alone does not close substantive source or applicability review.

All writes for this task were confined to this run and publication folder.
Shared state, log, status, registry and supplement updates belong to the
coordinator. `LOG-ROW.md` contains the prepared row. No Git command, external
provider call, deployment or server action was performed. No next model started.

Validation used the bundled Python interpreter with -B to avoid shared bytecode
writes and the existing read-only jsonschema copy through PYTHONPATH:
`R:/02_PROJECTS/02_Meta_Models_Platforms/Ver.cy/current/archives/codex-sessions/enterprise-vercy-apple-google-openai-2026-09-21/work/pydeps`.
No dependency was installed and no repository tool was edited.
See `local-package.validation.json` for package hashes and assurance checks.
''',encoding='utf-8')
(HERE/'LOG-ROW.md').write_text('| 2026-10-06 | WM-BLT-007 local publication | complete | Sequence 291 Construction Work written to publications/wm-blt-007-construction-work as a noncanonical reviewable draft. Codex source-grounded research, separate frozen no-tools self-audit, local adjudication and synthesis completed; validation valid, zero critical conflicts. 8 sources, 7 bundles, 14 layers, 14 findings, 42 questions, 14 artifacts and 6 proposed local functions. Claude and Grok skipped with zero attempts under the owner-authorized single-provider waiver. Legacy U6 reconciled: persistent undertaking identity, optional external masters, scoped partial acceptance, qualified authority and progress, material disposition and controlled handover. Independent-review, source/version, adoption-profile and executable-conformance holds remain. Direct HTTP not attempted under the owner-reported sandbox restriction; no status measured and coordinator checker prepared. Shared bookkeeping deferred to the coordinator. |\n',encoding='utf-8')

for path in list(HERE.iterdir())+list(PACKAGE.iterdir()):
    if path.is_file():
        content=path.read_text(encoding='utf-8')
        assert not re.search('[\u2010-\u2015\u2018-\u201f\u00ab\u00bb]',content),path.name
        assert content.isascii(),path.name
for hold in manifest['publication_holds']:
    assert hold in (PACKAGE/'AGENTS.md').read_text(encoding='utf-8')
report=dict(model_id='WM-BLT-007',checked_at=NOW,valid=True,critical_conflicts=0,counts=validation['counts'],synthesis_sha256=digest(HERE/'synthesis.result.json'),package_files={p.name:digest(p) for p in PACKAGE.iterdir() if p.is_file()},checks=['Repository schema and semantic validation','Frozen evidence and audit plan hashes','Publication identity, synthesis digest and projected structure','Noncanonical reviewable state, provider waiver and visible holds','Question answer references resolve to candidate data elements','Coordinator checker matches reference logic','ASCII and plain punctuation in run and package'],direct_http_attempts=0,http_status_measured=False,http_200_count=0,write_scope=['research/runs/wm-blt-007/','publications/wm-blt-007-construction-work/'])
write(HERE/'local-package.validation.json',report)
print(json.dumps(report,indent=2))
