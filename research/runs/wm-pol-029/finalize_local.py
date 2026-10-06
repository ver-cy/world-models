"""Verify and hand off only WM-POL-029; no shared-file or remote writes."""
import csv
import hashlib
import json
import re
from datetime import datetime, timezone
from pathlib import Path
HERE=Path(__file__).resolve().parent
ROOT=HERE.parents[2]
PACKAGE=ROOT/'publications/wm-pol-029-migration-residency-status'
NOW=datetime.now(timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ')
def read(path):
    return json.loads(path.read_text(encoding='utf-8'))
def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()
def write(name,value):
    (HERE/name).write_text(json.dumps(value,ensure_ascii=True,indent=2)+'\n',encoding='utf-8')
result=read(HERE/'synthesis.result.json')
validation=read(HERE/'synthesis.validation.json')
adjudication=read(HERE/'adjudication.json')
manifest=read(PACKAGE/'publication.json')
spec=json.loads((PACKAGE/'spec.yaml').read_text(encoding='utf-8').split('\n',1)[1])
assert validation['valid'] and not adjudication['critical_conflicts']
assert manifest['synthesis_sha256']==spec['publication']['synthesisSha256']==digest(HERE/'synthesis.result.json')
assert manifest['model_id']=='WM-POL-029' and spec['metaModel']['id']=='WM-POL-029'
assert manifest['review_state']=='reviewable-draft' and not manifest['canonical_publishable']
assert manifest['statistics']==validation['counts']
assert spec['structure']==result['structure'] and spec['serviceLayers']==result['service_layers']
assert manifest['publication_holds']==spec['researchAdjudication']['publicationHolds']
assert manifest['providers']==['codex'] and manifest['waived_providers']==['claude','grok']
for name,expected in read(HERE/'audit-freeze.json')['sha256'].items():
    assert digest(HERE/name)==expected, name

# The common publisher emits decorative Unicode; normalize only generated display text.
page=PACKAGE/'index.html'
content=page.read_text(encoding='utf-8')
for old,new in [('\u00b7','-'),('\u2026','...'),('\u2190','&lt;-'),('\u2013','-'),('\u2014','-'),('\u2018',"'"),('\u2019',"'"),('\u201c','"'),('\u201d','"')]:
    content=content.replace(old,new)
page.write_text(content,encoding='utf-8')
agents=PACKAGE/'AGENTS.md'
content=agents.read_text(encoding='utf-8')
if '## Local package assurance' not in content:
    content+='\n## Local package assurance\n\nThis is a locally generated reviewable draft. The generated publication status\nis package metadata and does not establish remote availability. Codex is the sole\nactive provider. Claude and Grok were skipped under the owner waiver; the local\nno-tools self-audit is not independent external review.\n\nPublication holds:\n\n'+'\n'.join('- '+h for h in manifest['publication_holds'])+'\n'
    agents.write_text(content,encoding='utf-8')

queue=HERE/'source-verification.csv'
with queue.open(encoding='utf-8',newline='') as f:
    reader=csv.DictReader(f); fields=reader.fieldnames; rows=list(reader)
for row in rows:
    readable=row['source_id'] in ['SRC-004','SRC-005','SRC-008']
    row['notes']='Direct HTTP not attempted under sandbox restriction; status unmeasured. '+('Readable web page; selected cited content reviewed.' if readable else 'Selected official indexed excerpts reviewed; full browser opening challenged.')+' Codex review only; version and applicability still require verification. See source-review.md.'
with queue.open('w',encoding='utf-8',newline='') as f:
    writer=csv.DictWriter(f,fieldnames=fields,lineterminator='\n');writer.writeheader();writer.writerows(rows)

expected=(ROOT/'research/runs/wm-pol-017/check_sources.py').read_text(encoding='utf-8').replace('WM-POL-017','WM-POL-029')
assert (HERE/'check_sources.py').read_text(encoding='utf-8')==expected
for file in PACKAGE.iterdir():
    value=file.read_text(encoding='utf-8')
    assert value.isascii(), file
    assert not re.search('[\u2010-\u2015\u2018-\u201f\u00ab\u00bb]',value), file
for file in HERE.iterdir():
    if file.is_file():
        assert file.read_text(encoding='utf-8').isascii(), file

write('local-package.validation.json',dict(model_id='WM-POL-029',sequence=205,checked_at=NOW,valid=True,critical_conflicts=0,counts=validation['counts'],synthesis_sha256=digest(HERE/'synthesis.result.json'),package_files={f.name:digest(f) for f in PACKAGE.iterdir()},checks=['Repository schema and semantic validation','Repository adjudication PLAN_SCHEMA and frozen evidence digests','Model identity, synthesis digest and projected content equality','Reviewable draft, noncanonical flag, provider waiver and holds','ASCII package and research text','Coordinator checker identical to reference except model ID'],http_attempted_count=0,http_200_count=0,http_status_measured=False))
(HERE/'HANDOFF.md').write_text('''# WM-POL-029 local package handoff

Sequence 205 completed through local package generation on 2026-10-06.
Validation is valid with zero critical conflicts: 8 primary sources from four
source organizations, 6 bundles, 12 layers, 12 findings, 36 questions,
12 artifacts and 6 proposed local functions.

Package: publications/wm-pol-029-migration-residency-status/.
Files: spec.yaml, publication.json, AGENTS.md and index.html.
Version: 0.1.0-reviewable-draft. Research state: reviewable-draft, noncanonical.
The publisher's published lifecycle denotes the generated package, not a live
deployment. See local-package.validation.json for digests and assurance checks.

Claude and Grok were skipped with zero attempts under the owner instruction and
existing provider waiver. Codex completed source-grounded research followed by
a separate frozen no-tools semantic self-audit. The adjudication helper schema
was used locally; the default external-provider CLI was not invoked.

The boundary is a person-jurisdiction-status relationship. Status, proof,
application, legal decision, citizenship and border event are distinct. The
registry jurisdiction parent is contextual; the candidate EXTEND to the unsplit
migration category is qualified lineage through ALIGN. No runtime inheritance
is claimed. The row has no legacy_alias. Related A16 concepts and the unreviewed
supplement were leads only and were not edited.

Holds remain: independent external review; source and current-version checks;
qualified jurisdictional review; nested schemas, parent/neighbor bindings,
mappings and executable conformance. Three source pages were readable through
the web tool; five relied on official indexed excerpts with challenged openings.
The 2026-06-12 long-term-residence consolidation was identified but not fully
verified. No direct HTTP requests were attempted, so the measured HTTP 200 count
is zero and HTTP status is unmeasured. This is not evidence of source failure.

The coordinator can run check_sources.py outside the sandbox. It is identical
to WM-POL-017's checker except the model ID. Inspect redirects and challenge
bodies and complete substantive source/version review independently of HTTP
success. source-verification.csv retains unverified gate fields.

Only this run directory and the model's publication folder were written. No
shared status, stream state, log, registry, supplement, server or site files were
updated. No Git commands or external provider calls were run. LOG-ROW.md is the
single coordinator-ready log row. No deployment or commit is claimed.

Validation used the bundled Python interpreter with PYTHONDONTWRITEBYTECODE=1
and the existing read-only dependency copy through PYTHONPATH:
R:/02_PROJECTS/02_Meta_Models_Platforms/Ver.cy/current/archives/codex-sessions/enterprise-vercy-apple-google-openai-2026-09-21/work/pydeps.
No tool or dependency installation was changed. No blocking problem remains
for local reviewable-draft packaging; the listed holds block canonical promotion.
''',encoding='utf-8')
(HERE/'LOG-ROW.md').write_text('| 2026-10-06 | WM-POL-029 local publication | complete | Sequence 205 Migration / Residency Status written to publications/wm-pol-029-migration-residency-status as a noncanonical reviewable draft. Validation valid; zero critical conflicts. 8 sources, 6 bundles, 12 layers, 12 findings, 36 questions, 12 artifacts and 6 proposed functions. Codex source-grounded research and separate frozen no-tools self-audit completed. Claude and Grok skipped with zero attempts under the owner waiver. Person-jurisdiction status relationship distinguishes legal standing, proof, case, rights and remedy effects; category-split lineage qualified. Three readable web sources and five indexed official sources with browser challenges. Direct HTTP not attempted under sandbox restrictions; zero measured HTTP 200, status unmeasured. Independent-review, source/version, jurisdiction-profile and executable-conformance holds remain. Shared files untouched; coordinator handoff and checker prepared. |\n',encoding='utf-8')
print(json.dumps(dict(model_id='WM-POL-029',valid=True,critical_conflicts=0,counts=validation['counts'],package=str(PACKAGE),holds=len(manifest['publication_holds']))))
