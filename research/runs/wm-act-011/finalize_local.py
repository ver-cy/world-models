"""Verify only this model's local package and write coordinator handoff records."""
import csv
import hashlib
import json
import re
from datetime import datetime, timezone
from pathlib import Path

HERE=Path(__file__).resolve().parent
ROOT=HERE.parents[2]
PACKAGE=ROOT/'publications/wm-act-011-agriculture-operation'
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
content=agents.read_text(encoding='utf-8')
if '## Local package assurance' not in content:
    content+='\n## Local package assurance\n\nThis is a locally generated noncanonical reviewable draft. Codex was the sole\nactive provider. Claude and Grok were skipped with zero attempts under the owner\nwaiver; the frozen no-tools self-audit was local and is not independent review.\n\nIndependent review, source/version verification, qualified adopting profiles and\nexecutable conformance remain holds. Direct HTTP checks were not attempted in\nthe owner-reported blocked sandbox; no HTTP status was measured. Historical\nFAO and legal sources and WOAH/EPCIS version ambiguities remain explicit. See\nresearchAdjudication.publicationHolds in spec.yaml. Local package generation\ndoes not establish remote availability, deployment or canonical completeness.\n'
    agents.write_text(content,encoding='utf-8')

queue=HERE/'source-verification.csv'
with queue.open(encoding='utf-8',newline='') as f:
    reader=csv.DictReader(f); fields=reader.fieldnames; rows=list(reader)
for row in rows:
    row['live_status']='unverified-direct-http-not-attempted'
    row['version_status']='unverified-current-edition-or-adoption'
    row['claim_support_status']='selected-passages-reviewed-by-codex'
    row['notes']='Browser text retrieved; review limited to source-review.md passages. No independent claim review. No direct HTTP measurement; coordinator checker supplied. '+{
      'SRC-001':'Historical WCA 2020; WCA 2030 changes unreconciled.',
      'SRC-002':'Dynamic vocabulary; exact release and concepts unpinned.',
      'SRC-003':'Current alias includes historical terminology; exact edition unresolved.',
      'SRC-004':'Historical 2008-10-28 consolidation; current EUR-Lex fetch returned anti-bot page.',
      'SRC-005':'URL 2.0.1 but returned PDF says Release 2.0, June 2022.',
      'SRC-006':'Version 1.1 text reviewed; no running endpoint or conformance test.',
      'SRC-007':'Recommendation 2013-04-30; proposed mapping untested.',
      'SRC-008':'2018 informational guidance expressly lacks formal legal status.'}[row['source_id']]
with queue.open('w',encoding='utf-8',newline='') as f:
    writer=csv.DictWriter(f,fieldnames=fields,lineterminator='\n'); writer.writeheader(); writer.writerows(rows)

result=read(HERE/'synthesis.result.json')
validation=read(HERE/'synthesis.validation.json')
adjudication=read(HERE/'adjudication.json')
manifest=read(PACKAGE/'publication.json')
spec=json.loads((PACKAGE/'spec.yaml').read_text(encoding='utf-8').split('\n',1)[1])
freeze=read(HERE/'audit-freeze.json')
for name,expected in freeze['sha256'].items():
    assert digest(HERE/name)==expected, 'Frozen input changed: '+name
assert validation['valid'] and not adjudication['critical_conflicts']
assert manifest['model_id']==spec['metaModel']['id']=='WM-ACT-011'
assert manifest['synthesis_sha256']==spec['publication']['synthesisSha256']==digest(HERE/'synthesis.result.json')
assert manifest['review_state']=='reviewable-draft' and not manifest['canonical_publishable']
assert manifest['providers']==['codex'] and set(manifest['waived_providers'])=={'claude','grok'}
assert manifest['statistics']==validation['counts']
assert spec['structure']==result['structure'] and spec['serviceLayers']==result['service_layers']
assert spec['functions']==result['functions'] and spec['composition']==result['composition']
assert manifest['publication_holds']==spec['researchAdjudication']['publicationHolds']
assert all(hold in page.read_text(encoding='utf-8') for hold in manifest['publication_holds'])
assert (HERE/'check_sources.py').read_text(encoding='utf-8')==(ROOT/'research/runs/wm-pol-017/check_sources.py').read_text(encoding='utf-8').replace('WM-POL-017','WM-ACT-011')
for folder in (HERE,PACKAGE):
    for file in folder.iterdir():
        if file.is_file():
            content=file.read_text(encoding='utf-8')
            assert not re.search('[\u2010-\u2015\u2018-\u201f\u00ab\u00bb]',content),file
            assert content.isascii(),file

