"""Verify the local package and write only model-local coordinator handoff files."""
import csv
import hashlib
import json
import re
from datetime import datetime, timezone
from pathlib import Path
HERE=Path(__file__).resolve().parent
ROOT=HERE.parents[2]
SLUG='wm-per-009-skill-competency-definition'
PACKAGE=ROOT/'publications'/SLUG
NOW=datetime.now(timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ')
def read(path): return json.loads(path.read_text(encoding='utf-8'))
def digest(path): return hashlib.sha256(path.read_bytes()).hexdigest()
def write(name,value): (HERE/name).write_text(json.dumps(value,ensure_ascii=True,indent=2)+'\n',encoding='utf-8')

page=PACKAGE/'index.html'
body=page.read_text(encoding='utf-8')
for old,new in [('\u00b7','-'),('\u2026','...'),('\u2190','&lt;-'),('\u2013','-'),('\u2014','-'),('\u2018',"'"),('\u2019',"'"),('\u201c','"'),('\u201d','"')]:
    body=body.replace(old,new)
page.write_text(body,encoding='utf-8')
agents=PACKAGE/'AGENTS.md'
body=agents.read_text(encoding='utf-8')
body+='\n## Local package assurance\n\nThis is a locally generated, noncanonical reviewable draft. Codex is the sole\nactive provider. Claude and Grok were skipped with zero attempts under the\nowner-authorized waiver. The frozen local no-tools self-audit is not independent\nexternal review. Independent review, source/version verification, qualified\nadoption profiles and executable conformance remain holds. Direct HTTP was\nnot attempted under the owner-reported sandbox restriction. No remote\navailability is established by this package. Read the full holds in spec.yaml.\n'
agents.write_text(body,encoding='utf-8')

queue=HERE/'source-verification.csv'
with queue.open(encoding='utf-8',newline='') as h:
    reader=csv.DictReader(h); fields=reader.fieldnames; rows=list(reader)
for row in rows:
    row['notes']='Selected primary sections reviewed by Codex via browser; not independent verification. Direct HTTP not attempted under owner-reported sandbox block. No status measured. See source-review.md; coordinator checker pending.'
with queue.open('w',encoding='utf-8',newline='') as h:
    writer=csv.DictWriter(h,fieldnames=fields,lineterminator='\n'); writer.writeheader(); writer.writerows(rows)

result=read(HERE/'synthesis.result.json')
validation=read(HERE/'synthesis.validation.json')
adj=read(HERE/'adjudication.json')
manifest=read(PACKAGE/'publication.json')
spec=json.loads((PACKAGE/'spec.yaml').read_text(encoding='utf-8').split('\n',1)[1])
freeze=read(HERE/'audit-freeze.json')
for name,expected in freeze['sha256'].items(): assert digest(HERE/name)==expected,name
audit=read(HERE/'adjudication-run.manifest.json')
assert audit['output_sha256']==digest(HERE/'synthesis-plan.json')
assert audit['audit_memo_sha256']==digest(HERE/'no-tools-audit.md')
assert validation['valid'] and not adj['critical_conflicts']
assert manifest['model_id']=='WM-PER-009' and manifest['slug']==SLUG
assert manifest['review_state']=='reviewable-draft' and not manifest['canonical_publishable']
assert manifest['synthesis_sha256']==spec['publication']['synthesisSha256']==digest(HERE/'synthesis.result.json')
assert manifest['statistics']==validation['counts']
assert spec['structure']==result['structure'] and spec['serviceLayers']==result['service_layers']
assert spec['functions']==result['functions'] and spec['composition']==result['composition']
assert manifest['providers']==['codex'] and set(manifest['waived_providers'])=={'claude','grok'}
assert manifest['publication_holds']==spec['researchAdjudication']['publicationHolds']
for hold in manifest['publication_holds']:
    import html
    assert html.escape(hold) in page.read_text(encoding='utf-8')
for folder in (HERE,PACKAGE):
    for file in folder.iterdir():
        if file.is_file():
            body=file.read_text(encoding='utf-8')
            assert not re.search('[\u2010-\u2015\u2018-\u201f\u00ab\u00bb]',body),file
            assert body.isascii(),file
checker=(ROOT/'research/runs/wm-pol-017/check_sources.py').read_text(encoding='utf-8').replace('WM-POL-017','WM-PER-009')
assert (HERE/'check_sources.py').read_text(encoding='utf-8')==checker
report=dict(model_id='WM-PER-009',sequence=262,checked_at=NOW,valid=True,critical_conflicts=0,counts=validation['counts'],synthesis_sha256=digest(HERE/'synthesis.result.json'),package_files={f.name:digest(f) for f in PACKAGE.iterdir() if f.is_file()},checks=['Research schema and semantic validation passed','Frozen audit evidence and plan/memo digests match','Publication identity, statistics and synthesis digest match','Structure, functions, composition and service rules equal synthesis','Noncanonical review state, provider waiver and all holds visible','ASCII punctuation in all local run and publication files','Source checker equals completed example with model ID substitution'],http_attempt_count=0,http_200_count=0,http_limitation='Direct HTTP not attempted under owner-reported sandbox block; coordinator must run checker outside sandbox.')
write('local-package.validation.json',report)
(HERE/'HANDOFF.md').write_text('''# WM-PER-009 local publication handoff

Sequence 262 is complete through local package generation only.
Validation: valid. Critical conflicts: zero.
Counts: 8 primary sources, 6 bundles, 12 layers, 12 findings, 36 questions,
12 artifacts and 6 proposed local functions.

Package: `publications/wm-per-009-skill-competency-definition/`.
Files: spec.yaml, publication.json, AGENTS.md and index.html.
Research state: reviewable-draft, noncanonical. See local-package.validation.json.

The current registry name and scheme-scoped definition boundary were retained.
Legacy K1 was reconciled without importing attribution, capacity or conformance.
The unreviewed supplement was read as leads only and not edited. Assessment,
position and credential masters retain the ownership stated in the relation ledger.

Claude and Grok were skipped with zero attempts under the owner override and
single-provider waiver. Codex conducted source-grounded authoring and a separate
frozen no-tools self-audit. Repository adjudication PLAN_SCHEMA and helpers were
used locally; the provider-launching adjudication CLI was not invoked.

Holds: independent external review; source/version and licensing verification;
qualified scheme/adoption review; executable nested schemas and conformance.
Synthesis also preserves the repository's additional waiver hold.
Browser-selected primary evidence is documented in source-review.md. ESCO's
dynamic interface reported a temporary issue. Living pages are not dataset pins.

Direct HTTP checks were not attempted under the owner-reported sandbox block.
No HTTP status was measured. Run check_sources.py outside the sandbox to write
source-http-checks.json. This checker matches wm-pol-017 except for model ID.
HTTP success alone does not close substantive source or version holds. The audit
freeze preserves the pre-check report; any later report change must be recorded
as post-audit verification rather than silently treated as frozen input.

Only this run directory and the named publication directory were written.
Shared bookkeeping and LOG-ROW.md integration are the coordinator's work.
No Git command, deployment, server action or external-provider pass was run.

Validation used the bundled interpreter:
`C:/Users/archi/.cache/codex-runtimes/codex-primary-runtime/dependencies/python/python.exe`
with PYTHONDONTWRITEBYTECODE=1 and the existing read-only dependency copy:
`R:/02_PROJECTS/02_Meta_Models_Platforms/Ver.cy/current/archives/codex-sessions/enterprise-vercy-apple-google-openai-2026-09-21/work/pydeps`.
No dependency installation or repository-tool modification was needed.
''',encoding='utf-8')
(HERE/'LOG-ROW.md').write_text('| 2026-10-06 | WM-PER-009 local publication | complete | Sequence 262 Skill / Competency Definition written to publications/wm-per-009-skill-competency-definition as a noncanonical reviewable draft. Codex source-grounded research, separate frozen no-tools self-audit, local adjudication and synthesis completed; validation valid, zero critical conflicts. 8 primary sources, 6 bundles, 12 layers, 12 findings, 36 questions, 12 artifacts and 6 proposed local functions. Claude and Grok skipped with zero attempts under the owner-authorized waiver. Scheme-scoped definitions, optional levels, typed composition and qualified mappings preserve external assessment, position and credential ownership. Legacy K1 reconciled and unreviewed supplement checked as leads only. Direct HTTP not attempted under the owner-reported sandbox restriction; no status measured, coordinator checker ready. Independent-review, source/version, qualified adoption and executable-conformance holds remain. Shared bookkeeping deferred to the coordinator. |\n',encoding='utf-8')
print(json.dumps(dict(valid=True,critical_conflicts=0,counts=validation['counts'],publication=str(PACKAGE),holds=len(manifest['publication_holds'])),indent=2))
