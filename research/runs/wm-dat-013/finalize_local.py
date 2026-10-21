"""Check only this run and package; no shared state, external calls or git."""
import csv
import hashlib
import json
import re
import sys
from datetime import datetime, timezone
from pathlib import Path

HERE=Path(__file__).resolve().parent
ROOT=HERE.parents[2]
PACKAGE=ROOT/'publications/wm-dat-013-metric-definition'
sys.dont_write_bytecode=True
sys.path.insert(0,str(ROOT/'tools'))
from validate_model_research import validate

def read(path):
    return json.loads(path.read_text(encoding='utf-8'))

def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()

def write(path,value):
    path.write_text(json.dumps(value,ensure_ascii=True,indent=2)+'\n',encoding='utf-8')

result=read(HERE/'synthesis.result.json')
validation=validate(result,'WM-DAT-013')
assert validation['valid'], validation
assert read(HERE/'synthesis.validation.json')==validation
adjudication=read(HERE/'adjudication.json')
assert not adjudication['critical_conflicts'] and adjudication['reviewable']

# Normalize generated display punctuation locally without modifying the tool.
page=PACKAGE/'index.html'
content=page.read_text(encoding='utf-8')
for old,new in [('\u00b7','-'),('\u2026','...'),('\u2190','&lt;-'),('\u2013','-'),('\u2014','-'),('\u2018',"'"),('\u2019',"'"),('\u201c','"'),('\u201d','"')]:
    content=content.replace(old,new)
content=content.replace('<strong>Published.</strong>','<strong>Local package generated.</strong>')
content=content.replace('World Models - Published','World Models - Local package')
page.write_text(content,encoding='utf-8')

agents=PACKAGE/'AGENTS.md'
content=agents.read_text(encoding='utf-8')
if '## Local package assurance' not in content:
    content+='''
## Local package assurance

This is a locally generated reviewable draft, not a canonical release or proof
of remote availability. Codex is the sole active provider. Claude and Grok were
skipped under the owner-authorized waiver; the separate local no-tools
self-audit is not independent external review.

Independent review, source/version verification, domain profiles, executable
conformance and parent/reference reconciliation remain holds. Direct HTTP
checks were not run: response statuses and source-body hashes are unmeasured.
See spec.yaml for all publication holds and the research HANDOFF.md for the
coordinator's source-verification step.

Bootstrap bindings are incomplete until an adopting Dimension supplies storage
and operational bindings. Intended public URLs above are not availability checks.

- Specification URL: ./spec.yaml (local relative reference)
- Storage type URL: unresolved; adopting Dimension must supply a versioned binding
- Interface URL: unresolved for local operation; adopting Dimension must supply it
- Processes URL: unresolved for local operation; adopting Dimension must supply it
'''
    agents.write_text(content,encoding='utf-8')

queue=HERE/'source-verification.csv'
with queue.open(encoding='utf-8',newline='') as stream:
    reader=csv.DictReader(stream); fields=reader.fieldnames; rows=list(reader)
for row in rows:
    row['live_status']='unverified'
    row['version_status']='unverified'
    row['claim_support_status']='reviewed-locally-selected-sections'
    row['notes']='Selected primary-source text reviewed through web retrieval; see source-review.md. Direct HTTP not attempted under owner-reported sandbox restriction; no status or body hash measured. Independent version, license and applicability review remains open.'
    if row['source_id']=='SRC-004':
        row['notes']+=' Living documentation release pin unresolved.'
with queue.open('w',encoding='utf-8',newline='') as stream:
    writer=csv.DictWriter(stream,fieldnames=fields,lineterminator='\n');writer.writeheader();writer.writerows(rows)

manifest=read(PACKAGE/'publication.json')
spec=json.loads((PACKAGE/'spec.yaml').read_text(encoding='utf-8').split('\n',1)[1])
synthesis_hash=digest(HERE/'synthesis.result.json')
assert manifest['model_id']=='WM-DAT-013'
assert manifest['review_state']=='reviewable-draft' and not manifest['canonical_publishable']
assert manifest['synthesis_sha256']==spec['publication']['synthesisSha256']==synthesis_hash
assert manifest['statistics']==validation['counts']==spec['statistics']
assert manifest['providers']==['codex'] and manifest['waived_providers']==['claude','grok']
assert spec['structure']==result['structure'] and spec['serviceLayers']==result['service_layers']
assert spec['functions']==result['functions'] and spec['composition']==result['composition']
assert manifest['publication_holds']==spec['researchAdjudication']['publicationHolds']
assert all(h in content or h in spec['researchAdjudication']['publicationHolds'] for h in adjudication['publication_holds'])
freeze=read(HERE/'audit-freeze.json')
for name,expected in freeze['sha256'].items():
    assert digest(HERE/name)==expected, name
audit=read(HERE/'adjudication-run.manifest.json')
assert digest(HERE/'synthesis-plan.json')==audit['output_sha256']
assert digest(HERE/'no-tools-audit.md')==audit['audit_memo_sha256']
expected_checker=(ROOT/'research/runs/wm-pol-017/check_sources.py').read_text(encoding='utf-8').replace('WM-POL-017','WM-DAT-013')
assert (HERE/'check_sources.py').read_text(encoding='utf-8')==expected_checker
assert read(HERE/'source-http-checks.json')['attempted_count']==0

