"""Verify and finalize this run and its publication folder only."""
import csv
import hashlib
import json
import re
from datetime import datetime, timezone
from pathlib import Path
HERE=Path(__file__).resolve().parent
ROOT=HERE.parents[2]
PACKAGE=ROOT/'publications/wm-civ-007-news-item'
def read(path):
    return json.loads(path.read_text(encoding='utf-8'))
def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()
def write(path,value):
    path.write_text(json.dumps(value,ensure_ascii=True,indent=2)+'\n',encoding='utf-8')

# Generated display punctuation is normalized locally; frozen evidence is unchanged.
page=PACKAGE/'index.html'
body=page.read_text(encoding='utf-8')
for old,new in [('\u00b7','-'),('\u2026','...'),('\u2190','&lt;-'),('\u2013','-'),('\u2014','-'),('\u2018',"'"),('\u2019',"'"),('\u201c','"'),('\u201d','"')]:
    body=body.replace(old,new)
page.write_text(body,encoding='utf-8')
agents=PACKAGE/'AGENTS.md'
body=agents.read_text(encoding='utf-8')
body=body.replace('Preserve\nimmutable history and resolvable references.', 'Preserve\npermitted history and resolvable references under the subject retention rules.')
body+='''
## Local package assurance

This is a locally generated, noncanonical reviewable draft. Codex is the sole
active provider. Claude and Grok were skipped under the owner-authorized waiver;
the separate no-tools Codex self-audit is not independent external review.
Package lifecycle metadata does not establish remote publication or availability.

Independent review, live source/version verification, adoption-specific editorial
and legal profiles, and executable conformance remain holds. Eight primary
documents were browser-readable for selected concepts; direct HTTP requests
were not attempted under the owner-reported sandbox restriction. No HTTP status
or source body hash was measured. See spec.yaml for the complete holds.

The subject's cancellation, source protection and retention rules qualify every
general history-preservation instruction. Do not preserve canceled or protected
payload indefinitely merely to retain revision history. Resolve conflicts with
qualified policy review and use only permitted minimal non-content tombstones.

## Instance bootstrap fields

- Specification URL: https://ver.cy/models/wm-civ-007-news-item/spec.yaml
- Storage type URL: supplied by the adopting Dimension before instance use
- Interface URL: supplied by the adopting Dimension before instance use
- Processes URL: supplied by the adopting Dimension before instance use

Resolve the instance storage and interface bindings explicitly; these research
artifacts do not supply an operational runtime.
'''
agents.write_text(body,encoding='utf-8')

queue=HERE/'source-verification.csv'
with queue.open(encoding='utf-8',newline='') as handle:
    reader=csv.DictReader(handle); fields=reader.fieldnames; rows=list(reader)
for row in rows:
    row['notes']='Selected concepts reviewed through browser by Codex only; see source-review.md. Direct HTTP not attempted under owner-reported sandbox block; no response measured. Coordinator checker and independent version/applicability/claim review pending.'
with queue.open('w',encoding='utf-8',newline='') as handle:
    writer=csv.DictWriter(handle,fieldnames=fields,lineterminator='\n'); writer.writeheader(); writer.writerows(rows)

result=read(HERE/'synthesis.result.json')
validation=read(HERE/'synthesis.validation.json')
adjudication=read(HERE/'adjudication.json')
manifest=read(PACKAGE/'publication.json')
spec=json.loads((PACKAGE/'spec.yaml').read_text(encoding='utf-8').split('\n',1)[1])
assert validation['valid'] and not adjudication['critical_conflicts']
assert manifest['synthesis_sha256']==spec['publication']['synthesisSha256']==digest(HERE/'synthesis.result.json')
assert manifest['review_state']=='reviewable-draft' and not manifest['canonical_publishable']
assert manifest['providers']==['codex'] and set(manifest['waived_providers'])=={'claude','grok'}
assert spec['structure']==result['structure'] and spec['serviceLayers']==result['service_layers']
assert spec['functions']==result['functions'] and spec['composition']==result['composition']
assert manifest['statistics']==validation['counts']
assert spec['researchAdjudication']['publicationHolds']==manifest['publication_holds']
assert all(hold in (PACKAGE/'index.html').read_text(encoding='utf-8') for hold in manifest['publication_holds'])
freeze=read(HERE/'audit-freeze.json')
assert all(digest(HERE/name)==value for name,value in freeze['sha256'].items())
audit_manifest=read(HERE/'adjudication-run.manifest.json')
assert audit_manifest['output_sha256']==digest(HERE/'synthesis-plan.json')
assert audit_manifest['audit_memo_sha256']==digest(HERE/'no-tools-audit.md')
assert (HERE/'check_sources.py').read_text(encoding='utf-8')==(ROOT/'research/runs/wm-pol-017/check_sources.py').read_text(encoding='utf-8').replace('WM-POL-017','WM-CIV-007')
for folder in [HERE,PACKAGE]:
    for file in folder.iterdir():
        if file.is_file():
            text=file.read_text(encoding='utf-8')
            assert text.isascii(),str(file)
            assert not re.search('[\u2010-\u2015\u2018-\u201f\u00ab\u00bb]',text),str(file)
