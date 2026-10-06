"""Verify this local package and write coordinator handoff; no shared writes."""
import csv
import hashlib
import json
import re
from datetime import datetime, timezone
from pathlib import Path
HERE=Path(__file__).resolve().parent
ROOT=HERE.parents[2]
PACKAGE=ROOT/'publications/wm-obj-005-medicinal-product'
def read(path): return json.loads(path.read_text(encoding='utf-8'))
def digest(path): return hashlib.sha256(path.read_bytes()).hexdigest()
page=PACKAGE/'index.html'
content=page.read_text(encoding='utf-8')
for old,new in [('\u00b7','-'),('\u2026','...'),('\u2190','&lt;-'),('\u2013','-'),('\u2014','-'),('\u2018',"'"),('\u2019',"'"),('\u201c','"'),('\u201d','"')]:
    content=content.replace(old,new)
page.write_text(content,encoding='utf-8')
agents=PACKAGE/'AGENTS.md'
text=agents.read_text(encoding='utf-8')
text+='\n## Local package assurance\n\nThis is a locally generated, noncanonical reviewable draft. Claude and Grok\nwere skipped under the owner-authorized single-provider waiver. The separate\nlocal Codex no-tools self-audit is not independent external review.\n\nIndependent review, source/version verification, jurisdiction and specialized\nprofiles, and executable conformance remain holds. Direct HTTP was not attempted\nunder the owner-reported sandbox restriction: zero statuses measured. The\ncoordinator can run research/runs/wm-obj-005/check_sources.py outside the sandbox.\nLocal generation does not establish remote availability. See spec.yaml for\nthe full holds.\n'
agents.write_text(text,encoding='utf-8')
queue=HERE/'source-verification.csv'
with queue.open(encoding='utf-8',newline='') as f:
    reader=csv.DictReader(f); fields=reader.fieldnames; rows=list(reader)
for row in rows:
    row['notes']='Official page retrieved through web tool; selected support reviewed locally by Codex, not independently. Direct HTTP not attempted; statuses unmeasured. See source-review.md. Current version, applicability and conformance remain open.'
with queue.open('w',encoding='utf-8',newline='') as f:
    writer=csv.DictWriter(f,fieldnames=fields,lineterminator='\n'); writer.writeheader(); writer.writerows(rows)
result=read(HERE/'synthesis.result.json')
validation=read(HERE/'synthesis.validation.json')
adjudication=read(HERE/'adjudication.json')
manifest=read(PACKAGE/'publication.json')
spec=json.loads((PACKAGE/'spec.yaml').read_text(encoding='utf-8').split('\n',1)[1])
sha=digest(HERE/'synthesis.result.json')
assert validation['valid'] and not adjudication['critical_conflicts']
assert manifest['synthesis_sha256']==spec['publication']['synthesisSha256']==sha
assert manifest['review_state']=='reviewable-draft' and not manifest['canonical_publishable']
assert manifest['providers']==['codex'] and set(manifest['waived_providers'])=={'claude','grok'}
assert manifest['statistics']==validation['counts']
for key,target in [('model','model'),('sources','sources'),('structure','structure'),('functions','functions'),('composition','composition'),('service_layers','serviceLayers'),('coverage','coverage')]:
    assert spec[target]==result[key],key
assert manifest['publication_holds']==spec['researchAdjudication']['publicationHolds']==adjudication['publication_holds']
for file in PACKAGE.iterdir():
    content=file.read_text(encoding='utf-8')
    assert content.isascii(),file
    assert not re.search('[\u2010-\u2015\u2018-\u201f\u00ab\u00bb]',content),file
