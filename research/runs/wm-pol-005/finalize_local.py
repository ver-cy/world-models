"""Verify and hand off only the Treaty run and its local package."""
import csv
import hashlib
import json
import re
from datetime import datetime, timezone
from pathlib import Path

HERE=Path(__file__).resolve().parent
ROOT=HERE.parents[2]
PACKAGE=ROOT/'publications/wm-pol-005-treaty'
NOW=datetime.now(timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ')

def read(path):
    return json.loads(path.read_text(encoding='utf-8'))
def write(name,value):
    (HERE/name).write_text(json.dumps(value,ensure_ascii=True,indent=2)+'\n',encoding='utf-8')
def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()

# Normalize generated display punctuation without changing frozen research.
page=PACKAGE/'index.html'
content=page.read_text(encoding='utf-8')
for old,new in [('\u00b7','-'),('\u2026','...'),('\u2190','&lt;-'),('\u2013','-'),('\u2014','-'),('\u2018',"'"),('\u2019',"'"),('\u201c','"'),('\u201d','"')]:
    content=content.replace(old,new)
page.write_text(content,encoding='utf-8')
agents=PACKAGE/'AGENTS.md'
text=agents.read_text(encoding='utf-8')
if '## Local package assurance' not in text:
    text+='\n## Local package assurance\n\nGenerated locally as a noncanonical reviewable draft. The publication lifecycle\nfield records package generation, not verified remote availability. Codex is the\nsole active provider; Claude and Grok were skipped under the owner waiver. The\nseparate no-tools self-audit is not independent external review.\n\nIndependent review, source/version verification, legal-profile review and\nexecutable conformance remain holds. Direct HTTP was not attempted under the\nowner-reported sandbox restriction; no HTTP status was measured. Selected\nbrowser evidence and its limits are recorded in the research dossier.\n'
    agents.write_text(text,encoding='utf-8')

queue=HERE/'source-verification.csv'
with queue.open(encoding='utf-8',newline='') as handle:
    reader=csv.DictReader(handle); fields=reader.fieldnames; rows=list(reader)
for row in rows:
    row['live_status']='direct-http-unmeasured'
    row['version_status']='label-reviewed-currentness-unverified'
    row['claim_support_status']='selected-claims-reviewed-by-codex'
    row['notes']='Browser content reviewed in selected passages; see source-review.md. Zero direct HTTP attempts under owner-reported sandbox block. Independent verification, applicability and licensing remain open.'
    if row['source_id']=='SRC-007':
        row['notes']+=' Partly garbled PDF extraction; narrow terminology admission only.'
with queue.open('w',encoding='utf-8',newline='') as handle:
    writer=csv.DictWriter(handle,fieldnames=fields,lineterminator='\n');writer.writeheader();writer.writerows(rows)

result=read(HERE/'synthesis.result.json')
validation=read(HERE/'synthesis.validation.json')
adjudication=read(HERE/'adjudication.json')
publication=read(PACKAGE/'publication.json')
spec=json.loads((PACKAGE/'spec.yaml').read_text(encoding='utf-8').split('\n',1)[1])
synthesis_digest=digest(HERE/'synthesis.result.json')
assert validation['valid'] and not adjudication['critical_conflicts']
assert publication['model_id']==spec['metaModel']['id']=='WM-POL-005'
assert publication['synthesis_sha256']==spec['publication']['synthesisSha256']==synthesis_digest
assert publication['review_state']=='reviewable-draft' and not publication['canonical_publishable']
assert publication['providers']==['codex'] and set(publication['waived_providers'])=={'claude','grok'}
assert publication['statistics']==validation['counts']==spec['statistics']
assert spec['structure']==result['structure'] and spec['serviceLayers']==result['service_layers']
assert spec['functions']==result['functions'] and spec['composition']==result['composition']
assert publication['publication_holds']==spec['researchAdjudication']['publicationHolds']
assert all(hold in page.read_text(encoding='utf-8') for hold in publication['publication_holds'])
freeze=read(HERE/'audit-freeze.json')
for name,expected in freeze['sha256'].items():
    assert digest(HERE/name)==expected, name
audit_manifest=read(HERE/'adjudication-run.manifest.json')
assert audit_manifest['output_sha256']==digest(HERE/'synthesis-plan.json')
assert audit_manifest['audit_memo_sha256']==digest(HERE/'no-tools-audit.md')
assert (HERE/'check_sources.py').read_text(encoding='utf-8')==(ROOT/'research/runs/wm-pol-017/check_sources.py').read_text(encoding='utf-8').replace('WM-POL-017','WM-POL-005')
for file in PACKAGE.iterdir():
    if file.is_file():
        content=file.read_text(encoding='utf-8')
        assert not re.search('[\u2010-\u2015\u2018-\u201f\u00ab\u00bb]',content),file
        assert content.isascii(), (file, sorted(set(c for c in content if not c.isascii())))
write('local-package.validation.json',dict(model_id='WM-POL-005',sequence=265,checked_at=NOW,valid=True,critical_conflicts=0,counts=validation['counts'],synthesis_sha256=synthesis_digest,package_files={f.name:digest(f) for f in PACKAGE.iterdir() if f.is_file()},checks=['Repository research schema and semantic validation','Frozen evidence hashes and validated local adjudication plan','Publication identity, counts and synthesis digest','Projected structure, service rules, functions and composition equal synthesis','Noncanonical review state, sole active provider and visible holds','Generated package ASCII punctuation','Coordinator HTTP checker equals example except model ID'],source_http_attempt_count=0,http_200_count=0,http_limitation='No direct HTTP status measured; owner-reported sandbox restriction.'))

(HERE/'HANDOFF.md').write_text('''# WM-POL-005 local publication handoff

Exactly Treaty, queue sequence 265, is complete through local package generation.
Validation is valid with zero critical conflicts. Counts: 7 primary sources from
4 organizations, 6 bundles, 12 layers, 12 findings, 36 questions, 12 artifacts
and 6 proposed local functions.

Package: `publications/wm-pol-005-treaty/`, version 0.1.0.
The package contains spec.yaml, publication.json, AGENTS.md and index.html.
Review state: reviewable-draft, noncanonical. The generated publication lifecycle
does not establish remote availability. See local-package.validation.json.

The legacy A15 specification and unreviewed supplement were reconciled as leads.
Treaty is narrowed to a persistent agreement entity; membership and diplomatic
mission lifecycles remain external. Domestic approval is separate from
international consent, and party-specific force, reservations, amendments and
cessation retain evidence and uncertainty. No legacy conformance claim survives.

Claude and Grok were skipped with zero attempts under the explicit owner override
and existing single-provider waiver. Codex source-grounded research, the separate
frozen no-tools self-audit, PLAN_SCHEMA validation, deterministic synthesis and
repository validation completed. This is not independent external review.

Holds: independent review; live source/version and licensing verification;
qualified treaty/legal-profile applicability; executable instance schemas,
neighbor bindings, mappings and conformance. Four substantive holds are in the
plan; synthesis adds the standard waiver reminder as a fifth manifest entry.

Direct HTTP was not attempted under the owner-reported sandbox restriction.
No HTTP status was measured: zero attempts, zero measured HTTP 200 responses.
Browser review of selected source text is documented in source-review.md. The
reservations PDF extraction was partly garbled and admitted only narrowly.
The coordinator can run `python research/runs/wm-pol-005/check_sources.py`
outside the sandbox; it matches the WM-POL-017 checker except the model ID.
HTTP success alone will not close substantive applicability or source holds.

Only this run and its publication folder were written. No git command, shared
checkpoint update, registry or supplement edit, server operation or deployment
was performed. LOG-ROW.md supplies the single row for coordinator integration.
No other model was researched or published in this task.

Validation used the bundled Python interpreter with the existing read-only
jsonschema dependency copy through PYTHONPATH:
`R:/02_PROJECTS/02_Meta_Models_Platforms/Ver.cy/current/archives/codex-sessions/enterprise-vercy-apple-google-openai-2026-09-21/work/pydeps`.
Python bytecode writes were disabled. No tool or dependency was modified.
''',encoding='utf-8')
(HERE/'LOG-ROW.md').write_text('| 2026-10-06 | WM-POL-005 local publication | complete | Sequence 265 Treaty written to publications/wm-pol-005-treaty as a noncanonical reviewable draft. Codex source-grounded research and separate frozen no-tools self-audit completed; validation valid, zero critical conflicts. 7 primary sources from 4 organizations, 6 bundles, 12 layers, 12 findings, 36 questions, 12 artifacts and 6 proposed local functions. Claude and Grok skipped with zero attempts under the owner-authorized waiver. Legacy scope narrowed to one treaty; domestic approval, international consent, participant-specific force, qualifications and later changes remain distinct. Direct HTTP unmeasured with zero attempts under the owner-reported sandbox restriction; browser evidence and coordinator checker provided. Independent-review, source/version, legal-profile and executable-conformance holds remain visible. Shared bookkeeping deferred to the coordinator. |\n',encoding='utf-8')

# Check all run text after handoff generation without mutating frozen evidence.
for file in HERE.iterdir():
    if file.is_file() and file.suffix in {'.json','.md','.py','.csv'}:
        content=file.read_text(encoding='utf-8')
        assert not re.search('[\u2010-\u2015\u2018-\u201f\u00ab\u00bb]',content),file
print(json.dumps(dict(valid=True,model_id='WM-POL-005',critical_conflicts=0,counts=validation['counts'],publication=str(PACKAGE),review_state=publication['review_state'])))
