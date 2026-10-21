"""Verify this local package and write coordinator handoff only."""
import csv
import hashlib
import html
import json
import re
from datetime import datetime, timezone
from pathlib import Path

HERE=Path(__file__).resolve().parent
ROOT=HERE.parents[2]
PACKAGE=ROOT/'publications/wm-ai-012-benchmark-result'

def read(path):
    return json.loads(path.read_text(encoding='utf-8'))

def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()

def write(name,value):
    (HERE/name).write_text(json.dumps(value,ensure_ascii=True,indent=2)+'\n',encoding='utf-8')

# The shared renderer inserts display punctuation. Normalize this package only.
page=PACKAGE/'index.html'
content=page.read_text(encoding='utf-8')
for old,new in [('\u00b7','-'),('\u2026','...'),('\u2190','&lt;-'),('\u2192','-&gt;'),('\u2013','-'),('\u2014','-'),('\u2018',"'"),('\u2019',"'"),('\u201c','"'),('\u201d','"')]:
    content=content.replace(old,new)
page.write_text(content,encoding='utf-8')
agents=PACKAGE/'AGENTS.md'
content=agents.read_text(encoding='utf-8')
if '## Local package assurance' not in content:
    content+='\n## Local package assurance\n\nThis is a locally generated noncanonical reviewable draft. Codex is the sole\nactive research provider. Claude and Grok were skipped with zero attempts under\nthe owner-authorized waiver. The separate frozen local no-tools self-audit is\nnot independent external review.\n\nIndependent review, source/version verification, qualified benchmark-profile\nadoption and executable conformance remain holds. Seven sources supplied\nselected readable web-service text. Direct HTTP checks were not attempted;\nstatus codes and body hashes remain unmeasured. No benchmark was executed.\nSee spec.yaml for the full holds. Package URLs do not establish remote\navailability. Local lifecycle publication does not imply deployment.\n'
    agents.write_text(content,encoding='utf-8')

with (HERE/'source-verification.csv').open(encoding='utf-8',newline='') as handle:
    reader=csv.DictReader(handle); fields=reader.fieldnames; rows=list(reader)
for row in rows:
    row['notes']='Selected web-service text reviewed by Codex; see source-review.md. Direct HTTP not attempted under owner-reported sandbox restriction; status and body hash unmeasured. Independent review and exact-version/applicability checks remain open.'
with (HERE/'source-verification.csv').open('w',encoding='utf-8',newline='') as handle:
    writer=csv.DictWriter(handle,fieldnames=fields,lineterminator='\n');writer.writeheader();writer.writerows(rows)

result=read(HERE/'synthesis.result.json')
validation=read(HERE/'synthesis.validation.json')
adjudication=read(HERE/'adjudication.json')
manifest=read(PACKAGE/'publication.json')
spec=json.loads((PACKAGE/'spec.yaml').read_text(encoding='utf-8').split('\n',1)[1])
assert validation['valid'] and not adjudication['critical_conflicts']
assert manifest['synthesis_sha256']==spec['publication']['synthesisSha256']==digest(HERE/'synthesis.result.json')
assert manifest['review_state']=='reviewable-draft' and not manifest['canonical_publishable']
assert manifest['model_id']=='WM-AI-012' and manifest['slug']=='wm-ai-012-benchmark-result'
assert manifest['statistics']==validation['counts']
for key in ('model','sources','structure','functions','composition','coverage'):
    assert spec[key]==result[key], key
assert spec['serviceLayers']==result['service_layers']
assert manifest['publication_holds']==spec['researchAdjudication']['publicationHolds']==adjudication['publication_holds']
page_text=html.unescape(page.read_text(encoding='utf-8'))
for hold in manifest['publication_holds']:
    assert hold in page_text, 'Hold missing from human page'
for name,expected in read(HERE/'audit-freeze.json')['sha256'].items():
    assert digest(HERE/name)==expected, 'Frozen evidence changed: '+name
for file in PACKAGE.iterdir():
    text=file.read_text(encoding='utf-8')
    assert not re.search('[\u2010-\u2015\u2018-\u201f\u00ab\u00bb]',text),file.name
    assert text.isascii(),file.name
