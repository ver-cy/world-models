"""Verify only this local package and write the coordinator handoff."""
import csv
import hashlib
import json
import re
from datetime import datetime, timezone
from pathlib import Path

HERE=Path(__file__).resolve().parent
ROOT=HERE.parents[2]
PACKAGE=ROOT/'publications/wm-vrt-006-channel-community'
NOW=datetime.now(timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ')
def read(path):
    return json.loads(path.read_text(encoding='utf-8'))
def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()
def write(name,value):
    (HERE/name).write_text(json.dumps(value,ensure_ascii=True,indent=2)+'\n',encoding='utf-8')

# Generated display punctuation only; never rewrite frozen research evidence.
page=PACKAGE/'index.html'
text=page.read_text(encoding='utf-8')
for old,new in [('\u00b7','-'),('\u2026','...'),('\u2190','&lt;-'),('\u2013','-'),('\u2014','-'),('\u2018',"'"),('\u2019',"'"),('\u201c','"'),('\u201d','"')]:
    text=text.replace(old,new)
page.write_text(text,encoding='utf-8')
agents=PACKAGE/'AGENTS.md'
text=agents.read_text(encoding='utf-8')
if '## Local package assurance' not in text:
    text+='\n## Local package assurance\n\nThis is a locally generated, noncanonical reviewable draft. Codex is the sole\nactive provider. Claude and Grok were skipped under the owner-authorized waiver;\nthe separate no-tools local self-audit is not independent external review.\n\nIndependent review, source/version verification, qualified adoption profiles\nand executable conformance remain holds. Eight source pages were accessible\nthrough browsing with selected sections reviewed. Direct HTTP was not run under\nthe owner-reported sandbox block; no direct statuses were measured. The local\nchecker is for coordinator execution outside that sandbox.\n\nThe publication lifecycle field records package generation, not verified remote\navailability. Generic history-preservation guidance is subject to the explicit\nretention and lawful payload-erasure rules in this model. No personal payload\nis retained indefinitely merely to preserve immutable history.\n'
    agents.write_text(text,encoding='utf-8')

queue=HERE/'source-verification.csv'
with queue.open(encoding='utf-8',newline='') as f:
    reader=csv.DictReader(f); fields=reader.fieldnames; rows=list(reader)
for row in rows:
    row['notes']='Browser content accessible; selected sections reviewed locally by Codex, not independently. Direct HTTP not attempted under owner-reported sandbox block; status unmeasured. Version, errata, licensing and complete claim verification remain open. See source-review.md.'
with queue.open('w',encoding='utf-8',newline='') as f:
    writer=csv.DictWriter(f,fieldnames=fields,lineterminator='\n'); writer.writeheader(); writer.writerows(rows)

result=read(HERE/'synthesis.result.json')
validation=read(HERE/'synthesis.validation.json')
adjudication=read(HERE/'adjudication.json')
manifest=read(PACKAGE/'publication.json')
spec=json.loads((PACKAGE/'spec.yaml').read_text(encoding='utf-8').split('\n',1)[1])
assert validation['valid'] and not adjudication['critical_conflicts']
assert manifest['model_id']==spec['metaModel']['id']=='WM-VRT-006'
assert manifest['synthesis_sha256']==spec['publication']['synthesisSha256']==digest(HERE/'synthesis.result.json')
assert manifest['review_state']=='reviewable-draft' and not manifest['canonical_publishable']
assert manifest['providers']==['codex'] and manifest['waived_providers']==['claude','grok']
assert manifest['statistics']==validation['counts']
assert spec['structure']==result['structure'] and spec['serviceLayers']==result['service_layers']
assert spec['functions']==result['functions'] and spec['composition']==result['composition']
assert all(h in spec['researchAdjudication']['publicationHolds'] for h in manifest['publication_holds'])
assert all(h.replace('&','&amp;').replace('<','&lt;').replace('>','&gt;').replace('"','&quot;').replace("'",'&#x27;') in page.read_text(encoding='utf-8') for h in manifest['publication_holds'])
freeze=read(HERE/'audit-freeze.json')
assert all(digest(HERE/name)==expected for name,expected in freeze['sha256'].items())
assert (HERE/'check_sources.py').read_text(encoding='utf-8')==(ROOT/'research/runs/wm-pol-017/check_sources.py').read_text(encoding='utf-8').replace('WM-POL-017','WM-VRT-006')
for file in [*HERE.iterdir(),*PACKAGE.iterdir()]:
    if not file.is_file():
        continue
    content=file.read_text(encoding='utf-8')
    assert not re.search('[\u2010-\u2015\u2018-\u201f\u00ab\u00bb]',content),file
    assert content.isascii(),file
report=dict(model_id='WM-VRT-006',checked_at=NOW,valid=True,critical_conflicts=0,counts=validation['counts'],synthesis_sha256=digest(HERE/'synthesis.result.json'),package_files={f.name:digest(f) for f in PACKAGE.iterdir() if f.is_file()},checks=['Repository schema and semantic validation','Frozen audit evidence intact and local plan bound by digest','Publication identity, statistics and synthesis digest','Projected structure, services, functions and composition equal synthesis','Provider waiver and all holds visible in specification, manifest and page','Generated AGENTS.md explains local assurance and retention exception','Research and package punctuation is ASCII','Source checker equals precedent except model ID'],direct_http_attempts=0,direct_http_statuses_measured=False,source_count=8)
write('local-package.validation.json',report)

(HERE/'LOG-ROW.md').write_text('| 2026-10-06 | WM-VRT-006 local publication | complete | Sequence 283 Channel / Community written to publications/wm-vrt-006-channel-community as a noncanonical reviewable draft. Codex source-grounded research, separate frozen no-tools self-audit, adjudication and synthesis completed; validation valid, zero critical conflicts. 8 sources, 6 bundles, 12 layers, 12 findings, 36 questions, 12 artifacts and 6 proposed local functions. Claude and Grok skipped with zero attempts under the owner-authorized single-provider waiver. Distinct channel/community identities, scoped governance and participation, audience controls, moderation evidence and remote-copy limits. Independent-review, source/version, adoption-profile and executable-conformance holds remain. Direct HTTP not attempted under the owner-reported sandbox block; statuses unmeasured and coordinator checker prepared. Shared bookkeeping deferred to the coordinator. |\n',encoding='utf-8')
(HERE/'HANDOFF.md').write_text('''# WM-VRT-006 local publication handoff

Sequence 283 only is complete through local package generation. Validation is
valid with zero critical conflicts: 8 sources, 6 bundles, 12 layers, 12 findings,
36 questions, 12 artifacts and 6 proposed local functions.

Package: publications/wm-vrt-006-channel-community/ with spec.yaml,
publication.json, AGENTS.md and index.html. Review state is reviewable-draft,
noncanonical. See local-package.validation.json for package checks and hashes.
The generated published lifecycle field does not establish remote availability.

Claude and Grok were skipped with zero attempts under the owner override and
research/provider-policy.json. Codex performed source-grounded research and a
separate frozen no-tools self-audit. The audit uses the repository adjudication
plan schema and helpers; its external-provider CLI was not invoked.

All eight source URLs returned readable browser content and selected sections
were reviewed. Direct HTTP was not attempted under the owner-reported sandbox
block. Zero statuses were measured; do not report eight failures or eight HTTP
200 responses. Run research/runs/wm-vrt-006/check_sources.py outside the sandbox.
It reproduces the WM-POL-017 checker except for model ID. Its output updates
source-http-checks.json, while the frozen audit pack preserves the original
not-run evidence. Successful HTTP responses alone do not close the source hold.

Independent external review, source/version verification, qualified adoption
profiles and executable conformance remain substantive holds. The synthesis
also includes the tool's standard provider-waiver reminder. All are visible in
the publication. No critical semantic conflict or publication blocker remains.

The registry has no legacy alias and no ledger edge for this model. Candidate
neighbor IDs were checked against the registry; runtime bindings remain open.
The supplement was treated as an untrusted lead, reconciled in boundary-design.md
and left unchanged. Local functions never execute external moderation actions.

Only this run directory and its publication folder were written. Shared state,
log, status, registry and supplements were not edited. LOG-ROW.md is the row for
the coordinator. No git command, server access or deployment was performed.
Branch and working-tree checks were intentionally omitted under the no-git
override. The coordinator owns shared bookkeeping and batch integration.

Validation used the bundled Python interpreter with PYTHONDONTWRITEBYTECODE=1
and the existing read-only jsonschema dependency copy supplied via PYTHONPATH:
R:/02_PROJECTS/02_Meta_Models_Platforms/Ver.cy/current/archives/codex-sessions/enterprise-vercy-apple-google-openai-2026-09-21/work/pydeps
No dependency installation or repository-tool change was needed.
''',encoding='utf-8')
print(json.dumps(dict(valid=True,model_id='WM-VRT-006',counts=validation['counts'],critical_conflicts=0,package=str(PACKAGE),review_state=manifest['review_state'])))
