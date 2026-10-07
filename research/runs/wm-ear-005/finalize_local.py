"""Finalize and verify only the WM-EAR-005 run and local publication package."""
import csv
import hashlib
import json
import re
import sys
from datetime import datetime, timezone
from pathlib import Path

HERE=Path(__file__).resolve().parent
ROOT=HERE.parents[2]
PACKAGE=ROOT/'publications/wm-ear-005-natural-hazard'
sys.path.insert(0,str(ROOT/'tools'))
from validate_model_research import validate

def read(path):
    return json.loads(path.read_text(encoding='utf-8'))
def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()
def write(path,value):
    path.write_text(json.dumps(value,ensure_ascii=True,indent=2)+'\n',encoding='utf-8')

result=read(HERE/'synthesis.result.json')
validation=validate(result,'WM-EAR-005')
assert validation['valid'],validation
write(HERE/'synthesis.validation.json',validation)
adjudication=read(HERE/'adjudication.json')
assert not adjudication['critical_conflicts'] and adjudication['reviewable']
manifest=read(PACKAGE/'publication.json')
spec=json.loads((PACKAGE/'spec.yaml').read_text(encoding='utf-8').split('\n',1)[1])
assert manifest['synthesis_sha256']==spec['publication']['synthesisSha256']==digest(HERE/'synthesis.result.json')
assert manifest['review_state']=='reviewable-draft' and not manifest['canonical_publishable']
assert spec['structure']==result['structure'] and spec['serviceLayers']==result['service_layers']
assert manifest['statistics']==validation['counts']
assert manifest['providers']==['codex'] and set(manifest['waived_providers'])=={'claude','grok'}
assert all(h in spec['researchAdjudication']['publicationHolds'] for h in manifest['publication_holds'])
freeze=read(HERE/'audit-freeze.json')
for name,sha in freeze['sha256'].items():
    assert digest(HERE/name)==sha,name
audit=read(HERE/'adjudication-run.manifest.json')
assert audit['output_sha256']==digest(HERE/'synthesis-plan.json')
assert audit['audit_memo_sha256']==digest(HERE/'no-tools-audit.md')
context=read(HERE/'input-context.json')
for key in ['legacy','supplement']:
    assert digest(ROOT/context[key]['path'])==context[key]['sha256']
assert (HERE/'check_sources.py').read_text(encoding='utf-8')==(ROOT/'research/runs/wm-pol-017/check_sources.py').read_text(encoding='utf-8').replace('WM-POL-017','WM-EAR-005')

page=PACKAGE/'index.html'
text=page.read_text(encoding='utf-8')
for old,new in [('\u00b7','-'),('\u2026','...'),('\u2190','&lt;-'),('\u2013','-'),('\u2014','-'),('\u2018',"'"),('\u2019',"'"),('\u201c','"'),('\u201d','"')]:
    text=text.replace(old,new)
text=text.replace('<strong>Published.</strong>','<strong>Local publication package.</strong> Remote availability has not been verified.')
page.write_text(text,encoding='utf-8')
agents=PACKAGE/'AGENTS.md'
text=agents.read_text(encoding='utf-8')
if '## Local package assurance' not in text:
    text+='\n## Local package assurance\n\nThis is a locally generated, noncanonical reviewable draft. Codex is the sole\nactive provider. Claude and Grok were skipped with zero attempts under the owner\nwaiver. The separate local no-tools self-audit is not independent external\nreview. Remote availability is not established by package generation.\n\nIndependent-review, source/version, hazard and regional applicability, and\nexecutable-conformance holds remain. Direct HTTP checks were not attempted under\nthe owner-reported sandbox restriction; no response status was measured. Nine\nsources supplied substantive browser pages or selected sections; one supplied\nonly an indexed official abstract. Preserve all publication holds from spec.yaml.\n'
agents.write_text(text,encoding='utf-8')
for f in PACKAGE.iterdir():
    if f.is_file():
        content=f.read_text(encoding='utf-8')
        assert content.isascii(),f
        assert not re.search('[\u2010-\u2015\u2018-\u201f\u00ab\u00bb]',content),f
for b in result['structure']['bundles']:
    for layer in b['layers']:
        for finding in layer['findings']:
            assert finding['id'] in page.read_text(encoding='utf-8')

queue=HERE/'source-verification.csv'
with queue.open(encoding='utf-8',newline='') as handle:
    reader=csv.DictReader(handle); fields=reader.fieldnames; rows=list(reader)
for row in rows:
    row['notes']='Direct HTTP not attempted under owner-reported sandbox restriction; no status measured. Local Codex claim review only, not independent verification. '+('Indexed official abstract only; browser 403. Full source remains unverified.' if row['source_id']=='SRC-005' else 'Substantive browser page or selected sections reviewed; see source-review.md for exact scope. Full version and applicability checks remain open.')
