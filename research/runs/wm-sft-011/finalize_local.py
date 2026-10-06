"""Verify and finish only WM-SFT-011 research and publication artifacts."""
import csv
import hashlib
import json
import re
from datetime import datetime, timezone
from pathlib import Path

HERE=Path(__file__).resolve().parent
ROOT=HERE.parents[2]
PACKAGE=ROOT/'publications/wm-sft-011-software-configuration'
NOW=datetime.now(timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ')
def read(path):
    return json.loads(path.read_text(encoding='utf-8'))
def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()
def write(path,value):
    path.write_text(json.dumps(value,ensure_ascii=True,indent=2)+'\n',encoding='utf-8')

# Apply the owner's punctuation rule to generated presentation text only.
page=PACKAGE/'index.html'
content=page.read_text(encoding='utf-8')
for old,new in [('\u00b7','-'),('\u2026','...'),('\u2190','&lt;-'),('\u2013','-'),('\u2014','-'),('\u2018',"'"),('\u2019',"'"),('\u201c','"'),('\u201d','"')]:
    content=content.replace(old,new)
page.write_text(content,encoding='utf-8')
agents=PACKAGE/'AGENTS.md'
text=agents.read_text(encoding='utf-8')
if '## Local package assurance' not in text:
    text+='\n## Local package assurance\n\nThis package was generated locally and has not been deployed or remotely\nverified. Codex was the sole research provider. Claude and Grok were skipped\nunder the owner-authorized waiver. The separate local no-tools self-audit is\nnot independent external review.\n\nIndependent review, source/version verification, executable conformance and\nadopting operational profiles remain holds. Direct HTTP checks were not run\nunder the stated sandbox restriction: zero attempts and zero measured HTTP 200\nresponses. Source readings and limits are recorded in the research run.\n\nOwner and maintainer assignments are generic accountable roles. Proposed local\nfunctions do not authorize deployment, secret retrieval or runtime changes.\nPreserving history is subject to the retention and controlled disposal rules\nin spec.yaml; it does not require indefinite retention of sensitive payloads.\n'
    agents.write_text(text,encoding='utf-8')

queue=HERE/'source-verification.csv'
with queue.open(encoding='utf-8',newline='') as handle:
    reader=csv.DictReader(handle); fields=reader.fieldnames; rows=list(reader)
for row in rows:
    row['live_status']='unverified'
    row['version_status']='unverified'
    row['claim_support_status']='codex-selected-sections-reviewed'
    row['notes']='Browser selected-section support reviewed, not independently; see source-review.md. Direct HTTP not attempted under stated sandbox restriction; coordinator checker prepared. Current version and applicability gate remains open.'
with queue.open('w',encoding='utf-8',newline='') as handle:
    writer=csv.DictWriter(handle,fieldnames=fields,lineterminator='\n');writer.writeheader();writer.writerows(rows)

result=read(HERE/'synthesis.result.json')
validation=read(HERE/'synthesis.validation.json')
adjudication=read(HERE/'adjudication.json')
manifest=read(PACKAGE/'publication.json')
spec=json.loads((PACKAGE/'spec.yaml').read_text(encoding='utf-8').split('\n',1)[1])
synthesis_digest=digest(HERE/'synthesis.result.json')
assert validation['valid'] and not adjudication['critical_conflicts']
assert manifest['synthesis_sha256']==spec['publication']['synthesisSha256']==synthesis_digest
assert manifest['review_state']=='reviewable-draft' and not manifest['canonical_publishable']
assert manifest['providers']==['codex'] and set(manifest['waived_providers'])=={'claude','grok'}
assert manifest['statistics']==validation['counts']==spec['statistics']
for result_key,spec_key in [('model','model'),('sources','sources'),('structure','structure'),('functions','functions'),('composition','composition'),('service_layers','serviceLayers'),('coverage','coverage')]:
    assert result[result_key]==spec[spec_key], result_key
assert manifest['publication_holds']==spec['researchAdjudication']['publicationHolds']==adjudication['publication_holds']
for hold in manifest['publication_holds']:
    assert hold in page.read_text(encoding='utf-8'), 'Human page omitted a hold'
freeze=read(HERE/'audit-freeze.json')
for name,expected in freeze['sha256'].items():
    assert digest(HERE/name)==expected, 'Frozen evidence changed: '+name
audit=read(HERE/'adjudication-run.manifest.json')
assert audit['output_sha256']==digest(HERE/'synthesis-plan.json')
assert audit['audit_memo_sha256']==digest(HERE/'no-tools-audit.md')
assert not audit['independent_external_review'] and audit['tools_enabled']==[]
assert (HERE/'check_sources.py').read_text(encoding='utf-8')==(ROOT/'research/runs/wm-pol-017/check_sources.py').read_text(encoding='utf-8').replace('WM-POL-017','WM-SFT-011')

handoff='''# WM-SFT-011 local publication handoff

Sequence 212 only is complete through local package generation on 2026-10-06.
Repository validation is valid with zero critical conflicts: 8 primary sources,
6 bundles, 12 layers, 12 findings, 36 questions, 24 candidate data groups,
12 artifacts and 6 proposed local functions.

Package: `publications/wm-sft-011-software-configuration/`, version 0.1.0.
Contains `spec.yaml`, `publication.json`, `AGENTS.md` and the human `index.html`.
The generator's publication lifecycle is `published`; research assurance is
`reviewable-draft` and noncanonical. This is a local package only, with no
deployment or remote availability claim. See `local-package.validation.json`.

Claude and Grok were skipped with zero attempts under the explicit owner
override and existing single-provider waiver. Codex completed source-grounded
research, froze the evidence, conducted a separate no-tools semantic self-audit
and serialized a plan validated against the repository adjudication schema.
The Claude-launching adjudication CLI was not invoked. Repository comparison,
synthesis, validation, source-queue and publication tools completed locally.

The boundary is one desired-configuration entity with separately identified
revisions, resolved projections and external adoption evidence. Source, release,
deployment, runtime, telemetry, secrets and flag evaluation remain separately
mastered. No legacy alias exists. The unreviewed supplement was read as a lead
and reconciled in source-review.md without modification.

Holds: independent external review; live source/version verification; executable
instance schemas, mappings and bindings; adopting operational and authority
profiles. The synthesizer adds a second waiver reminder to the four substantive
holds, giving five hold strings in the generated manifest.

All eight primary sources had selected content reviewed through browser tools.
Direct HTTP was not attempted because the owner stated the sandbox blocks it:
zero attempts and zero measured HTTP 200 responses. Do not report eight observed
failures or eight verified HTTP successes. `check_sources.py` is the WM-POL-017
implementation with only the model ID changed. The coordinator should run it
outside the sandbox, then inspect versions, errata and claim support. A future
run replaces source-http-checks.json; audit-evidence-pack.json preserves the
original report and audit-freeze.json records its original digest. Preserve that
audit history and document later verification separately before closing holds.

Validation used the bundled interpreter with PYTHONDONTWRITEBYTECODE=1 and
the existing read-only jsonschema dependency copy through PYTHONPATH:
`R:/02_PROJECTS/02_Meta_Models_Platforms/Ver.cy/current/archives/codex-sessions/enterprise-vercy-apple-google-openai-2026-09-21/work/pydeps`.
No dependency was installed and no repository tool was modified.

Only this research run and its publication package were written. Shared state,
log, status, registry, supplement and other model files were not edited. No git
command was run, so branch and cleanliness were not checked and no commit was
attempted. No server, deployment or external write was performed. The coordinator
owns shared queue updates and commits. `LOG-ROW.md` contains the requested
standalone row. No blocking problem remains for local reviewable publication.
'''
(HERE/'HANDOFF.md').write_text(handoff,encoding='utf-8')
log_row='| 2026-10-06 | WM-SFT-011 local publication | complete | Sequence 212 Software Configuration written to publications/wm-sft-011-software-configuration as a local reviewable draft. Validation valid; zero critical conflicts. 8 primary sources, 6 bundles, 12 layers, 12 findings, 36 questions, 12 artifacts and 6 proposed functions. Codex source-grounded research and separate frozen no-tools self-audit completed. Claude and Grok skipped under owner waiver. Desired configuration, resolved content and adoption evidence remain distinct. Direct HTTP not attempted under stated sandbox restriction: zero measured HTTP 200 responses; coordinator checker prepared. Independent-review, source/version, executable-conformance and adopting-profile holds remain. Shared batch records left for the coordinator. |\n'
(HERE/'LOG-ROW.md').write_text(log_row,encoding='utf-8')

for folder in (HERE,PACKAGE):
    for file in folder.iterdir():
        if not file.is_file():
            continue
        content=file.read_text(encoding='utf-8')
        assert content.isascii(), 'Non-ASCII content: '+str(file)
        assert not re.search('[\u2010-\u2015\u2018-\u201f\u00ab\u00bb]',content),str(file)
        if file.suffix=='.json':
            value=json.loads(content)
            decoded=json.dumps(value,ensure_ascii=False)
            assert not re.search('[\u2010-\u2015\u2018-\u201f\u00ab\u00bb]',decoded),str(file)
report={'model_id':'WM-SFT-011','sequence':212,'checked_at':NOW,'valid':True,'critical_conflicts':0,'counts':validation['counts'],
 'candidate_data_groups':sum(len(f['data_elements']) for b in result['structure']['bundles'] for l in b['layers'] for f in l['findings']),
 'synthesis_sha256':synthesis_digest,'package_files':{p.name:digest(p) for p in PACKAGE.iterdir() if p.is_file()},
 'checks':['Repository schema and semantic validation','Frozen audit inputs and audit plan digest','Exact publication projection of research content','Publication identity, counts and synthesis digest','Visible provider waiver and holds in machine and human artifacts','ASCII punctuation in run and package','Coordinator checker matches completed example except model ID'],
 'http_attempted_count':0,'http_200_count':0,'source_limitation':'Selected browser readings only; direct HTTP and current-version verification remain open',
 'review_state':'reviewable-draft','canonical_publishable':False,'deployment_performed':False,'git_commands_run':False}
write(HERE/'local-package.validation.json',report)
print(json.dumps({'valid':True,'critical_conflicts':0,'counts':validation['counts'],'publication_folder':str(PACKAGE),'hold_strings':len(manifest['publication_holds'])},indent=2))
