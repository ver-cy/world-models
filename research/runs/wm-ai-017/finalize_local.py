"""Verify and hand off only this local model package; never update shared state."""
import csv
import hashlib
import json
import re
from datetime import datetime, timezone
from pathlib import Path

HERE=Path(__file__).resolve().parent
ROOT=HERE.parents[2]
PACKAGE=ROOT/'publications/wm-ai-017-tool-description'
NOW=datetime.now(timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ')

def read(path):
    return json.loads(path.read_text(encoding='utf-8'))

def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()

def write(name,value):
    (HERE/name).write_text(json.dumps(value,ensure_ascii=True,indent=2)+'\n',encoding='utf-8')

# Normalize punctuation introduced by the shared publisher without editing it.
for path in PACKAGE.iterdir():
    text=path.read_text(encoding='utf-8')
    for old,new in [('\u00b7','-'),('\u2026','...'),('\u2190','&lt;-'),('\u2192','-&gt;'),('\u2013','-'),('\u2014','-'),('\u2018',"'"),('\u2019',"'"),('\u201c','"'),('\u201d','"')]:
        text=text.replace(old,new)
    # Historical policy model labels are unnecessary in the public projection.
    # The original policy remains in the frozen evidence pack and adjudication.
    text=text.replace('600-second Sonnet and 300-second Haiku passes','600-second and 300-second passes')
    path.write_text(text,encoding='utf-8')

agents=PACKAGE/'AGENTS.md'
text=agents.read_text(encoding='utf-8')
if '## Local package assurance' not in text:
    text+='\n## Local package assurance\n\nThis is a local noncanonical reviewable draft. Codex is the sole active\nprovider. Claude and Grok were skipped with zero attempts under the owner\nwaiver. The separate frozen no-tools self-audit is not independent review.\n\nIndependent external review, source/version verification, qualified adoption\npolicy review and executable conformance remain holds. Direct HTTP was not\nattempted under the owner-reported sandbox block; statuses are unmeasured.\nSee spec.yaml for complete holds. Generated publication URLs do not establish\nremote availability. No deployment or commit is part of this package.\n'
    agents.write_text(text,encoding='utf-8')

queue=HERE/'source-verification.csv'
with queue.open(encoding='utf-8',newline='') as handle:
    reader=csv.DictReader(handle)
    fields=reader.fieldnames
    rows=list(reader)
for row in rows:
    row['notes']='Selected primary document sections read via web service by Codex; see source-review.md. Direct HTTP unattempted under owner-reported sandbox block, status and response hash unmeasured. Version/currentness and independent claim-support gates remain open.'
with queue.open('w',encoding='utf-8',newline='') as handle:
    writer=csv.DictWriter(handle,fieldnames=fields,lineterminator='\n')
    writer.writeheader()
    writer.writerows(rows)

result=read(HERE/'synthesis.result.json')
validation=read(HERE/'synthesis.validation.json')
adjudication=read(HERE/'adjudication.json')
manifest=read(PACKAGE/'publication.json')
spec=json.loads((PACKAGE/'spec.yaml').read_text(encoding='utf-8').split('\n',1)[1])
assert validation['valid'] and not adjudication['critical_conflicts']
assert manifest['synthesis_sha256']==spec['publication']['synthesisSha256']==digest(HERE/'synthesis.result.json')
assert manifest['statistics']==spec['statistics']==validation['counts']
assert manifest['review_state']=='reviewable-draft' and not manifest['canonical_publishable']
assert manifest['providers']==['codex'] and manifest['waived_providers']==['claude','grok']
assert spec['model']==result['model'] and spec['structure']==result['structure']
assert spec['serviceLayers']==result['service_layers'] and spec['functions']==result['functions']
assert spec['sources']==result['sources'] and spec['composition']==result['composition']
assert manifest['publication_holds']==spec['researchAdjudication']['publicationHolds']==adjudication['publication_holds']
assert (HERE/'check_sources.py').read_text(encoding='utf-8')==(ROOT/'research/runs/wm-pol-017/check_sources.py').read_text(encoding='utf-8').replace('WM-POL-017','WM-AI-017')
for name,expected in read(HERE/'audit-freeze.json')['sha256'].items():
    assert digest(HERE/name)==expected, name
for path in PACKAGE.iterdir():
    text=path.read_text(encoding='utf-8')
    assert not re.search('[\u2010-\u2015\u2018-\u201f\u00ab\u00bb]',text),path
    assert text.isascii(),path
page=(PACKAGE/'index.html').read_text(encoding='utf-8')
assert 'reviewable-draft' in page and 'Publication holds' in page
assert page.count('class="question-list"')==12
report=dict(model_id='WM-AI-017',sequence=93,checked_at=NOW,valid=True,critical_conflicts=0,counts=validation['counts'],synthesis_sha256=digest(HERE/'synthesis.result.json'),package_files={p.name:digest(p) for p in PACKAGE.iterdir()},checks=['Repository schema and semantic validation','Frozen evidence and local audit-plan binding','Publication identity, counts and synthesis hash','Projected structure, sources, functions, composition and service rules match synthesis','Noncanonical review state, waiver and all holds visible','ASCII package punctuation','Coordinator checker identical to completed example except model ID'],publication_projection_note='Historical provider model labels omitted from public policy prose; original policy retained in frozen evidence and adjudication.',direct_http_attempts=0,http_200_count=0,http_status='unmeasured',shared_bookkeeping='Reserved for coordinator; no shared file writes by this run')
write('local-package.validation.json',report)
(HERE/'HANDOFF.md').write_text('''# WM-AI-017 local publication handoff

Sequence 93 only is complete through local package generation on 2026-10-21.
Validation is valid with zero critical conflicts. Counts: 8 primary sources,
6 bundles, 12 layers, 12 findings, 48 questions, 12 artifacts and 6 proposed
local functions. See local-package.validation.json for package hashes and checks.

Package: publications/wm-ai-017-tool-description/ with spec.yaml,
publication.json, AGENTS.md and index.html. Review state: reviewable-draft,
noncanonical. Publication status denotes the generated distribution, not a
deployment or remotely verified URL.

Claude and Grok were skipped with zero attempts under the owner-authorized
single-provider waiver. Codex performed source-grounded research and a separate
no-tools semantic self-audit of frozen evidence. The plan was checked with the
repository adjudication schema and helpers without its external-provider CLI.
Repository comparison, synthesis, validation, source-queue and publication tools
were used. No independent external review is claimed.

The root is a description entity with separate revision and callable identity.
The registry configuration parent is an optional contextual reference, not
inheritance. No relation-ledger rows, legacy alias, legacy specification or
matching supplement were present. External implementations, permission grants,
invocations and audit records keep their own masters.

Holds: independent review; source/version verification; qualified adoption
policy; executable schemas, bindings and conformance. Eight documents supplied
selected readable web-service content. Direct HTTP was not attempted under the
owner-reported sandbox block: zero measured HTTP 200 responses, all statuses
and response hashes unmeasured. Run check_sources.py outside the sandbox and
review source-verification.csv; HTTP success alone cannot close substantive
source or applicability holds. Do not rerun the serializer or freeze scripts
after coordinator HTTP checks without preserving the original audit evidence.

The dependency workaround used the same existing read-only pydeps directory
as the WM-POL-017 example, through PYTHONPATH. No dependency was installed and
no repository tool was modified. Bytecode writing was disabled.

Only this model's run and publication folders were written. Shared checkpoint,
log, status, registry and supplement files are reserved for the coordinator.
LOG-ROW.md contains the requested single row. No git command, server access,
external provider attempt or deployment was performed. Stop after this model.
''',encoding='utf-8')
(HERE/'LOG-ROW.md').write_text('| 2026-10-21 | WM-AI-017 local publication | complete | Sequence 93 Tool Description packaged in publications/wm-ai-017-tool-description/ as a noncanonical reviewable draft. Codex source-grounded research and separate frozen no-tools self-audit completed; validation valid, zero critical conflicts. 8 primary sources, 6 bundles, 12 layers, 12 findings, 48 questions, 12 artifacts and 6 proposed local functions. Claude and Grok skipped with zero attempts under the owner-authorized single-provider waiver. Description, revision, callable identity, declared effects and authority prerequisites remain separate; configuration parent retained as an optional reference. Eight selected web-readable documents; direct HTTP unattempted under owner-reported sandbox restriction, statuses unmeasured, coordinator checker prepared. Independent-review, source/version, adoption-policy and executable-conformance holds remain. Shared bookkeeping reserved for coordinator; stopped after this model. |\n',encoding='utf-8')
print(json.dumps(dict(valid=True,critical_conflicts=0,counts=validation['counts'],publication_folder=str(PACKAGE),hold_count=len(manifest['publication_holds']))))
