"""Verify only the WM-POL-028 local package and write its handoff."""
import csv
import hashlib
import json
import re
from datetime import datetime, timezone
from pathlib import Path
HERE=Path(__file__).resolve().parent
ROOT=HERE.parents[2]
PACKAGE=ROOT/'publications/wm-pol-028-border-crossing-event'
def read(p): return json.loads(p.read_text(encoding='utf-8'))
def digest(p): return hashlib.sha256(p.read_bytes()).hexdigest()
def write(name,value): (HERE/name).write_text(json.dumps(value,ensure_ascii=True,indent=2)+'\n',encoding='utf-8')

page=PACKAGE/'index.html'
content=page.read_text(encoding='utf-8')
for old,new in [('\u00b7','-'),('\u2026','...'),('\u2190','&lt;-'),('\u2013','-'),('\u2014','-'),('\u2018',"'"),('\u2019',"'"),('\u201c','"'),('\u201d','"')]:
    content=content.replace(old,new)
page.write_text(content,encoding='utf-8')
agents=PACKAGE/'AGENTS.md'
content=agents.read_text(encoding='utf-8')
content+='\n## Local package assurance\n\nThis is a locally generated noncanonical reviewable draft. Codex is the sole\nactive provider. Claude and Grok were skipped under the owner waiver; the\nseparate local no-tools self-audit is not independent external review.\n\nIndependent review, live source/version checks, qualified legal-profile review\nand executable conformance remain holds. Four source documents were readable\nthrough the browser and three had indexed excerpts only. Direct HTTP checks\nwere not attempted under the owner-reported sandbox restriction. No response\nstatus was measured. See spec.yaml for complete holds. Local package generation\ndoes not establish remote availability.\n'
agents.write_text(content,encoding='utf-8')
queue=HERE/'source-verification.csv'
with queue.open(encoding='utf-8',newline='') as f:
    reader=csv.DictReader(f);fields=reader.fieldnames;rows=list(reader)
for row in rows:
    row['notes']='Direct HTTP not attempted; coordinator checker pending. Selected support reviewed by Codex, not independently; see source-review.md. '+('Indexed excerpts only; full text and exact/current version require verification.' if row['source_id'] in ('SRC-001','SRC-004','SRC-005') else 'Browser document readable; only cited sections reviewed. Current applicability and independent review remain open.')
with queue.open('w',encoding='utf-8',newline='') as f:
    w=csv.DictWriter(f,fieldnames=fields,lineterminator='\n');w.writeheader();w.writerows(rows)

result=read(HERE/'synthesis.result.json')
validation=read(HERE/'synthesis.validation.json')
adjudication=read(HERE/'adjudication.json')
manifest=read(PACKAGE/'publication.json')
spec=json.loads((PACKAGE/'spec.yaml').read_text(encoding='utf-8').split('\n',1)[1])
assert validation['valid'] and not adjudication['critical_conflicts']
assert manifest['synthesis_sha256']==spec['publication']['synthesisSha256']==digest(HERE/'synthesis.result.json')
assert manifest['review_state']=='reviewable-draft' and not manifest['canonical_publishable']
assert spec['structure']==result['structure'] and spec['serviceLayers']==result['service_layers']
assert manifest['statistics']==validation['counts']
assert all(h in spec['researchAdjudication']['publicationHolds'] for h in manifest['publication_holds'])
for name,expected in read(HERE/'audit-freeze.json')['sha256'].items():
    assert digest(HERE/name)==expected,name
assert (HERE/'check_sources.py').read_text(encoding='utf-8')==(ROOT/'research/runs/wm-pol-017/check_sources.py').read_text(encoding='utf-8').replace('WM-POL-017','WM-POL-028')
for file in PACKAGE.iterdir():
    text=file.read_text(encoding='utf-8')
    assert text.isascii(),file
    assert not re.search('[\u2010-\u2015\u2018-\u201f\u00ab\u00bb]',text),file