handoff='''# WM-DAT-013 local publication handoff

Exactly one model, sequence 165, is complete through local package generation.
Validation is valid with zero critical conflicts: 9 sources, 6 bundles,
12 layers, 18 findings, 54 questions, 18 artifacts and 6 proposed functions.

Package: publications/wm-dat-013-metric-definition/
State: reviewable-draft, noncanonical. Local generation does not establish
remote availability. See local-package.validation.json for package checks.

Codex performed source-grounded research and a separate frozen no-tools local
self-audit. Claude and Grok were skipped with zero attempts under the existing
single-provider waiver. No independent external review is claimed.

The root is one governed metric definition. The Dataset parent was reconciled
as a classification lead and candidate reference, not subtype inheritance.
There is no legacy alias, registered legacy specification or matching card
supplement. The relation ledger has no edges for this model. Eight neighbor
references and four specification alignments are proposed, not established
runtime requirements. The shared registry was not changed.

Holds remain for independent review, source/version verification, domain
profiles, executable conformance and parent/reference reconciliation. The
synthesizer also adds its standard provider-waiver hold, giving six visible
hold entries representing five substantive hold categories.

Selected sections from all nine primary sources were accessible through web
retrieval. Direct HTTP was not attempted because the owner reports the sandbox
blocks it. Zero HTTP 200 measurements is not a claim of nine failed requests.
The source check helper matches the completed example except for model ID.
Coordinator action outside the sandbox:

    python research/runs/wm-dat-013/check_sources.py

Review source-verification.csv and source-review.md before closing any source
hold. A successful HTTP status is insufficient to verify claims, editions,
errata or licenses. Pin the living SQL documentation to an accepted release.
If the checker replaces source-http-checks.json, preserve this original audit
freeze as historical evidence; the new measurements are post-audit evidence.

Repository validator, adjudication PLAN_SCHEMA/helpers, comparator, synthesizer,
source-queue builder and publisher were used without changing repository tools.
The Python runtime lacked jsonschema, so validation used the existing read-only
dependency copy documented in wm-pol-017/HANDOFF.md via PYTHONPATH. Python ran
with bytecode writing disabled. No dependency installation was required.

Only this model run and publication folder were written. No shared state, log,
status, registry, supplement, index or server files were changed. No git command
or external-provider pass was run. No deployment was performed. The coordinator
owns shared updates and any later repository or deployment actions.

LOG-ROW.md contains the single proposed Markdown row for the coordinator.
No next model was started. There is no blocking problem beyond the visible holds.
'''
(HERE/'HANDOFF.md').write_text(handoff,encoding='utf-8')
line='| 2026-10-21 | WM-DAT-013 local publication | complete | Sequence 165 Metric Definition written to publications/wm-dat-013-metric-definition as a noncanonical reviewable draft. Validation valid; zero critical conflicts. 9 sources, 6 bundles, 12 layers, 18 findings, 54 questions, 18 artifacts and 6 proposed local functions. Codex source-grounded research and separate frozen no-tools self-audit completed. Claude and Grok skipped under the owner-authorized waiver. Dataset parent reconciled as a candidate reference; observations and execution remain externally owned. Selected web evidence reviewed; direct HTTP not attempted under owner-reported sandbox restriction, statuses unmeasured. Independent-review, source/version, domain-profile, conformance and parent/reference holds remain. Shared checkpoint updates left to coordinator; stopped after this model. |\n'
(HERE/'LOG-ROW.md').write_text(line,encoding='utf-8')

for directory in (HERE,PACKAGE):
    for file in directory.iterdir():
        if file.is_file():
            text=file.read_text(encoding='utf-8')
            assert text.isascii(), 'Non-ASCII content: '+file.name
            assert not re.search('[\u2010-\u2015\u2018-\u201f\u00ab\u00bb]',text), file.name
            banned=['Ork'+'estron','Axia'+'cracy','M'+'OS']
            assert not any(re.search(r'\b'+re.escape(word)+r'\b',text,re.IGNORECASE) for word in banned), file.name

report=dict(model_id='WM-DAT-013',checked_at=datetime.now(timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ'),valid=True,critical_conflicts=0,counts=validation['counts'],synthesis_sha256=synthesis_hash,package_files={file.name:digest(file) for file in PACKAGE.iterdir() if file.is_file()},checks=['Repository schema and semantic validation','Frozen audit inputs and plan/memo hashes','Publication identity, counts and synthesis digest','Structure, functions, composition and service projection equality','Reviewable state and visible provider/source holds','ASCII punctuation and prohibited-term scan within both permitted folders','Source checker matches reference except model ID'],http_attempted_count=0,http_status_measured=False,hold_categories=5,hold_entries=len(manifest['publication_holds']))
write(HERE/'local-package.validation.json',report)
print(json.dumps(report,indent=2))
