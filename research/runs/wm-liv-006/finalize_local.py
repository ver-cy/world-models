"""Verify only the WM-LIV-006 local package and write its coordinator handoff."""
import csv
import hashlib
import json
import re
from datetime import datetime, timezone
from pathlib import Path

HERE=Path(__file__).resolve().parent
ROOT=HERE.parents[2]
PACKAGE=ROOT/'publications/wm-liv-006-ecosystem-biome'
def read(path):
    return json.loads(path.read_text(encoding='utf-8'))
def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()
def write(path,value):
    path.write_text(json.dumps(value,ensure_ascii=True,indent=2)+'\n',encoding='utf-8')

# Match the owner's ASCII punctuation constraint in the generated display page.
page=PACKAGE/'index.html'
content=page.read_text(encoding='utf-8')
for old,new in [('\u00b7','-'),('\u2026','...'),('\u2190','&lt;-'),('\u2013','-'),('\u2014','-'),('\u2018',"'"),('\u2019',"'"),('\u201c','"'),('\u201d','"')]:
    content=content.replace(old,new)
page.write_text(content,encoding='utf-8')
agents=PACKAGE/'AGENTS.md'
text=agents.read_text(encoding='utf-8')
if '## Local package assurance' not in text:
    text+='\n## Local package assurance\n\nThis local package is a noncanonical reviewable draft. Codex is the sole active\nprovider. Claude and Grok were skipped under the owner-authorized waiver; the\nseparate no-tools self-audit is not independent external review.\n\nIndependent review, source/version verification, ecological profile review and\nexecutable conformance remain holds. Seven documents exposed readable text and\ntwo official SEEA pages exposed indexed excerpts only. Direct HTTP checks were\nnot attempted under the owner-reported sandbox block; no response status was\nmeasured. See spec.yaml for full publication holds. Local generation establishes\nno remote availability. Record stewardship confers no land or resource rights.\n'
    agents.write_text(text,encoding='utf-8')

queue=HERE/'source-verification.csv'
with queue.open(encoding='utf-8',newline='') as handle:
    reader=csv.DictReader(handle); fields=reader.fieldnames; rows=list(reader)
for row in rows:
    row['notes']='Direct HTTP not attempted; no measured status. Selected claim review by Codex only; see source-review.md. '+('Indexed official excerpt only; full page and normative verification pending.' if row['source_id'] in ('SRC-003','SRC-009') else 'Readable web-tool document; selected sections reviewed, not complete substantive or release verification.')
with queue.open('w',encoding='utf-8',newline='') as handle:
    writer=csv.DictWriter(handle,fieldnames=fields,lineterminator='\n');writer.writeheader();writer.writerows(rows)

result=read(HERE/'synthesis.result.json')
validation=read(HERE/'synthesis.validation.json')
adjudication=read(HERE/'adjudication.json')
manifest=read(PACKAGE/'publication.json')
spec=json.loads((PACKAGE/'spec.yaml').read_text(encoding='utf-8').split('\n',1)[1])
assert validation['valid'] and not adjudication['critical_conflicts']
assert manifest['model_id']=='WM-LIV-006'
assert manifest['synthesis_sha256']==spec['publication']['synthesisSha256']==digest(HERE/'synthesis.result.json')
assert manifest['review_state']=='reviewable-draft' and not manifest['canonical_publishable']
assert spec['structure']==result['structure'] and spec['serviceLayers']==result['service_layers']
assert manifest['statistics']==validation['counts']
assert all(h in spec['researchAdjudication']['publicationHolds'] for h in manifest['publication_holds'])
assert all(h in page.read_text(encoding='utf-8') for h in manifest['publication_holds'])
freeze=read(HERE/'audit-freeze.json')
for name,expected in freeze['sha256'].items():
    assert digest(HERE/name)==expected, name
audit_manifest=read(HERE/'adjudication-run.manifest.json')
assert audit_manifest['output_sha256']==digest(HERE/'synthesis-plan.json')
assert audit_manifest['audit_memo_sha256']==digest(HERE/'no-tools-audit.md')
expected_checker=(ROOT/'research/runs/wm-pol-017/check_sources.py').read_text(encoding='utf-8').replace('WM-POL-017','WM-LIV-006')
assert (HERE/'check_sources.py').read_text(encoding='utf-8')==expected_checker
findings=[f for b in result['structure']['bundles'] for l in b['layers'] for f in l['findings']]
for f in findings:
    names={d['name'] for d in f['data_elements']}
    assert all(set(q['answer_data'])<=names for q in f['questions']),f['id']
for folder in (HERE,PACKAGE):
    for file in folder.iterdir():
        if file.is_file():
            value=file.read_text(encoding='utf-8')
            assert not re.search('[\u2010-\u2015\u2018-\u201f\u00ab\u00bb]',value),file
            assert value.isascii(),file
