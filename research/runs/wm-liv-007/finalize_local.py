"""Verify and hand off only WM-LIV-007; never update shared stream state."""
import csv
import hashlib
import json
import re
from datetime import datetime, timezone
from pathlib import Path
HERE=Path(__file__).resolve().parent
ROOT=HERE.parents[2]
PACKAGE=ROOT/'publications/wm-liv-007-microorganism-pathogen'
def read(path):
    return json.loads(path.read_text(encoding='utf-8'))
def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()
def write(path,value):
    path.write_text(json.dumps(value,ensure_ascii=True,indent=2)+'\n',encoding='utf-8')

# Normalize generated presentation punctuation without changing research bytes.
for path in PACKAGE.iterdir():
    if path.is_file():
        content=path.read_text(encoding='utf-8')
        for old,new in [('\u00b7','-'),('\u2026','...'),('\u2190','&lt;-'),('\u2013','-'),('\u2014','-'),('\u2018',"'"),('\u2019',"'"),('\u201c','"'),('\u201d','"')]:
            content=content.replace(old,new)
        path.write_text(content,encoding='utf-8')
agents=PACKAGE/'AGENTS.md'
content=agents.read_text(encoding='utf-8')
if '## Local research assurance' not in content:
    content+='''
## Local research assurance

This is a locally generated reviewable draft, not a canonical release or a
claim of remote availability. Codex is the sole active provider. Claude and
Grok were skipped under the owner-authorized waiver. The separate frozen
no-tools self-audit is not independent external review.

Independent review, source/version verification, organism and jurisdiction
profiles, and executable instance conformance remain open. Direct HTTP checks
were not attempted under the stated sandbox restriction; zero HTTP 200
responses were measured. The coordinator can run the research check_sources.py.

History preservation is subject to the specification's lawful payload erasure,
retention and minimal-tombstone rules. A record is neither a physical holding
nor permission to manipulate or transfer biological material. Maintain the
policy-level boundary and source qualifiers in every projection.
'''
    agents.write_text(content,encoding='utf-8')

queue=HERE/'source-verification.csv'
with queue.open(encoding='utf-8',newline='') as handle:
    reader=csv.DictReader(handle); fields=reader.fieldnames; rows=list(reader)
for row in rows:
    row['live_status']='unverified'
    row['version_status']='unverified'
    row['claim_support_status']='partial-review'
    row['notes']='Selected browser content reviewed by Codex; see source-review.md. Direct HTTP not attempted under the owner-stated sandbox restriction; coordinator check required. No independent review or immutable version pin.'
    if row['source_id']=='SRC-006':
        row['notes']+=' Only official overview admitted; full manual not reviewed.'
with queue.open('w',encoding='utf-8',newline='') as handle:
    writer=csv.DictWriter(handle,fieldnames=fields,lineterminator='\n'); writer.writeheader(); writer.writerows(rows)

result=read(HERE/'synthesis.result.json')
validation=read(HERE/'synthesis.validation.json')
adjudication=read(HERE/'adjudication.json')
manifest=read(PACKAGE/'publication.json')
spec=json.loads((PACKAGE/'spec.yaml').read_text(encoding='utf-8').split('\n',1)[1])
assert validation['valid'] and not adjudication['critical_conflicts']
assert manifest['model_id']=='WM-LIV-007'
assert manifest['review_state']=='reviewable-draft' and not manifest['canonical_publishable']
assert manifest['synthesis_sha256']==spec['publication']['synthesisSha256']==digest(HERE/'synthesis.result.json')
assert manifest['statistics']==validation['counts']
for a,b in [('structure','structure'),('functions','functions'),('composition','composition'),('sources','sources'),('serviceLayers','service_layers')]:
    assert spec[a]==result[b], a
assert manifest['publication_holds']==spec['researchAdjudication']['publicationHolds']
assert manifest['providers']==['codex'] and set(manifest['waived_providers'])=={'claude','grok'}
page=(PACKAGE/'index.html').read_text(encoding='utf-8')
for hold in manifest['publication_holds']:
    assert hold in page
for name,expected in read(HERE/'audit-freeze.json')['sha256'].items():
    assert digest(HERE/name)==expected, name
assert (HERE/'check_sources.py').read_text(encoding='utf-8')==(ROOT/'research/runs/wm-pol-017/check_sources.py').read_text(encoding='utf-8').replace('WM-POL-017','WM-LIV-007')
for folder in [HERE,PACKAGE]:
    for path in folder.iterdir():
        if path.is_file():
            text=path.read_text(encoding='utf-8')
            assert not re.search('[\u2010-\u2015\u2018-\u201f\u00ab\u00bb]',text),path
            assert text.isascii(),path
