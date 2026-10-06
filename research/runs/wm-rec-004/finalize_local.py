"""Verify and finalize only the authorized run and publication directories."""
import csv
import hashlib
import html
import json
import re
from datetime import datetime, timezone
from pathlib import Path

HERE=Path(__file__).resolve().parent
ROOT=HERE.parents[2]
PACKAGE=ROOT/'publications/wm-rec-004-scholarly-publication'
def read(path):
    return json.loads(path.read_text(encoding='utf-8'))
def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()
def write(name,value):
    (HERE/name).write_text(json.dumps(value,ensure_ascii=True,indent=2)+'\n',encoding='utf-8')

# The shared publisher includes display punctuation. Normalize the local page
# to the owner's ASCII requirement without changing frozen synthesis bytes.
page=PACKAGE/'index.html'
body=page.read_text(encoding='utf-8')
for old,new in [('\u00b7','-'),('\u2026','...'),('\u2190','&lt;-'),('\u2013','-'),('\u2014','-'),('\u2018',"'"),('\u2019',"'"),('\u201c','"'),('\u201d','"')]:
    body=body.replace(old,new)
page.write_text(body,encoding='utf-8')
agents=PACKAGE/'AGENTS.md'
body=agents.read_text(encoding='utf-8')
if '## Local package assurance' not in body:
    body+='\n## Local package assurance\n\nThis is a locally generated, noncanonical reviewable draft. Codex is the sole\nactive provider. Claude and Grok were skipped with zero attempts under the\nowner-authorized waiver. The separate no-tools self-audit is not independent\nexternal review.\n\nIndependent review, source/version verification, specialist adoption profiles\nand executable conformance remain holds. Direct HTTP checks were not attempted\nin the owner-reported restricted sandbox; all 14 source statuses are unmeasured.\nJAV 2026 full-text review is incomplete. See spec.yaml for the complete holds.\nLocal package generation does not establish remote availability.\n'
    agents.write_text(body,encoding='utf-8')

queue=HERE/'source-verification.csv'
with queue.open(encoding='utf-8',newline='') as f:
    reader=csv.DictReader(f);fields=reader.fieldnames;rows=list(reader)
for row in rows:
    row['live_status']='unverified'
    row['version_status']='unverified'
    row['claim_support_status']='selected-claims-reviewed-by-codex'
    row['notes']='Selected browser content reviewed; no independent source audit. Direct HTTP not attempted under owner-reported sandbox restriction; status unmeasured. See source-review.md. '+('Official abstract only; linked full JAV 2026 PDF unreadable. Detailed vocabulary deferred.' if row['source_id']=='SRC-004' else 'Profile currency and applicability remain open; no full-document conformance claim.')
with queue.open('w',encoding='utf-8',newline='') as f:
    writer=csv.DictWriter(f,fieldnames=fields,lineterminator='\n');writer.writeheader();writer.writerows(rows)

result=read(HERE/'synthesis.result.json')
validation=read(HERE/'synthesis.validation.json')
adj=read(HERE/'adjudication.json')
manifest=read(PACKAGE/'publication.json')
spec=json.loads((PACKAGE/'spec.yaml').read_text(encoding='utf-8').split('\n',1)[1])
freeze=read(HERE/'audit-freeze.json')
audit=read(HERE/'adjudication-run.manifest.json')
for name,expected in freeze['sha256'].items():
    assert digest(HERE/name)==expected, name
assert digest(ROOT/'tools/adjudicate_model_research.py')==freeze['adjudication_tool_sha256']
assert audit['output_sha256']==digest(HERE/'synthesis-plan.json')
assert audit['audit_memo_sha256']==digest(HERE/'no-tools-audit.md')
assert validation['valid'] and adj['reviewable'] and not adj['critical_conflicts']
assert manifest['model_id']=='WM-REC-004'
assert manifest['review_state']=='reviewable-draft' and not manifest['canonical_publishable']
assert manifest['providers']==['codex'] and set(manifest['waived_providers'])=={'claude','grok'}
assert manifest['synthesis_sha256']==spec['publication']['synthesisSha256']==digest(HERE/'synthesis.result.json')
assert manifest['statistics']==spec['statistics']==validation['counts']
assert spec['structure']==result['structure'] and spec['serviceLayers']==result['service_layers']
assert manifest['publication_holds']==spec['researchAdjudication']['publicationHolds']==adj['publication_holds']
page_text=html.unescape(page.read_text(encoding='utf-8'))
assert all(hold in page_text for hold in adj['publication_holds'])
assert (HERE/'check_sources.py').read_text(encoding='utf-8')==(ROOT/'research/runs/wm-pol-017/check_sources.py').read_text(encoding='utf-8').replace('WM-POL-017','WM-REC-004')
for directory in [HERE,PACKAGE]:
    for path in directory.iterdir():
        if path.is_file():
            content=path.read_text(encoding='utf-8')
            assert not re.search('[\u2010-\u2015\u2018-\u201f\u00ab\u00bb]',content),path
            if directory==PACKAGE:
                assert content.isascii(),path

