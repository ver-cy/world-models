"""Verify only the WM-BLT-010 local publication and write its handoff."""
import csv
import hashlib
import html
import json
import re
import sys
from datetime import datetime, timezone
from pathlib import Path

HERE=Path(__file__).resolve().parent
ROOT=HERE.parents[2]
PACKAGE=ROOT/'publications/wm-blt-010-utility-network-topology'
sys.path.insert(0,str(ROOT/'tools'))
from validate_model_research import validate

def read(path):
    return json.loads(path.read_text(encoding='utf-8'))
def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()
def write(name,value):
    (HERE/name).write_text(json.dumps(value,ensure_ascii=True,indent=2)+'\n',encoding='utf-8')

# Generated page typography is normalized locally; repository tools remain unchanged.
page=PACKAGE/'index.html'
text=page.read_text(encoding='utf-8')
for old,new in [('\u00b7','-'),('\u2026','...'),('\u2190','&lt;-'),('\u2013','-'),('\u2014','-'),('\u2018',"'"),('\u2019',"'"),('\u201c','"'),('\u201d','"')]:
    text=text.replace(old,new)
page.write_text(text,encoding='utf-8')
agents=PACKAGE/'AGENTS.md'
text=agents.read_text(encoding='utf-8')
if '## Local package assurance' not in text:
    text+='\n## Local package assurance\n\nThis local package is a noncanonical reviewable draft. Codex is the sole\nactive provider. Claude and Grok were skipped with zero attempts under the\nowner-authorized waiver. The separate local no-tools self-audit is not\nindependent external review.\n\nHolds remain for independent review, live source/version verification, utility\nprofiles and executable conformance. Direct HTTP was not attempted because\nthe owner reports a sandbox block; no HTTP statuses or response hashes were\nmeasured. Browser claim review is separate evidence. See the full holds in\n`spec.yaml`; the coordinator can run `check_sources.py` outside the sandbox.\n\nPackage lifecycle metadata describes local package generation only. Remote\navailability is unverified. Graph connectivity never certifies physical safety,\nisolation or delivered service. No actuation is implemented or authorized.\n'
    agents.write_text(text,encoding='utf-8')

with (HERE/'source-verification.csv').open(encoding='utf-8',newline='') as f:
    reader=csv.DictReader(f);fields=reader.fieldnames;rows=list(reader)
for row in rows:
    row['notes']='Direct HTTP unattempted under owner-reported sandbox block; no status measured. Selected browser claim review by Codex only; see source-review.md. Current edition and applicability remain open.'
    if row['source_id']=='SRC-005':
        row['notes']+=' Public catalog abstract only; normative IEC text not accessed.'
with (HERE/'source-verification.csv').open('w',encoding='utf-8',newline='') as f:
    w=csv.DictWriter(f,fieldnames=fields,lineterminator='\n');w.writeheader();w.writerows(rows)

result=read(HERE/'synthesis.result.json')
report=validate(result,'WM-BLT-010')
adjudication=read(HERE/'adjudication.json')
manifest=read(PACKAGE/'publication.json')
spec=json.loads((PACKAGE/'spec.yaml').read_text(encoding='utf-8').split('\n',1)[1])
assert report['valid'] and not adjudication['critical_conflicts']
assert report==read(HERE/'synthesis.validation.json')
assert manifest['model_id']==spec['metaModel']['id']=='WM-BLT-010'
assert manifest['synthesis_sha256']==spec['publication']['synthesisSha256']==digest(HERE/'synthesis.result.json')
assert manifest['review_state']=='reviewable-draft' and not manifest['canonical_publishable']
assert manifest['providers']==['codex'] and set(manifest['waived_providers'])=={'claude','grok'}
assert spec['structure']==result['structure'] and spec['serviceLayers']==result['service_layers']
assert manifest['statistics']==spec['statistics']==report['counts']
assert manifest['publication_holds']==spec['researchAdjudication']['publicationHolds']==adjudication['publication_holds']
assert all(html.escape(h) in page.read_text(encoding='utf-8') for h in manifest['publication_holds'])
freeze=read(HERE/'audit-freeze.json')
for name,expected in freeze['sha256'].items():
    assert digest(HERE/name)==expected,name
assert digest(ROOT/'tools/adjudicate_model_research.py')==freeze['adjudication_tool_sha256']
audit=read(HERE/'adjudication-run.manifest.json')
assert audit['output_sha256']==digest(HERE/'synthesis-plan.json')
assert audit['audit_memo_sha256']==digest(HERE/'no-tools-audit.md')
assert not audit['tools_enabled'] and not audit['independent_external_review']
for bundle in result['structure']['bundles']:
    for layer in bundle['layers']:
        for finding in layer['findings']:
            names={d['name'] for d in finding['data_elements']}
            assert all(set(q['answer_data'])<=names for q in finding['questions'])
