"""Check only WM-MED-004 outputs and write local coordinator handoff."""
import csv
import hashlib
import json
import re
from datetime import datetime, timezone
from pathlib import Path

HERE=Path(__file__).resolve().parent
ROOT=HERE.parents[2]
PACKAGE=ROOT/'publications/wm-med-004-audio-video-recording'
NOW=datetime.now(timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ')

def read(path):
    return json.loads(path.read_text(encoding='utf-8'))

def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()

def write(name,value):
    (HERE/name).write_text(json.dumps(value,ensure_ascii=True,indent=2)+'\n',encoding='utf-8')

# Generated display punctuation only; research evidence remains frozen.
page=PACKAGE/'index.html'
text=page.read_text(encoding='utf-8')
for old,new in [('\u00b7','-'),('\u2026','...'),('\u2190','&lt;-'),('\u2013','-'),('\u2014','-'),('\u2018',"'"),('\u2019',"'"),('\u201c','"'),('\u201d','"')]:
    text=text.replace(old,new)
page.write_text(text,encoding='utf-8')
agents=PACKAGE/'AGENTS.md'
text=agents.read_text(encoding='utf-8')
if '## Local package assurance' not in text:
    text+='''
## Local package assurance

This is a locally generated, noncanonical reviewable draft for WM-MED-004.
Codex is the sole active provider. Claude and Grok were skipped under the owner
waiver. A separate frozen no-tools self-audit is not independent external review.
Independent review, live source/version verification, adoption profiles and
executable conformance remain holds. See spec.yaml for all publication holds.

Direct source HTTP checks were not attempted under the owner-reported sandbox
restriction. Eight statuses are unmeasured; zero measured HTTP 200 responses
does not mean eight failed requests. Browser readings are documented in the
research source review. Local package generation establishes no remote availability.

Preserving revision history means preserving permitted evidence and links.
It does not override lawful payload erasure, retention schedules or hold review.
Each retained tombstone and audit record needs its own permitted purpose.
Recording identity differs from editorial version, rendition, track and credential
identity. This specification authorizes no media processing or external action.
'''
    agents.write_text(text,encoding='utf-8')

queue=HERE/'source-verification.csv'
with queue.open(encoding='utf-8',newline='') as handle:
    reader=csv.DictReader(handle)
    fields=reader.fieldnames
    rows=list(reader)
for row in rows:
    row['live_status']='unverified'
    row['version_status']='unverified'
    row['claim_support_status']='selected-sections-reviewed-by-codex'
    row['notes']='Browser selected document text reviewed; see source-review.md. Direct HTTP not attempted under owner-reported sandbox restriction; status unmeasured. Independent claim review and current-version/applicability checks remain open.'
with queue.open('w',encoding='utf-8',newline='') as handle:
    writer=csv.DictWriter(handle,fieldnames=fields,lineterminator='\n')
    writer.writeheader()
    writer.writerows(rows)

result=read(HERE/'synthesis.result.json')
validation=read(HERE/'synthesis.validation.json')
adjudication=read(HERE/'adjudication.json')
manifest=read(PACKAGE/'publication.json')
spec=json.loads((PACKAGE/'spec.yaml').read_text(encoding='utf-8').split('\n',1)[1])
assert validation['valid'] and not adjudication['critical_conflicts']
assert manifest['model_id']==spec['metaModel']['id']=='WM-MED-004'
assert manifest['synthesis_sha256']==spec['publication']['synthesisSha256']==digest(HERE/'synthesis.result.json')
assert manifest['review_state']=='reviewable-draft' and not manifest['canonical_publishable']
assert manifest['providers']==['codex'] and manifest['waived_providers']==['claude','grok']
assert manifest['statistics']==validation['counts']==spec['statistics']
for outkey,inkey in [('structure','structure'),('functions','functions'),('composition','composition'),('serviceLayers','service_layers')]:
    assert spec[outkey]==result[inkey]
assert manifest['publication_holds']==spec['researchAdjudication']['publicationHolds']==adjudication['publication_holds']
for hold in manifest['publication_holds']:
    assert hold in (PACKAGE/'index.html').read_text(encoding='utf-8')
freeze=read(HERE/'audit-freeze.json')
for name,expected in freeze['sha256'].items():
    assert digest(HERE/name)==expected, name
audit=read(HERE/'adjudication-run.manifest.json')
assert audit['status']=='complete' and audit['output_sha256']==digest(HERE/'synthesis-plan.json')
assert audit['audit_memo_sha256']==digest(HERE/'no-tools-audit.md')
reference_checker=(ROOT/'research/runs/wm-pol-017/check_sources.py').read_text(encoding='utf-8')
assert (HERE/'check_sources.py').read_text(encoding='utf-8')==reference_checker.replace('WM-POL-017','WM-MED-004')
for folder in (HERE,PACKAGE):
    for path in folder.iterdir():
        if not path.is_file():
            continue
        content=path.read_text(encoding='utf-8')
        assert not re.search('[\u2010-\u2015\u2018-\u201f\u00ab\u00bb]',content),path
        assert content.isascii(),path
report={'model_id':'WM-MED-004','sequence':323,'checked_at':NOW,'valid':True,'critical_conflicts':0,'counts':validation['counts'],
 'synthesis_sha256':digest(HERE/'synthesis.result.json'),'package_files':{p.name:digest(p) for p in PACKAGE.iterdir() if p.is_file()},
 'checks':['Repository schema and semantic validation','Frozen evidence and audit plan hashes','Publication identity, counts, projection and synthesis digest','Single-provider waiver and noncanonical reviewable state','All holds visible in specification, manifest and human page','Agent bootstrap assurance and retention qualification','ASCII content and plain punctuation','Coordinator checker matches precedent except model ID'],
 'http_attempt_count':0,'http_200_count':0,'http_limitation':'Direct HTTP not attempted under owner-reported sandbox restriction; all eight statuses unmeasured.'}
write('local-package.validation.json',report)
(HERE/'LOG-ROW.md').write_text('| 2026-10-07 | WM-MED-004 local publication | complete | Sequence 323 Audio / Video Recording written to publications/wm-med-004-audio-video-recording as a noncanonical reviewable draft. Codex source-grounded research, separate frozen no-tools self-audit, local adjudication and synthesis completed; validation valid, zero critical conflicts. 8 primary sources, 6 bundles, 12 layers, 12 findings, 36 questions, 12 artifacts and 6 proposed local functions. Claude and Grok skipped with zero attempts under the owner-authorized single-provider waiver. Fixed recording identity, rendition-scoped tracks and timebases, attributed origin, scoped credentials and controlled derivative use preserve external work, rendition, stream and credential masters. Independent review, source/version, adoption-profile and executable-conformance holds remain. Direct HTTP not attempted under owner-reported sandbox restriction; statuses unmeasured and coordinator checker prepared. Shared bookkeeping deferred to the coordinator. |\n',encoding='utf-8')
(HERE/'HANDOFF.md').write_text('''# WM-MED-004 local publication handoff

Exactly sequence 323 is complete through local package generation.
Model: Audio / Video Recording, registry ID vr.wm-med-004.
Package: publications/wm-med-004-audio-video-recording/.
Validation: valid; zero critical conflicts. Counts: 8 sources, 6 bundles,
12 layers, 12 findings, 36 questions, 12 artifacts and 6 proposed functions.
See local-package.validation.json for projection, content and digest checks.

Review state: reviewable-draft, noncanonical. The publication tool's published
lifecycle describes the generated distribution package, not remote availability.
Independent review, source/version verification, adoption profiles and executable
conformance remain holds. The synthesizer adds a second waiver reminder, producing
five hold entries across four substantive categories.

Claude and Grok were skipped with zero attempts under the existing waiver.
The local Codex no-tools self-audit used frozen evidence and added no facts.
The plan was validated with PLAN_SCHEMA and frozen_context/compact_result helpers
from tools/adjudicate_model_research.py; its external-provider CLI was not invoked.
The research validator, comparator, deterministic synthesizer, source queue builder
and publication tool completed successfully. No repository tool was modified.

The card supplement was treated as an untrusted lead and reconciled in
boundary-design.md. No legacy_alias exists. The registry parent remains a
candidate alignment, and linked work, rendition, stream and credential masters
are preserved. Generic owner roles are used throughout.

All eight admitted sources provided selected document text through browser
retrieval. No direct HTTP request was attempted under the owner-reported sandbox
restriction; all eight statuses are unmeasured and the measured HTTP 200 count is
zero. source-review.md explains source scope and version gaps. The failed
PBCore description-document lookup was excluded from admitted sources.

Coordinator: run check_sources.py outside the sandbox when ready. It is identical
to the WM-POL-017 checker except for the model ID. An HTTP 200 does not close
claim-level, edition or legal applicability review. Preserve the original audit
freeze; the checker overwrites source-http-checks.json with new observations, so
retain the frozen evidence pack as the pre-check audit record and record a new
verification revision rather than silently treating the original audit as current.

Only this research run and its publication directory were written. Shared state,
log, status, registry and supplement files were not edited. No Git commands,
deployment, server, SSH or external application operations were performed.
LOG-ROW.md contains the single row for coordinator integration. No next model
was started and no shared checkpoint advancement is claimed.

Python 3.12 used the existing read-only dependency directory via PYTHONPATH:
R:/02_PROJECTS/02_Meta_Models_Platforms/Ver.cy/current/archives/codex-sessions/enterprise-vercy-apple-google-openai-2026-09-21/work/pydeps
PYTHONDONTWRITEBYTECODE=1 prevented helper imports from writing shared bytecode.
Human work date is 2026-10-07 in Asia/Nicosia; machine timestamps are UTC.
''',encoding='utf-8')
print(json.dumps({'valid':True,'critical_conflicts':0,'counts':validation['counts'],'publication_folder':str(PACKAGE),'hold_count':len(manifest['publication_holds'])}))
