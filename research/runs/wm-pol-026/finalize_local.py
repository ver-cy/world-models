"""Verify only this model's local publication and write its coordinator handoff."""
import csv
import hashlib
import json
import re
from datetime import datetime, timezone
from pathlib import Path

HERE=Path(__file__).resolve().parent
ROOT=HERE.parents[2]
PACKAGE=ROOT/'publications/wm-pol-026-customs-declaration-clearance'
NOW=datetime.now(timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ')

def read(path):
    return json.loads(path.read_text(encoding='utf-8'))

def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()

def write(path,value):
    path.write_text(json.dumps(value,ensure_ascii=True,indent=2)+'\n',encoding='utf-8')

page=PACKAGE/'index.html'
content=page.read_text(encoding='utf-8')
for old,new in [('\u00b7','-'),('\u2026','...'),('\u2190','&lt;-'),('\u2013','-'),('\u2014','-'),('\u2018',"'"),('\u2019',"'"),('\u201c','"'),('\u201d','"')]:
    content=content.replace(old,new)
page.write_text(content,encoding='utf-8')
agents=PACKAGE/'AGENTS.md'
text=agents.read_text(encoding='utf-8')
if '## Local package assurance' not in text:
    text+='''
## Local package assurance

This is a locally generated reviewable draft, not a deployed or canonical
release. Codex is the sole active provider. Claude and Grok were skipped under
the owner-authorised waiver. The separate frozen no-tools local self-audit is
not independent external review.

Independent review, source/version checks, jurisdiction-specific legal review
and executable conformance remain open. Eight official source pages were read
through browser retrieval. Direct HTTP checks were not attempted in the blocked
sandbox; zero HTTP 200 responses were measured. The coordinator can run the
research package's check_sources.py. EUCDM version labels remain inconsistent,
and current consolidated legal text and transition rules are unverified.

The declaration is an entity with line-scoped assertions. Receipt, acceptance,
release, exit, final assessment and discharge must remain distinct. All local
functions are proposed and unimplemented; they grant no filing, payment,
enforcement or release authority. Read the complete holds in spec.yaml.
'''
    agents.write_text(text,encoding='utf-8')

queue=HERE/'source-verification.csv'
with queue.open(encoding='utf-8',newline='') as f:
    reader=csv.DictReader(f);fields=reader.fieldnames;rows=list(reader)
for row in rows:
    row['live_status']='unverified'
    row['version_status']='unverified'
    row['claim_support_status']='selected-conceptual-support-reviewed-by-codex'
    row['notes']='Official browser text read; no independent review. Direct HTTP not attempted due to sandbox restriction. See source-review.md; legal/version applicability remains pending.'
    if row['source_id']=='SRC-008':
        row['notes']+=' Page labels 7.0.11 and 7.0.1 conflict; no runtime release selected.'
with queue.open('w',encoding='utf-8',newline='') as f:
    writer=csv.DictWriter(f,fieldnames=fields,lineterminator='\n');writer.writeheader();writer.writerows(rows)

result=read(HERE/'synthesis.result.json')
validation=read(HERE/'synthesis.validation.json')
adjudication=read(HERE/'adjudication.json')
publication=read(PACKAGE/'publication.json')
spec=json.loads((PACKAGE/'spec.yaml').read_text(encoding='utf-8').split('\n',1)[1])
synthesis_hash=digest(HERE/'synthesis.result.json')
assert validation['valid'] and not adjudication['critical_conflicts']
assert publication['model_id']==spec['metaModel']['id']=='WM-POL-026'
assert publication['synthesis_sha256']==spec['publication']['synthesisSha256']==synthesis_hash
assert publication['review_state']=='reviewable-draft' and not publication['canonical_publishable']
assert publication['providers']==['codex'] and set(publication['waived_providers'])=={'claude','grok'}
assert publication['statistics']==validation['counts']
assert spec['structure']==result['structure'] and spec['serviceLayers']==result['service_layers']
assert spec['functions']==result['functions'] and spec['composition']==result['composition']
assert publication['publication_holds']==spec['researchAdjudication']['publicationHolds']==adjudication['publication_holds']
for hold in publication['publication_holds']:
    import html
    assert html.escape(hold) in content
for file in PACKAGE.iterdir():
    if file.is_file():
        text=file.read_text(encoding='utf-8')
        assert text.isascii(),file
        assert not re.search('[\u2010-\u2015\u2018-\u201f\u00ab\u00bb]',text),file
for name,expected in read(HERE/'audit-freeze.json')['sha256'].items():
    assert digest(HERE/name)==expected,name
expected_checker=(ROOT/'research/runs/wm-pol-017/check_sources.py').read_text(encoding='utf-8').replace('WM-POL-017','WM-POL-026')
assert (HERE/'check_sources.py').read_text(encoding='utf-8')==expected_checker
write(HERE/'local-package.validation.json',dict(model_id='WM-POL-026',checked_at=NOW,valid=True,critical_conflicts=0,counts=validation['counts'],synthesis_sha256=synthesis_hash,package_files={f.name:digest(f) for f in PACKAGE.iterdir() if f.is_file()},checks=['Repository research schema and semantic validation','Adjudication PLAN_SCHEMA and unchanged frozen evidence digests','Package model identity, statistics and synthesis digest','Structure, functions, composition and service rules equal synthesis','Visible provider waiver, noncanonical state and full publication holds','ASCII package punctuation','Source checker matches WM-POL-017 except model ID'],direct_http_attempted_count=0,http_200_count=0,http_limitation='Not attempted: sandbox restriction; coordinator checker pending.',shared_files_written=False))

(HERE/'HANDOFF.md').write_text('''# WM-POL-026 local publication handoff

Queue sequence 203 only is complete through local package generation.
Validation is valid with zero critical conflicts: 8 sources, 6 bundles,
12 layers, 12 findings, 48 questions, 12 artifacts and 6 proposed functions.

Package: `publications/wm-pol-026-customs-declaration-clearance/`.
Research assurance: `reviewable-draft`, noncanonical. The publication manifest's
`published` lifecycle denotes generated distribution, not remote deployment.
See `local-package.validation.json` and `synthesis.validation.json`.

Claude and Grok were skipped with zero attempts under the owner override and
existing waiver. Codex researched the sources, froze the evidence, completed
a separate no-tools semantic self-audit and recorded 13 dispositions. The local
plan uses tools/adjudicate_model_research.py helpers and PLAN_SCHEMA; its
provider-launching CLI was not invoked. Repository comparison, validation,
synthesis, source-queue and publication tools completed successfully.

The declaration is a persistent entity. Goods, decisions, parties, proceedings
and financial instruments remain external. Stable line IDs are distinct from
tariff codes. Receipt, acceptance, release, exit, final assessment and discharge
are separate evidence states. No local function grants operational authority.
The supplement was read as an untrusted lead and left unchanged. The registry
has no legacy alias and no relationship-ledger row for this model.

Holds: independent review; source/version verification; jurisdiction-specific
legal review; and executable schemas/mappings/conformance. Eight official pages
were readable through browser retrieval. No direct HTTP requests were attempted
because of the sandbox restriction. Zero measured HTTP 200 responses is an
unmeasured status, not a claim of eight observed failures. The source checker
matches WM-POL-017 with only the model identifier changed. The coordinator can
run `check_sources.py` outside the sandbox. Preserve the original frozen HTTP
report or archive it before replacing it; the current evidence digest binds that
pending report. Source access alone cannot close legal applicability holds.

EUCDM overview labels 7.0.11 and 7.0.1 conflict. Current consolidated legal texts
and transition rules are not verified; no runtime release or current-law
certification was inferred. Source details and supplement reconciliation are
in `source-review.md`; the resumable queue is `source-verification.csv`.

Only this run folder and its publication folder were written. Shared state,
log, status, registry and supplements were not edited. No Git command, external
provider pass, deployment, server action or shared-index update was performed.
The coordinator owns integration and any later promotion. LOG-ROW.md contains
the standalone row for batch integration.

Validation used the bundled Python interpreter with the same read-only
jsonschema dependency copy as WM-POL-017, supplied through PYTHONPATH:
`R:/02_PROJECTS/02_Meta_Models_Platforms/Ver.cy/current/archives/codex-sessions/enterprise-vercy-apple-google-openai-2026-09-21/work/pydeps`.
PYTHONDONTWRITEBYTECODE=1 prevented dependency/tool cache writes.
No repository tool was modified and no dependency was installed.
''',encoding='utf-8')
(HERE/'LOG-ROW.md').write_text('| 2026-10-06 | WM-POL-026 local publication | complete | Sequence 203 Customs Declaration / Clearance written to publications/wm-pol-026-customs-declaration-clearance as a noncanonical reviewable draft. Codex source-grounded research and separate frozen no-tools self-audit completed; validation valid, zero critical conflicts. 8 sources, 6 bundles, 12 layers, 12 findings, 48 questions, 12 artifacts and 6 proposed local functions. Claude and Grok skipped with zero attempts under the owner-authorised single-provider waiver. Persistent declaration and line identities, scoped release, separate final assessment and discharge, qualified amendments and external review links. Eight official pages read through browser retrieval; direct HTTP not attempted in the restricted sandbox, zero measured HTTP 200 responses. Coordinator source checker supplied. Independent-review, source/version, legal-profile and conformance holds remain, including inconsistent EUCDM version labels. Shared files left unchanged; batch integration belongs to the coordinator. |\n',encoding='utf-8')
print(json.dumps(dict(valid=True,critical_conflicts=0,counts=validation['counts'],publication=str(PACKAGE))))
