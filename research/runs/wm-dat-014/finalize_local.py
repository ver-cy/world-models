"""Verify and finish only the WM-DAT-014 research and local package."""
import csv
import hashlib
import html
import json
import re
import sys
from pathlib import Path

HERE=Path(__file__).resolve().parent
ROOT=HERE.parents[2]
PACKAGE=ROOT/'publications/wm-dat-014-dimension-and-hierarchy'
sys.path.insert(0,str(ROOT/'tools'))
from validate_model_research import validate
def read(path):
    return json.loads(path.read_text(encoding='utf-8'))
def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()
def write(path,value):
    path.write_text(json.dumps(value,ensure_ascii=True,indent=2)+'\n',encoding='utf-8')

freeze=read(HERE/'audit-freeze.json')
for name,expected in freeze['sha256'].items():
    assert digest(HERE/name)==expected, 'Frozen file changed: '+name
assert (HERE/'check_sources.py').read_text(encoding='utf-8')==(ROOT/'research/runs/wm-pol-017/check_sources.py').read_text(encoding='utf-8').replace('WM-POL-017','WM-DAT-014')
result=read(HERE/'synthesis.result.json')
report=validate(result,'WM-DAT-014')
assert report['valid'], report
adjudication=read(HERE/'adjudication.json')
assert not adjudication['critical_conflicts']
assert adjudication['status']=='reviewable-draft' and not adjudication['publishable']
manifest=read(HERE/'adjudication-run.manifest.json')
assert manifest['output_sha256']==digest(HERE/'synthesis-plan.json')
assert manifest['audit_memo_sha256']==digest(HERE/'no-tools-audit.md')

# Normalize generator display punctuation locally without editing shared tools.
replacements={chr(0x2013):'-',chr(0x2014):'-',chr(0x2018):"'",chr(0x2019):"'",chr(0x201c):'"',chr(0x201d):'"',chr(0xab):'"',chr(0xbb):'"',chr(0xb7):'-',chr(0x2026):'...',chr(0x2190):'&lt;-'}
for path in PACKAGE.iterdir():
    if path.is_file() and path.suffix in ('.html','.md','.json','.yaml'):
        content=path.read_text(encoding='utf-8')
        for old,new in replacements.items():
            content=content.replace(old,new)
        path.write_text(content,encoding='utf-8')
agents=PACKAGE/'AGENTS.md'
text=agents.read_text(encoding='utf-8')
if '## Local package assurance' not in text:
    text+='\n## Local package assurance\n\nThis package was generated locally as a noncanonical reviewable draft. Codex\nis the sole research provider. Claude and Grok were skipped with zero attempts\nunder the owner waiver; the separate no-tools self-audit is not independent\nexternal review. No remote availability is established by local generation.\n\nIndependent review, source/version verification, adoption profiles and\nexecutable conformance remain holds. Direct HTTP checks were not attempted\nunder the owner-reported sandbox restriction; statuses and source body hashes\nare unmeasured. The coordinator checker is in the model research folder.\nSelected source text access is documented separately in source-review.md.\n\nPreserve structural reference continuity only within the adopting retention\npolicy. History is not a reason to retain sensitive payloads indefinitely.\nThe analytical dimension subject is distinct from the owner-package service\ncalled Dimension. See spec.yaml for all boundaries and holds.\n'
    agents.write_text(text,encoding='utf-8')

pub=read(PACKAGE/'publication.json')
spec=json.loads('\n'.join(line for line in (PACKAGE/'spec.yaml').read_text(encoding='utf-8').splitlines() if not line.startswith('#')))
assert pub['synthesis_sha256']==digest(HERE/'synthesis.result.json')
assert not pub['canonical_publishable'] and pub['review_state']=='reviewable-draft'
assert pub['publication_holds']==adjudication['publication_holds']
assert spec['researchAdjudication']['publicationHolds']==adjudication['publication_holds']
for key in ('model','sources','structure','functions','composition','coverage'):
    assert spec[key]==result[key], 'Projection mismatch: '+key
assert spec['serviceLayers']==result['service_layers']
page=html.unescape((PACKAGE/'index.html').read_text(encoding='utf-8'))
assert all(h in page for h in adjudication['publication_holds'])

# Check requested character and naming constraints in the model's artifacts.
forbidden_names=[''.join(map(chr,codes)) for codes in ([79,114,107,101,115,116,114,111,110],[65,120,105,97,99,114,97,99,121],[77,79,83])]
punctuation=set(map(chr,[0x2013,0x2014,0x2018,0x2019,0x201c,0x201d,0xab,0xbb]))
for folder in (HERE,PACKAGE):
    for path in folder.iterdir():
        if path.is_file() and path.suffix in ('.md','.json','.yaml','.html','.csv','.py'):
            content=html.unescape(path.read_text(encoding='utf-8'))
            assert not punctuation.intersection(content), 'Disallowed punctuation: '+str(path)
            assert not any(re.search(r'\b'+re.escape(n)+r'\b',content,re.I) for n in forbidden_names), 'Disallowed name: '+str(path)

queue=HERE/'source-verification.csv'
with queue.open(encoding='utf-8',newline='') as handle:
    reader=csv.DictReader(handle); fields=reader.fieldnames; rows=list(reader)
