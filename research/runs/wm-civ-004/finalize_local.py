"""Verify and finalize only the authorized run and its local package."""
import csv
import hashlib
import json
import sys
from datetime import datetime, timezone
from pathlib import Path
HERE=Path(__file__).resolve().parent
ROOT=HERE.parents[2]
PACKAGE=ROOT/'publications/wm-civ-004-public-discourse'
sys.path.insert(0,str(ROOT/'tools'))
from validate_model_research import validate
def read(path):
    text=path.read_text(encoding='utf-8')
    return json.loads(text.split('\n',1)[1] if text.startswith('#') else text)
def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()
def write(path,obj):
    path.write_text(json.dumps(obj,ensure_ascii=True,indent=2)+'\n',encoding='utf-8')

# Normalize only publisher display punctuation, never frozen research bytes.
page=PACKAGE/'index.html'
text=page.read_text(encoding='utf-8')
for old,new in [('\u2013','-'),('\u2014','-'),('\u2018',"'"),('\u2019',"'"),('\u201c','"'),('\u201d','"'),('\u00ab','"'),('\u00bb','"'),('\u00b7','-'),('\u2026','...'),('\u2190','&lt;-')]:
    text=text.replace(old,new)
page.write_text(text,encoding='utf-8')
agents=PACKAGE/'AGENTS.md'
text=agents.read_text(encoding='utf-8')
if '## Local package assurance' not in text:
    text+='\n## Local package assurance\n\nThis is a locally generated noncanonical reviewable draft. Codex is the sole\nactive provider. Claude and Grok were skipped with zero attempts under the\nowner-authorized waiver. A separate local no-tools self-audit does not provide\nindependent external review.\n\nIndependent review, source/version verification, adopting-profile review and\nexecutable conformance remain holds. Direct HTTP checks were not attempted\nunder the owner-reported sandbox restriction; no HTTP status was measured.\nSeven source documents were browser-readable; DSA evidence remains selected\nofficial indexed excerpts only. See spec.yaml for all holds. Package lifecycle\nstatus does not establish deployment or remote availability.\n'
    agents.write_text(text,encoding='utf-8')

queue=HERE/'source-verification.csv'
with queue.open(encoding='utf-8',newline='') as f:
    reader=csv.DictReader(f); fields=reader.fieldnames; rows=list(reader)
for row in rows:
    row['notes']='Direct HTTP not attempted under owner-reported sandbox restriction; no status measured. Source support reviewed by Codex only; see source-review.md. '+('Selected official indexed excerpts only; full act and current consolidation unresolved.' if row['source_id']=='SRC-007' else 'Browser-readable document; selected relevant sections reviewed. Independent revision and claim verification pending.')
with queue.open('w',encoding='utf-8',newline='') as f:
    writer=csv.DictWriter(f,fieldnames=fields,lineterminator='\n'); writer.writeheader(); writer.writerows(rows)

synthesis=read(HERE/'synthesis.result.json')
adjudication=read(HERE/'adjudication.json')
publication=read(PACKAGE/'publication.json')
spec=read(PACKAGE/'spec.yaml')
report=validate(synthesis,'WM-CIV-004')
assert report['valid'] and not adjudication['critical_conflicts']
assert publication['review_state']=='reviewable-draft' and not publication['canonical_publishable']
assert publication['synthesis_sha256']==digest(HERE/'synthesis.result.json')
assert spec['structure']==synthesis['structure']
assert spec['sources']==synthesis['sources']
assert spec['functions']==synthesis['functions']
assert publication['publication_holds']==adjudication['publication_holds']==spec['researchAdjudication']['publicationHolds']
assert publication['statistics']==report['counts']
for name,expected in read(HERE/'audit-freeze.json')['sha256'].items():
    assert digest(HERE/name)==expected, name
assert (HERE/'check_sources.py').read_text(encoding='utf-8')==(ROOT/'research/runs/wm-pol-017/check_sources.py').read_text(encoding='utf-8').replace('WM-POL-017','WM-CIV-004')
assert read(HERE/'input-context.json')['relations']==[]
assert all(p['status']=='skipped' and p['attempt_count']==0 for p in read(HERE/'provider-attempts.json')['providers'])
for path in list(HERE.glob('*'))+list(PACKAGE.glob('*')):
    if path.is_file() and path.suffix in {'.json','.md','.yaml','.html','.csv','.py'}:
        text=path.read_text(encoding='utf-8')
        assert not any(ch in text for ch in '\u2013\u2014\u2018\u2019\u201c\u201d\u00ab\u00bb'), str(path)
