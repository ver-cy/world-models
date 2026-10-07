"""Normalize and verify this local package only; no shared bookkeeping."""
import csv
import hashlib
import json
import re
from datetime import datetime, timezone
from pathlib import Path

HERE=Path(__file__).resolve().parent
ROOT=HERE.parents[2]
PACKAGE=ROOT/'publications/wm-per-015-reputation-trust-assessment'
NOW=datetime.now(timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ')

def read(path):
    return json.loads(path.read_text(encoding='utf-8'))

def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()

def write(name,value):
    (HERE/name).write_text(json.dumps(value,ensure_ascii=True,indent=2)+'\n',encoding='utf-8')

page=PACKAGE/'index.html'
text=page.read_text(encoding='utf-8')
for old,new in [('\u00b7','-'),('\u2026','...'),('\u2190','&lt;-'),('\u2013','-'),('\u2014','-'),('\u2018',"'"),('\u2019',"'"),('\u201c','"'),('\u201d','"')]:
    text=text.replace(old,new)
page.write_text(text,encoding='utf-8')
agents=PACKAGE/'AGENTS.md'
text=agents.read_text(encoding='utf-8')
if '## Local package assurance' not in text:
    text+='\n## Local package assurance\n\nThis is a locally generated, noncanonical reviewable draft. Codex is the sole\nactive provider; Claude and Grok were skipped with zero attempts under the\nowner-authorized waiver. The separate local no-tools self-audit is not\nindependent external review. Local generation does not establish remote\navailability.\n\nIndependent review, source/version verification, legal and sector applicability,\nand executable conformance remain holds. Direct HTTP has zero attempts and no\nmeasured statuses. The coordinator must run the run-folder check_sources.py\noutside the sandbox. Selected EU indexed excerpts and the ISO public abstract\nare not full normative-text review. Read all holds in spec.yaml.\n\nHistory preservation means lawful provenance continuity, not perpetual storage\nof personal payloads. Apply the specification retention and restriction rules\nto payloads and copies. Subject identity stewardship, assessment custody, issuer\nmandate and downstream decision responsibility remain distinct.\n'
    agents.write_text(text,encoding='utf-8')

result=read(HERE/'synthesis.result.json')
validation=read(HERE/'synthesis.validation.json')
adjudication=read(HERE/'adjudication.json')
manifest=read(PACKAGE/'publication.json')
spec=json.loads((PACKAGE/'spec.yaml').read_text(encoding='utf-8').split('\n',1)[1])
freeze=read(HERE/'audit-freeze.json')
for name,expected in freeze['sha256'].items():
    assert digest(HERE/name)==expected, name
audit=read(HERE/'adjudication-run.manifest.json')
assert audit['output_sha256']==digest(HERE/'synthesis-plan.json')
assert audit['audit_memo_sha256']==digest(HERE/'no-tools-audit.md')
assert validation['valid'] and not adjudication['critical_conflicts']
assert manifest['model_id']==spec['metaModel']['id']=='WM-PER-015'
assert manifest['synthesis_sha256']==spec['publication']['synthesisSha256']==digest(HERE/'synthesis.result.json')
assert manifest['review_state']=='reviewable-draft' and not manifest['canonical_publishable']
assert manifest['statistics']==validation['counts']
assert spec['structure']==result['structure'] and spec['serviceLayers']==result['service_layers']
assert spec['researchAdjudication']['publicationHolds']==manifest['publication_holds']
assert manifest['providers']==['codex'] and set(manifest['waived_providers'])=={'claude','grok'}
assert (HERE/'check_sources.py').read_text(encoding='utf-8')==(ROOT/'research/runs/wm-pol-017/check_sources.py').read_text(encoding='utf-8').replace('WM-POL-017','WM-PER-015')
for folder in (HERE,PACKAGE):
    for path in folder.iterdir():
        if path.is_file():
            content=path.read_text(encoding='utf-8')
            assert content.isascii(),path
            assert not re.search('[\u2010-\u2015\u2018-\u201f\u00ab\u00bb]',content),path
            excluded=['Orke'+'stron','Axia'+'cracy','M'+'OS']
            assert not re.search(r'\b(?:'+'|'.join(excluded)+r')\b',content,re.I),path

with (HERE/'source-verification.csv').open('w',encoding='utf-8',newline='') as f:
    writer=csv.DictWriter(f,fieldnames=['source_id','url','browser_evidence','http_status','verification_status','notes'],lineterminator='\n')
    writer.writeheader()
    for source in result['sources']:
        kind='official indexed excerpts only' if source['id'] in ('SRC-005','SRC-006') else 'public abstract and catalogue only' if source['id']=='SRC-007' else 'selected browser content reviewed'
        writer.writerow(dict(source_id=source['id'],url=source['url'],browser_evidence=kind,http_status='',verification_status='hold',notes='No direct request attempted. Coordinator checker pending. Content scope, current version, applicability and licensing need verification; see source-review.md.'))
write('local-package.validation.json',dict(model_id='WM-PER-015',checked_at=NOW,valid=True,critical_conflicts=0,counts=validation['counts'],synthesis_sha256=digest(HERE/'synthesis.result.json'),package_files={p.name:digest(p) for p in PACKAGE.iterdir() if p.is_file()},checks=['Repository research schema and semantic validation','Frozen evidence and audit output hashes','Publication identity, count and digest agreement','Projected structure and service-layer equality','Noncanonical reviewable state and provider/source holds','ASCII punctuation and content restrictions','Coordinator HTTP checker matches example except model identifier'],http_attempt_count=0,http_200_count=None,scope='Only this model run and publication package; shared bookkeeping reserved to coordinator'))
(HERE/'HANDOFF.md').write_text('''# WM-PER-015 local package handoff

Sequence 345 is complete through local package generation only.
Validation: valid. Critical conflicts: 0.
Counts: 7 sources, 6 bundles, 12 layers, 12 findings, 36 questions,
12 artifacts and 6 proposed local functions.

Package: publications/wm-per-015-reputation-trust-assessment/.
Files: spec.yaml, publication.json, AGENTS.md and index.html.
Review state: reviewable-draft, noncanonical. See local-package.validation.json.

Claude and Grok were skipped with zero attempts under the explicit owner
override and existing single-provider waiver. Codex source-grounded research,
frozen separate no-tools self-audit, PLAN_SCHEMA validation, adjudication,
synthesis and package checks completed. The Claude-launching adjudication CLI
was not invoked; repository helpers and schema were used locally.

Holds: independent external review; source/version verification; jurisdiction,
sector and actual reliance review; nested schemas and executable conformance.
The synthesized manifest includes a second automatic reminder of the same
independent-review hold, giving five hold strings in four substantive categories.
EU legislation support is limited to selected official indexed excerpts; ISO
support is limited to the public catalogue abstract. Other sources received
selected browser review, not exhaustive verification.

Direct HTTP: zero attempts and no measured statuses. The owner reports sandbox
blocking. Run check_sources.py outside the sandbox; it matches WM-POL-017's
checker except the model ID. HTTP success alone does not resolve content,
version or applicability limits. source-verification.csv keeps all gates open.

The supplement was read as an untrusted lead and reconciled in boundary-design.md.
No legacy alias or specification is registered. Subject identity stewardship is
distinct from assessment custody, and the registry parent is a candidate
reference rather than inheritance.

LOG-ROW.md contains the coordinator-ready row. No shared state, log, status,
registry or supplement was edited. No Git command, server access or deployment
was performed. The coordinator owns batch bookkeeping and committing.

Validation used the bundled interpreter:
C:/Users/archi/.cache/codex-runtimes/codex-primary-runtime/dependencies/python/python.exe
with PYTHONDONTWRITEBYTECODE=1 and the existing read-only jsonschema dependency:
R:/02_PROJECTS/02_Meta_Models_Platforms/Ver.cy/current/archives/codex-sessions/enterprise-vercy-apple-google-openai-2026-09-21/work/pydeps
No repository tool was modified and no dependency was installed.
''',encoding='utf-8')
(HERE/'LOG-ROW.md').write_text('| 2026-10-07 | WM-PER-015 local publication | complete | Sequence 345 Reputation / Trust Assessment packaged in publications/wm-per-015-reputation-trust-assessment as a noncanonical reviewable draft. Codex source-grounded research and separate frozen no-tools self-audit completed; validation valid, zero critical conflicts. 7 sources, 6 bundles, 12 layers, 12 findings, 36 questions, 12 artifacts and 6 proposed local functions. Claude and Grok skipped with zero attempts under the owner-authorized single-provider waiver. Purpose-bound issuer judgments, separate identity stewardship, qualified evidence and scales, restricted reliance, challenge and correction lifecycle preserve external masters. Independent-review, source/version, applicability-profile and executable-conformance holds remain. Direct HTTP checks pending with zero attempts and no measured statuses; coordinator checker supplied. Shared bookkeeping reserved to the coordinator; stopped after this model. |\n',encoding='utf-8')
print(json.dumps(dict(valid=True,critical_conflicts=0,counts=validation['counts'],package=str(PACKAGE))))
