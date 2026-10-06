"""Check the generated package and write only this model's handoff artifacts."""
import csv
import hashlib
import html
import json
import re
from datetime import datetime, timezone
from pathlib import Path

HERE=Path(__file__).resolve().parent
ROOT=HERE.parents[2]
PACKAGE=ROOT/'publications/wm-ear-011-land-cover-land-use'
NOW=datetime.now(timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ')

def read(path):
    return json.loads(path.read_text(encoding='utf-8'))
def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()
def write(path,value):
    path.write_text(json.dumps(value,ensure_ascii=True,indent=2)+'\n',encoding='utf-8')

# Normalize the generator's display punctuation without changing frozen research.
page=PACKAGE/'index.html'
content=page.read_text(encoding='utf-8')
for old,new in [('\u00b7','-'),('\u2026','...'),('\u2190','&lt;-'),('\u2010','-'),('\u2011','-'),('\u2012','-'),('\u2013','-'),('\u2014','-'),('\u2015','-'),('\u2018',"'"),('\u2019',"'"),('\u201c','"'),('\u201d','"'),('\u00ab','"'),('\u00bb','"')]:
    content=content.replace(old,new)
page.write_text(content,encoding='utf-8')
agents=PACKAGE/'AGENTS.md'
text=agents.read_text(encoding='utf-8')
text+='\n## Local package assurance\n\nThis package was generated locally as a noncanonical reviewable draft. Its\npublished lifecycle value describes the package, not remote availability.\nClaude and Grok were skipped with zero attempts under the owner-authorized\nwaiver. The separate local Codex no-tools self-audit is not independent review.\n\nIndependent review, live source/version verification, qualified adoption\nprofiles and executable conformance remain holds. Eight primary sources have\nselected browser evidence; direct HTTP was not attempted under the owner-reported\nsandbox block, and no HTTP status was measured. See spec.yaml for full holds.\n'
agents.write_text(text,encoding='utf-8')

queue=HERE/'source-verification.csv'
with queue.open(encoding='utf-8',newline='') as h:
    reader=csv.DictReader(h); fields=reader.fieldnames; rows=list(reader)
for row in rows:
    row['live_status']='unverified'
    row['version_status']='unverified'
    row['claim_support_status']='selected-claims-reviewed-by-codex'
    row['notes']='Selected browser evidence only; see source-review.md. Direct HTTP not attempted under owner-reported sandbox block; no status measured. Coordinator checker prepared. Current version, license, applicability and independent review remain open.'
with queue.open('w',encoding='utf-8',newline='') as h:
    writer=csv.DictWriter(h,fieldnames=fields,lineterminator='\n'); writer.writeheader(); writer.writerows(rows)

result=read(HERE/'synthesis.result.json')
validation=read(HERE/'synthesis.validation.json')
adjudication=read(HERE/'adjudication.json')
manifest=read(PACKAGE/'publication.json')
spec=json.loads((PACKAGE/'spec.yaml').read_text(encoding='utf-8').split('\n',1)[1])
assert validation['valid'] and not adjudication['critical_conflicts']
assert manifest['model_id']==spec['metaModel']['id']=='WM-EAR-011'
assert manifest['synthesis_sha256']==spec['publication']['synthesisSha256']==digest(HERE/'synthesis.result.json')
assert manifest['review_state']=='reviewable-draft' and not manifest['canonical_publishable']
assert manifest['providers']==['codex'] and manifest['waived_providers']==['claude','grok']
assert manifest['statistics']==validation['counts']==spec['statistics']
for target,key in [('structure','structure'),('functions','functions'),('composition','composition'),('serviceLayers','service_layers'),('sources','sources')]:
    assert spec[target]==result[key]
assert manifest['publication_holds']==spec['researchAdjudication']['publicationHolds']
decoded_page=html.unescape(page.read_text(encoding='utf-8'))
assert all(hold in decoded_page for hold in manifest['publication_holds'])
freeze=read(HERE/'audit-freeze.json')
for name,expected in freeze['sha256'].items():
    assert digest(HERE/name)==expected, name
audit=read(HERE/'adjudication-run.manifest.json')
assert audit['output_sha256']==digest(HERE/'synthesis-plan.json')
assert audit['audit_memo_sha256']==digest(HERE/'no-tools-audit.md')
assert (HERE/'check_sources.py').read_bytes()==(ROOT/'research/runs/wm-pol-017/check_sources.py').read_bytes().replace(b'WM-POL-017',b'WM-EAR-011')
for b in result['structure']['bundles']:
    for layer in b['layers']:
        for f in layer['findings']:
            field_names={d['name'] for d in f['data_elements']}
            assert all(set(q['answer_data'])<=field_names for q in f['questions'])
for file in PACKAGE.iterdir():
    content=file.read_text(encoding='utf-8')
    assert content.isascii(),file
    assert not re.search('[\u2010-\u2015\u2018-\u201f\u00ab\u00bb]',content),file
report=dict(model_id='WM-EAR-011',checked_at=NOW,valid=True,critical_conflicts=0,counts=validation['counts'],synthesis_sha256=digest(HERE/'synthesis.result.json'),package_files={p.name:digest(p) for p in PACKAGE.iterdir()},checks=['Repository JSON Schema and semantic validation','Frozen inputs and adjudication memo/plan hashes','Publication identity, provider mode, counts and synthesis digest','Source, structure, function, composition and service projections equal synthesis','Noncanonical reviewable state and holds in manifest, spec, human page and AGENTS.md','Question answer_data resolves to candidate field names','ASCII package punctuation','Source checker equals example except model ID'],http_status_measured=False,direct_http_attempts=0)
write(HERE/'local-package.validation.json',report)
(HERE/'HANDOFF.md').write_text('''# WM-EAR-011 local publication handoff

Exactly WM-EAR-011, queue sequence 296, completed through local package creation.
Validation is valid with zero critical conflicts: 8 primary sources, 6 bundles,
12 layers, 12 findings, 48 questions, 12 artifacts and 6 proposed local functions.

Package: `publications/wm-ear-011-land-cover-land-use/` with `spec.yaml`,
`publication.json`, `AGENTS.md` and `index.html`. Review state is reviewable-draft,
noncanonical. See `local-package.validation.json` for digest and projection checks.

Codex source-grounded research, a separate frozen no-tools local self-audit,
schema-checked adjudication plan, deterministic synthesis and validation are
complete. Claude and Grok were skipped with zero attempts under the explicit
owner override and existing single-provider waiver. No external review is claimed.

The entity is a producer-governed spatial classification unit record. Cover,
existing use and planned-use evidence are separate; parcel links are optional.
Map products, legends, parcels, plans and authorization decisions remain external
masters. The unreviewed supplement was reconciled against primary sources and
left unchanged. The registry has no legacy alias or existing specification for
this model, so no legacy successor input applies.

Holds: independent external review; live source/version verification; qualified
adoption profiles including legal applicability and licensing; executable schemas,
neighbor bindings, spatial/statistical fixtures and conformance. The synthesizer
also repeats the independent-review waiver as a fifth hold entry.

All 8 sources have selected browser evidence documented in `source-review.md`.
Direct HTTP was not attempted under the owner-reported sandbox restriction.
No HTTP statuses were measured; zero measured HTTP 200 responses is not an
availability result. The coordinator can run `check_sources.py` outside the
sandbox. Its bytes match the WM-POL-017 checker except for the model ID.
The audit pack preserves the original not-attempted evidence. Record subsequent
source-check results as later evidence; do not imply they preceded the audit.

Only this run and its publication folder were written. No shared state, log,
status, registry or card supplement was edited. No Git command, deployment,
server operation or external provider attempt was made. `LOG-ROW.md` supplies
the single row for coordinator integration. Stop after this model.

Repository tools used: validate_model_research.py, compare_model_research.py,
adjudicate_model_research.py PLAN_SCHEMA/compact_result/frozen_context helpers,
synthesize_model_research.py, build_source_verification_queue.py and
publish_model_research.py. The external-provider adjudication CLI was not run.
Python ran with -B to avoid shared bytecode writes and the existing read-only
dependency directory supplied via PYTHONPATH:
`R:/02_PROJECTS/02_Meta_Models_Platforms/Ver.cy/current/archives/codex-sessions/enterprise-vercy-apple-google-openai-2026-09-21/work/pydeps`.
No dependency or repository-tool modification was required.
''',encoding='utf-8')
(HERE/'LOG-ROW.md').write_text('| 2026-10-06 | WM-EAR-011 local publication | complete | Sequence 296 Land Cover / Land Use written to publications/wm-ear-011-land-cover-land-use as a noncanonical reviewable draft. Codex source-grounded research, separate frozen no-tools self-audit, local adjudication and synthesis completed; validation valid, zero critical conflicts. 8 primary sources, 6 bundles, 12 layers, 12 findings, 48 questions, 12 artifacts and 6 proposed local functions. Claude and Grok skipped with zero attempts under the owner-authorized single-provider waiver. Producer-governed unit identity, separate cover/existing-use/planned-use assertions, optional parcel references, method-aware comparisons and qualified quality/area outputs preserve external masters. Independent-review, source/version, adoption-profile and executable-conformance holds remain. Direct HTTP not attempted under the owner-reported sandbox block; no status measured and coordinator checker prepared. Shared bookkeeping deferred to the coordinator. |\n',encoding='utf-8')
print(json.dumps(dict(valid=True,critical_conflicts=0,counts=validation['counts'],package=str(PACKAGE)),indent=2))