checker=(ROOT/'research/runs/wm-pol-017/check_sources.py').read_text(encoding='utf-8').replace('WM-POL-017','WM-OBJ-005')
assert (HERE/'check_sources.py').read_text(encoding='utf-8')==checker
freeze=read(HERE/'audit-freeze.json')
for name,expected in freeze['sha256'].items(): assert digest(HERE/name)==expected,name
report=dict(model_id='WM-OBJ-005',sequence=329,checked_at=datetime.now(timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ'),valid=True,critical_conflicts=0,counts=validation['counts'],synthesis_sha256=sha,package_files={f.name:digest(f) for f in PACKAGE.iterdir()},checks=['Repository schema and semantic validation passed','Adjudication plan validated against repository PLAN_SCHEMA','Frozen audit evidence unchanged','Publication data and digest match synthesis','All source and provider holds visible in package','Generated package is ASCII with plain punctuation','Source checker matches completed example except model ID'],scope='Only this run and its publication folder were written. Shared integration remains coordinator-owned.')
(HERE/'local-package.validation.json').write_text(json.dumps(report,indent=2)+'\n',encoding='utf-8')
(HERE/'LOG-ROW.md').write_text('| 2026-10-07 | WM-OBJ-005 local publication | complete | Sequence 329 Medicinal Product written to publications/wm-obj-005-medicinal-product as a noncanonical reviewable draft. Codex source-grounded research, separate frozen no-tools self-audit, local adjudication and synthesis completed; validation valid, zero critical conflicts. 10 primary sources, 7 bundles, 14 layers, 14 findings, 42 questions, 14 artifacts and 6 proposed local functions. Claude and Grok skipped with zero attempts under the owner-authorized single-provider waiver. Legacy product/substance scope, authorization maximum, offer inheritance and pack-verification claims reconciled; substance, batch, pack and clinical masters remain external. Independent review, source/version, jurisdiction-profile and executable-conformance holds remain. Direct HTTP unattempted under the owner-reported sandbox restriction; zero statuses measured and coordinator checker prepared. Shared bookkeeping deferred to the coordinator. |\n',encoding='utf-8')
(HERE/'HANDOFF.md').write_text('''# WM-OBJ-005 local publication handoff

Exactly one model completed: WM-OBJ-005 Medicinal Product, queue sequence 329.
Package: publications/wm-obj-005-medicinal-product/.
Version: 0.1.0-reviewable-draft. Research assurance is noncanonical
reviewable-draft; the publication lifecycle flag does not assert deployment.

Validation is valid with zero critical conflicts: 10 primary sources, 7 bundles,
14 layers, 14 findings, 42 questions, 14 artifacts and 6 proposed local functions.
See local-package.validation.json for package, digest and frozen-evidence checks.

Claude and Grok were skipped with zero attempts under the existing waiver.
The separate local Codex no-tools self-audit used a frozen evidence pack and
the adjudication tool's plan schema/helpers; its external-provider CLI was not
invoked. See provider-attempts.json, no-tools-audit.md and adjudication.json.

Legacy M5 and the unreviewed supplement were read and reconciled, not edited or
admitted as authoritative evidence. This draft covers a human medicinal product
definition, with substance, batch, pack, clinical and decision masters external.
Specialized and veterinary profiles remain explicit gaps.

Independent review, source/version verification, jurisdiction and specialized
profiles, and executable conformance remain holds. Ten official pages were
retrieved through the web tool; review was limited to identified sections.
Direct HTTP was not attempted under the owner-reported sandbox restriction.
There are zero measured statuses, not measured failed requests. The coordinator
can run check_sources.py outside the sandbox. HTTP success alone does not close
claim, version or applicability review. The checker matches WM-POL-017 except
for the model ID. source-verification.csv retains open gates.

Only research/runs/wm-obj-005/ and this publication folder were written. Shared
state, log, status, registry and supplement files were not changed. LOG-ROW.md
contains the single row for coordinator integration. No Git command, deployment,
server operation or work on another model was performed. No blocking problem.

Python lacked jsonschema. Validation used the bundled interpreter with the same
read-only dependency directory as WM-POL-017 through PYTHONPATH:
R:/02_PROJECTS/02_Meta_Models_Platforms/Ver.cy/current/archives/codex-sessions/enterprise-vercy-apple-google-openai-2026-09-21/work/pydeps
PYTHONDONTWRITEBYTECODE=1 prevented imported repository tools from writing caches.
No dependency was installed and no repository tool was modified.
''',encoding='utf-8')
print(json.dumps(report,indent=2))