write(HERE/'local-package.validation.json',{'model_id':'WM-ACT-011','sequence':233,'checked_at':NOW,'valid':True,'critical_conflicts':0,'counts':validation['counts'],'review_state':'reviewable-draft','canonical':False,'synthesis_sha256':digest(HERE/'synthesis.result.json'),'package_files':{file.name:digest(file) for file in PACKAGE.iterdir() if file.is_file()},'checks':['Repository schema and semantic gates pass','Frozen inputs intact; local plan validated against repository PLAN_SCHEMA','Publication identity, counts, structure, functions and service layers match synthesis','Waiver, reviewable state and all publication holds visible','Package and run text use ASCII punctuation','Source checker identical to example except model ID'],'source_http_attempt_count':0,'measured_http_status_count':0,'http_200_count':0,'http_note':'Not attempted under owner-reported sandbox restriction; coordinator checker ready'})

(HERE/'LOG-ROW.md').write_text('| 2026-10-06 | WM-ACT-011 local publication | complete | Sequence 233 Agriculture Operation written to publications/wm-act-011-agriculture-operation as a noncanonical reviewable draft. Codex source-grounded research and separate frozen no-tools self-audit completed; validation valid, zero critical conflicts. 8 primary sources, 7 bundles, 14 layers, 14 findings, 56 questions, 14 artifacts and 7 proposed local functions. K9 activity scope reconciled with separate cultivated-organism, land, act and output masters. Claude and Grok skipped with zero attempts under owner waiver. Direct HTTP unattempted under sandbox restriction; no status measured and coordinator checker supplied. Independent-review, source/version, qualified-profile and executable-conformance holds remain visible. Shared checkpoint integration is reserved for the coordinator. |\n',encoding='utf-8')

(HERE/'HANDOFF.md').write_text('''# WM-ACT-011 local publication handoff

Exactly sequence 233, Agriculture Operation, completed through local package
generation. Validation is valid with zero critical conflicts: 8 primary sources,
7 bundles, 14 layers, 14 findings, 56 questions, 14 artifacts and 7 proposed local
functions. Package: publications/wm-act-011-agriculture-operation/.

Review state is reviewable-draft and noncanonical. The package contains spec.yaml,
publication.json, AGENTS.md and index.html. local-package.validation.json records
projection checks, frozen input integrity and package hashes.

Claude and Grok were skipped with zero attempts under the owner-authorized
single-provider waiver. Codex performed source-grounded research, then a separate
frozen no-tools self-audit. The repository adjudication PLAN_SCHEMA and helpers
were used locally; no Claude-launching adjudication CLI was called. Repository
validation, comparison, synthesis, source-queue and publication tools were used.

The legacy K9 card and unreviewed supplement were reconciled as inputs, not
authorities. WM-LIV-009 retains organism identity and biological lifecycle. The
operation root is an explicitly proposed dossier aggregate, with domain evidence
and optional references to separately mastered acts, sites, plans and outputs.

Holds remain: independent external review; source and exact-version verification;
qualified adopting profiles; executable instance schemas and conformance.
WCA 2020 and the 2008 legal consolidation are historical. WCA 2030 is not yet
reconciled. WOAH edition and EPCIS URL/PDF version identity are unresolved.
The 2018 Commission guidance is informational and not legally binding.

Browser text access and reviewed passages are recorded in source-review.md.
Direct HTTP checks were not attempted under the owner-reported sandbox block:
zero status measurements and zero measured HTTP 200 responses. check_sources.py
matches the wm-pol-017 checker except for the model ID. The coordinator can run
it outside the sandbox; HTTP success alone does not close source-content holds.
The frozen source-http-checks.json is the pre-audit unattempted state; a later
coordinator check will intentionally produce a post-audit report at that path.

Only research/runs/wm-act-011/ and this publication folder were written. No Git
command, external provider pass, deployment, server operation or shared registry,
queue, status, log or supplement edit was performed. LOG-ROW.md provides the
single row for coordinator integration. No work on another model was started.

Validation used the bundled interpreter at:
C:/Users/archi/.cache/codex-runtimes/codex-primary-runtime/dependencies/python/python.exe
with PYTHONDONTWRITEBYTECODE=1 and the existing read-only dependency directory:
R:/02_PROJECTS/02_Meta_Models_Platforms/Ver.cy/current/archives/codex-sessions/enterprise-vercy-apple-google-openai-2026-09-21/work/pydeps
provided through PYTHONPATH. No dependency was installed and no repository tool
was modified. The publication lifecycle value published denotes local package
distribution readiness, not deployment or canonical assurance.
''',encoding='utf-8')
print(json.dumps({'valid':True,'critical_conflicts':0,'counts':validation['counts'],'publication':str(PACKAGE)}))
