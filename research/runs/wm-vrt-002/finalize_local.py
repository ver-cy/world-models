"""Verify this package and write model-local handoff files only."""
import csv
import hashlib
import json
import re
from datetime import datetime, timezone
from pathlib import Path
HERE=Path(__file__).resolve().parent
ROOT=HERE.parents[2]
PACKAGE=ROOT/'publications/wm-vrt-002-virtual-game-world'
NOW=datetime.now(timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ')
def read(path):
    return json.loads(path.read_text(encoding='utf-8'))
def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()

# Generated display punctuation is normalized without changing synthesis bytes.
page=PACKAGE/'index.html'
content=page.read_text(encoding='utf-8')
for old,new in [('\u00b7','-'),('\u2026','...'),('\u2190','&lt;-'),('\u2013','-'),('\u2014','-'),('\u2018',"'"),('\u2019',"'"),('\u201c','"'),('\u201d','"')]:
    content=content.replace(old,new)
page.write_text(content,encoding='utf-8')
agents=PACKAGE/'AGENTS.md'
content=agents.read_text(encoding='utf-8')
if '## Local package assurance' not in content:
    content+='\n## Local package assurance\n\nThis package was generated locally as a noncanonical reviewable draft. Remote\navailability is unverified. Codex is the sole active provider; Claude and Grok\nwere skipped under the owner-authorized waiver. A separate local no-tools\nself-audit is not independent external review.\n\nIndependent review, live source/version verification, profile applicability and\nexecutable conformance remain holds. Direct HTTP checks were not attempted\nunder the declared sandbox restriction; the coordinator must run the supplied\nchecker. Browser retrieval does not establish measured HTTP status.\n\nPreserve all holds in spec.yaml. Apply lawful payload disposal and retention\nlimits even when preserving revision references; do not retain personal data\nindefinitely. The proposed functions update descriptive records only and do\nnot authorize live interaction, economic transactions or world operation.\n'
    agents.write_text(content,encoding='utf-8')

queue=HERE/'source-verification.csv'
with queue.open(encoding='utf-8',newline='') as handle:
    reader=csv.DictReader(handle); fields=reader.fieldnames; rows=list(reader)
for row in rows:
    row['live_status']='unverified'
    row['version_status']='unverified'
    row['claim_support_status']='unverified'
    row['notes']='Selected browser text reviewed by Codex; see source-review.md. Independent claim check and exact current-version verification remain open. Direct HTTP not attempted under owner-stated sandbox restriction; coordinator checker pending. No measured HTTP status.'
with queue.open('w',encoding='utf-8',newline='') as handle:
    writer=csv.DictWriter(handle,fieldnames=fields,lineterminator='\n'); writer.writeheader(); writer.writerows(rows)

result=read(HERE/'synthesis.result.json')
validation=read(HERE/'synthesis.validation.json')
adjudication=read(HERE/'adjudication.json')
manifest=read(PACKAGE/'publication.json')
spec=json.loads((PACKAGE/'spec.yaml').read_text(encoding='utf-8').split('\n',1)[1])
sha=digest(HERE/'synthesis.result.json')
assert validation['valid'] and not adjudication['critical_conflicts']
assert manifest['synthesis_sha256']==spec['publication']['synthesisSha256']==sha
assert manifest['review_state']=='reviewable-draft' and not manifest['canonical_publishable']
assert manifest['providers']==['codex'] and set(manifest['waived_providers'])=={'claude','grok'}
assert spec['structure']==result['structure'] and spec['serviceLayers']==result['service_layers']
assert spec['functions']==result['functions'] and spec['composition']==result['composition']
assert spec['sources']==result['sources'] and spec['model']==result['model']
assert manifest['statistics']==validation['counts']==spec['statistics']
assert manifest['publication_holds']==spec['researchAdjudication']['publicationHolds']==adjudication['publication_holds']
assert len(rows)==len(result['sources'])==9
assert all(row['used_by_codex']=='true' and row['used_by_claude']=='false' and row['used_by_grok']=='false' for row in rows)
freeze=read(HERE/'audit-freeze.json')
for name,expected in freeze['sha256'].items():
    assert digest(HERE/name)==expected,name
audit=read(HERE/'adjudication-run.manifest.json')
assert audit['output_sha256']==digest(HERE/'synthesis-plan.json')
assert audit['audit_memo_sha256']==digest(HERE/'no-tools-audit.md')
assert (HERE/'check_sources.py').read_text(encoding='utf-8')==(ROOT/'research/runs/wm-pol-017/check_sources.py').read_text(encoding='utf-8').replace('WM-POL-017','WM-VRT-002')
for directory in (HERE,PACKAGE):
    for file in directory.iterdir():
        if file.is_file():
            text=file.read_text(encoding='utf-8')
            assert text.isascii(),file
            assert not re.search('[\u2010-\u2015\u2018-\u201f\u00ab\u00bb]',text),file
            if file.suffix=='.py':
                compile(text,str(file),'exec')
report={'model_id':'WM-VRT-002','sequence':280,'checked_at':NOW,'valid':True,'critical_conflicts':0,'counts':validation['counts'],'synthesis_sha256':sha,'publication_folder':str(PACKAGE.relative_to(ROOT)).replace('\\','/'),'package_files':{p.name:digest(p) for p in PACKAGE.iterdir() if p.is_file()},'checks':['Repository schema and semantic validation passed','Frozen audit evidence and plan/memo hashes intact','Publication model, tree, service rules, functions, sources and composition equal synthesis','Package hashes, counts and holds match manifest','Codex-only waiver and noncanonical review state preserved','All source gates remain unresolved pending coordinator checks','Checker matches reference implementation except model ID','All model-local text is ASCII and local Python scripts compile'],'direct_http_attempted':False,'http_status_measured':False,'http_200_count':0,'scope':'Only research/runs/wm-vrt-002 and publications/wm-vrt-002-virtual-game-world were written by this task.'}
(HERE/'local-package.validation.json').write_text(json.dumps(report,indent=2)+'\n',encoding='utf-8')
(HERE/'HANDOFF.md').write_text('''# WM-VRT-002 local publication handoff

Sequence 280 completed through local publication on 2026-10-06. Repository
validation is valid with zero critical conflicts. Counts: 9 sources, 6 bundles,
12 layers, 12 findings, 48 questions, 12 artifacts and 6 proposed functions.
Package: publications/wm-vrt-002-virtual-game-world/.
Assurance: reviewable-draft, noncanonical. See local-package.validation.json.

Claude and Grok were skipped under the owner override and existing waiver.
Source-grounded Codex research, frozen local no-tools adversarial self-audit,
PLAN_SCHEMA validation, deterministic synthesis and publication are complete.
The audit is not independent external review. All publication holds remain
visible in the package and human card.

Holds: independent review; live source and exact version/claim verification;
adopting-profile legal, safety and accessibility review; nested schemas, pinned
neighbor mappings and executable conformance fixtures. Nine admitted source
URLs returned browser text, with selected sections reviewed. No direct HTTP
request was attempted under the owner-stated sandbox restriction. Zero measured
HTTP 200 responses must not be interpreted as nine failures. The coordinator
can run research/runs/wm-vrt-002/check_sources.py outside the sandbox; it matches
the WM-POL-017 checker except the model ID. HTTP success alone will not close
version or substantive claim-support holds.

The registry has no legacy alias for this model. The unreviewed supplement was
read only as a lead; its dispositions are in boundary-design.md. The relation
ledger contains no explicit edge; scene and economy parent pointers remain
candidate context, represented by optional proposed references. No registry
changes were made.

Only this run and its publication folder were written. Shared state, status,
log, registry, supplements and other model runs were not edited. LOG-ROW.md is
the coordinator-ready row. No deployment, server access or Git command was
run. The requested branch was taken from owner context without Git inspection.
The coordinator handles shared checkpoint updates and any later commit.

Validation used the bundled interpreter:
C:/Users/archi/.cache/codex-runtimes/codex-primary-runtime/dependencies/python/python.exe
with the existing read-only dependency directory through PYTHONPATH:
R:/02_PROJECTS/02_Meta_Models_Platforms/Ver.cy/current/archives/codex-sessions/enterprise-vercy-apple-google-openai-2026-09-21/work/pydeps
PYTHONDONTWRITEBYTECODE=1 prevented cache writes outside the allowed folders.
No dependency installation or repository tool modification was needed.

Stopped after this model. No blocking problem remains for local reviewable
publication; operational and canonical use remain subject to the stated holds.
''',encoding='utf-8')
(HERE/'LOG-ROW.md').write_text('| 2026-10-06 | WM-VRT-002 local publication | complete | Sequence 280 Virtual / Game World written to publications/wm-vrt-002-virtual-game-world as a noncanonical reviewable draft. Codex source-grounded research and separate frozen no-tools self-audit completed; validation valid, zero critical conflicts. 9 sources, 6 bundles, 12 layers, 12 findings, 48 questions, 12 artifacts and 6 proposed local functions. Claude and Grok skipped under the owner-authorized single-provider waiver. World identity distinguished from instances, scenes, personas, accounts and optional economy masters. Direct HTTP checks not attempted under sandbox restriction; coordinator checker supplied, zero measured HTTP 200 responses. Independent-review, source/version, profile-applicability and executable-conformance holds remain visible. Shared checkpoints left to coordinator; stopped after this model. |\n',encoding='utf-8')
print(json.dumps(report,indent=2))
