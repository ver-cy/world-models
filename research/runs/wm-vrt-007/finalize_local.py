"""Verify and finish only the WM-VRT-007 run and publication package."""
import csv
import hashlib
import json
import re
from datetime import datetime, timezone
from pathlib import Path
HERE=Path(__file__).resolve().parent
ROOT=HERE.parents[2]
PACKAGE=ROOT/'publications/wm-vrt-007-3d-scene-environment'
def read(path):
    return json.loads(path.read_text(encoding='utf-8'))
def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()
def write(name,value):
    (HERE/name).write_text(json.dumps(value,ensure_ascii=True,indent=2)+'\n',encoding='utf-8')

# The repository page template emits typographic punctuation. Normalize only
# presentation text in this package; keep the frozen synthesis unchanged.
page=PACKAGE/'index.html'
content=page.read_text(encoding='utf-8')
for old,new in [('\u00b7','-'),('\u2026','...'),('\u2190','&lt;-'),('\u2013','-'),('\u2014','-'),('\u2018',"'"),('\u2019',"'"),('\u201c','"'),('\u201d','"')]:
    content=content.replace(old,new)
page.write_text(content,encoding='utf-8')
agents=PACKAGE/'AGENTS.md'
text=agents.read_text(encoding='utf-8')
if '## Local package assurance' not in text:
    text+='\n## Local package assurance\n\nThis is a local reviewable draft, not a canonical release or remote availability\nclaim. Codex is the sole active provider; Claude and Grok were skipped under\nthe owner-authorized waiver. The separate no-tools self-audit is not independent\nexternal review. Direct HTTP checks were not attempted in the restricted\nsandbox; status and response hashes remain unmeasured.\n\nIndependent review, source/version verification, exact profile bindings,\nexecutable conformance and qualified use-context review remain holds. Read\nresearchAdjudication.publicationHolds in spec.yaml before use.\n'
    agents.write_text(text,encoding='utf-8')

queue=HERE/'source-verification.csv'
with queue.open(encoding='utf-8',newline='') as f:
    reader=csv.DictReader(f); fields=reader.fieldnames; rows=list(reader)
for row in rows:
    row['notes']='Selected browser content reviewed by Codex; see source-review.md. Direct HTTP not attempted by owner sandbox override; status and response hash unmeasured. Current version and complete claim-support review remain open.'
with queue.open('w',encoding='utf-8',newline='') as f:
    writer=csv.DictWriter(f,fieldnames=fields,lineterminator='\n'); writer.writeheader();writer.writerows(rows)

result=read(HERE/'synthesis.result.json')
validation=read(HERE/'synthesis.validation.json')
adjudication=read(HERE/'adjudication.json')
manifest=read(PACKAGE/'publication.json')
spec=json.loads((PACKAGE/'spec.yaml').read_text(encoding='utf-8').split('\n',1)[1])
assert validation['valid'] and not adjudication['critical_conflicts']
assert manifest['model_id']=='WM-VRT-007'
assert manifest['synthesis_sha256']==spec['publication']['synthesisSha256']==digest(HERE/'synthesis.result.json')
assert manifest['review_state']=='reviewable-draft' and not manifest['canonical_publishable']
assert manifest['providers']==['codex'] and manifest['waived_providers']==['claude','grok']
assert spec['structure']==result['structure'] and spec['serviceLayers']==result['service_layers']
assert manifest['statistics']==validation['counts']
assert manifest['publication_holds']==spec['researchAdjudication']['publicationHolds']
for hold in manifest['publication_holds']:
    assert hold in content
for name,expected in read(HERE/'audit-freeze.json')['sha256'].items():
    assert digest(HERE/name)==expected,name
assert (HERE/'check_sources.py').read_text(encoding='utf-8')==(ROOT/'research/runs/wm-pol-017/check_sources.py').read_text(encoding='utf-8').replace('WM-POL-017','WM-VRT-007')
for file in PACKAGE.iterdir():
    value=file.read_text(encoding='utf-8')
    assert value.isascii(),file
    assert not re.search('[\u2010-\u2015\u2018-\u201f\u00ab\u00bb]',value),file
