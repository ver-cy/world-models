"""Verify and finish only the WM-PER-014 local run and publication package."""
import csv
import hashlib
import json
import re
from datetime import datetime, timezone
from pathlib import Path
HERE=Path(__file__).resolve().parent
ROOT=HERE.parents[2]
PACKAGE=ROOT/'publications/wm-per-014-preference-personal-profile'
def read(path): return json.loads(path.read_text(encoding='utf-8'))
def digest(path): return hashlib.sha256(path.read_bytes()).hexdigest()
def write(path,value): path.write_text(json.dumps(value,ensure_ascii=True,indent=2)+'\n',encoding='utf-8')
result=read(HERE/'synthesis.result.json')
validation=read(HERE/'synthesis.validation.json')
adjudication=read(HERE/'adjudication.json')
manifest=read(PACKAGE/'publication.json')
spec=read(PACKAGE/'publication.json')
spec=json.loads((PACKAGE/'spec.yaml').read_text(encoding='utf-8').split('\n',1)[1])
assert validation['valid'] and not adjudication['critical_conflicts']
assert manifest['synthesis_sha256']==spec['publication']['synthesisSha256']==digest(HERE/'synthesis.result.json')
assert manifest['review_state']=='reviewable-draft' and not manifest['canonical_publishable']
assert manifest['statistics']==validation['counts']
assert spec['structure']==result['structure'] and spec['serviceLayers']==result['service_layers']
assert manifest['publication_holds']==spec['researchAdjudication']['publicationHolds']
assert manifest['providers']==['codex'] and set(manifest['waived_providers'])=={'claude','grok'}
freeze=read(HERE/'audit-freeze.json')
for name,expected in freeze['sha256'].items():
    assert digest(HERE/name)==expected, name
audit=read(HERE/'adjudication-run.manifest.json')
assert audit['output_sha256']==digest(HERE/'synthesis-plan.json')
assert audit['audit_memo_sha256']==digest(HERE/'no-tools-audit.md')
assert audit['independent_external_review'] is False
checker=(ROOT/'research/runs/wm-pol-017/check_sources.py').read_text(encoding='utf-8').replace('WM-POL-017','WM-PER-014')
assert (HERE/'check_sources.py').read_text(encoding='utf-8')==checker

# Normalize publisher display punctuation in this package only.
page=PACKAGE/'index.html'
text=page.read_text(encoding='utf-8')
for old,new in [('\u00b7','-'),('\u2026','...'),('\u2190','&lt;-'),('\u2013','-'),('\u2014','-'),('\u2018',"'"),('\u2019',"'"),('\u201c','"'),('\u201d','"')]:
    text=text.replace(old,new)
page.write_text(text,encoding='utf-8')
agents=PACKAGE/'AGENTS.md'
text=agents.read_text(encoding='utf-8').replace('Preserve\n   immutable history and resolvable references.','Preserve\n   only policy-permitted history and resolvable references; lawful payload\n   erasure takes precedence over full immutable personal-data history.')
text+='\n## Local package assurance\n\nGenerated locally as a noncanonical reviewable draft. Codex is the sole active\nprovider. Claude and Grok were skipped with zero attempts under the owner waiver.\nThe separate local no-tools self-audit is not independent external review.\nNo remote publication or availability is asserted by this package.\n\n'
text+='\n'.join('- '+hold for hold in manifest['publication_holds'])+'\n'
text+='\nRead the model-specific retention rules before preserving history. Data subject,\nsteward, controller and processor roles are separate. Device signals and imported\ninferences must not silently become person declarations.\n'
agents.write_text(text,encoding='utf-8')
queue=HERE/'source-verification.csv'
with queue.open(encoding='utf-8',newline='') as f:
    reader=csv.DictReader(f); fields=reader.fieldnames; rows=list(reader)
for row in rows:
    row['live_status']='unverified'
    row['version_status']='unverified'
    row['claim_support_status']='partial-local-review'
    row['notes']='Direct HTTP not attempted; response status unmeasured. Codex-only selected claim review, not independent verification. '+('Official indexed legal excerpts only; full current text unresolved.' if row['source_id']=='SRC-007' else 'Source document browser-readable; exact version applicability and full mappings not independently verified.')+' See source-review.md.'
with queue.open('w',encoding='utf-8',newline='') as f:
    writer=csv.DictWriter(f,fieldnames=fields,lineterminator='\n'); writer.writeheader(); writer.writerows(rows)