with queue.open('w',encoding='utf-8',newline='') as handle:
    writer=csv.DictWriter(handle,fieldnames=fields,lineterminator='\n');writer.writeheader();writer.writerows(rows)
report=dict(model_id='WM-EAR-005',sequence=378,checked_at=datetime.now(timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ'),valid=True,critical_conflicts=0,counts=validation['counts'],synthesis_sha256=digest(HERE/'synthesis.result.json'),package_files={f.name:digest(f) for f in PACKAGE.iterdir() if f.is_file()},checks=['Repository schema and semantic gate','Frozen evidence and audit plan integrity','Package identity, provider waiver, counts and synthesis digest','Projected hierarchy and service rules equal synthesis','Publication holds in manifest and specification','Plain ASCII package punctuation','Checker matches completed example except model ID','Legacy and supplement hashes unchanged'],http_attempt_count=0,http_status_measured=False,review_state='reviewable-draft',canonical=False)
write(HERE/'local-package.validation.json',report)
(HERE/'HANDOFF.md').write_text('''# WM-EAR-005 local publication handoff

Sequence 378 only is complete through local package generation. Validation is
valid with zero critical conflicts: 10 sources, 6 bundles, 12 layers,
12 findings, 48 questions, 12 artifacts and 6 proposed local functions.

Package: `publications/wm-ear-005-natural-hazard/`, version `0.3.0-draft`.
Files: `spec.yaml`, `publication.json`, `AGENTS.md` and `index.html`.
Review state: `reviewable-draft`, noncanonical. Publication lifecycle metadata
describes the generated distribution, not a deployment or verified live URL.
See `local-package.validation.json` for package hashes and checks.

Codex performed source-grounded research followed by a separate frozen no-tools
self-audit. The repository adjudication helpers and PLAN_SCHEMA were used
locally; the external-provider adjudication CLI was not invoked. Claude and
Grok were skipped with zero attempts under the explicit owner override and
existing waiver. No independent provider agreement is claimed.

The root is a proposed bounded hazard-context aggregate. Hazard definitions,
assessments, occurrences, exposed subjects, losses and warnings retain distinct
identities. The legacy P9 specification and unreviewed supplement were read,
hashed and reconciled in source-review.md, without modifying either. There are
no matching relation-ledger rows; all local sibling bindings remain candidates.

Holds: independent external review; source/version verification; scientific,
hazard-specific and regional applicability; executable schemas and conformance.
Nine sources supplied substantive browser pages or selected sections; SRC-005
supplied only an indexed official abstract after browser retrieval returned 403.
Direct sandbox HTTP was not attempted under the owner-reported block. There
were zero direct attempts and no measured response status. The coordinator can
run `check_sources.py` outside the sandbox; it matches the WM-POL-017 checker
except for the model identifier. HTTP success alone will not close claim holds.

Repository validation, waiver-aware comparison, synthesis, source queue and
publication tools completed successfully. Python used:
`C:/Users/archi/.cache/codex-runtimes/codex-primary-runtime/dependencies/python/python.exe`.
The existing jsonschema dependency was read via PYTHONPATH:
`R:/02_PROJECTS/02_Meta_Models_Platforms/Ver.cy/current/archives/codex-sessions/enterprise-vercy-apple-google-openai-2026-09-21/work/pydeps`.
Bytecode writes were disabled. No dependency was installed or tool modified.

Only this research run and publication directory were written. Shared state,
log, status, registry and supplements were not edited. No Git command, server
operation or deployment was attempted. `LOG-ROW.md` is ready for coordinator
bookkeeping. No other model was researched. No blocking problem remains for
this local reviewable-draft handoff.
''',encoding='utf-8')
(HERE/'LOG-ROW.md').write_text('| 2026-10-07 | WM-EAR-005 local publication | complete | Sequence 378 Natural Hazard packaged in publications/wm-ear-005-natural-hazard as a noncanonical reviewable draft. Codex source-grounded research, separate frozen no-tools self-audit, local adjudication and synthesis completed; validation valid, zero critical conflicts. 10 sources, 6 bundles, 12 layers, 12 findings, 48 questions, 12 artifacts and 6 proposed local functions. Claude and Grok skipped with zero attempts under the owner-authorized single-provider waiver. Hazard-context aggregate separates characterization, occurrence, exposure, impact and warning evidence; slow onset, uncertain attribution, nonadditive losses and expiry versus cancellation are explicit. Legacy and unreviewed supplement reconciled. Nine substantive browser sources and one indexed official abstract; direct HTTP unattempted under owner-reported sandbox block, no response status measured, coordinator checker supplied. Independent-review, source/version, applicability-profile and executable-conformance holds remain. Shared bookkeeping reserved for the coordinator; stopped after this model. |\n',encoding='utf-8')
print(json.dumps(report,indent=2))
