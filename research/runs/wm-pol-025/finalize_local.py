"""Verify and finalize only this model's local package and handoff files."""
import csv
import hashlib
import json
import re
from datetime import datetime, timezone
from pathlib import Path

HERE=Path(__file__).resolve().parent
ROOT=HERE.parents[2]
PACKAGE=ROOT/'publications/wm-pol-025-immigration-visa-case'
NOW=datetime.now(timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ')

def read(path):
    return json.loads(path.read_text(encoding='utf-8'))

def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()

def write(name,value):
    (HERE/name).write_text(json.dumps(value,ensure_ascii=True,indent=2)+'\n',encoding='utf-8')

result=read(HERE/'synthesis.result.json')
validation=read(HERE/'synthesis.validation.json')
adjudication=read(HERE/'adjudication.json')
assert validation['valid'] and not adjudication['critical_conflicts']
page=PACKAGE/'index.html'
content=page.read_text(encoding='utf-8')
for old,new in [('\u00b7','-'),('\u2026','...'),('\u2190','&lt;-'),('\u2013','-'),('\u2014','-'),('\u2018',"'"),('\u2019',"'"),('\u201c','"'),('\u201d','"')]:
    content=content.replace(old,new)
page.write_text(content,encoding='utf-8')
agents=PACKAGE/'AGENTS.md'
agent_text=agents.read_text(encoding='utf-8')
if '## Local package assurance' not in agent_text:
    agent_text+='\n## Local package assurance\n\nThis package was generated locally as a noncanonical reviewable draft. Codex\nis the sole active provider; Claude and Grok were skipped under the owner\nwaiver. The separate local no-tools self-audit is not independent review.\n\nIndependent review, source/version verification, jurisdiction-specific legal\nprofiles and executable conformance remain holds. Direct HTTP checks were not\nattempted under the owner-reported sandbox restriction; no HTTP status was\nmeasured. The coordinator can run the prepared source checker. Web content\nreadings do not close the source or current-law gate. See spec.yaml for all\nholds. Local package generation establishes no remote availability.\n'
    agents.write_text(agent_text,encoding='utf-8')

queue=HERE/'source-verification.csv'
with queue.open(encoding='utf-8',newline='') as f:
    reader=csv.DictReader(f);fields=reader.fieldnames;rows=list(reader)
for row in rows:
    row['accepted_in_synthesis']='true'
with queue.open('w',encoding='utf-8',newline='') as f:
    writer=csv.DictWriter(f,fieldnames=fields,lineterminator='\n');writer.writeheader();writer.writerows(rows)

manifest=read(PACKAGE/'publication.json')
spec=json.loads((PACKAGE/'spec.yaml').read_text(encoding='utf-8').split('\n',1)[1])
synthesis_digest=digest(HERE/'synthesis.result.json')
assert manifest['model_id']==spec['metaModel']['id']=='WM-POL-025'
assert manifest['synthesis_sha256']==spec['publication']['synthesisSha256']==synthesis_digest
assert manifest['statistics']==spec['statistics']==validation['counts']
assert manifest['review_state']=='reviewable-draft' and not manifest['canonical_publishable']
assert manifest['providers']==['codex'] and manifest['waived_providers']==['claude','grok']
assert spec['structure']==result['structure'] and spec['serviceLayers']==result['service_layers']
assert spec['functions']==result['functions'] and spec['composition']==result['composition']
assert manifest['publication_holds']==spec['researchAdjudication']['publicationHolds']
assert all(hold in content for hold in manifest['publication_holds'])
assert manifest['runtime_requires']==['WM-POL-017']
freeze=read(HERE/'audit-freeze.json')
for name,expected in freeze['sha256'].items():
    assert digest(HERE/name)==expected, name
audit=read(HERE/'adjudication-run.manifest.json')
assert audit['output_sha256']==digest(HERE/'synthesis-plan.json')
assert audit['audit_memo_sha256']==digest(HERE/'no-tools-audit.md')
reference=(ROOT/'research/runs/wm-pol-017/check_sources.py').read_text(encoding='utf-8').replace('WM-POL-017','WM-POL-025')
assert (HERE/'check_sources.py').read_text(encoding='utf-8')==reference
for folder in (HERE,PACKAGE):
    for file in folder.iterdir():
        if file.is_file():
            value=file.read_text(encoding='utf-8')
            assert not re.search('[\u2010-\u2015\u2018-\u201f\u00ab\u00bb]',value),file
            assert value.isascii(),file

write('local-package.validation.json',dict(model_id='WM-POL-025',sequence=356,checked_at=NOW,valid=True,critical_conflicts=0,counts=validation['counts'],synthesis_sha256=synthesis_digest,package_files={file.name:digest(file) for file in PACKAGE.iterdir() if file.is_file()},checks=['Repository research schema and semantic validation','Frozen evidence and audit plan/memo digests','Publication identity, provider contract, counts and digest','Structure, functions, composition and service projection equality','Noncanonical reviewable status and visible holds','All local text uses ASCII punctuation','Source checker equals reference with only model label changed'],direct_http_attempt_count=0,http_statuses_measured=False,source_verification_hold=True))

handoff='''# WM-POL-025 local publication handoff

Sequence 356 only is complete through local package generation on 2026-10-07
(Asia/Nicosia). UTC machine timestamps can fall on the preceding date.

Validation: valid. Critical conflicts: 0. Counts: 7 sources, 7 bundles,
14 layers, 14 findings, 56 questions, 56 candidate field groups, 14 artifacts
and 6 proposed local functions.

Package: publications/wm-pol-025-immigration-visa-case/ with spec.yaml,
publication.json, AGENTS.md and index.html. Research assurance is
reviewable-draft, noncanonical. See local-package.validation.json.

Claude and Grok were skipped with zero attempts under the explicit owner
override and existing waiver. Codex performed source-grounded authoring and a
separate frozen no-tools self-audit. Repository adjudication helpers and plan
schema were used locally; the provider-launching CLI was not invoked.

The case specializes WM-POL-017 while preserving separate person, application,
decision, credential, immigration status and border-admission masters. Generic
case engines remain delegated. There is no registered legacy alias. The
unreviewed supplement was reconciled as a lead and was not edited.

Holds: independent external review; source/version verification; qualified
jurisdictional legal profiles; executable schemas, pinned bindings and
conformance fixtures. Seven official documents were readable through the web
research tool and selected content was reviewed. Direct HTTP was not attempted
under the owner-reported sandbox restriction; no status was measured.
The coordinator can run check_sources.py outside the sandbox. Its algorithm
matches WM-POL-017 with only the model label changed. Do not equate endpoint
success with current-law or substantive verification.

Only this run folder and the named publication folder were written. Shared
STATE.json, LOG.md, status.csv, registry and supplements were not edited.
LOG-ROW.md contains the coordinator's proposed single log row. No Git command,
server, deployment, site-runtime or other remote mutation was performed.
No other model was processed. Shared bookkeeping remains for the coordinator.

Validation used the bundled interpreter:
C:/Users/archi/.cache/codex-runtimes/codex-primary-runtime/dependencies/python/python.exe
with -B to suppress bytecode writes. jsonschema was supplied read-only through
PYTHONPATH from the same dependency directory used by WM-POL-017:
R:/02_PROJECTS/02_Meta_Models_Platforms/Ver.cy/current/archives/codex-sessions/enterprise-vercy-apple-google-openai-2026-09-21/work/pydeps
No dependency was installed and no repository tool was modified.
'''
(HERE/'HANDOFF.md').write_text(handoff,encoding='utf-8')
log='| 2026-10-07 | WM-POL-025 local publication | complete | Sequence 356 Immigration / Visa Case packaged in publications/wm-pol-025-immigration-visa-case as a noncanonical reviewable draft. Codex source-grounded research and separate frozen no-tools self-audit completed; validation valid, zero critical conflicts. 7 sources, 7 bundles, 14 layers, 14 findings, 56 questions, 14 artifacts and 6 proposed local functions. Claude and Grok skipped with zero attempts under the owner-authorized single-provider waiver. Case specialization preserves separate application, decision, credential, immigration status and border-admission masters; family links do not merge identities or access. Independent-review, source/version, jurisdiction-profile and executable-conformance holds remain. Seven official web documents readable; direct HTTP not attempted under owner-reported sandbox restriction, no status measured, coordinator checker supplied. Shared bookkeeping deferred to the coordinator; stopped after this model. |\n'
(HERE/'LOG-ROW.md').write_text(log,encoding='utf-8')
print(json.dumps(dict(valid=True,critical_conflicts=0,counts=validation['counts'],package=str(PACKAGE),holds=len(manifest['publication_holds']))))