context=read(HERE/'frozen-input-context.json')
assert digest(ROOT/context['legacy_path'])==context['legacy_sha256']
assert digest(ROOT/context['supplement_path'])==context['supplement_sha256']

report=dict(model_id='WM-LIV-006',checked_at=datetime.now(timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ'),valid=True,critical_conflicts=0,counts=validation['counts'],synthesis_sha256=digest(HERE/'synthesis.result.json'),package_files={f.name:digest(f) for f in PACKAGE.iterdir() if f.is_file()},checks=['Repository research schema and semantic validation','Frozen evidence and no-tools audit input/output digests','Publication identity, counts and synthesis digest','Projected structure and service rules equal synthesis','Visible reviewable state, noncanonical flag and all holds in spec and human page','All question answer fields resolve within their finding','Run and package ASCII punctuation','Legacy and supplement input hashes unchanged','Coordinator HTTP checker matches example except model ID'],http_attempt_count=0,http_status_measured=False)
write(HERE/'local-package.validation.json',report)
(HERE/'HANDOFF.md').write_text('''# WM-LIV-006 local publication handoff

Exactly Ecosystem / Biome, sequence 387, is complete through local package generation.
Validation is valid with zero critical conflicts: 9 sources, 6 bundles, 12 layers,
12 findings, 48 questions, 12 artifacts and 6 proposed local functions.

Package: publications/wm-liv-006-ecosystem-biome/.
Version: 0.3.0-reviewable-draft. Research state: reviewable-draft, noncanonical.
The publisher wrote spec.yaml, publication.json, AGENTS.md and the human index.html.
See local-package.validation.json for package hashes and projection checks.

Claude and Grok were skipped with zero attempts under the existing waiver.
Codex completed source-grounded research and a separate frozen no-tools self-audit.
The repository adjudication helpers and PLAN_SCHEMA were used locally; the
Claude-launching CLI was not invoked. Comparison, synthesis, source queue and
validation used unmodified repository tools.

The entity root is a persistent ecosystem unit. Biomes and types are versioned
classifier references. Epoch is separate from identity, mapping corrections are
separate from ecological change, and condition, type-level risk, capacity, flows
and monetary valuation remain distinct. The legacy P8 specification and unreviewed
supplement were reconciled, not treated as authority. Their hashes are unchanged.

Holds: independent external review; live source/version verification; ecological
and governance profiles; executable schemas, bindings, mappings and conformance.
Seven admitted documents exposed readable web-tool text, with selected sections
reviewed. Two official SEEA pages exposed indexed excerpts only. Full normative
SEEA retrieval and exact classifier/term release verification remain incomplete.

Direct HTTP: zero attempts and no measured response statuses. The sandbox block
is owner-reported, not a fabricated local exception. Run check_sources.py outside
the sandbox as the coordinator. It matches wm-pol-017 except the model ID and will
write source-http-checks.json. HTTP success is not semantic verification. The frozen
audit pack preserves the pre-check state; do not rerun the frozen audit against a
later coordinator-overwritten HTTP report without a new explicit audit phase.

LOG-ROW.md contains the proposed single stream-log row. Shared queue, state, log,
registry and supplements were not changed. No Git, deployment, server or external
provider command was run. Coordinator bookkeeping is still required. Stop after
this model; no next model was started.

Validation used the bundled Python interpreter with PYTHONDONTWRITEBYTECODE=1 and
-B, plus the same read-only dependency copy as wm-pol-017 through PYTHONPATH:
R:/02_PROJECTS/02_Meta_Models_Platforms/Ver.cy/current/archives/codex-sessions/enterprise-vercy-apple-google-openai-2026-09-21/work/pydeps.
No dependency installation or shared tool modification was needed.
''',encoding='utf-8')
(HERE/'LOG-ROW.md').write_text('| 2026-10-07 | WM-LIV-006 local publication | complete | Sequence 387 Ecosystem / Biome packaged in publications/wm-liv-006-ecosystem-biome as a noncanonical reviewable draft. Codex source-grounded research, separate frozen no-tools self-audit, local adjudication and synthesis completed; validation valid, zero critical conflicts. 9 sources, 6 bundles, 12 layers, 12 findings, 48 questions, 12 artifacts and 6 proposed local functions. Claude and Grok skipped with zero attempts under the owner-authorized single-provider waiver. Persistent ecosystem unit identity, referenced biome/type concepts, qualified observations, map correction versus ecological change, scoped condition and risk, physical capacity and controlled evidence views preserve external masters. Seven readable source documents and two official indexed-excerpt sources; direct HTTP unattempted under owner-reported sandbox block, no response status measured, coordinator checker supplied. Independent-review, source/version, ecological-profile and executable-conformance holds remain. Shared bookkeeping reserved for the coordinator; stopped after this model. |\n',encoding='utf-8')
print(json.dumps(dict(valid=True,critical_conflicts=0,counts=validation['counts'],publication=str(PACKAGE)),indent=2))
