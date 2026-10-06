"""Verify and document only WM-LIV-013 and its local publication package."""
import csv
import hashlib
import json
import re
from datetime import datetime, timezone
from pathlib import Path

HERE=Path(__file__).resolve().parent
ROOT=HERE.parents[2]
PACKAGE=ROOT/'publications/wm-liv-013-gene-genomic-feature'
NOW=datetime.now(timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ')
def read(path): return json.loads(path.read_text(encoding='utf-8'))
def digest(path): return hashlib.sha256(path.read_bytes()).hexdigest()
def write(name,data): (HERE/name).write_text(json.dumps(data,ensure_ascii=True,indent=2)+'\n',encoding='utf-8')

# The shared publisher adds display punctuation. Normalize this package only.
page=PACKAGE/'index.html'
content=page.read_text(encoding='utf-8')
for old,new in [('\u00b7','-'),('\u2026','...'),('\u2190','&lt;-'),('\u2013','-'),('\u2014','-'),('\u2018',"'"),('\u2019',"'"),('\u201c','"'),('\u201d','"')]:
    content=content.replace(old,new)
page.write_text(content,encoding='utf-8')
agents=PACKAGE/'AGENTS.md'
content=agents.read_text(encoding='utf-8')
if '## Local package assurance' not in content:
    content+='\n## Local package assurance\n\nThis is a locally generated reviewable draft, not a canonical release or a\nclaim of remote availability. Codex is the sole active provider. Claude and\nGrok were skipped under the owner-authorized waiver. The separate frozen\nno-tools audit is local self-review, not independent external review.\n\nSource verification, immutable version pins, executable schemas and operations,\ntaxon-specific profiles and qualified adoption-policy review remain holds.\nSix primary sources were reviewed in selected web sections. No direct HTTP\nrequests were attempted in the sandbox; all six statuses remain unmeasured.\nThe coordinator can run the source checker outside the sandbox.\n\nHistory preservation is subject to the retention and sensitive-payload disposal\nrules in spec.yaml and the adopting policy. Reference access does not authorize\nclinical inference, biological experimentation or disclosure of private evidence.\n'
    agents.write_text(content,encoding='utf-8')

queue=HERE/'source-verification.csv'
with queue.open(encoding='utf-8',newline='') as handle:
    reader=csv.DictReader(handle); fields=reader.fieldnames; rows=list(reader)
for row in rows:
    row['notes']='Selected web sections reviewed by Codex; see source-review.md. Direct HTTP not attempted under sandbox restriction, status unmeasured. Immutable snapshot and independent claim/version review pending.'
with queue.open('w',encoding='utf-8',newline='') as handle:
    writer=csv.DictWriter(handle,fieldnames=fields,lineterminator='\n');writer.writeheader();writer.writerows(rows)

result=read(HERE/'synthesis.result.json')
validation=read(HERE/'synthesis.validation.json')
adjudication=read(HERE/'adjudication.json')
manifest=read(PACKAGE/'publication.json')
spec=json.loads((PACKAGE/'spec.yaml').read_text(encoding='utf-8').split('\n',1)[1])
sha=digest(HERE/'synthesis.result.json')
assert validation['valid'] and not adjudication['critical_conflicts']
assert manifest['synthesis_sha256']==spec['publication']['synthesisSha256']==sha
assert manifest['review_state']=='reviewable-draft' and not manifest['canonical_publishable']
assert spec['structure']==result['structure'] and spec['serviceLayers']==result['service_layers']
assert manifest['statistics']==validation['counts']
assert manifest['providers']==['codex'] and set(manifest['waived_providers'])=={'claude','grok'}
assert all(h in spec['researchAdjudication']['publicationHolds'] for h in manifest['publication_holds'])
assert all(h in page.read_text(encoding='utf-8') for h in manifest['publication_holds'])
for file in PACKAGE.iterdir():
    content=file.read_text(encoding='utf-8')
    assert content.isascii() and not re.search('[\u2010-\u2015\u2018-\u201f\u00ab\u00bb]',content),file
freeze=read(HERE/'audit-freeze.json')
for name,expected in freeze['sha256'].items(): assert digest(HERE/name)==expected,name
expected_checker=(ROOT/'research/runs/wm-pol-017/check_sources.py').read_text(encoding='utf-8').replace('WM-POL-017','WM-LIV-013')
assert (HERE/'check_sources.py').read_text(encoding='utf-8')==expected_checker
assert len(rows)==6 and all(r['live_status']=='unverified' for r in rows)
report={'model_id':'WM-LIV-013','checked_at':NOW,'valid':True,'critical_conflicts':0,'counts':validation['counts'],'synthesis_sha256':sha,'package_files':{f.name:digest(f) for f in PACKAGE.iterdir()},'checks':['Repository schema and semantic validation','Frozen audit hashes and repository plan schema','Publication identity, statistics and synthesis digest','Projected structure and service rules equal synthesis','Reviewable-draft status, provider waiver and visible holds in manifest, spec and page','Package ASCII punctuation','Model-specific HTTP checker matches completed example apart from model ID','Source queue remains unverified'],'http_attempted_count':0,'http_200_count':0,'http_limitation':'No direct HTTP attempted under sandbox restriction; selected web content reviewed separately','scope':'Only this model run and its publication package were written; no shared checkpoint, registry, supplement or site updates'}
write('local-package.validation.json',report)
(HERE/'HANDOFF.md').write_text('''# WM-LIV-013 local publication handoff

Queue sequence 309 is complete through local package generation on 2026-10-07
Asia/Nicosia (2026-10-06 UTC). Validation is valid with zero critical conflicts:
6 sources, 6 bundles, 12 layers, 12 findings, 36 questions, 12 artifacts and
6 proposed local functions. See local-package.validation.json.

Package: `publications/wm-liv-013-gene-genomic-feature/` contains spec.yaml,
publication.json, AGENTS.md and index.html. The research state is reviewable-draft
and noncanonical. The generated published lifecycle denotes the local package;
remote availability was not checked or established.

Claude and Grok were skipped with zero attempts under the owner override and
existing single-provider waiver. Codex source-grounded research, frozen local
no-tools self-audit, repository plan validation, synthesis and publication gates
completed. This does not establish independent external review.

Holds remain for independent review; direct source/version/claim verification;
executable schemas, bindings, profiles, operations and fixtures; and qualified
licensing, privacy, access, retention, clinical-use and biological-risk policy.
Six primary documents were reviewed in selected web sections. Direct HTTP was
not attempted because the owner identified sandbox blocking. All six statuses
remain unmeasured, with zero attempts and zero measured HTTP 200 responses.
Run check_sources.py outside the sandbox, then review its results and version
pins before closing source holds. HTTP success alone is not evidence clearance.
That run will update source-http-checks.json; preserve the frozen historical pack
and record a new verification revision rather than rewriting this audit record.

The registry has no legacy alias. Its assembly parent is qualified as reference
context; sequence, variant, product and observation masters remain separate.
The unreviewed supplement was reconciled as a lead and was not edited.

Only this run and its publication folder were written. Shared STATE.json,
LOG.md, status.csv, registry and supplements were not edited. LOG-ROW.md supplies
the coordinator's standalone row. No Git command, deployment, server access or
other model work was performed. Branch and working-tree state were not verified
because Git was prohibited. The coordinator owns batch integration.

Validation used the bundled Python interpreter with PYTHONDONTWRITEBYTECODE=1
and the same existing read-only dependency copy as WM-POL-017 via PYTHONPATH:
`R:/02_PROJECTS/02_Meta_Models_Platforms/Ver.cy/current/archives/codex-sessions/enterprise-vercy-apple-google-openai-2026-09-21/work/pydeps`.
No dependency installation or repository-tool modification was needed.
''',encoding='utf-8')
(HERE/'LOG-ROW.md').write_text('| 2026-10-07 | WM-LIV-013 local publication | complete | Sequence 309, Gene / Genomic Feature written to publications/wm-liv-013-gene-genomic-feature as a noncanonical reviewable draft. Codex research and separate frozen no-tools self-audit completed; validation valid, zero critical conflicts. 6 sources, 6 bundles, 12 layers, 12 findings, 36 questions, 12 artifacts and 6 proposed local functions. Claude and Grok skipped under the owner-authorized waiver. Scoped identity, versioned placements, typed feature graphs, product-subject evidence and revision continuity retained. Direct HTTP not attempted under sandbox restriction; six statuses unmeasured, zero measured HTTP 200. Independent-review, source/version, executable-conformance and adoption-policy holds remain. Model-local package complete; shared checkpoint integration reserved for coordinator. |\n',encoding='utf-8')
print(json.dumps({'valid':True,'critical_conflicts':0,'counts':validation['counts'],'package':str(PACKAGE)},indent=2))
