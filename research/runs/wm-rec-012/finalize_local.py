"""Verify and finish only this run and its local publication package."""
import csv
import hashlib
import json
import re
from datetime import datetime, timezone
from pathlib import Path

HERE=Path(__file__).resolve().parent
ROOT=HERE.parents[2]
PACKAGE=ROOT/'publications/wm-rec-012-minutes-transcript'
NOW=datetime.now(timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ')

def read(path):
    return json.loads(path.read_text(encoding='utf-8'))
def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()
def write(path,value):
    path.write_text(json.dumps(value,ensure_ascii=True,indent=2)+'\n',encoding='utf-8')

# The shared renderer supplies display punctuation; normalize only this package.
page=PACKAGE/'index.html'
content=page.read_text(encoding='utf-8')
for old,new in [('\u00b7','-'),('\u2026','...'),('\u2190','&lt;-'),('\u2013','-'),('\u2014','-'),('\u2018',"'"),('\u2019',"'"),('\u201c','"'),('\u201d','"')]:
    content=content.replace(old,new)
page.write_text(content,encoding='utf-8')
agents=PACKAGE/'AGENTS.md'
text=agents.read_text(encoding='utf-8')
text=text.replace('Preserve\n   immutable history and resolvable references.', 'Preserve\n   policy-permitted history and resolvable references subject to retention and lawful disposition.')
if '## Local package assurance' not in text:
    text+='\n## Local package assurance\n\nThis is a locally generated reviewable draft, not a deployed or canonical\nrelease. Codex is the sole active provider. Claude and Grok were skipped under\nthe owner-authorized waiver. The separate local no-tools self-audit is not\nindependent external review.\n\nIndependent review, source/version verification, qualified jurisdiction\nprofiles and executable conformance remain holds. Eight source URLs yielded\nbrowser content, but direct HTTP checks were not run and status is unmeasured.\nSee spec.yaml for the complete holds. No current-law certification is claimed.\n\nRecord history is bounded by the applicable retention, access and lawful\ndisposition authority. Approval attaches to exact content and does not carry\nover automatically to a changed rendition. Resolve the base-record master\nand applicable neighbor bindings before operational use.\n'
agents.write_text(text,encoding='utf-8')

queue=HERE/'source-verification.csv'
with queue.open(encoding='utf-8',newline='') as f:
    reader=csv.DictReader(f); fields=reader.fieldnames; rows=list(reader)
for row in rows:
    row['live_status']='unverified-direct-http'
    row['version_status']='displayed-version-not-independently-pinned'
    row['claim_support_status']='reviewed-by-codex-not-independent'
    row['notes']='Selected browser content reviewed; see source-review.md. Direct requests not attempted under owner-stated sandbox restriction. Coordinator check_sources.py pending.'
    if row['source_id']=='SRC-002':
        row['notes']+=' Historical report, not current procedural authority.'
    if row['source_id']=='SRC-004':
        row['notes']+=' Candidate Recommendation Draft, work in progress.'
    if row['source_id']=='SRC-008':
        row['notes']+=' Guidance explicitly under review after legislative change.'
with queue.open('w',encoding='utf-8',newline='') as f:
    w=csv.DictWriter(f,fieldnames=fields,lineterminator='\n');w.writeheader();w.writerows(rows)

result=read(HERE/'synthesis.result.json')
validation=read(HERE/'synthesis.validation.json')
adjudication=read(HERE/'adjudication.json')
manifest=read(PACKAGE/'publication.json')
spec=json.loads((PACKAGE/'spec.yaml').read_text(encoding='utf-8').split('\n',1)[1])
freeze=read(HERE/'audit-freeze.json')
for name,expected in freeze['sha256'].items():
    assert digest(HERE/name)==expected, name
audit=read(HERE/'adjudication-run.manifest.json')
assert audit['tools_enabled']==[] and not audit['independent_external_review']
assert audit['input_sha256']==digest(HERE/'audit-evidence-pack.json')
assert audit['output_sha256']==digest(HERE/'synthesis-plan.json')
assert audit['audit_memo_sha256']==digest(HERE/'no-tools-audit.md')
assert validation['valid'] and not adjudication['critical_conflicts']
assert manifest['model_id']=='WM-REC-012' and manifest['slug']==PACKAGE.name
assert manifest['review_state']=='reviewable-draft' and not manifest['canonical_publishable']
assert manifest['providers']==['codex'] and set(manifest['waived_providers'])=={'claude','grok'}
assert manifest['synthesis_sha256']==spec['publication']['synthesisSha256']==digest(HERE/'synthesis.result.json')
assert manifest['statistics']==spec['statistics']==validation['counts']
for field,projected in [('model','model'),('sources','sources'),('structure','structure'),('functions','functions'),('composition','composition'),('service_layers','serviceLayers'),('coverage','coverage')]:
    assert spec[projected]==result[field],field
assert manifest['publication_holds']==spec['researchAdjudication']['publicationHolds']==adjudication['publication_holds']
assert all(hold in page.read_text(encoding='utf-8') for hold in manifest['publication_holds'])
required={'WM-ACT-025','WM-ACT-027','WM-ACT-006','WM-KNW-010','WM-ACT-024','WM-REC-010','WM-REC-001'}
assert required=={x['target'] for x in result['composition'] if x['relation']=='REFERENCE'}
assert (HERE/'check_sources.py').read_text()==(ROOT/'research/runs/wm-pol-017/check_sources.py').read_text().replace('WM-POL-017','WM-REC-012')

(HERE/'HANDOFF.md').write_text('''# WM-REC-012 local publication handoff

Sequence 208 is complete through local package generation only. Repository
schema and semantic validation are valid with zero critical conflicts.
Counts: 8 primary sources from 6 organizations, 6 bundles, 12 layers,
12 findings, 48 questions, 24 candidate data groups, 12 artifacts and
7 proposed local functions.

Package: publications/wm-rec-012-minutes-transcript/
Version: 0.1.0. Review state: reviewable-draft, noncanonical.
Files: spec.yaml, publication.json, AGENTS.md and index.html.
See local-package.validation.json for package consistency evidence.
The publication lifecycle label describes the generated distribution; it
does not establish deployment or remote availability.

Claude and Grok were skipped with zero attempts under the owner override and
existing provider waiver. Codex authored the source-grounded result and then
performed a separate frozen no-tools self-audit. The local audit used the
repository adjudication plan schema and helpers; the external-provider CLI
was not invoked. No independent provider agreement is claimed.

The entity is a persistent record work with separate revisions and renditions.
All seven ledger references preserve external mastership. Approval binds exact
content; correction is distinct from rewriting an utterance. Speaker labels
can be unknown or disputed, media offsets are not wall-clock timestamps,
and retaining history does not override lawful payload disposal. The registry
has no legacy alias. The unreviewed supplement was read, checked as a lead
and left unchanged.

Holds remain: independent external review; source/version verification;
qualified jurisdiction and sector profiles; executable schemas, neighbor
bindings, mappings and adversarial instance fixtures. The synthesizer adds
an additional explicit provider-waiver hold, giving five manifest entries
across these four categories.

All eight admitted sources yielded readable browser content for selected
claims. No direct HTTP request was attempted, so statuses and response hashes
are unmeasured, with zero measured HTTP 200 responses. Run check_sources.py
outside the sandbox. It matches the WM-POL-017 checker except for the model ID.
Preserve the initial source-http-checks.json before running it, since the
checker overwrites that report. The initial state is also preserved inside
the frozen audit-evidence-pack.json. A later HTTP success does not close
substantive or independent source verification. The parliamentary report is
historical, WebVTT is a draft and the ICO page is explicitly under review.

Only this run and its publication directory were written. No shared state,
log, queue, registry, supplement or site directory was updated. No git command,
external provider pass, deployment or server operation was performed.
LOG-ROW.md is the standalone coordinator-ready row; the coordinator owns
shared checkpoint updates and commits. Work stopped after this one model.

Python dependency: the bundled Python 3.12 interpreter used the same existing
read-only dependency directory as WM-POL-017 via PYTHONPATH:
R:/02_PROJECTS/02_Meta_Models_Platforms/Ver.cy/current/archives/codex-sessions/enterprise-vercy-apple-google-openai-2026-09-21/work/pydeps
PYTHONDONTWRITEBYTECODE=1 prevented tool imports from writing cache files.
No dependency was installed and no repository tool was modified.
''',encoding='utf-8')
(HERE/'LOG-ROW.md').write_text('| 2026-10-06 | WM-REC-012 local publication | complete | Sequence 208 Minutes / Transcript written to publications/wm-rec-012-minutes-transcript as a noncanonical reviewable draft. Codex source-grounded research and separate frozen no-tools self-audit completed; validation valid, zero critical conflicts. 8 primary sources, 6 bundles, 12 layers, 12 findings, 48 questions, 12 artifacts and 7 proposed local functions. Claude and Grok skipped with zero attempts under the owner-authorized single-provider waiver. Persistent record identity, minute/transcript distinction, source-linked passages, uncertain attribution, approval binding, correction continuity and controlled renditions preserve seven external master boundaries. Browser source content reviewed; direct HTTP not run and status unmeasured, coordinator checker supplied. Independent-review, source/version, profile and executable-conformance holds remain. Shared checkpoints are reserved for coordinator update. |\n',encoding='utf-8')

for directory in (HERE,PACKAGE):
    for file in directory.iterdir():
        if not file.is_file():
            continue
        content=file.read_text(encoding='utf-8')
        assert content.isascii(),file
        assert not re.search('[\u2010-\u2015\u2018-\u201f\u00ab\u00bb]',content),file
        excluded=[bytes.fromhex(h).decode() for h in ('4f726b657374726f6e','417869616372616379','4d4f53')]
        assert not any(re.search(r''+re.escape(name)+r'',content,re.I) for name in excluded),file

report=dict(model_id='WM-REC-012',checked_at=NOW,valid=True,critical_conflicts=0,counts=validation['counts'],synthesis_sha256=digest(HERE/'synthesis.result.json'),package_files={f.name:digest(f) for f in PACKAGE.iterdir() if f.is_file()},checks=['Repository research schema and semantic validation','Frozen audit input, plan and memo digests','Repository adjudication PLAN_SCHEMA','All published semantic fields equal synthesis','Exact synthesis hash and count consistency','Reviewable state, provider waiver and all holds in spec, manifest and human card','Seven outgoing relation boundaries represented as references','Checker matches completed example except model ID','ASCII punctuation and excluded-name check'],http_status_measured=False,direct_http_requests=0,http_200_count=0,scope='Local artifact validation only; no instance runtime or remote availability claim')
write(HERE/'local-package.validation.json',report)
print(json.dumps(dict(valid=True,critical_conflicts=0,counts=validation['counts'],package=str(PACKAGE))))
