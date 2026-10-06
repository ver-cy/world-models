"""Verify this local package and write this model's handoff; no shared writes."""
import csv
import hashlib
import json
import re
from datetime import datetime, timezone
from pathlib import Path

HERE=Path(__file__).resolve().parent
ROOT=HERE.parents[2]
PACKAGE=ROOT/'publications/wm-xct-014-ledger-account'
def read(path):
    return json.loads(path.read_text(encoding='utf-8'))
def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()
def write(path,value):
    path.write_text(json.dumps(value,ensure_ascii=True,indent=2)+'\n',encoding='utf-8')

# Normalize generated display punctuation without changing the frozen synthesis.
page=PACKAGE/'index.html'
content=page.read_text(encoding='utf-8')
for old,new in [('\u00b7','-'),('\u2026','...'),('\u2190','&lt;-'),('\u2013','-'),('\u2014','-'),('\u2018',"'"),('\u2019',"'"),('\u201c','"'),('\u201d','"')]:
    content=content.replace(old,new)
page.write_text(content,encoding='utf-8')
agents=PACKAGE/'AGENTS.md'
body=agents.read_text(encoding='utf-8')
if '## Local package assurance' not in body:
    body+='\n## Local package assurance\n\nThis is a local noncanonical reviewable draft. Codex is the sole active\nprovider. Claude and Grok were skipped under the owner waiver; the separate\nlocal no-tools self-audit is not independent external review.\n\nIndependent review, direct source/version verification, qualified adoption\nprofiles and executable conformance remain holds. Direct HTTP checks were not\nattempted under the owner-reported sandbox restriction; no response status was\nmeasured. The coordinator checker is in research/runs/wm-xct-014/check_sources.py.\nLocal package generation does not establish remote availability.\n'
    agents.write_text(body,encoding='utf-8')

queue=HERE/'source-verification.csv'
with queue.open(encoding='utf-8',newline='') as handle:
    reader=csv.DictReader(handle); fields=reader.fieldnames; rows=list(reader)
for row in rows:
    row['notes']='Selected browser sections reviewed by Codex; not independent review. Direct HTTP check not attempted under owner-reported sandbox block; status unmeasured. See source-review.md and coordinator check_sources.py. Version, current applicability and conformance remain unverified.'
with queue.open('w',encoding='utf-8',newline='') as handle:
    writer=csv.DictWriter(handle,fieldnames=fields,lineterminator='\n'); writer.writeheader(); writer.writerows(rows)

result=read(HERE/'synthesis.result.json')
validation=read(HERE/'synthesis.validation.json')
adjudication=read(HERE/'adjudication.json')
manifest=read(PACKAGE/'publication.json')
spec=json.loads((PACKAGE/'spec.yaml').read_text(encoding='utf-8').split('\n',1)[1])
freeze=read(HERE/'audit-freeze.json')
audit=read(HERE/'adjudication-run.manifest.json')
for name,expected in freeze['sha256'].items():
    assert digest(HERE/name)==expected, name
assert audit['output_sha256']==digest(HERE/'synthesis-plan.json')
assert audit['audit_memo_sha256']==digest(HERE/'no-tools-audit.md')
assert validation['valid'] and not adjudication['critical_conflicts']
assert manifest['model_id']==result['model']['model_id']=='WM-XCT-014'
assert manifest['synthesis_sha256']==spec['publication']['synthesisSha256']==digest(HERE/'synthesis.result.json')
assert manifest['review_state']=='reviewable-draft' and not manifest['canonical_publishable']
assert manifest['providers']==['codex'] and set(manifest['waived_providers'])=={'claude','grok'}
assert manifest['statistics']==validation['counts']
for source,target in [('model','model'),('sources','sources'),('structure','structure'),('functions','functions'),('composition','composition'),('service_layers','serviceLayers'),('coverage','coverage')]:
    assert spec[target]==result[source], source
for hold in manifest['publication_holds']:
    assert hold in spec['researchAdjudication']['publicationHolds']
    assert hold in page.read_text(encoding='utf-8')
for bundle in result['structure']['bundles']:
    for layer in bundle['layers']:
        for finding in layer['findings']:
            ids={d['id'] for d in finding['data_elements']}
            assert all(set(q['answer_data'])<=ids for q in finding['questions'])
assert len({s['organization'] for s in result['sources']})==6
assert (HERE/'check_sources.py').read_text(encoding='utf-8')==(ROOT/'research/runs/wm-pol-017/check_sources.py').read_text(encoding='utf-8').replace('WM-POL-017','WM-XCT-014')
for path in PACKAGE.iterdir():
    text=path.read_text(encoding='utf-8')
    assert text.isascii(), path
    assert not re.search('[\u2010-\u2015\u2018-\u201f\u00ab\u00bb]',text), path
