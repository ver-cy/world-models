"""Verify this local package and write its handoff; no shared-file mutations."""
import csv
import hashlib
import json
import re
from datetime import datetime, timezone
from pathlib import Path

HERE=Path(__file__).resolve().parent
ROOT=HERE.parents[2]
PACKAGE=ROOT/'publications/wm-xct-035-retention-disposition'

def read(path):
    return json.loads(path.read_text(encoding='utf-8-sig'))

def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()

# The repository renderer supplies typographic punctuation; normalize this
# package only to the owner's explicit plain-hyphen content requirement.
page=PACKAGE/'index.html'
content=page.read_text(encoding='utf-8')
for old,new in [('\u00b7','-'),('\u2026','...'),('\u2190','&lt;-'),('\u2013','-'),('\u2014','-'),('\u2018',"'"),('\u2019',"'"),('\u201c','"'),('\u201d','"')]:
    content=content.replace(old,new)
page.write_text(content,encoding='utf-8')
agents=PACKAGE/'AGENTS.md'
content=agents.read_text(encoding='utf-8')
content=content.replace('Preserve\n   immutable history and resolvable references.', 'Preserve\n   lawful, purpose-limited history and resolvable references subject to the\n   retention, privacy and minimal-tombstone rules in spec.yaml.')
if '## Local package assurance' not in content:
    content+='\n## Local package assurance\n\nThis is a local, noncanonical reviewable draft. Codex is the sole research\nprovider. Claude and Grok were skipped under the owner-authorized waiver; the\nseparate local no-tools self-audit is not independent external review.\n\nIndependent review, live source/version verification, qualified legal profiles\nand executable conformance remain holds. Direct HTTP requests were not attempted\nbecause the owner reports sandbox blocking. Eight browser-selected primary\nsources support the research; no HTTP response status was measured here.\nLocal package generation establishes no remote availability.\n'
agents.write_text(content,encoding='utf-8')

queue=HERE/'source-verification.csv'
with queue.open(encoding='utf-8',newline='') as f:
    reader=csv.DictReader(f); fields=reader.fieldnames; rows=list(reader)
for row in rows:
    row['notes']='Selected browser evidence reviewed locally by Codex; see source-review.md. Direct HTTP not attempted under owner-reported sandbox restriction; run check_sources.py externally. Independent claim review and applicable version verification remain open.'
with queue.open('w',encoding='utf-8',newline='') as f:
    writer=csv.DictWriter(f,fieldnames=fields,lineterminator='\n'); writer.writeheader(); writer.writerows(rows)

result=read(HERE/'synthesis.result.json')
validation=read(HERE/'synthesis.validation.json')
adjudication=read(HERE/'adjudication.json')
manifest=read(PACKAGE/'publication.json')
spec=json.loads((PACKAGE/'spec.yaml').read_text(encoding='utf-8').split('\n',1)[1])
assert validation['valid'] and not adjudication['critical_conflicts']
assert manifest['model_id']=='WM-XCT-035'
assert manifest['synthesis_sha256']==spec['publication']['synthesisSha256']==digest(HERE/'synthesis.result.json')
assert manifest['review_state']=='reviewable-draft' and not manifest['canonical_publishable']
assert manifest['providers']==['codex'] and set(manifest['waived_providers'])=={'claude','grok'}
assert spec['structure']==result['structure'] and spec['serviceLayers']==result['service_layers']
assert manifest['statistics']==validation['counts']
assert manifest['publication_holds']==spec['researchAdjudication']['publicationHolds']
assert len(rows)==8 and all(row['live_status']=='unverified' for row in rows)
assert (HERE/'check_sources.py').read_text(encoding='utf-8')==(ROOT/'research/runs/wm-pol-017/check_sources.py').read_text(encoding='utf-8').replace('WM-POL-017','WM-XCT-035')
for b in result['structure']['bundles']:
    for l in b['layers']:
        for f in l['findings']:
            ids={d['id'] for d in f['data_elements']}
            assert all(set(q['answer_data'])<=ids for q in f['questions'])
for path in PACKAGE.iterdir():
    if path.is_file():
        text=path.read_text(encoding='utf-8')
        assert text.isascii(),path
        assert not re.search('[\u2010-\u2015\u2018-\u201f\u00ab\u00bb]',text),path