report=dict(model_id='WM-LIV-007',sequence=388,checked_at=datetime.now(timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ'),valid=True,critical_conflicts=0,counts=validation['counts'],review_state=manifest['review_state'],canonical_publishable=False,synthesis_sha256=digest(HERE/'synthesis.result.json'),package_files={p.name:digest(p) for p in PACKAGE.iterdir() if p.is_file()},checks=['Repository schema and semantic gates pass','Frozen audit inputs unchanged; PLAN_SCHEMA validated locally','Package identity, counts and synthesis digest match','Projected structures, functions, sources, composition and service rules match synthesis','Provider waiver and full holds visible in manifest, specification and page','ASCII content and plain punctuation','Coordinator checker matches example except model ID'],direct_http_attempts=0,http_200_count=0,source_check_status='Coordinator action required; browser content review recorded separately')
write(HERE/'local-package.validation.json',report)
(HERE/'LOG-ROW.md').write_text('| 2026-10-07 | WM-LIV-007 local publication | complete | Sequence 388, Microorganism / Pathogen: reviewable draft in publications/wm-liv-007-microorganism-pathogen/. Validation valid; zero critical conflicts. 8 primary sources from 6 organizations, 6 bundles, 12 layers, 12 findings, 36 questions, 12 artifacts and 6 proposed local record functions. Codex source-grounded research and separate frozen no-tools self-audit completed; Claude and Grok skipped under the existing owner-authorized waiver. Strain/isolate identity, taxonomy, specimens, sequences, host associations, holdings and rights remain qualified and distinct. Direct HTTP not attempted under the stated sandbox restriction; coordinator checker supplied. Independent-review, source/version, organism/jurisdiction-profile and instance-conformance holds remain. Shared coordination files left to the coordinator; stopped after this model. |\n',encoding='utf-8')
(HERE/'HANDOFF.md').write_text('''# WM-LIV-007 local publication handoff

Exactly one model completed: WM-LIV-007, sequence 388, Microorganism / Pathogen.
Package: publications/wm-liv-007-microorganism-pathogen/.
Validation is valid with zero critical conflicts: 8 sources, 6 bundles,
12 layers, 12 findings, 36 questions, 12 artifacts and 6 proposed functions.
The package contains spec.yaml, publication.json, AGENTS.md and index.html.
Research assurance is reviewable-draft and canonical_publishable is false.
See local-package.validation.json for package digests and verified projections.

Codex completed source-grounded authoring, deterministic comparison, a separate
frozen no-tools self-audit, schema-validated local adjudication and synthesis.
The adjudication helpers and PLAN_SCHEMA were used without calling the default
external-provider CLI. Claude and Grok were skipped with zero attempts under
the owner override; see provider-attempts.json. No independent review is claimed.

The registry has no legacy alias or declared relationship-ledger entries for
this model. Optional neighbors are proposed bindings. The unreviewed supplement
was reconciled in source-review.md and left unchanged. Biological subjects stay
at descriptive metadata and policy level; no operational biological data or
procedures are included.

Open holds: independent external review; source/version verification; organism
and jurisdiction profiles; executable schemas, mappings and conformance.
All eight admitted sources had selected browser content reviewed. The full WHO
manual, live dataset releases and current national rules were not verified.
Direct HTTP checks were not attempted because the owner states the sandbox
blocks them. Zero attempts and zero measured HTTP 200 responses are recorded,
without claiming observed network failures. The coordinator can run:

    python research/runs/wm-liv-007/check_sources.py

The checker is identical to the WM-POL-017 example except for the model ID.
HTTP success does not close claim, version, authority or applicability review.
It will update source-http-checks.json, which is frozen audit input; preserve
the original audit evidence pack and record any post-handoff verification as
new evidence rather than representing it as part of the original self-audit.

Only this run folder and its publication folder were written. No shared state,
log, status, registry or supplement was changed. LOG-ROW.md contains the one
row for the coordinator. No Git commands, deployment, server access or external
provider pass was performed. Publication status denotes local package output,
not a claim that the remote site was updated.

Validation used the bundled Python interpreter:
C:/Users/archi/.cache/codex-runtimes/codex-primary-runtime/dependencies/python/python.exe
with PYTHONDONTWRITEBYTECODE=1 and the existing read-only dependency copy on
PYTHONPATH used by WM-POL-017:
R:/02_PROJECTS/02_Meta_Models_Platforms/Ver.cy/current/archives/codex-sessions/enterprise-vercy-apple-google-openai-2026-09-21/work/pydeps

No dependency or repository tool was installed or modified. Work stopped after
local package generation and verification. No task-blocking problem remains.
''',encoding='utf-8')
print(json.dumps(report,indent=2))
