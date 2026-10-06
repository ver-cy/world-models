"""Verify and finish only this model's local publication and handoff."""
import csv
import hashlib
import json
import re
from datetime import datetime, timezone
from pathlib import Path

HERE=Path(__file__).resolve().parent
ROOT=HERE.parents[2]
PACKAGE=ROOT/'publications/wm-sft-017-telemetry-operational-signal'

def read(path):
    return json.loads(path.read_text(encoding='utf-8'))

def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()

page=PACKAGE/'index.html'
content=page.read_text(encoding='utf-8')
for old,new in [('\u00b7','-'),('\u2026','...'),('\u2190','&lt;-'),('\u2013','-'),('\u2014','-'),('\u2018',"'"),('\u2019',"'"),('\u201c','"'),('\u201d','"')]:
    content=content.replace(old,new)
page.write_text(content,encoding='utf-8')

adjudication=read(HERE/'adjudication.json')
agents=PACKAGE/'AGENTS.md'
text=agents.read_text(encoding='utf-8')
if '## Local research assurance' not in text:
    text+='\n## Local research assurance\n\nThis package was generated locally only. Codex is the sole active provider.\nClaude and Grok were skipped under the owner-authorized waiver with zero\nattempts. The separate no-tools Codex self-audit is not independent review.\nPublication lifecycle metadata does not establish remote availability.\n\n'
    text+='\n'.join('- '+h for h in adjudication['publication_holds'])+'\n'
    agents.write_text(text,encoding='utf-8')

queue=HERE/'source-verification.csv'
with queue.open(encoding='utf-8',newline='') as handle:
    reader=csv.DictReader(handle)
    fields=reader.fieldnames
    rows=list(reader)
for row in rows:
    row['notes']='Selected primary browser text reviewed by Codex; see source-review.md for claim scope and retrieval limits. Direct HTTP not attempted due to owner-reported sandbox restriction; immutable version and independent claim verification remain pending.'
with queue.open('w',encoding='utf-8',newline='') as handle:
    writer=csv.DictWriter(handle,fieldnames=fields,lineterminator='\n')
    writer.writeheader()
    writer.writerows(rows)

validation=read(HERE/'synthesis.validation.json')
result=read(HERE/'synthesis.result.json')
manifest=read(PACKAGE/'publication.json')
spec=json.loads((PACKAGE/'spec.yaml').read_text(encoding='utf-8').split('\n',1)[1])
assert validation['valid'] and not adjudication['critical_conflicts']
assert manifest['model_id']==spec['metaModel']['id']=='WM-SFT-017'
assert manifest['synthesis_sha256']==spec['publication']['synthesisSha256']==digest(HERE/'synthesis.result.json')
assert manifest['statistics']==validation['counts']==spec['statistics']
assert manifest['review_state']=='reviewable-draft' and not manifest['canonical_publishable']
assert spec['structure']==result['structure'] and spec['serviceLayers']==result['service_layers']
assert manifest['publication_holds']==spec['researchAdjudication']['publicationHolds']==adjudication['publication_holds']
assert all(h in agents.read_text(encoding='utf-8') for h in manifest['publication_holds'])
assert all(__import__('html').escape(h) in page.read_text(encoding='utf-8') for h in manifest['publication_holds'])
freeze=read(HERE/'audit-freeze.json')
assert all(digest(HERE/n)==expected for n,expected in freeze['sha256'].items())
audit=read(HERE/'adjudication-run.manifest.json')
assert audit['output_sha256']==digest(HERE/'synthesis-plan.json')
assert audit['audit_memo_sha256']==digest(HERE/'no-tools-audit.md')
assert (HERE/'check_sources.py').read_text(encoding='utf-8')==(ROOT/'research/runs/wm-pol-017/check_sources.py').read_text(encoding='utf-8').replace('WM-POL-017','WM-SFT-017')

