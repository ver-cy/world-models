"""Verify and hand off only WM-POL-023 and its generated local package."""
import csv
import hashlib
import html
import json
import re
import sys
from datetime import datetime, timezone
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
PACKAGE = ROOT/'publications/wm-pol-023-enforcement-action'
sys.path.insert(0,str(ROOT/'tools'))
from validate_model_research import validate

def read(path):
    return json.loads(path.read_text(encoding='utf-8'))

def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()

def write(path,value):
    path.write_text(json.dumps(value,ensure_ascii=True,indent=2)+'\n',encoding='utf-8')

page = PACKAGE/'index.html'
content = page.read_text(encoding='utf-8')
for old,new in [('\u00b7','-'),('\u2026','...'),('\u2190','&lt;-'),('\u2013','-'),('\u2014','-'),('\u2018',"'"),('\u2019',"'"),('\u201c','"'),('\u201d','"')]:
    content = content.replace(old,new)
page.write_text(content,encoding='utf-8')

result = read(HERE/'synthesis.result.json')
adjudication = read(HERE/'adjudication.json')
validation = validate(result,'WM-POL-023')
manifest = read(PACKAGE/'publication.json')
spec = json.loads((PACKAGE/'spec.yaml').read_text(encoding='utf-8').split('\n',1)[1])
assert validation['valid'] and not adjudication['critical_conflicts']
assert read(HERE/'synthesis.validation.json') == validation
assert manifest['synthesis_sha256'] == spec['publication']['synthesisSha256'] == digest(HERE/'synthesis.result.json')
assert manifest['model_id'] == spec['model']['model_id'] == 'WM-POL-023'
assert manifest['review_state'] == 'reviewable-draft' and not manifest['canonical_publishable']
assert manifest['providers'] == ['codex'] and set(manifest['waived_providers']) == {'claude','grok'}
assert spec['structure'] == result['structure'] and spec['functions'] == result['functions']
assert spec['composition'] == result['composition'] and spec['serviceLayers'] == result['service_layers']
assert manifest['statistics'] == validation['counts']
assert spec['researchAdjudication']['publicationHolds'] == manifest['publication_holds'] == adjudication['publication_holds']
for hold in manifest['publication_holds']:
    assert html.escape(hold) in content
freeze = read(HERE/'audit-freeze.json')
for name,expected in freeze['sha256'].items():
    assert digest(HERE/name)==expected, name
audit = read(HERE/'adjudication-run.manifest.json')
assert audit['output_sha256']==digest(HERE/'synthesis-plan.json')
assert audit['audit_memo_sha256']==digest(HERE/'no-tools-audit.md')
assert not audit['independent_external_review'] and audit['tools_enabled']==[]
assert (HERE/'check_sources.py').read_text(encoding='utf-8')==(ROOT/'research/runs/wm-pol-017/check_sources.py').read_text(encoding='utf-8').replace('WM-POL-017','WM-POL-023')

agents = PACKAGE/'AGENTS.md'
agent_text = agents.read_text(encoding='utf-8')
if '## Local package assurance' not in agent_text:
    agent_text += '\n## Local package assurance\n\nThis is a locally generated, noncanonical reviewable draft. Package status\n`published` is a distribution lifecycle label, not evidence of remote availability.\nClaude and Grok were skipped under the owner waiver; Codex is the sole active\nprovider. The separate no-tools audit is a local self-audit.\n\n' + '\n'.join('- '+h for h in manifest['publication_holds']) + '\n'
    agents.write_text(agent_text,encoding='utf-8')

queue=HERE/'source-verification.csv'
with queue.open(encoding='utf-8',newline='') as handle:
    reader=csv.DictReader(handle)
    fields=reader.fieldnames
    rows=list(reader)
for row in rows:
    row['notes']='Direct HTTP unattempted under owner-reported sandbox restriction; no status measured. Codex selected claim review only, not independent verification. ' + ('Official indexed excerpts only; full legal text, current consolidation and translation pin unresolved.' if row['source_id'] in ['SRC-001','SRC-002'] else 'Browser-readable document; selected claims reviewed. Version/applicability verification remains open.')
with queue.open('w',encoding='utf-8',newline='') as handle:
    writer=csv.DictWriter(handle,fieldnames=fields,lineterminator='\n')
    writer.writeheader()
    writer.writerows(rows)

