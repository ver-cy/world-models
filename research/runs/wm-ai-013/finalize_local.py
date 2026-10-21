"""Verify and finalize only the WM-AI-013 run and publication package."""
import csv
import hashlib
import html
import json
import re
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
PACKAGE = ROOT/'publications/wm-ai-013-ablation-study'

def read(path):
    return json.loads(path.read_text(encoding='utf-8'))

def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()

def write(name,obj):
    (HERE/name).write_text(json.dumps(obj,ensure_ascii=True,indent=2)+'\n',encoding='utf-8')

# Only display punctuation is normalized. Frozen research bytes stay unchanged.
replacements={'\u2010':'-','\u2011':'-','\u2012':'-','\u2013':'-','\u2014':'-','\u2015':'-','\u2018':"'",'\u2019':"'",'\u201c':'"','\u201d':'"','\u00ab':'"','\u00bb':'"','\u2026':'...','\u00b7':'-','\u2190':'&lt;-'}
page_path=PACKAGE/'index.html'
page=page_path.read_text(encoding='utf-8')
for old,new in replacements.items():
    page=page.replace(old,new)
page_path.write_text(page,encoding='utf-8')
agents_path=PACKAGE/'AGENTS.md'
agents=agents_path.read_text(encoding='utf-8')
if '## Local package assurance' not in agents:
    agents+='\n## Local package assurance\n\nGenerated locally as a noncanonical reviewable draft. Codex is the sole active\nprovider. Claude and Grok were skipped with zero attempts under the owner\nwaiver; the separate no-tools self-audit is not independent external review.\nIndependent review, live source/version verification, statistical-method\nprofile review, executable conformance and adoption policy remain holds.\nDirect HTTP checks were unattempted in this sandbox and no status was measured.\nSee researchAdjudication.publicationHolds in spec.yaml for the full holds.\nPackage generation establishes no remote availability or deployment status.\n'
    agents_path.write_text(agents,encoding='utf-8')

queue=HERE/'source-verification.csv'
with queue.open(encoding='utf-8-sig',newline='') as f:
    reader=csv.DictReader(f)
    fields=reader.fieldnames
    rows=list(reader)
for row in rows:
    row['notes']='Selected web-service evidence reviewed locally by Codex; not independent verification. Direct HTTP unattempted under owner-reported sandbox restriction; status unmeasured. See source-review.md. '+('Primary research abstract only; full paper not reviewed.' if row['source_id']=='SRC-007' else 'Only selected sections reviewed; version and applicability remain open.')
with queue.open('w',encoding='utf-8',newline='') as f:
    writer=csv.DictWriter(f,fieldnames=fields,lineterminator='\n')
    writer.writeheader()
    writer.writerows(rows)

result=read(HERE/'synthesis.result.json')
validation=read(HERE/'synthesis.validation.json')
adjudication=read(HERE/'adjudication.json')
manifest=read(PACKAGE/'publication.json')
spec=json.loads((PACKAGE/'spec.yaml').read_text(encoding='utf-8').split('\n',1)[1])
freeze=read(HERE/'audit-freeze.json')
audit=read(HERE/'adjudication-run.manifest.json')
for name,expected in freeze['sha256'].items():
    assert digest(HERE/name)==expected, 'Frozen evidence changed: '+name
assert audit['output_sha256']==digest(HERE/'synthesis-plan.json')
assert audit['audit_memo_sha256']==digest(HERE/'no-tools-audit.md')
assert validation['valid'] and not adjudication['critical_conflicts']
assert adjudication['input_sha256']['codex']==digest(HERE/'codex.result.json')
assert manifest['synthesis_sha256']==spec['publication']['synthesisSha256']==digest(HERE/'synthesis.result.json')
assert manifest['statistics']==validation['counts']==spec['statistics']
assert manifest['review_state']=='reviewable-draft' and not manifest['canonical_publishable']
assert not spec['publication']['publishableCanonical']
assert manifest['providers']==['codex'] and set(manifest['waived_providers'])=={'claude','grok'}
assert spec['model']==result['model'] and spec['structure']==result['structure']
assert spec['functions']==result['functions'] and spec['composition']==result['composition']
assert spec['serviceLayers']==result['service_layers'] and spec['sources']==result['sources']
assert manifest['publication_holds']==spec['researchAdjudication']['publicationHolds']==adjudication['publication_holds']
decoded_page=html.unescape(page)
for hold in manifest['publication_holds']:
    assert hold in decoded_page, 'Missing visible hold'
for name in ('spec.yaml','publication.json','AGENTS.md','index.html'):
    text=(PACKAGE/name).read_text(encoding='utf-8')
    assert not re.search('[\u2010-\u2015\u2018\u2019\u201c\u201d\u00ab\u00bb]',text), name+' punctuation'
