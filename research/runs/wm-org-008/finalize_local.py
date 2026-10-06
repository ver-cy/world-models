"""Check and document only the WM-ORG-008 local package; no shared bookkeeping."""
import csv
import hashlib
import json
import re
from datetime import datetime, timezone
from pathlib import Path

HERE=Path(__file__).resolve().parent
ROOT=HERE.parents[2]
PACKAGE=ROOT/'publications/wm-org-008-vacancy-matching'
NOW=datetime.now(timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ')
def read(path):
    return json.loads(path.read_text(encoding='utf-8'))
def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()
def write(name,obj):
    (HERE/name).write_text(json.dumps(obj,ensure_ascii=True,indent=2)+'\n',encoding='utf-8')

# Normalize display punctuation emitted by the repository publisher, without
# modifying the frozen synthesis or any shared template.
page=PACKAGE/'index.html'
text=page.read_text(encoding='utf-8')
for old,new in [('\u00b7','-'),('\u2026','...'),('\u2190','&lt;-'),('\u2013','-'),('\u2014','-'),('\u2018',"'"),('\u2019',"'"),('\u201c','"'),('\u201d','"')]:
    text=text.replace(old,new)
note='<p>Local reviewable package only. Remote availability has not been checked. Claude and Grok were skipped; the separate Codex self-audit is not independent external review. Direct source HTTP status is unmeasured.</p>'
if note not in text:
    text=text.replace('<section class="facts">',note+'\n<section class="facts">')
page.write_text(text,encoding='utf-8')
agents=PACKAGE/'AGENTS.md'
text=agents.read_text(encoding='utf-8')
if '## Local research assurance' not in text:
    text+='\n## Local research assurance\n\nCodex is the sole active research provider. Claude and Grok were skipped with\nzero attempts under the owner-authorized waiver. The separate frozen no-tools\nself-audit is not an independent second-provider review. This local package is\na noncanonical reviewable draft; its URLs do not prove remote availability.\n\nIndependent review, source/version verification, qualified regional profiles\nand executable conformance remain holds. Direct HTTP was not attempted under\nthe owner-reported sandbox restriction; no HTTP status was measured. Browser\nsource readings are described in the run source-review.md.\n\nHistory preservation means only lawfully retained evidence. Do not keep\npersonal payload indefinitely to preserve immutable history. Follow the\nrecord-category retention, scoped hold and disposal rules in spec.yaml.\nExternal recruitment decisions, offer execution and employment creation remain\nwith their authorized masters. A local match score or placement assertion does\nnot grant authority to act for a candidate or employer.\n'
agents.write_text(text,encoding='utf-8')

queue=HERE/'source-verification.csv'
with queue.open(encoding='utf-8',newline='') as handle:
    reader=csv.DictReader(handle); fields=reader.fieldnames; rows=list(reader)
for row in rows:
    row['notes']='Selected primary-source browser text reviewed by Codex; see source-review.md. No direct HTTP attempted under owner-reported sandbox restriction. Version, applicability and independent verification remain open.'
with queue.open('w',encoding='utf-8',newline='') as handle:
    writer=csv.DictWriter(handle,fieldnames=fields,lineterminator='\n');writer.writeheader();writer.writerows(rows)

result=read(HERE/'synthesis.result.json')
validation=read(HERE/'synthesis.validation.json')
adj=read(HERE/'adjudication.json')
publication=read(PACKAGE/'publication.json')
spec=json.loads((PACKAGE/'spec.yaml').read_text(encoding='utf-8').split('\n',1)[1])
assert validation['valid'] and not adj['critical_conflicts']
assert publication['model_id']=='WM-ORG-008'
assert publication['synthesis_sha256']==spec['publication']['synthesisSha256']==digest(HERE/'synthesis.result.json')
assert publication['review_state']=='reviewable-draft' and not publication['canonical_publishable']
assert publication['providers']==['codex'] and set(publication['waived_providers'])=={'claude','grok'}
assert publication['statistics']==validation['counts']==spec['statistics']
assert spec['structure']==result['structure'] and spec['serviceLayers']==result['service_layers']
assert spec['composition']==result['composition'] and spec['functions']==result['functions']
assert publication['publication_holds']==spec['researchAdjudication']['publicationHolds']==adj['publication_holds']
assert all(hold in page.read_text(encoding='utf-8') for hold in adj['publication_holds'])
freeze=read(HERE/'audit-freeze.json')
for name,expected in freeze['sha256'].items():
    assert digest(HERE/name)==expected, name
manifest=read(HERE/'adjudication-run.manifest.json')
assert manifest['output_sha256']==digest(HERE/'synthesis-plan.json')
assert manifest['audit_memo_sha256']==digest(HERE/'no-tools-audit.md')
assert (HERE/'check_sources.py').read_text(encoding='utf-8')==(ROOT/'research/runs/wm-pol-017/check_sources.py').read_text(encoding='utf-8').replace('WM-POL-017','WM-ORG-008')
for path in [*HERE.glob('*'),*PACKAGE.glob('*')]:
    if path.is_file():
        text=path.read_text(encoding='utf-8')
        assert not re.search('[\u2010-\u2015\u2018-\u201f\u00ab\u00bb]',text),path
        assert text.isascii(),path
report={'model_id':'WM-ORG-008','sequence':256,'checked_at':NOW,'valid':True,'critical_conflicts':0,'counts':validation['counts'],'synthesis_sha256':digest(HERE/'synthesis.result.json'),'package_files':{p.name:digest(p) for p in PACKAGE.iterdir() if p.is_file()},'checks':['Research schema and semantic validation','Frozen evidence and adjudication hashes','Publication identity, counts and synthesis digest','Structure, service, function and composition projection equality','Noncanonical reviewable state and visible provider/source holds','ASCII punctuation in run and package','Coordinator HTTP checker matches example except model ID'],'http_attempt_count':0,'http_status_measured':False,'write_scope':['research/runs/wm-org-008/','publications/wm-org-008-vacancy-matching/']}
write('local-package.validation.json',report)
(HERE/'HANDOFF.md').write_text('''# WM-ORG-008 local publication handoff

Sequence 256 is complete through local package generation only.
Validation is valid with zero critical conflicts: 8 primary sources from
5 organizations, 6 bundles, 12 layers, 12 findings, 36 questions, 12 artifacts
and 6 proposed local functions.

Package: publications/wm-org-008-vacancy-matching/
Version: 0.3.0-draft. Review state: reviewable-draft, noncanonical.
See local-package.validation.json for hashes and package consistency checks.

Claude and Grok were skipped with zero attempts under the existing waiver.
Codex produced source-grounded research, then performed a separate no-tools
self-audit of frozen evidence. The local audit is not independent external
review. The repository adjudication PLAN_SCHEMA and helpers were used without
invoking its external-provider CLI. Repository comparison, synthesis,
validation, source-queue and publication tools completed successfully.

The root is a vacancy-centered aggregate with scoped interaction records.
Recruitment workflow, person identity, organization and employment masters stay
external. O6 and the unreviewed supplement were reconciled as leads; consent-only
processing, mandatory one-to-one chains, wildcard imports and automatic
employment creation were not admitted. Input hashes and decisions are retained.

Independent review, source/version checks, regional applicability and executable
conformance remain holds. All eight sources supplied substantive browser text,
limited to the documented sections. Direct HTTP checks were not attempted under
the owner-reported sandbox block; no status was measured. The coordinator can
run check_sources.py outside the sandbox. It matches the WM-POL-017 checker
except for the model identifier. HTTP success alone will not close claim,
version or applicability review. ICO retention guidance is draft and under
review; the posting vocabulary page is a development version.

Only this run directory and its publication folder were written. Shared state,
logs, queue/status, registry, supplements and site files were not edited.
No git command, server operation, remote write or deployment was performed.
LOG-ROW.md is ready for coordinator integration. Stop after this one model.

Validation used the bundled Python 3.12 interpreter with bytecode writes disabled
and the existing read-only dependency copy supplied by PYTHONPATH:
R:/02_PROJECTS/02_Meta_Models_Platforms/Ver.cy/current/archives/codex-sessions/enterprise-vercy-apple-google-openai-2026-09-21/work/pydeps
No dependency was installed and no repository tool was modified.
''',encoding='utf-8')
(HERE/'LOG-ROW.md').write_text('| 2026-10-06 | WM-ORG-008 local publication | complete | Sequence 256 Vacancy / Matching written to publications/wm-org-008-vacancy-matching as a noncanonical reviewable draft. Codex source-grounded research and separate frozen no-tools self-audit completed; validation valid, zero critical conflicts. 8 primary sources from 5 organizations, 6 bundles, 12 layers, 12 findings, 36 questions, 12 artifacts and 6 proposed local functions. Claude and Grok skipped with zero attempts under the owner-authorized single-provider waiver. Vacancy-centered interaction aggregate preserves scoped candidacy, qualified match evidence, versioned offers and separately observed placement/start outcomes; external process and employment masters remain separate. Legacy and supplement assumptions reconciled. Independent-review, source/version, regional-profile and executable-conformance holds remain. Direct HTTP not attempted under owner-reported sandbox restriction; no HTTP status measured. Coordinator checker and local handoff prepared; shared bookkeeping deferred to the coordinator. |\n',encoding='utf-8')
print(json.dumps({'valid':True,'critical_conflicts':0,'counts':validation['counts'],'package':str(PACKAGE)},indent=2))