assert len({s['url'] for s in result['sources']})==8
reference_checker=(ROOT/'research/runs/wm-pol-017/check_sources.py').read_text(encoding='utf-8').replace('WM-POL-017','WM-BLT-010')
assert (HERE/'check_sources.py').read_text(encoding='utf-8')==reference_checker
for folder in (HERE,PACKAGE):
    for file in folder.iterdir():
        if file.is_file():
            content=file.read_text(encoding='utf-8')
            assert content.isascii(),file
            assert not re.search('[\u2010-\u2015\u2018-\u201f\u00ab\u00bb]',content),file
write('local-package.validation.json',{'model_id':'WM-BLT-010','sequence':293,'checked_at':datetime.now(timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ'),'valid':True,'critical_conflicts':0,'counts':report['counts'],'synthesis_sha256':digest(HERE/'synthesis.result.json'),'package_files':{f.name:digest(f) for f in PACKAGE.iterdir() if f.is_file()},'checks':['Repository schema and semantic validation','Frozen audit input and output digests','Publication identity, synthesis digest, counts and exact projection','Noncanonical review state, waiver and visible holds','Question answer keys resolve to candidate fields','ASCII and plain punctuation','Coordinator HTTP checker matches example except model ID'],'source_http_status':'unmeasured - not attempted','http_attempt_count':0,'http_200_count':0})
(HERE/'HANDOFF.md').write_text('''# WM-BLT-010 local publication handoff

Queue sequence 293 only is complete through local package generation.
Validation is valid with zero critical conflicts: 8 primary sources, 6 bundles,
12 layers, 12 findings, 48 questions, 12 artifacts and 6 proposed local functions.

Package: `publications/wm-blt-010-utility-network-topology/`.
Review state: `reviewable-draft`, noncanonical. Required spec.yaml,
publication.json and AGENTS.md plus the human index.html card are present.
See local-package.validation.json for package digests and assurance checks.

Codex source-grounded research, separate frozen no-tools self-audit, local
PLAN_SCHEMA adjudication, synthesis and repository validation are complete.
The audit is not independent external review. Claude and Grok were skipped
with zero attempts under the owner override and existing provider waiver.

The model owns a persistent digital topology representation and its graph
revisions, not the physical network or asset masters. Parent WM-BLT-003 is
reconciled as external context; WM-BLT-009 is an optional candidate binding.
No legacy_alias or existing_spec_ref is registered for WM-BLT-010. The
unreviewed supplement was reconciled against primary evidence and not edited.
Binary-state universality, universal capacities and reachability-as-safety
claims were rejected. Field uncertainty and partial coverage remain explicit.

Holds remain: independent external review; live source/version verification;
specialist utility and operating profiles; executable instance and mapping
conformance. The IEC catalog was read, not its paid normative text. Other
primary texts were selectively reviewed through the browser. No direct HTTP
request was attempted under the owner-reported sandbox block; no status or
response hash was measured. Zero measured HTTP 200 responses does not mean
zero reachable sources. The coordinator should run check_sources.py outside
the sandbox and review editions/claims before changing source hold status.

Only this run folder and its publication folder were written. Shared state,
log, queue status, registry and supplements were not edited. LOG-ROW.md is
provided for coordinator integration. No git command, deployment or server
operation was run. Remote availability is not claimed. Stop after this model.

Validation used the bundled Python interpreter with -B and the existing
read-only dependency copy through PYTHONPATH:
`R:/02_PROJECTS/02_Meta_Models_Platforms/Ver.cy/current/archives/codex-sessions/enterprise-vercy-apple-google-openai-2026-09-21/work/pydeps`.
No repository tool was modified and no dependency was installed.
''',encoding='utf-8')
(HERE/'LOG-ROW.md').write_text('| 2026-10-06 | WM-BLT-010 local publication | complete | Sequence 293 Utility Network Topology written to publications/wm-blt-010-utility-network-topology as a noncanonical reviewable draft. Codex source-grounded research, separate frozen no-tools self-audit, local adjudication and synthesis completed; validation valid, zero critical conflicts. 8 primary sources, 6 bundles, 12 layers, 12 findings, 48 questions, 12 artifacts and 6 proposed local functions. Claude and Grok skipped with zero attempts under the single-provider waiver. Persistent topology identity, terminal-aware incidence, state uncertainty, revision history and qualified connectivity preserve external asset and operating authority masters. Independent-review, source/version, utility-profile and executable-conformance holds remain. Direct HTTP not attempted under owner-reported sandbox block; statuses unmeasured and coordinator checker prepared. Shared bookkeeping deferred to the coordinator. |\n',encoding='utf-8')
print(json.dumps({'valid':True,'critical_conflicts':0,'counts':report['counts'],'package':str(PACKAGE)}))