(HERE/'HANDOFF.md').write_text('''# WM-SFT-017 local publication handoff

Queue sequence 215 only is complete through local publication. Validation is
valid with zero critical conflicts: 10 sources, 6 bundles, 12 layers,
12 findings, 36 questions, 12 artifacts and 6 proposed local functions.

Package: `publications/wm-sft-017-telemetry-operational-signal/`, version 0.1.0.
Files: `spec.yaml`, `publication.json`, `AGENTS.md` and `index.html`.
Research state: `reviewable-draft`, noncanonical. See
`local-package.validation.json` for package and evidence checks.

Claude and Grok were skipped with zero attempts under the owner override and
existing waiver. Codex researched selected primary browser text, then conducted
a separate frozen no-tools self-audit. No external provider result was admitted.
The repository adjudication PLAN_SCHEMA and helpers were used locally without
invoking the external-provider CLI. Synthesis, comparison, source queue,
validation and package generation used unmodified repository tools.

The root is a typed operational signal record. Runtime, deployment, endpoint,
reliability and incident masters remain external. The incoming endpoint
reference was reconciled explicitly. The registry has no legacy alias or
existing specification reference. The supplement was read as an untrusted
lead and reconciled in `source-review.md`; it was not edited.

Holds remain for independent review, direct HTTP and immutable source versions,
executable nested schemas and adapters, adopting privacy/retention profiles,
and deferred profiling and broader aggregate coverage. These appear in the
manifest, AI specification, agent instructions and human card.

Direct HTTP was not attempted because the owner reports sandbox blocking.
There are 0 measured HTTP 200 responses, not 10 failed requests. Run
`check_sources.py` outside the sandbox to produce actual response evidence.
The checker matches the WM-POL-017 implementation with only its model ID
changed. HTTP success alone does not close claim/version verification.
The audit freeze retains the pre-check evidence; if the coordinator overwrites
`source-http-checks.json`, preserve the old report or record that post-audit
change separately rather than claiming the old freeze still matches it.

Only this run folder and publication folder were written. Shared STATE, LOG,
status, registry and supplement files were not edited. No version-control
commands, deployment or server operations were run. The coordinator owns
shared-state updates and the batch commit. `LOG-ROW.md` contains one row ready
for coordinator integration. No other model was started.

Validation used the bundled Python interpreter and the same read-only local
jsonschema dependency copy as WM-POL-017, with bytecode writing disabled:
`C:/Users/archi/.cache/codex-runtimes/codex-primary-runtime/dependencies/python/python.exe`
and PYTHONPATH
`R:/02_PROJECTS/02_Meta_Models_Platforms/Ver.cy/current/archives/codex-sessions/enterprise-vercy-apple-google-openai-2026-09-21/work/pydeps`.
No dependencies or repository tools were modified.
''',encoding='utf-8')
(HERE/'LOG-ROW.md').write_text('| 2026-10-06 | WM-SFT-017 local publication | complete | Sequence 215 Telemetry / Operational Signal packaged at publications/wm-sft-017-telemetry-operational-signal as a noncanonical reviewable draft. Codex source-grounded research and separate frozen no-tools self-audit completed; validation valid, zero critical conflicts. 10 sources, 6 bundles, 12 layers, 12 findings, 36 questions, 12 artifacts and 6 proposed local functions. Claude and Grok skipped with zero attempts under the owner-authorized waiver. Typed record boundary and inbound endpoint reference reconciled; no registered legacy alias. Direct HTTP not attempted in the restricted sandbox, 0 measured HTTP 200 responses; coordinator checker prepared. Independent-review, source/version, executable-profile, adopter-policy and coverage holds remain visible. Shared-state updates left to coordinator; stopped after this model. |\n',encoding='utf-8')

for directory in (HERE,PACKAGE):
    for file in directory.iterdir():
        if file.is_file():
            value=file.read_text(encoding='utf-8')
            assert not re.search('[\u2010-\u2015\u2018-\u201f\u00ab\u00bb]',value),file
            assert value.isascii(),file
report={'model_id':'WM-SFT-017','sequence':215,'checked_at':datetime.now(timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ'),'valid':True,'critical_conflicts':0,'counts':validation['counts'],'review_state':'reviewable-draft','canonical_publishable':False,'synthesis_sha256':digest(HERE/'synthesis.result.json'),'package_files':{p.name:digest(p) for p in PACKAGE.iterdir() if p.is_file()},'checks':['Repository schema and semantic validation','Frozen evidence and audit output digests','Publication identity, counts and synthesis digest','Structure and service projection equality','Holds visible in manifest, spec, agent instructions and human card','ASCII punctuation across authored run and package files','Source checker equals reference implementation except model ID'],'http_attempted_count':0,'http_200_count':0,'source_verification':'Selected browser text only; direct checks and immutable version verification pending coordinator.'}
(HERE/'local-package.validation.json').write_text(json.dumps(report,indent=2)+'\n',encoding='utf-8')
print(json.dumps(report,indent=2))
