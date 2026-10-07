"""Verify and hand off this model's local package only; no shared writes."""
import csv
import hashlib
import html
import json
import re
from datetime import datetime, timezone
from pathlib import Path

HERE=Path(__file__).resolve().parent
ROOT=HERE.parents[2]
PACKAGE=ROOT/'publications/wm-pol-022-sanction-sentence'
def read(path):
    return json.loads(path.read_text(encoding='utf-8'))
def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()
def write(name,obj):
    (HERE/name).write_text(json.dumps(obj,ensure_ascii=True,indent=2)+'\n',encoding='utf-8')

result=read(HERE/'synthesis.result.json')
validation=read(HERE/'synthesis.validation.json')
adj=read(HERE/'adjudication.json')
manifest=read(PACKAGE/'publication.json')
spec=json.loads((PACKAGE/'spec.yaml').read_text(encoding='utf-8').split('\n',1)[1])
assert validation['valid'] and not adj['critical_conflicts']
assert manifest['model_id']=='WM-POL-022'
assert manifest['review_state']=='reviewable-draft' and not manifest['canonical_publishable']
assert manifest['synthesis_sha256']==spec['publication']['synthesisSha256']==digest(HERE/'synthesis.result.json')
assert manifest['statistics']==spec['statistics']==validation['counts']
assert manifest['providers']==['codex'] and manifest['waived_providers']==['claude','grok']
assert spec['structure']==result['structure'] and spec['functions']==result['functions']
assert spec['serviceLayers']==result['service_layers'] and spec['composition']==result['composition']
assert spec['researchAdjudication']['publicationHolds']==manifest['publication_holds']==adj['publication_holds']
for name,sha in read(HERE/'audit-freeze.json')['sha256'].items():
    assert digest(HERE/name)==sha, name
audit=read(HERE/'adjudication-run.manifest.json')
assert audit['tools_enabled']==[] and not audit['independent_external_review']
assert audit['output_sha256']==digest(HERE/'synthesis-plan.json')
assert audit['audit_memo_sha256']==digest(HERE/'no-tools-audit.md')
expected=(ROOT/'research/runs/wm-pol-017/check_sources.py').read_text(encoding='utf-8').replace('WM-POL-017','WM-POL-022')
assert (HERE/'check_sources.py').read_text(encoding='utf-8')==expected

# Generated display punctuation is normalized inside this package only.
page=PACKAGE/'index.html'
text=page.read_text(encoding='utf-8')
for old,new in [('\u00b7','-'),('\u2026','...'),('\u2190','&lt;-'),('\u2013','-'),('\u2014','-'),('\u2018',"'"),('\u2019',"'"),('\u201c','"'),('\u201d','"')]:
    text=text.replace(old,new)
page.write_text(text,encoding='utf-8')
agents=PACKAGE/'AGENTS.md'
text=agents.read_text(encoding='utf-8')
if '## Local package assurance' not in text:
    text+='\n## Local package assurance\n\nThis is a locally generated, noncanonical reviewable draft. Codex is the sole\nactive provider; Claude and Grok were skipped with zero attempts under the\nowner-authorized waiver. The separate no-tools Codex self-audit is not\nindependent external review. Package generation does not establish remote\navailability.\n\n'
    text+='\n'.join('- '+h for h in manifest['publication_holds'])+'\n'
    text+='\nPreservation of historical provenance is subject to lawful retention, restriction\nand payload disposal. Follow the detailed serviceLayers rules in spec.yaml;\nno perpetual personal-data history is required.\n'
    agents.write_text(text,encoding='utf-8')

queue=HERE/'source-verification.csv'
with queue.open(encoding='utf-8',newline='') as f:
    reader=csv.DictReader(f); fields=reader.fieldnames; rows=list(reader)
for row in rows:
    row['notes']='Selected sections readable and reviewed by Codex through the web tool; not independent review. Direct HTTP not attempted under owner-reported sandbox block; no status measured. Version/applicability gate remains open; see source-review.md.'
with queue.open('w',encoding='utf-8',newline='') as f:
    writer=csv.DictWriter(f,fieldnames=fields,lineterminator='\n');writer.writeheader();writer.writerows(rows)

for path in PACKAGE.iterdir():
    assert path.is_file(), path
    text=path.read_text(encoding='utf-8')
    assert text.isascii(), path
    assert not re.search('[\u2010-\u2015\u2018-\u201f\u00ab\u00bb]',text),path
for path in HERE.iterdir():
    if path.suffix in ['.md','.json','.py','.csv']:
        assert not re.search('[\u2010-\u2015\u2018-\u201f\u00ab\u00bb]',path.read_text(encoding='utf-8')),path
