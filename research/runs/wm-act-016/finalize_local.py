"""Verify and finish only this model's local package and handoff."""
import csv
import hashlib
import json
import re
from datetime import datetime, timezone
from pathlib import Path

HERE=Path(__file__).resolve().parent
ROOT=HERE.parents[2]
PACKAGE=ROOT/'publications/wm-act-016-observed-phenomenon'
NOW=datetime.now(timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ')

def read(path):
    return json.loads(path.read_text(encoding='utf-8'))

def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()

# Generated display punctuation only; frozen synthesis bytes are unchanged.
page=PACKAGE/'index.html'
content=page.read_text(encoding='utf-8')
for old,new in [('\u00b7','-'),('\u2026','...'),('\u2190','&lt;-'),('\u2013','-'),('\u2014','-'),('\u2018',"'"),('\u2019',"'"),('\u201c','"'),('\u201d','"')]:
    content=content.replace(old,new)
page.write_text(content,encoding='utf-8')
agents=PACKAGE/'AGENTS.md'
content=agents.read_text(encoding='utf-8')
content+='\n## Local package assurance\n\nThis is a locally generated, noncanonical reviewable draft. Codex is the sole\nactive provider; Claude and Grok were skipped with zero attempts under the\nowner-authorized waiver. A separate frozen no-tools self-audit is complete,\nbut is not independent external review.\n\nIndependent review, direct source/version verification, qualified domain\nprofiles and executable schemas and mappings remain holds. Selected browser\ncontent from all eight sources was reviewed. Direct HTTP was not attempted\nunder the sandbox restriction; no HTTP status was measured. The coordinator\nchecker is in research/runs/wm-act-016/check_sources.py.\n\nThe generated publication status describes the local distribution only.\nRemote availability is not established by this package.\n'
agents.write_text(content,encoding='utf-8')

queue=HERE/'source-verification.csv'
with queue.open(encoding='utf-8',newline='') as f:
    reader=csv.DictReader(f); fields=reader.fieldnames; rows=list(reader)
for row in rows:
    row['live_status']='unverified-direct-http'
    row['version_status']='pinned-document-current-suitability-unverified'
    row['claim_support_status']='selected-sections-reviewed-by-codex'
    row['notes']='Browser-readable source content reviewed; see source-review.md for scope. Direct HTTP not attempted under owner-reported sandbox restriction. Independent review, body hash and current applicability remain open.'
with queue.open('w',encoding='utf-8',newline='') as f:
    writer=csv.DictWriter(f,fieldnames=fields,lineterminator='\n'); writer.writeheader(); writer.writerows(rows)

result=read(HERE/'synthesis.result.json')
validation=read(HERE/'synthesis.validation.json')
adjudication=read(HERE/'adjudication.json')
manifest=read(PACKAGE/'publication.json')
spec=json.loads((PACKAGE/'spec.yaml').read_text(encoding='utf-8').split('\n',1)[1])
synthesis_digest=digest(HERE/'synthesis.result.json')
assert validation['valid'] and not adjudication['critical_conflicts']
assert manifest['model_id']==spec['model']['model_id']=='WM-ACT-016'
assert manifest['synthesis_sha256']==spec['publication']['synthesisSha256']==synthesis_digest
assert manifest['review_state']=='reviewable-draft' and not manifest['canonical_publishable']
assert manifest['providers']==['codex'] and set(manifest['waived_providers'])=={'claude','grok'}
assert manifest['statistics']==validation['counts']
for key in ('structure','functions','composition'):
    assert spec[key]==result[key]
assert spec['serviceLayers']==result['service_layers']
assert manifest['publication_holds']==spec['researchAdjudication']['publicationHolds']
for hold in manifest['publication_holds']:
    import html
    assert html.escape(hold) in page.read_text(encoding='utf-8') or hold in page.read_text(encoding='utf-8')
freeze=read(HERE/'audit-freeze.json')
for name,expected in freeze['sha256'].items():
    assert digest(HERE/name)==expected, name
assert (HERE/'check_sources.py').read_text(encoding='utf-8')==(ROOT/'research/runs/wm-pol-017/check_sources.py').read_text(encoding='utf-8').replace('WM-POL-017','WM-ACT-016')
for file in PACKAGE.iterdir():
    text=file.read_text(encoding='utf-8')
    assert text.isascii(),file
    assert not re.search('[\u2010-\u2015\u2018-\u201f\u00ab\u00bb]',text),file
report={'model_id':'WM-ACT-016','checked_at':NOW,'valid':True,'critical_conflicts':0,'counts':validation['counts'],'synthesis_sha256':synthesis_digest,'package_files':{file.name:digest(file) for file in PACKAGE.iterdir()},'checks':['Repository research schema and semantic validation','Frozen audit evidence intact and plan schema validated','Publication identity, counts, synthesis digest and structure equality','Visible holds and noncanonical reviewable state','Provider skips and waiver preserved','Package ASCII punctuation','Coordinator checker matches example except model ID'],'direct_http_attempt_count':0,'measured_http_200_count':0,'scope':'Only this model run and publication folder; coordinator owns all shared bookkeeping.'}
(HERE/'local-package.validation.json').write_text(json.dumps(report,indent=2)+'\n',encoding='utf-8')
(HERE/'HANDOFF.md').write_text('''# WM-ACT-016 local publication handoff

Sequence 236, Observed Phenomenon, is complete through local publication only.
Validation is valid with zero critical conflicts: 8 primary sources from
4 organizations, 6 bundles, 12 layers, 12 findings, 48 questions, 48 candidate
data elements, 12 artifacts and 6 proposed local functions.

Package: publications/wm-act-016-observed-phenomenon/.
Includes spec.yaml, publication.json, AGENTS.md and index.html.
Research state: reviewable-draft, noncanonical. See local-package.validation.json.

The root is a recurring-pattern description. Observations, events, situations,
official statistical products and analytical execution retain separate masters.
Legacy X2 and the unreviewed supplement were reconciled as inputs. Universal
unit, territory, series-membership and anomaly-to-trend assumptions were
qualified; no inherited conformance badge or wildcard import was admitted.
No relation-ledger rows existed for this model; proposed references are optional.

Claude and Grok were skipped with zero attempts under the owner override and
provider waiver. Codex research passed schema and semantic validation, followed
by a separately assessed frozen no-tools self-audit. The local adjudication uses
the repository plan schema and helpers without invoking its Claude CLI.

Holds: independent external review; source/current-version verification;
scientific and adopting-policy profiles; executable schemas, bindings and
acceptance fixtures. These remain visible in the package. Eight admitted sources
were browser-readable and selected claims reviewed. Direct HTTP was not
attempted under the sandbox restriction: zero measured HTTP 200 responses,
not a finding that the URLs failed. check_sources.py matches WM-POL-017 except
for the model ID and is ready for the coordinator to run outside the sandbox.
After running it, reconcile the measured results with source-verification.csv;
HTTP success alone cannot close version, applicability or independent-review holds.

Only research/runs/wm-act-016/ and this publication folder were written.
Shared state, log, status, registry and supplements were left to the coordinator.
LOG-ROW.md contains the proposed single integration row. No Git command,
deployment, server operation or external provider pass was run.

Validation used the bundled Python interpreter with PYTHONDONTWRITEBYTECODE=1
and the existing read-only jsonschema dependency copy supplied via PYTHONPATH:
R:/02_PROJECTS/02_Meta_Models_Platforms/Ver.cy/current/archives/codex-sessions/enterprise-vercy-apple-google-openai-2026-09-21/work/pydeps.
No repository tool was changed and no dependency installed. No blocking problem
remains for the authorized local-package scope. Stop after this model.
''',encoding='utf-8')
(HERE/'LOG-ROW.md').write_text('| 2026-10-06 | WM-ACT-016 local publication | complete | Sequence 236 Observed Phenomenon packaged at publications/wm-act-016-observed-phenomenon as a noncanonical reviewable draft. Codex source-grounded research, separate frozen no-tools self-audit, local adjudication and synthesis completed; validation valid, zero critical conflicts. 8 primary sources, 6 bundles, 12 layers, 12 findings, 48 questions, 12 artifacts and 6 proposed local functions. Claude and Grok skipped with zero attempts under the owner-authorized waiver. Recurring-pattern boundary reconciled with legacy X2 and unreviewed supplement; observation masters, analytical execution and official products remain external. Direct HTTP not attempted under the sandbox restriction, no status measured; coordinator checker prepared. Independent-review, source/version, domain-profile and executable-conformance holds remain. Shared integration is coordinator-owned; stopped after this model. |\n',encoding='utf-8')
print(json.dumps({'valid':True,'critical_conflicts':0,'counts':validation['counts'],'package':str(PACKAGE),'holds':len(manifest['publication_holds'])}))
