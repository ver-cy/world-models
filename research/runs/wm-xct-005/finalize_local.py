"""Check and finalize only WM-XCT-005 run and local publication artifacts."""
import csv
import hashlib
import json
import re
from datetime import datetime, timezone
from pathlib import Path

HERE=Path(__file__).resolve().parent
ROOT=HERE.parents[2]
PACKAGE=ROOT/'publications/wm-xct-005-privacy-aggregation-floor'
NOW=datetime.now(timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ')

def read(path):
    return json.loads(path.read_text(encoding='utf-8'))
def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()
def write(path,value):
    path.write_text(json.dumps(value,ensure_ascii=True,indent=2)+'\n',encoding='utf-8')

for file in PACKAGE.iterdir():
    if file.is_file():
        content=file.read_text(encoding='utf-8')
        for old,new in [('\u00b7','-'),('\u2026','...'),('\u2190','&lt;-'),('\u2010','-'),('\u2011','-'),('\u2012','-'),('\u2013','-'),('\u2014','-'),('\u2015','-'),('\u2018',"'"),('\u2019',"'"),('\u201c','"'),('\u201d','"')]:
            content=content.replace(old,new)
        file.write_text(content,encoding='utf-8')

agents=PACKAGE/'AGENTS.md'
content=agents.read_text(encoding='utf-8')
if '## Local package assurance' not in content:
    content+='\n## Local package assurance\n\nThis is a locally generated, noncanonical reviewable draft. Codex is the sole\nactive provider. Claude and Grok were skipped under the owner-authorized waiver;\nthe separate no-tools Codex self-audit is not independent external review.\n\nIndependent review, source/version verification, qualified adoption profiles and\nexecutable conformance remain holds. Seven selected primary sources were read\nthrough browser tools. No direct HTTP checks were attempted under the reported\nsandbox restriction, so all source HTTP statuses remain unmeasured. See the full\nholds in spec.yaml and the run source-review.md and check_sources.py.\n\nThe package does not certify anonymity, DP, legal compliance or deployment. Its\nfunctions are proposed contracts. Actual computation, accounting mutation and\nrelease require authorized external systems and tested bindings.\n'
    agents.write_text(content,encoding='utf-8')

queue=HERE/'source-verification.csv'
with queue.open(encoding='utf-8',newline='') as h:
    reader=csv.DictReader(h); fields=reader.fieldnames; rows=list(reader)
for row in rows:
    row['live_status']='browser-content-observed; direct-http-unmeasured'
    row['version_status']='document-date-observed; current-version-review-pending' if row['source_id']!='SRC-003' else 'unversioned-guidance-under-review'
    row['claim_support_status']='selected-passages-reviewed-by-codex; independent-review-pending'
    row['notes']='See source-review.md for precise scope. No direct HTTP attempts; coordinator checker prepared. Browser retrieval does not establish full-document review, latest version or operational applicability.'
with queue.open('w',encoding='utf-8',newline='') as h:
    writer=csv.DictWriter(h,fieldnames=fields,lineterminator='\n');writer.writeheader();writer.writerows(rows)

result=read(HERE/'synthesis.result.json')
validation=read(HERE/'synthesis.validation.json')
adjudication=read(HERE/'adjudication.json')
manifest=read(PACKAGE/'publication.json')
spec=json.loads((PACKAGE/'spec.yaml').read_text(encoding='utf-8').split('\n',1)[1])
freeze=read(HERE/'audit-freeze.json')
for name,expected in freeze['sha256'].items():
    assert digest(HERE/name)==expected, name
audit=read(HERE/'adjudication-run.manifest.json')
assert audit['output_sha256']==digest(HERE/'synthesis-plan.json')
assert audit['audit_memo_sha256']==digest(HERE/'no-tools-audit.md')
assert validation['valid'] and not adjudication['critical_conflicts']
assert manifest['synthesis_sha256']==spec['publication']['synthesisSha256']==digest(HERE/'synthesis.result.json')
assert manifest['statistics']==validation['counts']
assert manifest['review_state']=='reviewable-draft' and not manifest['canonical_publishable']
assert manifest['providers']==['codex'] and set(manifest['waived_providers'])=={'claude','grok'}
for target,key in [('structure','structure'),('functions','functions'),('composition','composition'),('serviceLayers','service_layers'),('sources','sources'),('coverage','coverage')]:
    assert spec[target]==result[key],target
assert all(x in spec['researchAdjudication']['publicationHolds'] for x in manifest['publication_holds'])
assert 'source and version verification remains incomplete' in (PACKAGE/'index.html').read_text(encoding='utf-8').lower()
assert (HERE/'check_sources.py').read_text(encoding='utf-8')==(ROOT/'research/runs/wm-pol-017/check_sources.py').read_text(encoding='utf-8').replace('WM-POL-017','WM-XCT-005')
for file in list(HERE.iterdir())+list(PACKAGE.iterdir()):
    if file.is_file():
        content=file.read_text(encoding='utf-8')
        assert not re.search('[\u2010-\u2015\u2018-\u201f\u00ab\u00bb]',content),file
        assert content.isascii(),file
report={'model_id':'WM-XCT-005','checked_at':NOW,'valid':True,'critical_conflicts':0,'counts':validation['counts'],'synthesis_sha256':digest(HERE/'synthesis.result.json'),'package_files':{file.name:digest(file) for file in PACKAGE.iterdir() if file.is_file()},'checks':['Repository schema and semantic validation','Frozen evidence and audit output integrity','Publication identity, counts and synthesis digest','Projected structure, functions, composition, sources and services equal synthesis','Reviewable state, provider waiver, noncanonical flag and visible holds','Plain ASCII artifact punctuation','Coordinator checker matches example with only model identifier changed'],'direct_http_attempt_count':0,'direct_http_status':'unmeasured','http_200_count':0,'http_note':'No requests attempted; zero measured successes is not a source availability result.'}
write(HERE/'local-package.validation.json',report)

handoff='''# WM-XCT-005 local publication handoff

Sequence 221, Privacy Aggregation Floor, is complete through local package
generation only. Validation is valid with zero critical conflicts: 7 primary
sources from 5 organizations, 6 bundles, 12 layers, 12 findings, 48 questions,
12 artifacts and 6 proposed local functions.

Package: `publications/wm-xct-005-privacy-aggregation-floor/`.
Version: `0.1.0`. Review state: `reviewable-draft`, noncanonical.
See `local-package.validation.json` for package and frozen-evidence checks.

Claude and Grok were skipped with zero attempts under the owner override and
existing single-provider waiver. Codex performed source-grounded research,
then a separate frozen no-tools self-audit. Local adjudication used the schema
and helpers from tools/adjudicate_model_research.py without its external CLI.
Repository synthesis, validation and publication tools completed successfully.

Legacy S5 and the unreviewed supplement were reconciled as leads. The draft
separates distinct contributors, count floors, k-anonymity and optional formal
privacy claims. The incoming projection-policy relation leaves threshold
calculation and privacy aggregation assurance here; host release, access,
accountant mutation and audit operations stay external. No source guarantee
or operational conformance is fabricated.

Holds remain: independent external review, source/version verification,
qualified adoption and legal profiles, and executable conformance. Direct HTTP
checks were not attempted because of the owner-reported sandbox restriction.
All seven direct statuses remain unmeasured, with zero measured HTTP 200
responses. Browser readings are documented in source-review.md. The coordinator
can run check_sources.py outside the sandbox; HTTP success alone does not close
claim support, current-version or applicability review.

Only this run and its publication folder were written. Shared STATE.json,
LOG.md, status.csv, registry and supplements were not edited. No git command,
external provider pass, server operation or deployment was performed. The
package's generated published lifecycle is local distribution metadata, not a
claim of remote availability. The coordinator owns batch integration. LOG-ROW.md
contains the proposed single table row. No other model was processed.

Validation used the bundled Python interpreter and the existing read-only
jsonschema copy through PYTHONPATH:
`R:/02_PROJECTS/02_Meta_Models_Platforms/Ver.cy/current/archives/codex-sessions/enterprise-vercy-apple-google-openai-2026-09-21/work/pydeps`.
Python bytecode writes were disabled. No dependency or repository tool changed.

No blocking problem remains for this local reviewable package. Operational use
and any canonical promotion remain subject to the documented holds.
'''
(HERE/'HANDOFF.md').write_text(handoff,encoding='utf-8')
row='| 2026-10-06 | WM-XCT-005 local publication | complete | Sequence 221 Privacy Aggregation Floor written to publications/wm-xct-005-privacy-aggregation-floor as a noncanonical reviewable draft. Codex source-grounded research and separate frozen no-tools self-audit completed; local adjudication and synthesis valid with zero critical conflicts. 7 primary sources from 5 organizations, 6 bundles, 12 layers, 12 findings, 48 questions, 12 artifacts and 6 proposed local functions. Claude and Grok skipped with zero attempts under the owner-authorized single-provider waiver. Host-attached mixin distinguishes count floors, k-anonymity and optional DP evidence; joint disclosure review and cumulative accounting remain explicit. Independent-review, source/version, qualified-adoption and executable-conformance holds remain. Direct HTTP not attempted under the owner-reported sandbox restriction; all statuses unmeasured and coordinator checker prepared. Shared-file integration deferred to the coordinator. |\n'
(HERE/'LOG-ROW.md').write_text(row,encoding='utf-8')
print(json.dumps({'valid':True,'critical_conflicts':0,'counts':validation['counts'],'package':str(PACKAGE),'direct_http_attempts':0}))