for row in rows:
    row['live_status']='unverified-direct-http-not-attempted'
    row['version_status']='pinned-selected-text-current-version-review-pending'
    row['claim_support_status']='selected-content-reviewed-by-codex-not-independent'
    row['notes']='See source-review.md. Web-service content access is not a measured direct HTTP status. Full version/errata and operational applicability review remain held.'
    if row['source_id']=='SRC-008':
        row['notes']+=' Index supports version discovery only; linked 3.1 Information Model retrieval failed.'
with queue.open('w',encoding='utf-8',newline='') as handle:
    writer=csv.DictWriter(handle,fieldnames=fields,lineterminator='\n'); writer.writeheader(); writer.writerows(rows)

checks={'valid':True,'model_id':'WM-DAT-014','sequence':166,'critical_conflicts':0,'research_validation':report,'publication_folder':PACKAGE.relative_to(ROOT).as_posix(),'review_state':'reviewable-draft','canonical_publishable':False,'holds_count':len(pub['publication_holds']),'checks':['Frozen evidence hashes intact','Repository PLAN_SCHEMA validated by local adjudication helper','Research schema and semantic validation valid','Publication synthesis digest matches','Specification preserves complete research structure and service layers','All four holds visible in manifest, specification and human page','Source checker matches the completed example except model ID','Requested punctuation and prohibited-name scans passed'],'package_sha256':{p.name:digest(p) for p in PACKAGE.iterdir() if p.is_file()},'direct_http_attempted':False,'http_statuses_measured':0,'independent_external_review':False}
write(HERE/'local-package.validation.json',checks)
(HERE/'HANDOFF.md').write_text('''# WM-DAT-014 local publication handoff

Sequence 166, Dimension and Hierarchy, is complete through local package
generation only. Validation is valid with zero critical conflicts: 8 primary
sources from 3 organizations, 6 bundles, 12 layers, 12 findings, 48 questions,
12 artifacts and 6 proposed local functions.

Package: publications/wm-dat-014-dimension-and-hierarchy/.
Required files spec.yaml, publication.json and AGENTS.md are present, together
with index.html. Review state is reviewable-draft, noncanonical. See
local-package.validation.json for package hashes and projection checks.

The root is one reusable analytical dimension definition. Hierarchy views,
occurrences and source members have distinct identities. Flat, multi-parent,
multi-root and ragged cases are supported by explicit profiles. Roll-up
eligibility depends on metric-specific evidence; this model computes no totals.
The registry Dataset parent is an optional consumer/reference boundary.
No relationship-ledger rows, legacy alias/specification or matching card
supplement were found for this model.

Claude and Grok were skipped with zero attempts under the existing waiver.
Codex performed source-grounded research, then a separate frozen no-tools
self-audit. The repository adjudication helpers and plan schema were used
locally; the external-provider-launching adjudication CLI was not invoked.
Fifteen dispositions, four holds and three deferred items are recorded.

Holds: independent external review; live source/version/errata verification;
qualified adoption profiles; nested schemas, neighbor pins and executable
conformance. Eight admitted URLs supplied selected readable web-service text.
No direct HTTP request was attempted under the owner-reported sandbox block;
no statuses or source body hashes were measured. check_sources.py is ready for
the coordinator outside the sandbox. The SDMX 3.1 Information Model link failed
in the web service; substantive SDMX alignment is explicitly pinned to 3.0.
HTTP success alone will not close substantive source or applicability holds.

Validation used the bundled interpreter:
C:/Users/archi/.cache/codex-runtimes/codex-primary-runtime/dependencies/python/python.exe
with PYTHONDONTWRITEBYTECODE=1 and the existing read-only dependency copy used
by WM-POL-017 on PYTHONPATH:
R:/02_PROJECTS/02_Meta_Models_Platforms/Ver.cy/current/archives/codex-sessions/enterprise-vercy-apple-google-openai-2026-09-21/work/pydeps
No dependency was installed and no shared tool was modified.

Only this model run and publication folder were written by this task. Shared
state, log, status, registry and supplements were not edited. No git command,
deployment, server, SSH or external publication operation was run. LOG-ROW.md
is the coordinator-ready row. Shared bookkeeping and any commit are reserved
for the coordinator. No other model was started.
''',encoding='utf-8')
(HERE/'LOG-ROW.md').write_text('| 2026-10-21 | WM-DAT-014 local publication | complete | Sequence 166 Dimension and Hierarchy packaged in publications/wm-dat-014-dimension-and-hierarchy/ as a noncanonical reviewable draft. Codex source-grounded research, separate frozen no-tools self-audit, local adjudication and synthesis completed; validation valid, zero critical conflicts. 8 primary sources, 6 bundles, 12 layers, 12 findings, 48 questions, 12 artifacts and 6 proposed local functions. Claude and Grok skipped with zero attempts under the owner waiver. Qualified dimension, hierarchy, occurrence and member identities preserve external masters; hierarchy structure alone does not authorize additive roll-up. Independent-review, source/version, adoption-profile and executable-conformance holds remain. Selected web-service content reviewed; direct HTTP unattempted and statuses unmeasured, with coordinator checker prepared. Shared bookkeeping reserved for the coordinator; stopped after this model. |\n',encoding='utf-8')
print(json.dumps({'valid':True,'counts':report['counts'],'critical_conflicts':0,'holds':len(pub['publication_holds']),'package':str(PACKAGE)},indent=2))
