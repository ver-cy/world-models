"""Verify and hand off only WM-CIV-001; never edit shared bookkeeping."""
import csv
import hashlib
import json
import re
from datetime import datetime, timezone
from pathlib import Path

HERE=Path(__file__).resolve().parent
ROOT=HERE.parents[2]
PACKAGE=ROOT/'publications/wm-civ-001-sport'
NOW=datetime.now(timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ')

def read(path):
    return json.loads(path.read_text(encoding='utf-8'))

def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()

def write(name,value):
    (HERE/name).write_text(json.dumps(value,ensure_ascii=True,indent=2)+'\n',encoding='utf-8')

# Normalize publisher display punctuation only; preserve frozen synthesis bytes.
page=PACKAGE/'index.html'
content=page.read_text(encoding='utf-8')
for old,new in [('\u00b7','-'),('\u2026','...'),('\u2190','&lt;-'),('\u2013','-'),('\u2014','-'),('\u2018',"'"),('\u2019',"'"),('\u201c','"'),('\u201d','"')]:
    content=content.replace(old,new)
page.write_text(content,encoding='utf-8')

agents=PACKAGE/'AGENTS.md'
content=agents.read_text(encoding='utf-8')
assurance='''
## Local research assurance

This package was generated locally as a noncanonical reviewable draft. Codex
was the sole active research provider. Claude and Grok were skipped with zero
attempts under the owner-authorized waiver. The separate no-tools Codex self-audit
does not constitute independent external review.

Independent review, source/version verification, sport and jurisdiction profile
review, and executable conformance remain holds. Direct HTTP checks were not
attempted in the restricted sandbox; no status was measured. Seven admitted URLs
provided substantive browser text, while athletics relied on indexed official
excerpts and full PDF retrieval failed. The source checker is ready for the
coordinator. Package generation establishes no remote availability.

Candidate fields and functions are proposed research design. Resolve nested
instance constraints and external master bindings before operational use.
'''
if '## Local research assurance' not in content:
    agents.write_text(content+assurance,encoding='utf-8')

queue=HERE/'source-verification.csv'
with queue.open(encoding='utf-8',newline='') as handle:
    reader=csv.DictReader(handle)
    fields=reader.fieldnames
    rows=list(reader)
for row in rows:
    row['live_status']='unverified'
    row['version_status']='unverified'
    row['claim_support_status']='selected-claims-reviewed-by-codex'
    row['notes']='Direct HTTP not attempted under owner-reported sandbox restriction; no status measured. See source-review.md. '+('Indexed official excerpts only; full PDF opening failed and applicable amendments unresolved.' if row['source_id']=='SRC-007' else 'Substantive browser text available; selected sections or official overview reviewed, not entire normative corpus. Applicability, license and version pins remain open.')
with queue.open('w',encoding='utf-8',newline='') as handle:
    writer=csv.DictWriter(handle,fieldnames=fields,lineterminator='\n')
    writer.writeheader()
    writer.writerows(rows)

result=read(HERE/'synthesis.result.json')
validation=read(HERE/'synthesis.validation.json')
adjudication=read(HERE/'adjudication.json')
publication=read(PACKAGE/'publication.json')
spec=json.loads((PACKAGE/'spec.yaml').read_text(encoding='utf-8').split('\n',1)[1])
freeze=read(HERE/'audit-freeze.json')
for name,expected in freeze['sha256'].items():
    assert digest(HERE/name)==expected, 'Frozen evidence changed: '+name
manifest=read(HERE/'adjudication-run.manifest.json')
assert manifest['output_sha256']==digest(HERE/'synthesis-plan.json')
assert manifest['audit_memo_sha256']==digest(HERE/'no-tools-audit.md')
assert validation['valid'] and not adjudication['critical_conflicts']
assert publication['model_id']==spec['metaModel']['id']=='WM-CIV-001'
assert publication['slug']=='wm-civ-001-sport'
assert publication['review_state']=='reviewable-draft' and not publication['canonical_publishable']
assert publication['synthesis_sha256']==spec['publication']['synthesisSha256']==digest(HERE/'synthesis.result.json')
assert publication['statistics']==spec['statistics']==validation['counts']
assert spec['structure']==result['structure'] and spec['serviceLayers']==result['service_layers']
assert spec['functions']==result['functions'] and spec['composition']==result['composition']
assert publication['providers']==['codex'] and set(publication['waived_providers'])=={'claude','grok'}
assert publication['publication_holds']==spec['researchAdjudication']['publicationHolds']
for hold in publication['publication_holds']:
    assert hold in page.read_text(encoding='utf-8')
expected_checker=(ROOT/'research/runs/wm-pol-017/check_sources.py').read_text(encoding='utf-8').replace('WM-POL-017','WM-CIV-001')
assert (HERE/'check_sources.py').read_text(encoding='utf-8')==expected_checker
for path in PACKAGE.iterdir():
    text=path.read_text(encoding='utf-8')
    assert text.isascii(), 'Non-ASCII package content: '+str(path)
    assert not re.search('[\u2010-\u2015\u2018-\u201f\u00ab\u00bb]',text), str(path)

write('local-package.validation.json',{'model_id':'WM-CIV-001','sequence':367,'checked_at':NOW,'valid':True,'critical_conflicts':0,'counts':validation['counts'],'synthesis_sha256':digest(HERE/'synthesis.result.json'),'package_files':{p.name:digest(p) for p in PACKAGE.iterdir()},'checks':['Research JSON Schema and semantic validation','Frozen audit input hashes and audit output hashes','Publication identity, source digest and structure projection','Counts, provider waiver, noncanonical state and visible holds','ASCII package punctuation','Coordinator checker matches WM-POL-017 except model identifier'],'http_checks_attempted':False,'http_status_measured':False,'http_200_count':0,'independent_external_review':False})

(HERE/'HANDOFF.md').write_text('''# WM-CIV-001 local package handoff

Sequence 367 only. Sport is complete through local reviewable-draft package
generation. Validation is valid with zero critical conflicts: 8 sources,
6 bundles, 12 layers, 16 findings, 48 questions, 16 artifacts and 6 proposed
local functions. See local-package.validation.json and synthesis.validation.json.

Package: `publications/wm-civ-001-sport/` containing spec.yaml, publication.json,
AGENTS.md and the human-facing index.html. Review state: reviewable-draft,
noncanonical. Published lifecycle in the generated manifest means distribution
package state; this run did not establish remote availability.

Claude and Grok were skipped with zero attempts under the owner override and
single-provider waiver. Codex performed source-grounded research and a separate
no-tools self-audit after evidence freeze. The repository adjudication helpers
and PLAN_SCHEMA were used locally; no external adjudication process ran.

Legacy D5 and its unreviewed supplement were reconciled as leads and left intact.
No relationship-ledger row matched this model. Legacy master bindings remain
optional candidates pending current registry pins. Sport is a bounded aggregate
of sporting records, with external person, organization, venue and case masters.

Holds remain: independent review; live source/version, amendment and license
verification; sport and jurisdiction profile review; nested schemas and
executable conformance. Seven sources had substantive browser text; athletics
had indexed official excerpts only and full PDF retrieval failed. This does not
represent full review of seven complete normative documents.

Direct HTTP checks were not attempted because the owner reported the sandbox
restriction. No HTTP status was measured; zero measured HTTP 200 responses is
not a claim of eight failed requests. The coordinator can run check_sources.py
outside the sandbox and then review claim support separately. Its implementation
matches WM-POL-017, changing only the model identifier. source-verification.csv
retains open live and version gates.

Only this run directory and the package directory were written. Shared STATE,
LOG, status, registry and supplement files were not edited. LOG-ROW.md contains
one row for coordinator integration. No Git command or deployment was run.
No server, site runtime, remote application or external message was touched.

Validation used the bundled Python interpreter and the existing read-only
jsonschema dependency copy via PYTHONPATH:
`R:/02_PROJECTS/02_Meta_Models_Platforms/Ver.cy/current/archives/codex-sessions/enterprise-vercy-apple-google-openai-2026-09-21/work/pydeps`.
All Python processes disabled bytecode writes. No shared tool was modified and
no dependency was installed. Stop here; no further model was started.
''',encoding='utf-8')
(HERE/'LOG-ROW.md').write_text('| 2026-10-07 | WM-CIV-001 local publication | complete | Sequence 367 Sport packaged in publications/wm-civ-001-sport as a noncanonical reviewable draft. Codex source-grounded research, separate frozen no-tools self-audit, local adjudication and synthesis completed; validation valid, zero critical conflicts. 8 sources, 6 bundles, 12 layers, 16 findings, 48 questions, 16 artifacts and 6 proposed local functions. Claude and Grok skipped with zero attempts under the owner-authorized single-provider waiver. Bounded sport context, optional seasons, separate participant masters, scoped eligibility references, revised outcomes, standing lineage, record recognition and informal recreation preserve the model boundary. Independent-review, source/version, applicability-profile and executable-conformance holds remain. Direct HTTP unattempted under owner-reported sandbox restriction; no status measured; coordinator checker prepared. Shared bookkeeping deferred to the coordinator. |\n',encoding='utf-8')
print(json.dumps({'valid':True,'critical_conflicts':0,'counts':validation['counts'],'package':str(PACKAGE)},indent=2))
