"""Check and document only the WM-KNW-002 local publication package."""
import csv
import hashlib
import json
import re
from datetime import datetime, timezone
from pathlib import Path

HERE=Path(__file__).resolve().parent
ROOT=HERE.parents[2]
PACKAGE=ROOT/'publications/wm-knw-002-language-terminology'
NOW=datetime.now(timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ')

def read(path):
    return json.loads(path.read_text(encoding='utf-8'))

def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()

def write(path,value):
    path.write_text(json.dumps(value,ensure_ascii=True,indent=2)+'\n',encoding='utf-8')

# Repository rendering introduces typographic punctuation; normalize only this
# package's generated display text, leaving frozen evidence and synthesis intact.
page=PACKAGE/'index.html'
content=page.read_text(encoding='utf-8')
for old,new in [('\u00b7','-'),('\u2026','...'),('\u2190','&lt;-'),('\u2013','-'),('\u2014','-'),('\u2018',"'"),('\u2019',"'"),('\u201c','"'),('\u201d','"')]:
    content=content.replace(old,new)
page.write_text(content,encoding='utf-8')
agents=PACKAGE/'AGENTS.md'
content=agents.read_text(encoding='utf-8')
if '## Local package assurance' not in content:
    content+='\n## Local package assurance\n\nThis is a locally generated, noncanonical reviewable draft. Codex is the sole\nactive provider; Claude and Grok were skipped with zero attempts under the\nowner-authorized waiver. The separate frozen no-tools self-audit is not\nindependent external review.\n\nIndependent review, direct source/version verification, qualified adoption and\nexecutable conformance remain holds. All nine direct source response statuses\nand payload hashes are unmeasured: checks were not attempted under the\nowner-reported sandbox restriction. The coordinator can run the per-model\ncheck_sources.py outside the sandbox. Browser observations do not close these\nholds. See spec.yaml for their complete wording.\n\nThe root is a governed reference package with optional typed components. Keep\nconcept and term masters external, qualify translation approval and locale\ninference, and pin dependencies when their components are adopted. Publication\nmetadata describes the local distribution lifecycle, not remote availability.\n'
    agents.write_text(content,encoding='utf-8')

queue=HERE/'source-verification.csv'
with queue.open(encoding='utf-8',newline='') as f:
    reader=csv.DictReader(f); fields=reader.fieldnames; rows=list(reader)
for row in rows:
    row['notes']='Selected primary-source browser evidence reviewed by Codex; see source-review.md. Direct checks not attempted under owner-reported sandbox block; HTTP status and payload digest unmeasured. Current version, license and independent claim verification remain open.'
with queue.open('w',encoding='utf-8',newline='') as f:
    writer=csv.DictWriter(f,fieldnames=fields,lineterminator='\n'); writer.writeheader(); writer.writerows(rows)

result=read(HERE/'synthesis.result.json')
validation=read(HERE/'synthesis.validation.json')
adjudication=read(HERE/'adjudication.json')
manifest=read(PACKAGE/'publication.json')
spec=json.loads((PACKAGE/'spec.yaml').read_text(encoding='utf-8').split('\n',1)[1])
synthesis_digest=digest(HERE/'synthesis.result.json')
assert validation['valid'] and not adjudication['critical_conflicts']
assert manifest['model_id']==spec['metaModel']['id']=='WM-KNW-002'
assert manifest['synthesis_sha256']==spec['publication']['synthesisSha256']==synthesis_digest
assert manifest['review_state']=='reviewable-draft' and not manifest['canonical_publishable']
assert spec['structure']==result['structure'] and spec['serviceLayers']==result['service_layers']
assert manifest['statistics']==validation['counts']==spec['statistics']
assert manifest['providers']==['codex'] and set(manifest['waived_providers'])=={'claude','grok'}
assert manifest['publication_holds']==spec['researchAdjudication']['publicationHolds']==adjudication['publication_holds']
assert len(rows)==len(result['sources'])==9
freeze=read(HERE/'audit-freeze.json')
for name,expected in freeze['sha256'].items():
    assert digest(HERE/name)==expected, 'Frozen input changed: '+name
audit=read(HERE/'adjudication-run.manifest.json')
assert audit['output_sha256']==digest(HERE/'synthesis-plan.json')
assert audit['audit_memo_sha256']==digest(HERE/'no-tools-audit.md')
checker=(ROOT/'research/runs/wm-pol-017/check_sources.py').read_text(encoding='utf-8').replace('WM-POL-017','WM-KNW-002')
assert (HERE/'check_sources.py').read_text(encoding='utf-8')==checker
for file in PACKAGE.iterdir():
    text=file.read_text(encoding='utf-8')
    assert text.isascii(), file
    assert not re.search('[\u2010-\u2015\u2018-\u201f\u00ab\u00bb]',text), file

report=dict(model_id='WM-KNW-002',sequence=251,checked_at=NOW,valid=True,critical_conflicts=0,counts=validation['counts'],review_state='reviewable-draft',canonical_publishable=False,synthesis_sha256=synthesis_digest,package_files={file.name:digest(file) for file in PACKAGE.iterdir()},checks=['Repository schema and semantic validation','Frozen evidence and audit-plan integrity','Publication identity, provider waiver, digest and counts','Projected structure and service layers equal synthesis','All holds visible in spec and manifest; assurance explicit in AGENTS.md and page','Package ASCII punctuation','Coordinator checker matches reference except model ID'],http_200_count=0,measured_response_count=0,source_check_note='Direct checks not attempted under owner-reported sandbox restriction; browser content observations are separate evidence.')
write(HERE/'local-package.validation.json',report)

handoff='''# WM-KNW-002 local publication handoff

Sequence 251 only is complete through local package generation on 2026-10-06.
Validation is valid with zero critical conflicts: 9 primary sources from six
named source organizations, 6 bundles, 12 layers, 12 findings, 48 questions,
12 artifacts and 6 proposed local functions.

Package: publications/wm-knw-002-language-terminology/.
Version: 0.3.0-reviewable-draft. Research state: reviewable-draft, noncanonical.
See local-package.validation.json for package hashes and checks.

The package root is an aggregate of optional language/script profiles, glossary
memberships, translation assessments and locale selections. Concept and term
masters remain in WM-KNW-006; imported translation state, local approval,
language observation and locale inference stay distinct. N9 0.2.0 and its
unreviewed supplement were reconciled as leads, not treated as sources of truth.

Claude and Grok were skipped with zero attempts under the explicit owner override
and existing provider waiver. Codex source-grounded research was frozen before a
separate no-tools self-audit. The repository adjudication plan schema and helpers
were used locally; its external-provider CLI was not called. Research validation,
comparison, deterministic synthesis, source queue and publisher used repository
tools without modifications. No executable instance or standards-conformance
tests are claimed.

Holds remain: independent external review; direct source/version, license and
claim verification; qualified linguistic/domain adoption; executable schemas,
neighbor bindings and interoperability conformance. The synthesis tool adds a
second waiver reminder, giving five manifest hold entries across four categories.

Direct HTTP checks were not attempted under the owner-reported sandbox block.
All nine statuses and source payload digests are unmeasured, with zero measured
HTTP 200 responses. Selected browser evidence is documented in source-review.md.
check_sources.py is the WM-POL-017 checker with only its model ID replaced. The
coordinator can run it outside the sandbox from the repository root:

    python research/runs/wm-knw-002/check_sources.py

HTTP success does not establish current normative status or substantive support.
Preserve the source and independent-review holds until separately closed. A later
checker run replaces source-http-checks.json and intentionally differs from the
audit's frozen pre-check evidence; retain audit-evidence-pack.json and audit-freeze.json
as the historical record and document that later check separately.

Only research/runs/wm-knw-002/ and this model's publication folder were written.
No git command, shared checkpoint/status/registry edit, server access or deployment
was performed. LOG-ROW.md contains one proposed coordinator integration row.
Do not infer remote availability from the local publication lifecycle field.

Python used the bundled interpreter with -B and PYTHONDONTWRITEBYTECODE=1 to avoid
shared bytecode writes. jsonschema came from the same existing read-only copy as
WM-POL-017 through PYTHONPATH:
R:/02_PROJECTS/02_Meta_Models_Platforms/Ver.cy/current/archives/codex-sessions/enterprise-vercy-apple-google-openai-2026-09-21/work/pydeps

No blocking problem remains for the authorized local reviewable package.
Coordinator owns shared-file integration and any later release actions.
'''
(HERE/'HANDOFF.md').write_text(handoff,encoding='utf-8')
line='| 2026-10-06 | WM-KNW-002 local publication | complete | Sequence 251 Language / Terminology written to publications/wm-knw-002-language-terminology as a noncanonical reviewable draft. Codex source-grounded research and separate frozen no-tools self-audit completed; validation valid, zero critical conflicts. 9 primary sources from six named source organizations, 6 bundles, 12 layers, 12 findings, 48 questions, 12 artifacts and 6 proposed local functions. Claude and Grok skipped with zero attempts under the owner-authorized single-provider waiver. Governed linguistic reference aggregate keeps concept/term masters external and separates tag evidence, glossary editions, translation approval and locale inference. Direct HTTP checks not attempted under owner-reported sandbox restriction; no response statuses or payload hashes measured. Browser evidence and coordinator checker provided. Independent-review, source/version, qualified-adoption and executable-conformance holds remain. Shared-file integration is deferred to the coordinator. |\n'
(HERE/'LOG-ROW.md').write_text(line,encoding='utf-8')
print(json.dumps(dict(valid=True,critical_conflicts=0,counts=validation['counts'],publication_folder=str(PACKAGE),review_state='reviewable-draft'),indent=2))