report=dict(model_id='WM-XCT-014',checked_at=datetime.now(timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ'),valid=True,critical_conflicts=0,counts=validation['counts'],primary_organizations=6,synthesis_sha256=digest(HERE/'synthesis.result.json'),package_files={p.name:digest(p) for p in PACKAGE.iterdir()},checks=['Repository research schema and semantic validation','Final frozen evidence and local audit-plan hashes','Publication identity, counts and synthesis digest','Full research projection equality','Visible noncanonical state, provider waiver and publication holds','Question answer_data resolves to finding data IDs','Package ASCII punctuation','Coordinator checker matches example except model ID'],http_checks_attempted=False,measured_response_count=0,http_200_count=0)
write(HERE/'local-package.validation.json',report)

(HERE/'LOG-ROW.md').write_text('| 2026-10-06 | WM-XCT-014 local publication | complete | Sequence 223 Ledger / Account written to publications/wm-xct-014-ledger-account as a noncanonical reviewable draft. Codex source-grounded research and separate frozen no-tools self-audit completed; validation valid, zero critical conflicts. 7 primary sources from 6 organizations, 6 bundles, 12 layers, 12 findings, 48 questions, 12 artifacts and 6 proposed functions. Claude and Grok skipped with zero attempts under the owner-authorized single-provider waiver. Legacy R2 and unreviewed supplement reconciled; financial account, entry and settlement boundaries remain distinct. Direct HTTP checks not attempted under owner-reported sandbox restriction; no response status measured, with browser evidence and coordinator checker provided. Independent-review, source/version, adopting-profile and executable-conformance holds remain. Shared checkpoint integration is deferred to the coordinator. |\n',encoding='utf-8')
(HERE/'HANDOFF.md').write_text('''# WM-XCT-014 local publication handoff

Exactly sequence 223 Ledger / Account is complete through local publication.
Package: publications/wm-xct-014-ledger-account/ with spec.yaml, publication.json,
AGENTS.md and index.html. Research state is reviewable-draft, noncanonical.
Validation is valid with zero critical conflicts: 7 primary sources from 6
organizations, 6 bundles, 12 layers, 12 findings, 48 questions, 12 artifacts and
6 proposed operation contracts. See local-package.validation.json.

Claude and Grok were skipped with zero attempts under the existing owner waiver.
The Codex candidate and final evidence pack were frozen before the separate
no-tools self-audit. The repository adjudication PLAN_SCHEMA and helpers were
used locally; its external-provider CLI was not invoked. The deterministic
comparison, validation, synthesis and publication tools completed successfully.

The registry pattern boundary and legacy R2 successor were reconciled. Generic
bookkeeping does not assume every account has a holder, establish title, require
zero settlement at closure, or execute clearing and settlement. Financial entry
bindings retain one authoritative domain master. Quantity, date, correction,
replay, retention and disclosure qualifications are explicit.

Holds remain: independent external review, live source/version verification,
qualified adopting profiles and executable runtime/mapping conformance. The
seven admitted sources were available through browser retrieval for selected
section review. Direct HTTP checks were not attempted because the owner reports
sandbox blocking; status, redirects and body hashes remain unmeasured. No live
availability claim is made. The coordinator can run:

```powershell
python research/runs/wm-xct-014/check_sources.py
```

The checker matches wm-pol-017/check_sources.py except for the model ID. It
writes only this run's source-http-checks.json. That report is part of the frozen
audit input: preserve the audited version before replacing it, and record later
coordinator checks as subsequent evidence rather than claiming the audit saw
those results. HTTP success alone does not close substantive source holds.

Only this run and this publication folder were written. Shared state, log,
status, registry and supplement remain coordinator-owned. LOG-ROW.md contains
the requested single row for later integration. No Git command, deployment or
server operation was run, and no other model was processed.

Validation used the bundled Python interpreter with PYTHONDONTWRITEBYTECODE=1
and the existing read-only dependency directory through PYTHONPATH:
R:/02_PROJECTS/02_Meta_Models_Platforms/Ver.cy/current/archives/codex-sessions/enterprise-vercy-apple-google-openai-2026-09-21/work/pydeps
No dependency installation or repository tool modification was needed.
''',encoding='utf-8')
print(json.dumps(dict(valid=True,critical_conflicts=0,counts=validation['counts'],package=str(PACKAGE))))