for file in PACKAGE.iterdir():
    value=file.read_text(encoding='utf-8')
    assert value.isascii(), file
    assert not re.search('[\u2010-\u2015\u2018-\u201f\u00ab\u00bb]',value),file
report=dict(model_id='WM-POL-023',sequence=354,checked_at=datetime.now(timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ'),valid=True,critical_conflicts=0,counts=validation['counts'],synthesis_sha256=digest(HERE/'synthesis.result.json'),package_files={file.name:digest(file) for file in PACKAGE.iterdir()},checks=['Repository schema and semantic validation','Frozen evidence and no-tools audit hashes','Model identity, counts and synthesis digest','Structure, functions, composition and services preserved','Noncanonical review state and all holds visible in manifest, spec, human page and bootstrap','Checker matches reference except model ID','ASCII punctuation in package'],http_attempt_count=0,http_status_measured=False,publication_scope='local package only')
write(HERE/'local-package.validation.json',report)

log='| 2026-10-07 | WM-POL-023 local publication | complete | Sequence 354 Enforcement Action packaged in publications/wm-pol-023-enforcement-action as a noncanonical reviewable draft. Codex source-grounded research, separate frozen no-tools self-audit, adjudication and synthesis completed; validation valid, zero critical conflicts. 8 sources, 6 bundles, 12 layers, 12 findings, 36 questions, 12 artifacts and 6 proposed local functions. Claude and Grok skipped with zero attempts under the owner-authorized single-provider waiver. Persistent action identity, qualified enforceability, scoped safeguards, separate service and review effects, partial outcomes and residual obligations preserve external masters. Six readable browser documents and two selected indexed legal sources; direct HTTP unattempted, statuses unmeasured, coordinator checker prepared. Independent-review, source/version, legal-profile and executable-conformance holds remain visible. Shared bookkeeping reserved for the coordinator; stopped after this model. |\n'
(HERE/'LOG-ROW.md').write_text(log,encoding='utf-8')
handoff='''# WM-POL-023 local publication handoff

Sequence 354 is complete through local package generation only.
Validation is valid with zero critical conflicts: 8 sources, 6 bundles,
12 layers, 12 findings, 36 questions, 12 artifacts and 6 proposed functions.
Package: `publications/wm-pol-023-enforcement-action/` with spec.yaml,
publication.json, AGENTS.md and the human index.html card.
Research assurance is reviewable-draft and noncanonical.

Claude and Grok were skipped with zero attempts under the owner override and
existing waiver. Codex performed source-grounded research and a separate frozen
no-tools self-audit. The repository adjudication helpers and PLAN_SCHEMA were
used locally; its external-provider CLI was not invoked. See audit-freeze.json,
no-tools-audit.md, synthesis-plan.json and adjudication-run.manifest.json.

Six source documents were browser-readable; two legal texts had selected
official indexed evidence only. No direct HTTP requests were attempted and no
response statuses were measured. The owner-reported sandbox restriction was
not converted into fabricated HTTP failures. The coordinator can run
`check_sources.py` outside the sandbox. It matches WM-POL-017 apart from model ID.
The checker overwrites source-http-checks.json: preserve the frozen original
before running and treat the new result as post-audit verification, not a change
to the audit's historical evidence. The complete frozen report is also embedded
in audit-evidence-pack.json. HTTP success alone will not resolve legal currency.

Independent external review, live source/version verification, qualified legal
profiles and executable conformance remain holds in every package surface.
The supplement remains unedited and was used only as a lead. Finality was not
accepted as a universal prerequisite. The empty registry legacy_alias means
there is no legacy successor reconciliation for this model.

No shared state, log, status, registry or supplement file was changed. The
coordinator owns integration and can use LOG-ROW.md. No git command, deployment,
server operation or remote publication was performed. Generated publication
URLs are targets, not claims that this package is currently served there.

Validation used the bundled interpreter with -B to prevent shared bytecode
writes, and the existing read-only dependency copy through PYTHONPATH:
`R:/02_PROJECTS/02_Meta_Models_Platforms/Ver.cy/current/archives/codex-sessions/enterprise-vercy-apple-google-openai-2026-09-21/work/pydeps`.
Interpreter:
`C:/Users/archi/.cache/codex-runtimes/codex-primary-runtime/dependencies/python/python.exe`.
No dependency was installed and no repository tool was edited.
See local-package.validation.json for package hashes and completed checks.
'''
(HERE/'HANDOFF.md').write_text(handoff,encoding='utf-8')
print(json.dumps(report,indent=2))