checks=dict(model_id='WM-CIV-004',sequence=370,valid=True,critical_conflicts=0,review_state='reviewable-draft',counts=report['counts'],package='publications/wm-civ-004-public-discourse',checks=['Research schema and semantic validation valid','Publication/spec/synthesis structure, sources, functions, counts and holds agree','Synthesis digest and frozen audit input digests intact','Provider skips recorded with zero attempts','Source checker matches reference except model identifier','Generated display punctuation normalized; no forbidden typography found','All required package artifacts present'],direct_http_attempts=0,http_statuses_measured=0,checked_at=datetime.now(timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ'),package_sha256={n:digest(PACKAGE/n) for n in ['spec.yaml','publication.json','AGENTS.md','index.html']})
write(HERE/'local-package.validation.json',checks)
(HERE/'HANDOFF.md').write_text('''# WM-CIV-004 local publication handoff

Sequence 370 is complete through local package generation only. Validation is
valid with zero critical conflicts: 8 sources, 6 bundles, 12 layers, 12 findings,
36 questions, 12 artifacts and 6 proposed local functions.

Package: publications/wm-civ-004-public-discourse/.
Review state: reviewable-draft, noncanonical. Local lifecycle status published
means a generated distribution; it is not a claim of deployment or live access.
See local-package.validation.json for integrity and consistency checks.

The dossier aggregate preserves external master identities and optional study
and campaign facets. Corpus counts, human polling, generated cases, reach and
causal persuasion remain distinct. Legacy D8 and its unreviewed supplement were
reconciled as leads; neither supplied authoritative evidence or a provider pass.

Claude and Grok were skipped with zero attempts under the existing waiver.
The separate frozen local Codex no-tools audit is not independent external review.
The repository adjudicator's PLAN_SCHEMA and helpers were used without its
external-provider CLI. Comparison, adjudication, synthesis and validation pass.

Holds: independent external review; live source/version verification; qualified
jurisdiction, inference, language, privacy and retention profiles; typed instance
schemas, pinned bindings, standard mappings and executable conformance.

Seven source documents were browser-readable and selected relevant portions were
reviewed. DSA evidence remains selected official indexed excerpts: full text and
current legal consolidation were not verified. Direct HTTP checks were not
attempted under the owner-reported sandbox restriction. Zero responses were
measured; this is not evidence of endpoint failure. The coordinator can run
check_sources.py outside the sandbox. It matches the WM-POL-017 checker except
for the model ID and writes only this run's source-http-checks.json. A later
HTTP 200 does not by itself close the version or substantive source gate.

Only this run and this publication folder were written. Shared stream state,
log, status, registry and card supplements are reserved for the coordinator.
LOG-ROW.md contains the proposed single table row. No git command, server action,
deployment or external write was performed. The branch name was confirmed by
reading .git/HEAD without running git; tree cleanliness was not claimed in the
parallel batch. No other model was processed.

Validation used the bundled Python 3.12 interpreter and the same existing
read-only jsonschema dependency copy used by WM-POL-017, through PYTHONPATH:
R:/02_PROJECTS/02_Meta_Models_Platforms/Ver.cy/current/archives/codex-sessions/enterprise-vercy-apple-google-openai-2026-09-21/work/pydeps.
No dependency was installed or repository tool changed. Python bytecode writing
was disabled to avoid writes outside the authorized folders.
''',encoding='utf-8')
(HERE/'LOG-ROW.md').write_text('| 2026-10-07 | WM-CIV-004 local publication | complete | Sequence 370 Public Discourse packaged in publications/wm-civ-004-public-discourse/ as a noncanonical reviewable draft. Codex source-grounded research, separate frozen no-tools self-audit, local adjudication and synthesis completed; validation valid, zero critical conflicts. 8 sources, 6 bundles, 12 layers, 12 findings, 36 questions, 12 artifacts and 6 proposed local functions. Claude and Grok skipped with zero attempts under the single-provider waiver. Bounded dossier identity preserves external masters and separates corpus counts, human polling, generated cases, reach and causal effect. Seven browser-readable source documents and one official indexed-excerpt source; direct HTTP not attempted and statuses unmeasured, coordinator checker supplied. Independent-review, source/version, adopting-profile and executable-conformance holds remain. Shared bookkeeping reserved for the coordinator; stopped after this model. |\n',encoding='utf-8')
print(json.dumps(checks,indent=2))
