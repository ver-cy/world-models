"""Verify and finalize only this model's local package and handoff."""
import csv
import hashlib
import json
import re
from datetime import datetime, timezone
from pathlib import Path

HERE=Path(__file__).resolve().parent
ROOT=HERE.parents[2]
PACKAGE=ROOT/'publications/wm-dat-011-knowledge-graph'
NOW=datetime.now(timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ')
def read(path): return json.loads(path.read_text(encoding='utf-8'))
def digest(path): return hashlib.sha256(path.read_bytes()).hexdigest()
def write(name,value): (HERE/name).write_text(json.dumps(value,ensure_ascii=True,indent=2)+'\n',encoding='utf-8')

# The publisher generates display punctuation. Normalize only this package.
page=PACKAGE/'index.html'
text=page.read_text(encoding='utf-8')
for old,new in [('\u00b7','-'),('\u2026','...'),('\u2190','&lt;-'),('\u2013','-'),('\u2014','-'),('\u2018',"'"),('\u2019',"'"),('\u201c','"'),('\u201d','"')]:
    text=text.replace(old,new)
page.write_text(text,encoding='utf-8')
agents=PACKAGE/'AGENTS.md'
text=agents.read_text(encoding='utf-8')
text+='\n## Local research assurance\n\nThis local package is a noncanonical reviewable draft. Codex is the sole active\nprovider. Claude and Grok were skipped with zero attempts under the owner waiver.\nThe separate frozen no-tools Codex self-audit is not independent external review.\nIndependent review, source/version checks, adoption policies and executable\nconformance remain holds; see spec.yaml for their full wording.\nDirect HTTP was not attempted in the sandbox and no status was measured.\nLocal package generation does not establish remote availability.\n\nPreserving history means retaining permitted continuity evidence, not indefinite\nretention of protected payloads. The model-specific disposal policy governs\nwhat can remain after an authorized deletion.\n'
agents.write_text(text,encoding='utf-8')

queue=HERE/'source-verification.csv'
with queue.open(encoding='utf-8',newline='') as handle:
    reader=csv.DictReader(handle); fields=reader.fieldnames; rows=list(reader)
for row in rows:
    row['live_status']='unverified'
    row['version_status']='unverified'
    row['claim_support_status']='selected-sections-reviewed-by-codex'
    row['notes']='Official browser content reviewed as described in source-review.md. Direct HTTP not attempted; status unmeasured. Exact revision/errata and independent claim checks remain open.'
    if row['source_id']=='SRC-008': row['notes']+=' NIST review limited to landing-page abstract and metadata; PDF not reviewed.'
with queue.open('w',encoding='utf-8',newline='') as handle:
    writer=csv.DictWriter(handle,fieldnames=fields,lineterminator='\n'); writer.writeheader(); writer.writerows(rows)

result=read(HERE/'synthesis.result.json')
validation=read(HERE/'synthesis.validation.json')
adjudication=read(HERE/'adjudication.json')
manifest=read(PACKAGE/'publication.json')
spec=json.loads((PACKAGE/'spec.yaml').read_text(encoding='utf-8').split('\n',1)[1])
freeze=read(HERE/'audit-freeze.json')
for name,expected in freeze['sha256'].items(): assert digest(HERE/name)==expected,name
assert digest(ROOT/'tools/adjudicate_model_research.py')==freeze['adjudication_tool_sha256']
assert validation['valid'] and not adjudication['critical_conflicts']
assert manifest['model_id']==spec['metaModel']['id']=='WM-DAT-011'
assert manifest['synthesis_sha256']==spec['publication']['synthesisSha256']==digest(HERE/'synthesis.result.json')
assert manifest['review_state']=='reviewable-draft' and not manifest['canonical_publishable']
assert manifest['providers']==['codex'] and set(manifest['waived_providers'])=={'claude','grok'}
assert manifest['statistics']==validation['counts']==spec['statistics']
for src,dst in [('model','model'),('sources','sources'),('structure','structure'),('functions','functions'),('composition','composition'),('service_layers','serviceLayers'),('coverage','coverage')]: assert spec[dst]==result[src],src
assert manifest['publication_holds']==spec['researchAdjudication']['publicationHolds']
assert all(hold in (PACKAGE/'index.html').read_text(encoding='utf-8') for hold in manifest['publication_holds'])
expected_checker=(ROOT/'research/runs/wm-pol-017/check_sources.py').read_text(encoding='utf-8').replace('WM-POL-017','WM-DAT-011')
assert (HERE/'check_sources.py').read_text(encoding='utf-8')==expected_checker
for directory in (HERE,PACKAGE):
    for file in directory.iterdir():
        if file.is_file():
            content=file.read_text(encoding='utf-8')
            assert not re.search('[\u2010-\u2015\u2018-\u201f\u00ab\u00bb]',content),file
            assert content.isascii(),file

report=dict(model_id='WM-DAT-011',checked_at=NOW,valid=True,critical_conflicts=0,counts=validation['counts'],synthesis_sha256=digest(HERE/'synthesis.result.json'),package_files={file.name:digest(file) for file in PACKAGE.iterdir() if file.is_file()},checks=['Repository structural and semantic validation','Frozen audit inputs and adjudication helper digest','Publication identity, counts, synthesis digest and full data projection','Codex-only reviewable state and visible holds','ASCII content and plain punctuation','Coordinator source checker matches reference except model ID'],direct_http_attempts=0,http_status_measured=False)
write('local-package.validation.json',report)
(HERE/'HANDOFF.md').write_text('''# WM-DAT-011 local publication handoff

Sequence 294, Knowledge Graph, completed through local reviewable-draft package
generation. Validation is valid with zero critical conflicts: 8 primary sources
from 3 organizations, 6 bundles, 12 layers, 12 findings, 48 questions, 48 candidate
answer fields, 12 artifacts and 6 proposed local functions.

Package: publications/wm-dat-011-knowledge-graph/ with spec.yaml,
publication.json, AGENTS.md and index.html. See local-package.validation.json
for package hashes, projection checks and validation evidence.

Claude and Grok were skipped with zero attempts under the existing waiver.
Codex source-grounded research was frozen before a separate no-tools self-audit.
The audit used repository PLAN_SCHEMA and helpers locally; no external provider
CLI was invoked. Fourteen dispositions and no critical conflicts were recorded.
The draft remains noncanonical. Independent external review, source/version
verification, adoption-profile review and executable-conformance holds remain.

Selected official browser-rendered sections support the claims. NIST was limited
to the official abstract and metadata. Direct HTTP was not attempted under the
owner-reported restriction, so no HTTP statuses were measured. The coordinator
can run check_sources.py outside the sandbox. It matches WM-POL-017 exactly
except for this model ID. HTTP success alone does not close claim, version,
errata or applicability verification. source-verification.csv remains open.

Registry identity and relation context are frozen in registry-context.json.
No legacy alias or source is registered, and no relation ledger rows exist.
The ontology parent is reconciled as a proposed reference, not inheritance.
The unreviewed supplement was verified selectively and left unchanged; its
no-properties assertion was rejected for logical graph properties.

All writes were confined to this run and its publication folder. Shared state,
log, status, registry and supplement files were not edited. LOG-ROW.md contains
the coordinator-ready row. No Git command, deployment or server operation was
performed. No other model was processed.

Validation used the bundled Python interpreter with -B and
PYTHONDONTWRITEBYTECODE=1. jsonschema was loaded read-only through PYTHONPATH:
R:/02_PROJECTS/02_Meta_Models_Platforms/Ver.cy/current/archives/codex-sessions/enterprise-vercy-apple-google-openai-2026-09-21/work/pydeps
Interpreter:
C:/Users/archi/.cache/codex-runtimes/codex-primary-runtime/dependencies/python/python.exe

No blocking problem remains for local reviewable-draft packaging. Coordinator
integration and source checks remain outside this completed model-local task.
''',encoding='utf-8')
(HERE/'LOG-ROW.md').write_text('| 2026-10-06 | WM-DAT-011 local publication | complete | Sequence 294 Knowledge Graph written to publications/wm-dat-011-knowledge-graph as a noncanonical reviewable draft. Codex source-grounded research, separate frozen no-tools self-audit, local adjudication and synthesis completed; validation valid, zero critical conflicts. 8 primary sources, 6 bundles, 12 layers, 12 findings, 48 questions, 12 artifacts and 6 proposed local functions. Claude and Grok skipped with zero attempts under the owner-authorized single-provider waiver. Persistent graph identity, scoped assertions, reviewed identity links and pinned evidence preserve ontology, dataset, entity, lineage and engine masters. Independent-review, source/version, adoption-profile and executable-conformance holds remain. Direct HTTP not attempted under the owner-reported sandbox restriction; no status measured and coordinator checker prepared. Shared bookkeeping deferred to the coordinator. |\n',encoding='utf-8')
print(json.dumps(dict(valid=True,critical_conflicts=0,counts=validation['counts'],package=str(PACKAGE))))
