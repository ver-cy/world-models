"""Verify only this local publication and write its coordinator handoff."""
import csv
import hashlib
import json
import re
from datetime import datetime, timezone
from pathlib import Path

HERE=Path(__file__).resolve().parent
ROOT=HERE.parents[2]
PACKAGE=ROOT/'publications/wm-blt-005-civil-works'
NOW=datetime.now(timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ')

def read(path):
    return json.loads(path.read_text(encoding='utf-8'))
def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()
def write(name,value):
    (HERE/name).write_text(json.dumps(value,ensure_ascii=True,indent=2)+'\n',encoding='utf-8')

# Normalize display punctuation only in the generated human-facing page.
page=PACKAGE/'index.html'
body=page.read_text(encoding='utf-8')
for old,new in [('\u00b7','-'),('\u2026','...'),('\u2190','&lt;-'),('\u2192','-&gt;'),('\u2013','-'),('\u2014','-'),('\u2018',"'"),('\u2019',"'"),('\u201c','"'),('\u201d','"')]:
    body=body.replace(old,new)
page.write_text(body,encoding='utf-8')
agents=PACKAGE/'AGENTS.md'
body=agents.read_text(encoding='utf-8')
if '## Local package assurance' not in body:
    body+='\n## Local package assurance\n\nThis is a locally generated, noncanonical reviewable draft. Codex is the sole\nactive provider; Claude and Grok were skipped under the owner-authorized waiver.\nThe separate local no-tools self-audit is not independent external review.\n\nIndependent review, source/version verification, jurisdiction and asset-class\nadoption profiles, and executable conformance remain holds. Direct HTTP was\nnot attempted under the owner-reported sandbox block; no response status was\nmeasured. Browser evidence and the coordinator checker are in the research run.\nThe publication lifecycle field describes this local distribution and does not\nestablish deployment or remote URL availability. Read all holds in spec.yaml.\n'
    agents.write_text(body,encoding='utf-8')

queue=HERE/'source-verification.csv'
with queue.open(encoding='utf-8',newline='') as f:
    reader=csv.DictReader(f); fields=reader.fieldnames; rows=list(reader)
for row in rows:
    row['notes']='Selected official browser sections reviewed by Codex only; see source-review.md. Direct HTTP not attempted under owner-reported sandbox block; no measured status. Coordinator checker prepared. Edition, licensing, claim applicability and independent verification remain open.'
with queue.open('w',encoding='utf-8',newline='') as f:
    writer=csv.DictWriter(f,fieldnames=fields,lineterminator='\n'); writer.writeheader(); writer.writerows(rows)

result=read(HERE/'synthesis.result.json')
validation=read(HERE/'synthesis.validation.json')
adjudication=read(HERE/'adjudication.json')
publication=read(PACKAGE/'publication.json')
spec=json.loads((PACKAGE/'spec.yaml').read_text(encoding='utf-8').split('\n',1)[1])
freeze=read(HERE/'audit-freeze.json')
for name,expected in freeze['sha256'].items():
    assert digest(HERE/name)==expected, name
assert validation['valid'] and not adjudication['critical_conflicts']
assert adjudication['input_sha256']['codex']==digest(HERE/'codex.result.json')
assert publication['synthesis_sha256']==spec['publication']['synthesisSha256']==digest(HERE/'synthesis.result.json')
assert publication['model_id']==spec['metaModel']['id']=='WM-BLT-005'
assert publication['review_state']=='reviewable-draft' and not publication['canonical_publishable']
assert publication['providers']==['codex'] and set(publication['waived_providers'])=={'claude','grok'}
assert publication['statistics']==validation['counts']
assert spec['structure']==result['structure'] and spec['serviceLayers']==result['service_layers']
assert spec['functions']==result['functions'] and spec['composition']==result['composition']
assert publication['publication_holds']==spec['researchAdjudication']['publicationHolds']
assert all(hold in (PACKAGE/'index.html').read_text(encoding='utf-8') for hold in publication['publication_holds'])
assert (HERE/'check_sources.py').read_text(encoding='utf-8')==(ROOT/'research/runs/wm-pol-017/check_sources.py').read_text(encoding='utf-8').replace('WM-POL-017','WM-BLT-005')
for path in list(PACKAGE.iterdir())+list(HERE.iterdir()):
    if not path.is_file():
        continue
    content=path.read_text(encoding='utf-8')
    assert not re.search('[\u2010-\u2015\u2018-\u201f\u00ab\u00bb]',content), path
    assert content.isascii(), path

report={'model_id':'WM-BLT-005','checked_at':NOW,'valid':True,'critical_conflicts':0,'counts':validation['counts'],'synthesis_sha256':digest(HERE/'synthesis.result.json'),'package_files':{p.name:digest(p) for p in PACKAGE.iterdir() if p.is_file()},'checks':['Research schema and semantic gates valid','Frozen evidence digests intact','Local no-tools plan validated with repository adjudication schema','Synthesis identity and input hashes match','Publication counts, hashes, structure, functions and service layers match synthesis','Noncanonical reviewable state, provider skips and all holds visible','English ASCII content and plain hyphen punctuation','Coordinator source checker identical to prior model except model ID'],'http_checks_attempted':False,'measured_response_count':0,'scope':'Only this run and publications/wm-blt-005-civil-works; no shared bookkeeping or remote action'}
write('local-package.validation.json',report)

(HERE/'LOG-ROW.md').write_text('| 2026-10-06 | WM-BLT-005 local publication | complete | Sequence 290 Civil Works written to publications/wm-blt-005-civil-works as a noncanonical reviewable draft. Codex source-grounded research, separate frozen no-tools self-audit, adjudication and synthesis completed; validation valid, zero critical conflicts. 7 primary sources, 6 bundles, 12 layers, 12 findings, 36 questions, 12 artifacts and 6 proposed local functions. Claude and Grok skipped with zero attempts under the owner-authorized single-provider waiver. Persistent civil asset identity, engineered ground and fabric, qualified observations, explicit service authority and external project/network masters reconcile the legacy U1 umbrella. Independent-review, source/version, adoption-profile and executable-conformance holds remain. Direct HTTP unattempted under the owner-reported sandbox block; no status measured, coordinator checker prepared. Shared bookkeeping deferred to the coordinator. |\n',encoding='utf-8')

(HERE/'HANDOFF.md').write_text('''# WM-BLT-005 local publication handoff

Exactly model WM-BLT-005, Civil Works, queue sequence 290 was processed.
Validation is valid with zero critical conflicts: 7 primary sources from four
organizations, 6 bundles, 12 layers, 12 findings, 36 questions, 12 artifacts and
6 proposed local functions. See local-package.validation.json.

Package: `publications/wm-blt-005-civil-works/`, version 0.1.0-reviewable.
Files: spec.yaml, publication.json, AGENTS.md and index.html.
Review state: reviewable-draft, noncanonical. The publication lifecycle field
describes local package generation, not remote availability.

Claude and Grok were skipped with zero attempts under the owner override and
existing provider waiver. Codex performed source-grounded research, a separate
no-tools assessment of frozen evidence, local adjudication, deterministic
synthesis and repository validation. No independent external review is claimed.

The legacy U1 specification and unreviewed supplement were read and reconciled.
The root is one enduring civil infrastructure asset, not construction execution.
Building/Structure overlap requires a same-master correspondence or a scoped
part reference. All new neighbor bindings are candidates; no relation-ledger
row referenced this model at the input freeze. See boundary-design.md and the
source and legacy input hashes.

Holds: independent review; live source/version and licensing verification;
jurisdiction and asset-class adoption profiles; nested schemas, migration
fixtures and executable conformance. The two independent-review entries in the
generated adjudication are the specific run hold and the repository's automatic
waiver hold. They do not represent two separate missing providers.

All seven official sources were available through browser text retrieval and
selected sections were reviewed. Direct HTTP was not attempted because the
owner reports it is blocked in the sandbox. No HTTP status was measured.
The coordinator can run `research/runs/wm-blt-005/check_sources.py` outside the
sandbox. It matches the prior model's checker apart from the model identifier.
It will replace source-http-checks.json; the audit pack preserves the original
unmeasured state. Do not reinterpret later HTTP success as independent semantic
verification or rewrite the frozen audit retroactively.

Only this run and its publication folder were written. Shared state, log,
status, registry, supplements and other model runs were not edited. No Git,
server, deployment or other remote write command was run. LOG-ROW.md contains
the single row for coordinator integration. No other model was started.

Validation used the bundled Python interpreter with PYTHONDONTWRITEBYTECODE=1
and the same read-only jsonschema dependency directory used by WM-POL-017:
`R:/02_PROJECTS/02_Meta_Models_Platforms/Ver.cy/current/archives/codex-sessions/enterprise-vercy-apple-google-openai-2026-09-21/work/pydeps`.
No dependency was installed and no repository tool was modified.
''',encoding='utf-8')
print(json.dumps({'valid':True,'critical_conflicts':0,'counts':validation['counts'],'publication':str(PACKAGE),'review_state':publication['review_state']},indent=2))
