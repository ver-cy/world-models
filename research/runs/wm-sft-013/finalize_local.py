"""Verify and finish only WM-SFT-013's local publication and handoff."""
import csv
import hashlib
import json
import re
from datetime import datetime, timezone
from pathlib import Path

HERE=Path(__file__).resolve().parent
ROOT=HERE.parents[2]
PACKAGE=ROOT/'publications/wm-sft-013-software-change-pull-request'
NOW=datetime.now(timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ')

def read(path):
    return json.loads(path.read_text(encoding='utf-8'))

def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()

def write(name,value):
    (HERE/name).write_text(json.dumps(value,ensure_ascii=True,indent=2)+'\n',encoding='utf-8')

# Generated display punctuation only; frozen research and synthesis stay intact.
page=PACKAGE/'index.html'
content=page.read_text(encoding='utf-8')
for old,new in [('\u00b7','-'),('\u2026','...'),('\u2190','&lt;-'),('\u2013','-'),('\u2014','-'),('\u2018',"'"),('\u2019',"'"),('\u201c','"'),('\u201d','"')]:
    content=content.replace(old,new)
page.write_text(content,encoding='utf-8')
agents=PACKAGE/'AGENTS.md'
text=agents.read_text(encoding='utf-8')
if '## Local package assurance' not in text:
    text+='\n## Local package assurance\n\nThis is a locally generated reviewable draft, not a canonical specification.\nCodex was the sole research provider. Claude and Grok were skipped under the\nowner-authorized waiver. The separate frozen local no-tools self-audit is not\nindependent external review.\n\nIndependent review, live source/version checks, adoption-profile review and\nexecutable conformance remain holds. Eight selected source documents were read\nthrough the web tool. Direct HTTP checks were not attempted in the blocked\nsandbox; zero measured HTTP 200 responses is not a claim of failed source URLs.\nThe coordinator can run the model-local check_sources.py outside the sandbox.\nLocal generation establishes no remote availability. Full holds are in spec.yaml.\n\nHistory preservation is subject to the specification\'s access, lawful\nredaction, retention and deletion rules; do not preserve sensitive payloads\nindefinitely merely to keep a revision history.\n'
    agents.write_text(text,encoding='utf-8')

queue=HERE/'source-verification.csv'
with queue.open(encoding='utf-8',newline='') as handle:
    reader=csv.DictReader(handle); fields=reader.fieldnames; rows=list(reader)
for row in rows:
    row['notes']='Selected sections read by Codex through web tool; see source-review.md. No direct HTTP request attempted; coordinator checker pending. Current deployed-profile applicability and independent claim review remain unverified.'
with queue.open('w',encoding='utf-8',newline='') as handle:
    writer=csv.DictWriter(handle,fieldnames=fields,lineterminator='\n'); writer.writeheader(); writer.writerows(rows)

result=read(HERE/'synthesis.result.json')
validation=read(HERE/'synthesis.validation.json')
adjudication=read(HERE/'adjudication.json')
manifest=read(PACKAGE/'publication.json')
spec=json.loads((PACKAGE/'spec.yaml').read_text(encoding='utf-8').split('\n',1)[1])
synthesis_digest=digest(HERE/'synthesis.result.json')
freeze=read(HERE/'audit-freeze.json')
for name,expected in freeze['sha256'].items():
    assert digest(HERE/name)==expected, name
assert validation['valid'] and not adjudication['critical_conflicts']
assert manifest['model_id']==spec['metaModel']['id']=='WM-SFT-013'
assert manifest['synthesis_sha256']==spec['publication']['synthesisSha256']==synthesis_digest
assert manifest['review_state']=='reviewable-draft' and not manifest['canonical_publishable']
assert manifest['providers']==['codex'] and set(manifest['waived_providers'])=={'claude','grok'}
assert manifest['statistics']==validation['counts']
assert manifest['publication_holds']==spec['researchAdjudication']['publicationHolds']==adjudication['publication_holds']
for key in ('model','sources','structure','functions','composition','coverage'):
    assert spec[key]==result[key],key
assert spec['serviceLayers']==result['service_layers']
for hold in manifest['publication_holds']:
    assert hold in page.read_text(encoding='utf-8'), 'Human page omits hold'
for file in PACKAGE.iterdir():
    if file.is_file():
        assert file.read_text(encoding='utf-8').isascii(), 'Non-ASCII package text: '+file.name
for file in HERE.iterdir():
    if file.is_file():
        assert not re.search('[\u2010-\u2015\u2018-\u201f\u00ab\u00bb]',file.read_text(encoding='utf-8')),file.name
assert (HERE/'check_sources.py').read_text(encoding='utf-8')==(ROOT/'research/runs/wm-pol-017/check_sources.py').read_text(encoding='utf-8').replace('WM-POL-017','WM-SFT-013')
report=dict(model_id='WM-SFT-013',checked_at=NOW,valid=True,critical_conflicts=0,counts=validation['counts'],synthesis_sha256=synthesis_digest,package_files={f.name:digest(f) for f in PACKAGE.iterdir() if f.is_file()},checks=['Repository schema and semantic validation','Audit freeze input digests intact','Local audit plan validated against repository PLAN_SCHEMA','Publication identity, counts and synthesis hash','All research projections equal synthesis','Noncanonical reviewable state, provider waiver and full visible holds','ASCII publication and plain punctuation','Coordinator checker matches prior model except ID'],direct_http_attempted=False,http_200_count=0,http_note='No direct requests attempted; zero measured responses, not eight failed requests',shared_files_updated=False)
write('local-package.validation.json',report)
handoff='''# WM-SFT-013 local publication handoff

Sequence 213 only is complete through local package generation on 2026-10-06.
Validation is valid with zero critical conflicts: 8 sources, 6 bundles,
12 layers, 12 findings, 36 questions, 12 artifacts and 6 proposed functions.

Package: `publications/wm-sft-013-software-change-pull-request/`.
Version: 0.1.0. Review state: reviewable-draft, noncanonical.
See `local-package.validation.json` for projection and digest checks.

Claude and Grok were skipped with zero attempts under the owner instruction
and existing single-provider waiver. Codex performed source-grounded research
and a separate frozen no-tools self-audit. The audit is not independent review.
The repository adjudication schema and helpers were used locally; its external
provider CLI was not invoked. The unreviewed supplement was reconciled and left
unchanged. No legacy predecessor is registered.

Holds remain: independent external review, live source/version verification,
adoption-profile review and executable conformance. The synthesizer also adds
its standard waiver hold, so the manifest contains five hold strings covering
four substantive categories.

Eight selected primary documents were read through the web tool. No direct
HTTP check was attempted in this blocked sandbox. Zero measured HTTP 200
responses does not mean eight failed URLs. The coordinator can run:

```text
python research/runs/wm-sft-013/check_sources.py
```

The checker is identical to WM-POL-017 except for the model ID. Preserve the
frozen evidence pack before updating the generated HTTP report. New checks
do not retroactively close this published draft's holds; any revised claims
or promotion require renewed gates. HTTP success alone is not claim verification.

Only this run folder and this model's publication folder were written.
STATE.json, shared LOG.md, status.csv, registry and card supplement were not
updated. `LOG-ROW.md` is supplied for the coordinator. No Git command was run.
No deployment, server, remote catalogue, messaging or other model was touched.
Coordinator integration and commit remain outside this completed local scope.

Validation used the bundled Python interpreter with PYTHONDONTWRITEBYTECODE=1
and the existing read-only dependency copy through PYTHONPATH:
`R:/02_PROJECTS/02_Meta_Models_Platforms/Ver.cy/current/archives/codex-sessions/enterprise-vercy-apple-google-openai-2026-09-21/work/pydeps`.
No repository tool or dependency installation was changed.
'''
(HERE/'HANDOFF.md').write_text(handoff,encoding='utf-8')
row='| 2026-10-06 | WM-SFT-013 local publication | complete | Software Change / Pull Request, sequence 213, written to publications/wm-sft-013-software-change-pull-request as a noncanonical reviewable draft. Validation valid; zero critical conflicts. 8 primary sources, 6 bundles, 12 layers, 12 findings, 36 questions, 12 artifacts and 6 proposed local functions. Codex source-grounded research and separate frozen no-tools self-audit completed; Claude and Grok skipped under the owner-authorized waiver. Persistent proposal identity, revision-bound review/check evidence, policy-qualified readiness, strategy-dependent outcomes and separately mastered repository/defect/delivery records. Direct HTTP checks unattempted in the blocked sandbox; coordinator checker supplied. Independent-review, source/version, adoption-profile and executable-conformance holds remain. Shared coordinator files unchanged. |\n'
(HERE/'LOG-ROW.md').write_text(row,encoding='utf-8')
print(json.dumps(dict(valid=True,critical_conflicts=0,counts=validation['counts'],publication=str(PACKAGE),hold_strings=len(manifest['publication_holds'])),indent=2))