assert 'Preserve\n   immutable history' not in agents.read_text(encoding='utf-8')
report={'model_id':'WM-XCT-035','checked_at':datetime.now(timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ'),'valid':True,'critical_conflicts':0,'counts':validation['counts'],'synthesis_sha256':digest(HERE/'synthesis.result.json'),'package_files':{p.name:digest(p) for p in PACKAGE.iterdir() if p.is_file()},'checks':['Repository schema and semantic validation','No critical adjudication conflicts','Package model identity, counts and synthesis digest','Projected structure and services equal synthesis','Reviewable state, waiver and visible holds','Question answer references resolve to candidate fields','Generated package plain ASCII punctuation','HTTP checker matches example except model ID','Source gate remains honestly unverified','Generated agent history instruction qualified by lawful retention'],'http_checks_attempted':0,'http_200_count':0,'http_status_measured':False}
(HERE/'local-package.validation.json').write_text(json.dumps(report,indent=2)+'\n',encoding='utf-8')
(HERE/'HANDOFF.md').write_text('''# WM-XCT-035 local publication handoff

Sequence 218 is complete through local package generation only.
Validation: valid. Critical conflicts: 0.
Counts: 8 primary sources from 5 organizations, 6 bundles, 12 layers,
12 findings, 36 questions, 12 artifacts and 6 proposed local functions.
Package: publications/wm-xct-035-retention-disposition/ (version 0.1.0).
Research state: reviewable-draft, noncanonical. The generated publication
lifecycle value published describes the local distribution, not a deployment.

Claude and Grok were skipped with zero attempts under the explicit owner waiver.
The Codex result was schema-validated, compared, frozen and separately assessed
without tools. The local self-audit found no critical contradictions and is not
independent external review. Repository adjudication helpers and PLAN_SCHEMA
were used without invoking the Claude-launching CLI. Synthesis, explicit final
validation and publication used the unmodified repository tools.

The supplement was read as an untrusted lead and not edited. Its blanket
evidence-preservation and no-properties claims were rejected; execution stays
external. The registry has no legacy alias or existing specification reference,
and no relation-ledger edges were present. Proposed links are review candidates.

Holds: independent external review; live source/version verification; qualified
jurisdiction/sector applicability; executable schemas, bindings and conformance.
NARA freeze guidance has older citations and ICO guidance is under review.
NIST and PREMIS support is limited to official overview material. See
source-review.md and adjudication.json for the precise source limits.

Direct HTTP checks were not attempted because the owner reports sandbox blocking.
No HTTP status was measured. check_sources.py matches the wm-pol-017 checker with
only the model ID changed; the coordinator can run it outside the sandbox.
source-http-checks.json explicitly records not-run, not eight failed checks.
HTTP success does not by itself close substantive version or applicability holds.

Only research/runs/wm-xct-035/ and its publication folder were written. Shared
state, log, status, registry and supplements were not edited. No git command,
external provider pass, deployment or server operation was run. LOG-ROW.md is
ready for coordinator integration; this run makes no commit or deployment claim.

The bundled Python interpreter required the same read-only jsonschema copy used
by wm-pol-017, supplied through PYTHONPATH:
R:/02_PROJECTS/02_Meta_Models_Platforms/Ver.cy/current/archives/codex-sessions/enterprise-vercy-apple-google-openai-2026-09-21/work/pydeps
Python was run with -B to avoid writing imported-module caches outside the scope.
No repository tool was edited and no dependency installed. No blocking problem
remains for this reviewable local package. Stop here; no next model was started.
''',encoding='utf-8')
(HERE/'LOG-ROW.md').write_text('| 2026-10-06 | WM-XCT-035 local publication | complete | Sequence 218 Retention / Disposition written to publications/wm-xct-035-retention-disposition as a noncanonical reviewable draft. Codex source-grounded research and separate frozen no-tools self-audit completed; validation valid, zero critical conflicts. 8 primary sources, 6 bundles, 12 layers, 12 findings, 36 questions, 12 artifacts and 6 proposed local functions. Claude and Grok skipped with zero attempts under the owner-authorized single-provider waiver. Host-attached mixin preserves separate rule, evaluation, decision, execution and evidence ownership; partial holds, residual copies, privacy and lawful evidence retention remain explicit. Direct HTTP checks not attempted under owner-reported sandbox restriction; no HTTP status measured. Independent-review, source/version, legal-profile and executable-conformance holds remain. Local package and per-model handoff only; coordinator owns shared-file integration. |\n',encoding='utf-8')
print(json.dumps({'valid':True,'critical_conflicts':0,'counts':validation['counts'],'package':str(PACKAGE),'holds':len(manifest['publication_holds'])}))