assert (HERE/'check_sources.py').read_text(encoding='utf-8')==(ROOT/'research/runs/wm-pol-017/check_sources.py').read_text(encoding='utf-8').replace('WM-POL-017','WM-AI-013')
assert not any(HERE.glob('*.result.json.tmp'))

handoff='''# WM-AI-013 local package handoff

Sequence 251 only: Ablation Study is complete through local package generation.
Validation is valid with zero critical conflicts: 8 sources, 6 bundles, 12 layers,
12 findings, 48 questions, 12 artifacts and 6 proposed local functions.

Package: publications/wm-ai-013-ablation-study/ with spec.yaml, publication.json,
AGENTS.md and index.html. The package is a noncanonical reviewable-draft.
The publication tool's published field describes the generated distribution;
it does not claim remote deployment. See local-package.validation.json.

Codex authored the source-grounded result. Claude and Grok were skipped with
zero attempts under the owner override and existing single-provider waiver.
A separate local no-tools semantic self-audit used frozen evidence, followed by
PLAN_SCHEMA validation through the repository adjudication helpers. No external
adjudicator was invoked. Fourteen dispositions and zero critical conflicts are
recorded in the plan and adjudication.

The study is a persistent entity distinct from its external runs, corpus,
labels, scorer and results. Common evaluation cases and a shared scorer contract
bound each contrast. Retraining, failures, unmatched pairs, interaction limits,
uncertainty and outcome-informed amendments remain explicit. No experiment was
executed and no empirical effect is claimed.

All 8 URLs supplied selected web-service text; one source was abstract-only.
Direct HTTP was not attempted under the owner-reported sandbox restriction.
Zero HTTP 200 responses were measured, with no known direct statuses. The
coordinator can run check_sources.py outside the sandbox. It is the WM-POL-017
checker with only the model ID changed. A successful HTTP response will not
close substantive source, version or applicability review.

Holds: independent external review; source/version verification; qualified
statistical-method profiles; nested schemas, pinned bindings and executable
conformance; adoption-specific rights, privacy, retention and disclosure policy.
The synthesizer adds a second waiver reminder, so the manifest has six hold
entries covering these five categories. All are visible in the package.

No legacy alias or existing specification reference is present. The expected
card supplement is absent. The registry parent is a candidate conceptual
alignment; no relation row mentions this model. Registry historical provenance
was not counted as provider evidence.

No shared coordinator file was changed. LOG-ROW.md contains the proposed single
table row. No git command, server operation or deployment was performed. The
coordinator owns shared status updates and any later source checks or release.

Validation used the bundled interpreter:
C:/Users/archi/.cache/codex-runtimes/codex-primary-runtime/dependencies/python/python.exe
with -B and PYTHONDONTWRITEBYTECODE=1. Because jsonschema was missing, PYTHONPATH
used the existing read-only dependency copy from WM-POL-017:
R:/02_PROJECTS/02_Meta_Models_Platforms/Ver.cy/current/archives/codex-sessions/enterprise-vercy-apple-google-openai-2026-09-21/work/pydeps
No dependency installation or repository tool modification was required.
'''
(HERE/'HANDOFF.md').write_text(handoff,encoding='utf-8')
(HERE/'LOG-ROW.md').write_text('| 2026-10-21 | WM-AI-013 local publication | complete | Sequence 251 Ablation Study packaged in publications/wm-ai-013-ablation-study/ as a noncanonical reviewable draft. Validation valid; zero critical conflicts. 8 sources, 6 bundles, 12 layers, 12 findings, 48 questions, 12 artifacts and 6 proposed local functions. Codex source-grounded research, separate frozen no-tools self-audit, local adjudication and synthesis completed. Claude and Grok skipped with zero attempts under the existing owner waiver. Common-corpus and common-scorer contrasts preserve intervention semantics, paired outcomes, failures and qualified inference. Independent-review, source/version, statistical-profile, executable-conformance and adoption-policy holds remain. Eight selected web-service readings include one abstract-only source; direct HTTP unattempted and statuses unmeasured, coordinator checker prepared. Shared bookkeeping reserved for the coordinator; stopped after this model. |\n',encoding='utf-8')
write('local-package.validation.json',dict(model_id='WM-AI-013',valid=True,critical_conflicts=0,counts=validation['counts'],review_state=manifest['review_state'],canonical_publishable=False,package=str(PACKAGE.relative_to(ROOT)).replace('\\','/'),checks=['Frozen evidence hashes intact','Audit plan and memo hashes bound','Synthesis digest and package projections agree','Counts agree across validation and package','All holds visible in manifest, spec and human page','Single-provider waiver and noncanonical status preserved','Display punctuation normalized','HTTP checker matches example except model ID'],direct_http_attempted=False,http_statuses_measured=0,publication_holds=len(manifest['publication_holds'])))
print(json.dumps(read(HERE/'local-package.validation.json'),indent=2))
