"""Verify and document only WM-ACT-041's local package. No shared writes."""
import csv
import hashlib
import json
import re
from datetime import datetime, timezone
from pathlib import Path

HERE=Path(__file__).resolve().parent
ROOT=HERE.parents[2]
PACKAGE=ROOT/'publications/wm-act-041-public-consultation'
NOW=datetime.now(timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ')

def read(path):
    return json.loads(path.read_text(encoding='utf-8'))

def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()

page=PACKAGE/'index.html'
content=page.read_text(encoding='utf-8')
for old,new in [('\u00b7','-'),('\u2026','...'),('\u2190','&lt;-'),('\u2013','-'),('\u2014','-'),('\u2018',"'"),('\u2019',"'"),('\u201c','"'),('\u201d','"')]:
    content=content.replace(old,new)
page.write_text(content,encoding='utf-8')
agents=PACKAGE/'AGENTS.md'
content=agents.read_text(encoding='utf-8')
if '## Local package assurance' not in content:
    content+='\n## Local package assurance\n\nThis is a locally generated, noncanonical reviewable draft. Codex is the sole\nactive provider; Claude and Grok were skipped with zero attempts under the\nowner-authorized waiver. The separate local no-tools audit is a self-audit,\nnot independent external review. Publication lifecycle metadata describes this\npackage and does not establish remote availability.\n\nIndependent review, live source/version verification, jurisdiction profiles and\nexecutable conformance remain holds. Direct HTTP was not attempted under the\nowner-reported sandbox block; no statuses were measured. Six browser documents\nand one official indexed excerpt support selected readings. See spec.yaml for\nthe full holds and research evidence.\n\nFor this model, history preservation is constrained by lawful retention and\ndisposal. Do not retain personal payloads indefinitely to satisfy generic\nrevision-history guidance. Authority, participant, proposal and decision\nmasters remain external. Local functions are proposed and unimplemented.\n'
    agents.write_text(content,encoding='utf-8')

queue=HERE/'source-verification.csv'
with queue.open(encoding='utf-8',newline='') as handle:
    reader=csv.DictReader(handle); fields=reader.fieldnames; rows=list(reader)
for row in rows:
    row['live_status']='unverified'
    row['version_status']='unverified'
    row['claim_support_status']='partial-local-review'
    row['notes']='Direct HTTP unattempted under owner-reported sandbox block; status unmeasured. Coordinator checker prepared. '+('Official indexed excerpt only; full browser retrieval failed. ' if row['source_id']=='SRC-003' else 'Browser document available; selected claims reviewed locally. ')+'See source-review.md; independent and current-applicability verification remain open.'
with queue.open('w',encoding='utf-8',newline='') as handle:
    writer=csv.DictWriter(handle,fieldnames=fields,lineterminator='\n'); writer.writeheader(); writer.writerows(rows)

result=read(HERE/'synthesis.result.json')
validation=read(HERE/'synthesis.validation.json')
adjudication=read(HERE/'adjudication.json')
manifest=read(PACKAGE/'publication.json')
spec=json.loads((PACKAGE/'spec.yaml').read_text(encoding='utf-8').split('\n',1)[1])
freeze=read(HERE/'audit-freeze.json')
for name,expected in freeze['sha256'].items():
    assert digest(HERE/name)==expected, 'Frozen evidence changed: '+name
assert validation['valid'] and not adjudication['critical_conflicts']
assert manifest['synthesis_sha256']==spec['publication']['synthesisSha256']==digest(HERE/'synthesis.result.json')
assert manifest['review_state']=='reviewable-draft' and not manifest['canonical_publishable']
assert spec['structure']==result['structure'] and spec['serviceLayers']==result['service_layers']
assert manifest['statistics']==validation['counts']
assert all(h in spec['researchAdjudication']['publicationHolds'] for h in manifest['publication_holds'])
assert manifest['providers']==['codex'] and set(manifest['waived_providers'])=={'claude','grok'}
assert (HERE/'check_sources.py').read_text(encoding='utf-8')==(ROOT/'research/runs/wm-pol-017/check_sources.py').read_text(encoding='utf-8').replace('WM-POL-017','WM-ACT-041')
for file in PACKAGE.iterdir():
    if file.is_file():
        text=file.read_text(encoding='utf-8')
        assert not re.search('[\u2010-\u2015\u2018-\u201f\u00ab\u00bb]',text),file
        assert text.isascii(),file
report=dict(model_id='WM-ACT-041',sequence=285,checked_at=NOW,valid=True,critical_conflicts=0,counts=validation['counts'],synthesis_sha256=digest(HERE/'synthesis.result.json'),package_files={f.name:digest(f) for f in PACKAGE.iterdir() if f.is_file()},checks=['Repository research schema and semantic validation','Repository adjudication plan schema and frozen input hashes','Publication identity, counts, synthesis hash, structure and service projection','Reviewable state, noncanonical flag, provider waiver and visible holds','Generated package ASCII punctuation','Checker identical to reference except model ID'],http_attempted_count=0,http_statuses_measured=False,http_200_count=0,source_limitation='Six browser document readings and one indexed official excerpt; no direct HTTP verification.')
(HERE/'local-package.validation.json').write_text(json.dumps(report,indent=2)+'\n',encoding='utf-8')
(HERE/'HANDOFF.md').write_text('''# WM-ACT-041 local publication handoff

Sequence 285 only is complete through local package generation. Validation is
valid with zero critical conflicts: 7 sources, 6 bundles, 12 layers, 12 findings,
36 questions, 12 artifacts and 6 proposed local functions.

Package: publications/wm-act-041-public-consultation/ with spec.yaml,
publication.json, AGENTS.md and index.html. Research assurance is
reviewable-draft and noncanonical. See local-package.validation.json for hashes
and checks. Publication metadata does not establish remote availability.

Claude and Grok were skipped with zero attempts under the owner override and
existing single-provider waiver. The separate frozen Codex no-tools self-audit
was recorded using the adjudication tool's helpers and plan schema; its
Claude-launching CLI was not invoked.

Holds: independent review, live source/version verification, jurisdiction
profiles and executable conformance. Six official documents were available for
selected browser readings. UNECE has indexed official evidence only after full
retrieval failed. The US source is a historical 2022 edition and the EU legal
source is original text, not verified current consolidated law.

Direct HTTP was not attempted under the owner-reported sandbox block. There
were zero requests and no measured HTTP statuses. check_sources.py matches the
WM-POL-017 checker with only the model ID changed. The coordinator should run
it outside the sandbox, then review claim support, versions and applicability;
HTTP success alone does not close the source hold.

The unreviewed supplement was reconciled without editing it. No legacy alias
exists. Campaign is a candidate alignment, not ratified inheritance. The draft
separates receipt, inclusion, analysis, response, release and final decision;
cancelled, unanswered and reopened processes remain representable.

Only this run and this model's publication folder were written. Shared state,
log, status, registry and supplements remain for coordinator integration.
LOG-ROW.md contains the single table row for that integration. No Git command,
deployment, server, Bitrix, SSH or site-tree action was performed.

Validation used the bundled Python interpreter and the same existing read-only
jsonschema dependency copy used by WM-POL-017:
R:/02_PROJECTS/02_Meta_Models_Platforms/Ver.cy/current/archives/codex-sessions/enterprise-vercy-apple-google-openai-2026-09-21/work/pydeps
PYTHONDONTWRITEBYTECODE was enabled for every Python invocation. No dependency
was installed and no repository tool was changed. Stop after this model.
''',encoding='utf-8')
(HERE/'LOG-ROW.md').write_text('| 2026-10-06 | WM-ACT-041 local publication | complete | Sequence 285 Public Consultation written to publications/wm-act-041-public-consultation as a noncanonical reviewable draft. Codex source-grounded research, separate frozen no-tools self-audit, local adjudication and synthesis completed; validation valid, zero critical conflicts. 7 sources, 6 bundles, 12 layers, 12 findings, 36 questions, 12 artifacts and 6 proposed local functions. Claude and Grok skipped with zero attempts under the owner-authorized single-provider waiver. Persistent consultation identity, candidate Campaign alignment, scoped input provenance, qualified counting and disclosure, response traceability and separate decision ownership. Independent-review, source/version, jurisdiction-profile and executable-conformance holds remain. Direct HTTP unattempted under the owner-reported sandbox block; no statuses measured; coordinator checker prepared. Shared bookkeeping deferred to the coordinator. |\n',encoding='utf-8')
print(json.dumps(dict(valid=True,critical_conflicts=0,counts=validation['counts'],publication=str(PACKAGE)),indent=2))