(HERE/'HANDOFF.md').write_text('''# WM-PER-014 local publication handoff

Sequence 344 is complete through local package generation only. The repository
schema and semantic validation are valid, with zero critical conflicts.
Counts: 7 sources, 6 bundles, 12 layers, 12 findings, 36 questions, 12 artifacts
and 6 proposed local functions. Review state is reviewable-draft, noncanonical.

Package: `publications/wm-per-014-preference-personal-profile/`, version 0.1.0.
Files include spec.yaml, publication.json, AGENTS.md and the human index.html.
See local-package.validation.json for digest and projection checks.

Codex performed source-grounded research, then a separately frozen no-tools
adversarial self-audit. The local plan was validated against PLAN_SCHEMA and
used the repository adjudication helpers without invoking the provider CLI.
Claude and Grok were explicitly skipped with zero attempts under the waiver.

The registry mixin kind is retained with an external Person host. No matching
relationship-ledger rows, legacy alias or prior specification were registered.
The unreviewed supplement was reconciled and not edited. Profile control does
not collapse controller roles, inferred values are not declarations, privacy
intent is not consent, and history preservation does not defeat lawful erasure.

Holds: independent external review; source, version and licensing verification;
qualified domain and legal applicability; nested instance schemas, pinned
bindings and executable conformance. Six source documents were browser-readable;
the legal source was supported only by selected official indexed excerpts.
Direct HTTP was not attempted under the owner-reported sandbox restriction.
All seven HTTP statuses are unmeasured. Zero measured HTTP 200 responses does
not mean seven failed checks. The coordinator can run check_sources.py outside
the sandbox; it matches the WM-POL-017 checker except for the model ID.

Only this run folder and the corresponding publication folder were written.
Shared status, stream state, log, registry and supplement were not edited.
LOG-ROW.md contains the one row for coordinator use. No git command, external
provider pass, deployment or server action was performed. Branch was checked
read-only via .git/HEAD; no clean-tree assertion is made during parallel work.

Validation used the bundled Python interpreter with -B and the existing local
dependency copy through PYTHONPATH:
`R:/02_PROJECTS/02_Meta_Models_Platforms/Ver.cy/current/archives/codex-sessions/enterprise-vercy-apple-google-openai-2026-09-21/work/pydeps`.
No dependency installation or shared tool modification was needed.

The coordinator owns subsequent HTTP checks, shared bookkeeping and commit.
This run stops after WM-PER-014; no next model was started.
''',encoding='utf-8')
(HERE/'LOG-ROW.md').write_text('| 2026-10-07 | WM-PER-014 local publication | complete | Sequence 344 Preference / Personal Profile packaged in publications/wm-per-014-preference-personal-profile as a noncanonical reviewable draft. Codex source-grounded research, separate frozen no-tools self-audit, local adjudication and synthesis completed; validation valid, zero critical conflicts. 7 sources, 6 bundles, 12 layers, 12 findings, 36 questions, 12 artifacts and 6 proposed local functions. Claude and Grok skipped with zero attempts under the owner-authorized single-provider waiver. Person-hosted mixin preserves scoped choices, distinct device signals and inferences, qualified privacy intent and controlled record continuity. Six browser-readable source documents and selected official legal excerpts; direct HTTP not attempted, all response statuses unmeasured, coordinator checker supplied. Independent-review, source/version, domain/legal-profile and executable-conformance holds remain. Shared bookkeeping deferred to the coordinator; stopped after this model. |\n',encoding='utf-8')

for file in [*HERE.iterdir(),*PACKAGE.iterdir()]:
    if file.is_file():
        content=file.read_text(encoding='utf-8')
        assert not re.search('[\u2010-\u2015\u2018-\u201f\u00ab\u00bb]',content),file
        assert content.isascii(),file
for hold in manifest['publication_holds']:
    assert hold in agents.read_text(encoding='utf-8')
report=dict(model_id='WM-PER-014',checked_at=datetime.now(timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ'),valid=True,critical_conflicts=0,counts=validation['counts'],synthesis_sha256=digest(HERE/'synthesis.result.json'),package_files={f.name:digest(f) for f in PACKAGE.iterdir() if f.is_file()},checks=['Repository research schema and semantic validation','Frozen audit input and plan digests intact','Publication identity, statistics and synthesis digest','Projected structure and service layers equal synthesis','Reviewable state and noncanonical flag','Waivers and all holds visible in specification, manifest and bootstrap','Plain ASCII punctuation throughout local output','Source checker matches completed example except model ID'],http_attempt_count=0,http_200_count=0,http_note='Unmeasured; source checks delegated to coordinator under owner-reported sandbox restriction')
write(HERE/'local-package.validation.json',report)
print(json.dumps(report,indent=2))