visible=html.unescape(page.read_text(encoding='utf-8'))
assert all(h in visible for h in manifest['publication_holds'])
assert all(h in agents.read_text(encoding='utf-8') for h in manifest['publication_holds'])
assert read(HERE/'source-http-checks.json')['attempt_count']==0
write('local-package.validation.json',dict(model_id='WM-POL-022',sequence=353,checked_at=datetime.now(timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ'),valid=True,critical_conflicts=0,counts=validation['counts'],review_state=manifest['review_state'],synthesis_sha256=digest(HERE/'synthesis.result.json'),package_files={p.name:digest(p) for p in PACKAGE.iterdir()},checks=['Repository research schema and semantic validation','Frozen evidence digests and no-tools plan/memo hashes','Publication identity, counts, structure, functions, service layers and synthesis hash','Noncanonical reviewable state, provider skips and visible holds in all package views','Plain punctuation across local research and publication artifacts','Coordinator HTTP checker matches WM-POL-017 except model ID'],direct_http_attempts=0,http_statuses_measured=False,http_200_count=0))
(HERE/'HANDOFF.md').write_text('''# WM-POL-022 local publication handoff

Sequence 353, Sanction / Sentence, is complete through local package generation.
Validation is valid with zero critical conflicts: 7 sources, 6 bundles,
12 layers, 12 findings, 36 questions, 12 artifacts and 6 proposed local functions.

Package: publications/wm-pol-022-sanction-sentence/ (version 0.1.0).
Contains spec.yaml, publication.json, AGENTS.md and the human card index.html.
Review state is reviewable-draft, noncanonical. See local-package.validation.json.
The publication tool's published lifecycle denotes this generated distribution;
it does not establish a live site deployment or source repository availability.

Codex source-grounded research, a separate frozen no-tools local self-audit,
repository-plan adjudication and deterministic synthesis are complete. Claude
and Grok were skipped with zero attempts under the existing waiver. No external
result was admitted. The unreviewed supplement was reconciled and left unchanged.
The registry has no legacy alias. The candidate incoming judgment relation is
preserved without absorbing judgment or enforcement lifecycles.

Independent external review, source/version verification, qualified legal-profile
review and executable conformance remain holds. Seven documents were readable
through the web tool for selected-section review. Direct HTTP was not attempted
under the owner-reported sandbox restriction; zero local response statuses were
measured. check_sources.py matches the WM-POL-017 checker except the model ID and
is ready for coordinator execution outside the sandbox. HTTP success alone will
not close substantive source or current-law review.

Only this research run and publication folder were written. Shared STATE.json,
LOG.md, status.csv, registry, supplements and indexes were left to the coordinator.
LOG-ROW.md contains one prepared coordinator row. No git command, commit,
deployment, server operation or external provider call was performed. The branch
name was read from .git/HEAD; clean-tree status was not asserted.

Validation used the bundled interpreter and the existing read-only jsonschema
copy through PYTHONPATH:
R:/02_PROJECTS/02_Meta_Models_Platforms/Ver.cy/current/archives/codex-sessions/enterprise-vercy-apple-google-openai-2026-09-21/work/pydeps
PYTHONDONTWRITEBYTECODE=1 prevented dependency or repository import cache writes.
No dependency was installed and no repository tool was modified.

No blocking problem remains for this local reviewable draft. Stop after this
model; the coordinator owns batch bookkeeping and further source checks.
''',encoding='utf-8')
(HERE/'LOG-ROW.md').write_text('| 2026-10-07 | WM-POL-022 local publication | complete | Sequence 353 Sanction / Sentence packaged in publications/wm-pol-022-sanction-sentence as a noncanonical reviewable draft. Codex source-grounded research, separate frozen no-tools self-audit, local adjudication and synthesis completed; validation valid, zero critical conflicts. 7 sources, 6 bundles, 12 layers, 12 findings, 36 questions, 12 artifacts and 6 proposed local functions. Claude and Grok skipped with zero attempts under the owner-authorized single-provider waiver. Persistent consequence identity, distinct legal-effect dimensions, qualified term and credit relationships, separate breach allegations and determinations, residual obligations and scoped record disposition preserve external masters. Dangerous subjects remain at policy level. Independent-review, source/version, legal-profile and executable-conformance holds remain. Seven documents readable for selected-section review; direct HTTP not attempted, no status measured, coordinator checker prepared. Shared bookkeeping reserved for the coordinator; stopped after this model. |\n',encoding='utf-8')
print(json.dumps({'valid':True,'critical_conflicts':0,'counts':validation['counts'],'publication':str(PACKAGE)}))