report={'model_id':'WM-POL-028','checked_at':datetime.now(timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ'),'valid':True,'critical_conflicts':0,'counts':validation['counts'],'synthesis_sha256':digest(HERE/'synthesis.result.json'),'package_files':{p.name:digest(p) for p in PACKAGE.iterdir()},'checks':['Repository schema and semantic validation','Frozen audit evidence intact','Adjudication PLAN_SCHEMA validation','Publication identity, counts and synthesis digest','Projected structure and service rules equal synthesis','Visible reviewable state, provider waiver and holds','Package ASCII punctuation','Coordinator checker identical to WM-POL-017 except model ID'],'http_attempt_count':0,'http_200_count':0,'http_status_measured':False}
write('local-package.validation.json',report)
(HERE/'HANDOFF.md').write_text('''# WM-POL-028 local publication handoff

Sequence 357 is complete through local package generation only.
Validation is valid with zero critical conflicts: 7 sources, 6 bundles,
12 layers, 12 findings, 36 questions, 12 artifacts and 6 proposed local functions.
Package: publications/wm-pol-028-border-crossing-event/.
Research state: reviewable-draft, noncanonical.

Claude and Grok were skipped with zero attempts under the existing waiver.
Codex source-grounded research was frozen before the separate no-tools self-audit.
The repository adjudication helpers and PLAN_SCHEMA were used locally; the
Claude-launching CLI was not invoked. Synthesis, validation and publication used
the repository tools. See local-package.validation.json for package assurance.

Four source documents were browser-readable and three had indexed evidence only.
Direct HTTP was not attempted under the owner-reported sandbox block. Zero
responses were measured; this is not a claim of seven failed requests.
The coordinator should run check_sources.py outside the sandbox. It uses the
WM-POL-017 checker unchanged except for the model ID. HTTP success alone will not
close substantive source/version review. Source-verification.csv remains open.

Independent-review, source/version, legal-profile and executable-conformance
holds remain visible in the package. Event identity, subject-specific outcomes,
attempts versus passage and advance notices remain distinct. The candidate
EXTEND relation to WM-POL-006 is preserved; parent versions remain to be pinned.
The supplement was treated as untrusted and not edited. There is no direct
legacy alias; parent A16 was reconciled as non-authoritative input.

Only this model's run and publication folders were written. Shared state, log,
status, registry and supplements were not edited. LOG-ROW.md is ready for the
coordinator. No git command, external provider pass or deployment was run.
Stop here; shared bookkeeping and any later publication actions belong to the
coordinator. No other model was researched in this run.

Python: C:/Users/archi/.cache/codex-runtimes/codex-primary-runtime/dependencies/python/python.exe
Run with -B and PYTHONPATH pointing to the existing read-only dependency copy:
R:/02_PROJECTS/02_Meta_Models_Platforms/Ver.cy/current/archives/codex-sessions/enterprise-vercy-apple-google-openai-2026-09-21/work/pydeps
No dependency installation or repository tool changes were needed.
''',encoding='utf-8')
(HERE/'LOG-ROW.md').write_text('| 2026-10-07 | WM-POL-028 local publication | complete | Sequence 357 Border Crossing Event packaged in publications/wm-pol-028-border-crossing-event as a noncanonical reviewable draft. Codex source-grounded research, separate frozen no-tools self-audit, local adjudication and synthesis completed; validation valid, zero critical conflicts. 7 sources, 6 bundles, 12 layers, 12 findings, 36 questions, 12 artifacts and 6 proposed local functions. Claude and Grok skipped with zero attempts under the single-provider waiver. Event identity, observed attempts, actual passage, prior messages and subject-specific outcomes remain distinct; WM-POL-006 event specialization retained with qualified bindings. Sensitive subjects remain at policy level. Four browser-readable documents and three indexed-excerpt sources; direct HTTP not attempted under owner-reported sandbox restriction, no status measured, coordinator checker supplied. Independent-review, source/version, legal-profile and executable-conformance holds remain. Shared bookkeeping reserved for the coordinator; stopped after this model. |\n',encoding='utf-8')
print(json.dumps(report,indent=2))