for file in HERE.iterdir():
    if file.suffix in ('.json','.md','.csv'):
        value=file.read_text(encoding='utf-8-sig')
        assert not re.search('[\u2010-\u2015\u2018-\u201f\u00ab\u00bb]',value),file
report=dict(model_id='WM-VRT-007',sequence=359,checked_at=datetime.now(timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ'),valid=True,critical_conflicts=0,counts=validation['counts'],synthesis_sha256=digest(HERE/'synthesis.result.json'),package_files={p.name:digest(p) for p in PACKAGE.iterdir()},checks=['Research schema and semantic validation','Frozen audit evidence and repository plan schema','Publication identity, statistics and synthesis digest','Projected structure and service rules equal synthesis','Reviewable state, waiver and all visible holds','ASCII publication and plain punctuation','Source checker matches prior implementation except model ID'],http_attempted_count=0,http_200_count=0,http_limitation='Direct checks deferred to coordinator outside sandbox; no status or response hash measured.')
write('local-package.validation.json',report)
(HERE/'LOG-ROW.md').write_text('| 2026-10-07 | WM-VRT-007 local publication | complete | Sequence 359: 3D Scene / Environment written to publications/wm-vrt-007-3d-scene-environment as a noncanonical reviewable draft. Codex source-grounded research, frozen local no-tools self-audit and schema-valid adjudication completed. Validation valid; zero critical conflicts. 6 sources, 6 bundles, 12 layers, 12 findings, 48 questions, 12 artifacts and 6 proposed functions. Claude and Grok skipped under owner waiver. Independent-review, source/version, profile/conformance and use-context holds remain. Direct HTTP unmeasured; coordinator checker ready. Shared checkpoint updates reserved for coordinator. |\n',encoding='utf-8')
(HERE/'HANDOFF.md').write_text('''# WM-VRT-007 local publication handoff

Exactly sequence 359 is complete through local package generation.
Validation is valid with zero critical conflicts: 6 sources, 6 bundles,
12 layers, 12 findings, 48 questions, 12 artifacts and 6 proposed functions.

Package: publications/wm-vrt-007-3d-scene-environment/.
Contains spec.yaml, publication.json, AGENTS.md and index.html.
Research state: reviewable-draft, noncanonical. See local-package.validation.json.

Claude and Grok were skipped with zero attempts under the existing waiver.
The frozen local Codex no-tools self-audit is separate but not independent.
Repository adjudication PLAN_SCHEMA and helpers were used without invoking
the provider-launching CLI. Validation, comparison, synthesis, source queue
and publication used the unmodified repository tools.

Six primary browser documents were accessible, with selected content reviewed.
Direct HTTP was not attempted under the owner sandbox restriction. Zero
measured HTTP 200 responses does not mean any source failed. The checker is
identical to WM-POL-017 except the model ID. The coordinator should run
research/runs/wm-vrt-007/check_sources.py outside the sandbox, then finish
version and claim-support verification. Do not promote status based only on HTTP.

Holds: independent external review; source and version verification; pinned
profiles, nested schemas and executable conformance; context-specific rights,
privacy, accessibility, comfort, physical correspondence and safety review.
Geodetic, advanced content and multiuser profiles remain deferred.

The supplement was treated as an untrusted lead and left unchanged. Its blanket
property exclusion was rejected. The registry has no legacy alias and no
relation-ledger edges; its world parent is an optional candidate association.

Only this run and its publication directory were written. No shared status,
state, log, registry or supplement was changed. No Git command was run.
No server, deployment, remote application or live site action was performed.
LOG-ROW.md is ready for the coordinator to integrate after the batch.

Python dependency workaround: existing read-only jsonschema copy at
R:/02_PROJECTS/02_Meta_Models_Platforms/Ver.cy/current/archives/codex-sessions/enterprise-vercy-apple-google-openai-2026-09-21/work/pydeps
was supplied through PYTHONPATH to the bundled interpreter. Bytecode writes
were disabled. No dependency installation or repository tool edit was needed.
''',encoding='utf-8')
print(json.dumps(report,indent=2))