report=dict(model_id='WM-CIV-007',sequence=373,checked_at=datetime.now(timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ'),valid=True,critical_conflicts=0,counts=validation['counts'],synthesis_sha256=digest(HERE/'synthesis.result.json'),package_files={file.name:digest(file) for file in PACKAGE.iterdir() if file.is_file()},checks=['Repository schema and semantic validation','Frozen evidence digests and adjudication plan binding','Publication identity, provider waiver, counts and synthesis digest','Structure, functions, composition and service projection equality','Visible holds and noncanonical reviewable state','Plain ASCII content and punctuation','Coordinator checker identical to example except model ID'],source_http_attempt_count=0,measured_response_count=0,http_note='Not attempted under owner-reported sandbox restriction; coordinator checker prepared')
write(HERE/'local-package.validation.json',report)
(HERE/'HANDOFF.md').write_text('''# WM-CIV-007 local publication handoff

Sequence 373, News Item, is complete through local package generation only.
Validation is valid with zero critical conflicts. Counts: 8 sources, 7 bundles,
14 layers, 14 findings, 56 questions, 14 artifacts and 7 proposed local functions.

Package: publications/wm-civ-007-news-item/ with spec.yaml, publication.json,
AGENTS.md and index.html. It is a noncanonical reviewable draft. The local package
report checks hashes, projections, holds and frozen audit evidence.

Claude and Grok were skipped with zero attempts under the owner override and
existing waiver. Codex performed source-grounded research, then a separate
frozen no-tools self-audit. The repository adjudication PLAN_SCHEMA and helpers
were used locally; the default external-provider CLI was not invoked.

Holds remain for independent review, source/version verification, adoption
profiles and executable conformance. Eight primary documents were browser-readable
for selected concepts. Direct HTTP checks were not attempted: no response status
or body hash was measured. Run check_sources.py outside the sandbox to replace
the honest pending source-http-checks.json. The checker matches wm-pol-017 except
for the model ID. HTTP success alone does not verify claims or close other holds.

The supplement was read only as an untrusted lead and reconciled in
boundary-design.md. No legacy alias or registered relationship rows exist.
Neighbor bindings are optional proposals; runtime pins remain unresolved.

Only this run folder and its publication folder were written. Shared state,
log, status, registry and supplement files were not edited. No Git commands,
deployment or server actions were run. LOG-ROW.md is ready for the coordinator.
No other model was started.

Validation used the bundled Python interpreter with -B and the existing
read-only dependency directory via PYTHONPATH:
R:/02_PROJECTS/02_Meta_Models_Platforms/Ver.cy/current/archives/codex-sessions/enterprise-vercy-apple-google-openai-2026-09-21/work/pydeps
No repository tool was modified and no dependency was installed.
''',encoding='utf-8')
(HERE/'LOG-ROW.md').write_text('| 2026-10-07 | WM-CIV-007 local publication | complete | Sequence 373 News Item packaged in publications/wm-civ-007-news-item as a noncanonical reviewable draft. Codex source-grounded research and separate frozen no-tools self-audit completed; validation valid, zero critical conflicts. 8 sources, 7 bundles, 14 layers, 14 findings, 56 questions, 14 artifacts and 7 proposed local functions. Claude and Grok skipped with zero attempts under the owner-authorized single-provider waiver. Editorial identity, partial representations, protected sources, distinct dateline/event geography, publication and correction evidence, scoped rights and cancellation/retention conflicts preserve external masters. Independent-review, source/version, adoption-profile and executable-conformance holds remain. Eight browser-readable primary documents; direct HTTP unattempted under owner-reported sandbox restriction, no status measured, coordinator checker supplied. Shared bookkeeping reserved for the coordinator; stopped after this model. |\n',encoding='utf-8')
print(json.dumps(report,indent=2))
