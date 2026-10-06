"""Verify the single local package and write coordinator handoff only."""
import csv
import hashlib
import json
import re
from pathlib import Path
HERE=Path(__file__).resolve().parent
ROOT=HERE.parents[2]
PACKAGE=ROOT/'publications/wm-com-001-communications-service'
def read(path): return json.loads(path.read_text(encoding='utf-8'))
def digest(path): return hashlib.sha256(path.read_bytes()).hexdigest()
def write(path,value): path.write_text(json.dumps(value,ensure_ascii=True,indent=2)+'\n',encoding='utf-8')
validation=read(HERE/'synthesis.validation.json')
adjudication=read(HERE/'adjudication.json')
result=read(HERE/'synthesis.result.json')
assert validation['valid'] and not adjudication['critical_conflicts']
page=PACKAGE/'index.html'
text=page.read_text(encoding='utf-8')
for old,new in [('\u00b7','-'),('\u2026','...'),('\u2190','&lt;-'),('\u2013','-'),('\u2014','-'),('\u2018',"'"),('\u2019',"'"),('\u201c','"'),('\u201d','"')]:
    text=text.replace(old,new)
page.write_text(text,encoding='utf-8')
agents=PACKAGE/'AGENTS.md'
text=agents.read_text(encoding='utf-8')
text+='\n## Local package assurance\n\nGenerated locally as a noncanonical reviewable draft. No remote availability is asserted.\nCodex is the sole active provider; Claude and Grok were skipped with zero attempts.\nThe separate no-tools audit is a local self-audit, not independent external review.\n\n'
text+='\n'.join('- '+hold for hold in adjudication['publication_holds'])+'\n'
agents.write_text(text,encoding='utf-8')
manifest=read(PACKAGE/'publication.json')
spec=json.loads((PACKAGE/'spec.yaml').read_text(encoding='utf-8').split('\n',1)[1])
sha=digest(HERE/'synthesis.result.json')
assert manifest['synthesis_sha256']==spec['publication']['synthesisSha256']==sha
assert manifest['review_state']=='reviewable-draft' and not manifest['canonical_publishable']
assert manifest['statistics']==validation['counts']
assert spec['structure']==result['structure'] and spec['serviceLayers']==result['service_layers']
assert manifest['providers']==['codex'] and set(manifest['waived_providers'])=={'claude','grok'}
assert manifest['publication_holds']==spec['researchAdjudication']['publicationHolds']
assert all(hold in agents.read_text(encoding='utf-8') for hold in manifest['publication_holds'])
for file in PACKAGE.iterdir():
    content=file.read_text(encoding='utf-8')
    assert not re.search('[\u2010-\u2015\u2018-\u201f\u00ab\u00bb]',content),file
    assert content.isascii(),file
queue=HERE/'source-verification.csv'
with queue.open(encoding='utf-8',newline='') as f:
    reader=csv.DictReader(f); fields=reader.fieldnames; rows=list(reader)
for row in rows:
    row['notes']='Direct HTTP unattempted under owner-reported sandbox restriction; status and body hash unmeasured. Codex selected-section browser review only; see source-review.md. Independent version and claim review pending.'
with queue.open('w',encoding='utf-8',newline='') as f:
    writer=csv.DictWriter(f,fieldnames=fields,lineterminator='\n'); writer.writeheader(); writer.writerows(rows)
freeze=read(HERE/'audit-freeze.json')
assert all(digest(HERE/n)==expected for n,expected in freeze['sha256'].items())
assert (HERE/'check_sources.py').read_text(encoding='utf-8')==(ROOT/'research/runs/wm-pol-017/check_sources.py').read_text(encoding='utf-8').replace('WM-POL-017','WM-COM-001')
report={'model_id':'WM-COM-001','valid':True,'critical_conflicts':0,'counts':validation['counts'],'review_state':'reviewable-draft','synthesis_sha256':sha,'package_files':{f.name:digest(f) for f in PACKAGE.iterdir()},'checks':['Repository schema and semantic validation','Frozen evidence hashes intact','Plan validated against repository adjudication schema','Publication digest, counts, structure and service rules match synthesis','Provider waiver and all holds visible in specification, manifest and bootstrap','Package ASCII punctuation','Source checker identical to example except model ID'],'direct_http_attempt_count':0,'http_200_count':0,'http_note':'No status measured; coordinator verification pending.'}
write(HERE/'local-package.validation.json',report)
(HERE/'HANDOFF.md').write_text('''# WM-COM-001 local publication handoff

Sequence 241 completed through local package generation only.
Validation: valid. Critical conflicts: 0.
Counts: 10 primary sources from 5 named organizations, 6 bundles, 12 layers,
12 findings, 36 questions, 12 artifacts and 6 proposed local functions.

Package: publications/wm-com-001-communications-service/.
Required spec.yaml, publication.json and AGENTS.md plus index.html were generated
by tools/publish_model_research.py. Review state is reviewable-draft, noncanonical.
See local-package.validation.json for package consistency and digest checks.

Claude and Grok were skipped with zero attempts under the owner override and
single-provider waiver. Codex performed source-grounded research followed by a
separate frozen no-tools self-audit. The local audit used the repository plan
schema and helpers; its external-provider CLI was not invoked.

Legacy F9 and the unreviewed supplement were reconciled into one persistent
service entity with externally mastered resource, party and infrastructure
references. All proposed neighbor bindings are optional candidates. Automatic
spectrum return, blanket public access and inherited conformance were rejected.

Holds: independent external review; source/version verification; adopting
jurisdiction and specialist profiles; executable schemas and conformance.
Direct HTTP requests were not attempted under the owner-reported sandbox block.
No response status or body hash was measured. The coordinator can run
research/runs/wm-com-001/check_sources.py outside the sandbox; it matches the
wm-pol-017 checker except for the model ID. HTTP success alone will not close
claim support or current-version review. Browser evidence and catalogue-only
limitations are documented in source-review.md and source-verification.csv.

Only this run and its publication folder were written. Shared state, log,
status, registry, supplements and other model folders are reserved for the
coordinator. No Git command, deployment or server action was run.
LOG-ROW.md contains the proposed shared-log row for coordinator integration.

Validation used the bundled Python interpreter with PYTHONDONTWRITEBYTECODE=1
and the same read-only jsonschema dependency copy used by wm-pol-017:
R:/02_PROJECTS/02_Meta_Models_Platforms/Ver.cy/current/archives/codex-sessions/enterprise-vercy-apple-google-openai-2026-09-21/work/pydeps.
No dependency installation or repository tool modification was needed.
''',encoding='utf-8')
(HERE/'LOG-ROW.md').write_text('| 2026-10-06 | WM-COM-001 local publication | complete | Sequence 241 Communications Service packaged at publications/wm-com-001-communications-service as a noncanonical reviewable draft. Validation valid; zero critical conflicts. 10 sources, 6 bundles, 12 layers, 12 findings, 36 questions, 12 artifacts and 6 proposed local functions. Codex source-grounded research and separate frozen no-tools self-audit completed; Claude and Grok skipped with zero attempts under the owner waiver. Legacy F9 reconciled to a persistent service entity with separately mastered spectrum, numbering, network and evidence dependencies. Direct HTTP unattempted under the stated sandbox restriction; coordinator checker prepared. Independent-review, source/version, adopting-profile and executable-conformance holds remain. Shared bookkeeping reserved for coordinator. |\n',encoding='utf-8')
print(json.dumps({'valid':True,'critical_conflicts':0,'counts':validation['counts'],'publication':str(PACKAGE)},indent=2))