assert (HERE/'check_sources.py').read_text(encoding='utf-8')==(ROOT/'research/runs/wm-pol-017/check_sources.py').read_text(encoding='utf-8').replace('WM-POL-017','WM-AI-012')
report=dict(model_id='WM-AI-012',sequence=158,checked_at=datetime.now(timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ'),valid=True,critical_conflicts=0,counts=validation['counts'],review_state='reviewable-draft',canonical=False,publication_folder='publications/wm-ai-012-benchmark-result',synthesis_sha256=digest(HERE/'synthesis.result.json'),package_files={p.name:digest(p) for p in PACKAGE.iterdir()},checks=['Research schema and semantic validator passed','Local PLAN_SCHEMA validated with frozen evidence intact','Package identity, synthesis digest and counts match','All result sections project without semantic change','All holds visible in specification, manifest and human page','Agent bootstrap discloses waiver and source limits','Package punctuation is ASCII','Coordinator checker equals reference except model ID'],direct_http_attempts=0,measured_http_200=0,source_status='Selected web-service text only; direct status and body hashes unmeasured')
write('local-package.validation.json',report)
(HERE/'HANDOFF.md').write_text('''# WM-AI-012 local publication handoff

Sequence 158 only is complete through local package generation on 2026-10-21.
Repository validation is valid with zero critical conflicts: 7 primary sources,
6 bundles, 12 layers, 12 findings, 48 questions, 12 artifacts and 6 proposed
local functions. Package: `publications/wm-ai-012-benchmark-result/`.

Research state: noncanonical `reviewable-draft`. The publication lifecycle field
is the repository tool's local package status; remote availability was not
checked. The package contains `spec.yaml`, `publication.json`, `AGENTS.md` and
`index.html`. See `local-package.validation.json` for package hashes and checks.

The boundary is a persistent reported-result entity. Evaluation execution,
benchmark/dataset definitions and tested artifacts remain external masters.
The registry parent is reconciled as context, not automatic inheritance.
No legacy alias, model-specific supplement or direct relation ledger row was
present. No actual benchmark was run and no real score was verified.

Claude and Grok were skipped with zero attempts under the explicit owner
override and existing single-provider waiver. Source-grounded Codex research
was frozen, followed by a separate no-tools local self-audit. This is not
independent external review. The repository adjudication helpers and PLAN_SCHEMA
were used; the default external-provider CLI was not invoked. Deterministic
comparison, synthesis, research validation and local publication tools ran.

Holds remain: independent external review; source/version/rights verification;
qualified benchmark and statistical profile adoption; executable instance
schemas, pinned neighbor bindings, mappings and conformance fixtures. All are
visible in the specification, manifest and human page, with a bootstrap summary.

Seven admitted URLs supplied selected readable text through the web service.
Direct HTTP checks were not attempted under the owner-reported sandbox
restriction: 0 attempts, 0 measured HTTP 200, every status and body hash
unmeasured. This does not mean seven requests failed. The checker is identical
to wm-pol-017/check_sources.py except for the model ID. The coordinator may run:

`python research/runs/wm-ai-012/check_sources.py`

That replaces the explicit not-attempted `source-http-checks.json` placeholder
with measured results; the original placeholder remains in the frozen evidence
pack. A rerun will necessarily change that file's freeze hash and must be
recorded as post-audit verification, not as original audit evidence. HTTP success
alone does not close version, substance, licensing or applicability holds.

Python dependency: the bundled interpreter at
`C:/Users/archi/.cache/codex-runtimes/codex-primary-runtime/dependencies/python/python.exe`
used `-B` and the existing read-only jsonschema dependency copy from the
wm-pol-017 handoff via PYTHONPATH. No dependency installation or shared tool edit.

Only this run and this publication folder were written. Shared state, log,
status, registry and supplements were not edited. LOG-ROW.md is provided for
the coordinator. No git command, deployment, server action or remote write was
performed. Stop here; coordinator owns batch bookkeeping and any later release.
''',encoding='utf-8')
(HERE/'LOG-ROW.md').write_text('| 2026-10-21 | WM-AI-012 local publication | complete | Sequence 158 Benchmark Result packaged in publications/wm-ai-012-benchmark-result as a noncanonical reviewable draft. Validation valid; zero critical conflicts. 7 primary sources, 6 bundles, 12 layers, 12 findings, 48 questions, 12 artifacts and 6 proposed local functions. Codex source-grounded research, separate frozen no-tools self-audit, adjudication and synthesis complete. Claude and Grok skipped with zero attempts under the owner-authorized waiver. Result identity, typed outcomes, reproduction evidence, scoped verification, qualified comparison and correction lineage remain distinct. Seven sources supplied selected web-service text; direct HTTP unattempted, statuses and hashes unmeasured, coordinator checker prepared. Independent-review, source/version, benchmark-profile and executable-conformance holds remain. Shared bookkeeping reserved for the coordinator; stopped after this model. |\n',encoding='utf-8')
print(json.dumps(dict(valid=True,critical_conflicts=0,counts=validation['counts'],publication=str(PACKAGE)),indent=2))