write('local-package.validation.json',dict(model_id='WM-REC-004',sequence=274,checked_at=datetime.now(timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ'),valid=True,critical_conflicts=0,counts=validation['counts'],synthesis_sha256=digest(HERE/'synthesis.result.json'),package_files={p.name:digest(p) for p in PACKAGE.iterdir() if p.is_file()},checks=['Repository schema and semantic validation','Frozen evidence and audit plan/memo digests','Publication identity, counts, synthesis digest and noncanonical review state','Exact structure and service-layer projection','All holds visible in manifest, specification and human card','Provider waiver visible including AGENTS.md','ASCII package punctuation','Coordinator source checker matches reference except model ID'],http_checks_attempted=0,http_200_count=0,http_status='unmeasured'))
(HERE/'HANDOFF.md').write_text('''# WM-REC-004 local publication handoff

Sequence 274 only is complete through local package generation.
Validation: valid. Critical conflicts: zero.
Counts: 7 bundles, 14 layers, 14 findings, 42 questions, 14 artifacts,
7 proposed local functions and 14 primary sources from seven organizations.

Package: publications/wm-rec-004-scholarly-publication/.
Files include spec.yaml, publication.json, AGENTS.md and index.html.
Research state: reviewable-draft, noncanonical. See local-package.validation.json.

Claude and Grok were skipped with zero attempts under the owner override and
existing waiver. Codex performed source-grounded research and a separate
frozen no-tools self-audit. The repository adjudication PLAN_SCHEMA and helpers
were used locally; the Claude-launching command was not invoked.

The boundary is a persistent scholarly work with separately scoped versions,
reviews, citations, rights and status notices. Legacy N5 was reconciled but not
inherited; the registry split leaves it with WM-MED-001. The supplement was read
as an untrusted lead, qualified against sources and left untouched.

Holds remain: independent review; source and version verification; specialist
publication and jurisdiction profiles; executable schemas, bindings and mapping
conformance. JAV RP-8-2026 was published 2026-10-05, but only its official
landing abstract was readable. Detailed ethics-guideline fetches returned 403
through browsing and were not admitted as substantive sources.

Direct HTTP checks were not attempted under the owner-reported sandbox block.
All 14 source statuses are null; zero HTTP 200 responses were measured. This
does not mean the sources are unavailable. Run check_sources.py outside the
sandbox and retain the distinction between successful retrieval and verified
claim support. source-review.md and source-verification.csv record the limits.
The checker is identical to WM-POL-017 except for the model ID.

Only this run and its publication folder were written. No shared checkpoint,
registry, supplement or index was edited. No git command or deployment was
run, and no server interaction was performed. LOG-ROW.md contains the single
row for coordinator integration; shared bookkeeping remains with the coordinator.
There is no blocking local package problem. Stop here after this one model.

Validation runtime:
C:/Users/archi/.cache/codex-runtimes/codex-primary-runtime/dependencies/python/python.exe
used with -B to avoid shared bytecode writes. jsonschema was loaded via
PYTHONPATH from the same existing read-only dependency directory used by
WM-POL-017:
R:/02_PROJECTS/02_Meta_Models_Platforms/Ver.cy/current/archives/codex-sessions/enterprise-vercy-apple-google-openai-2026-09-21/work/pydeps
No dependency installation or shared tool modification was needed.
''',encoding='utf-8')
(HERE/'LOG-ROW.md').write_text('| 2026-10-06 | WM-REC-004 local publication | complete | Sequence 274 Scholarly Publication written to publications/wm-rec-004-scholarly-publication as a noncanonical reviewable draft. Codex source-grounded research and separate frozen no-tools self-audit completed; validation valid, zero critical conflicts. 14 primary sources from 7 organizations, 7 bundles, 14 layers, 14 findings, 42 questions, 14 artifacts and 7 proposed local functions. Claude and Grok skipped with zero attempts under the owner-authorized waiver. Work, version, copy and catalogue-record identities remain separate; review, citation, notice and rights assertions retain evidence and scope. Legacy N5 reconciled without inherited media scope. Independent-review, source/version, specialist-profile and executable-conformance holds remain. Direct HTTP unattempted under the owner-reported sandbox restriction; all statuses unmeasured, with coordinator checker prepared. Shared bookkeeping deferred to the coordinator. |\n',encoding='utf-8')
print(json.dumps(dict(valid=True,critical_conflicts=0,counts=validation['counts'],package=str(PACKAGE)),indent=2))
