"""Verify and finish only the WM-LIV-017 local package and handoff."""
import csv
import hashlib
import json
import re
from datetime import datetime, timezone
from pathlib import Path

HERE=Path(__file__).resolve().parent
ROOT=HERE.parents[2]
PACKAGE=ROOT/'publications/wm-liv-017-pedigree-biological-lineage'
NOW=datetime.now(timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ')
def read(path):
    return json.loads(path.read_text(encoding='utf-8'))
def write(path,value):
    path.write_text(json.dumps(value,ensure_ascii=True,indent=2)+'\n',encoding='utf-8')
def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()

# Normalize generated display punctuation without altering frozen research.
page=PACKAGE/'index.html'
content=page.read_text(encoding='utf-8')
for old,new in [('\u00b7','-'),('\u2026','...'),('\u2190','&lt;-'),('\u2013','-'),('\u2014','-'),('\u2018',"'"),('\u2019',"'"),('\u201c','"'),('\u201d','"')]:
    content=content.replace(old,new)
page.write_text(content,encoding='utf-8')
agents=PACKAGE/'AGENTS.md'
content=agents.read_text(encoding='utf-8')
if '## Local package assurance' not in content:
    content+='\n## Local package assurance\n\nThis package was generated locally as a noncanonical reviewable draft. Codex is\nthe sole active provider. Claude and Grok were skipped with zero attempts under\nthe owner-authorized waiver. The separate frozen no-tools Codex self-audit is\nnot independent external review.\n\nHolds: independent review; source and version verification; qualified adoption,\nprivacy and ethics review; executable schemas and exchange conformance; and\nspecialized biological profiles and analysis methods. All nine direct HTTP\nstatuses remain unmeasured because requests were not attempted under the\nowner-reported sandbox block. Browser claim review is separate. See spec.yaml\nfor full holds and the research run for check_sources.py. Local generation\ndoes not establish remote availability or operational capability.\n'
    agents.write_text(content,encoding='utf-8')

queue=HERE/'source-verification.csv'
with queue.open(encoding='utf-8',newline='') as handle:
    reader=csv.DictReader(handle); fields=reader.fieldnames; rows=list(reader)
for row in rows:
    row['notes']='Selected primary-source concepts reviewed by Codex; see source-review.md. Direct HTTP unattempted under owner-reported sandbox block; status unmeasured. Coordinator must verify live URL, version, claim support and reuse rights. No independent review.'
with queue.open('w',encoding='utf-8',newline='') as handle:
    writer=csv.DictWriter(handle,fieldnames=fields,lineterminator='\n');writer.writeheader();writer.writerows(rows)

validation=read(HERE/'synthesis.validation.json')
result=read(HERE/'synthesis.result.json')
adjudication=read(HERE/'adjudication.json')
manifest=read(PACKAGE/'publication.json')
spec=json.loads((PACKAGE/'spec.yaml').read_text(encoding='utf-8').split('\n',1)[1])
assert validation['valid'] and not adjudication['critical_conflicts']
assert manifest['model_id']=='WM-LIV-017'
assert manifest['review_state']=='reviewable-draft' and not manifest['canonical_publishable']
assert manifest['providers']==['codex'] and set(manifest['waived_providers'])=={'claude','grok'}
assert manifest['synthesis_sha256']==spec['publication']['synthesisSha256']==digest(HERE/'synthesis.result.json')
assert manifest['statistics']==validation['counts']==spec['statistics']
assert spec['structure']==result['structure'] and spec['serviceLayers']==result['service_layers']
assert spec['composition']==result['composition'] and spec['functions']==result['functions']
assert manifest['publication_holds']==spec['researchAdjudication']['publicationHolds']
for hold in manifest['publication_holds']:
    assert hold in page.read_text(encoding='utf-8')
for name,expected in read(HERE/'audit-freeze.json')['sha256'].items():
    assert digest(HERE/name)==expected, name
reference=(ROOT/'research/runs/wm-pol-017/check_sources.py').read_text(encoding='utf-8')
assert (HERE/'check_sources.py').read_text(encoding='utf-8')==reference.replace('WM-POL-017','WM-LIV-017')
for path in list(HERE.iterdir())+list(PACKAGE.iterdir()):
    if path.is_file():
        text=path.read_text(encoding='utf-8')
        assert not re.search('[\u2010-\u2015\u2018-\u201f\u00ab\u00bb]',text),path
        assert text.isascii(),path
report=dict(model_id='WM-LIV-017',checked_at=NOW,valid=True,critical_conflicts=0,counts=validation['counts'],synthesis_sha256=digest(HERE/'synthesis.result.json'),package_files={p.name:digest(p) for p in PACKAGE.iterdir() if p.is_file()},checks=['Repository schema and semantic gates','PLAN_SCHEMA and frozen audit digests','Publication identity, counts, provider waiver and noncanonical review state','Projected structure, functions, composition and service layers equal synthesis','Full holds present in specification, manifest and human page','Run and publication ASCII punctuation','Coordinator checker equivalent to WM-POL-017 except model identifier'],direct_http_attempt_count=0,http_200_count=0,http_status='unmeasured',limitation='Local package verification is not runtime conformance, scientific validation or remote availability verification.')
write(HERE/'local-package.validation.json',report)

(HERE/'HANDOFF.md').write_text('''# WM-LIV-017 local publication handoff

Sequence 312 completed through local package generation on 2026-10-07 local date.
Repository schema and semantic validation: valid. Critical conflicts: zero.
Counts: 9 primary sources, 6 bundles, 12 layers, 12 findings, 36 questions,
12 artifacts and 6 proposed local functions.

Package: publications/wm-liv-017-pedigree-biological-lineage/.
Review state: reviewable-draft, noncanonical. See local-package.validation.json.
The package includes spec.yaml, publication.json, AGENTS.md and index.html.

Codex source-grounded research, a separately frozen no-tools self-audit,
PLAN_SCHEMA validation, repository synthesis and local publication completed.
Claude and Grok were skipped with zero attempts under the owner override and
existing waiver. No external result or independent-review claim is admitted.

The pattern root is retained. WM-LIV-002 is a candidate master reference, not
type inheritance. Identity granularity, genetic versus gestational roles,
uncertain ancestry, stale analysis, protected views and lossy exchange remain
explicit. No legacy alias exists. The unreviewed supplement was reconciled and
left unchanged. No pedigree analysis algorithm or clinical decision is supplied.

Five substantive holds remain: independent external review; source/version
verification; qualified adoption and legal/privacy/ethics review; executable
schema and conformance work; specialized biological profiles and analysis.
The synthesizer also adds its standard independent-review reminder.

Direct HTTP requests were not attempted under the owner-reported sandbox block.
All nine statuses are unmeasured; zero measured HTTP 200 responses is not a
claim that the sources failed. Browser evidence is in source-review.md.
check_sources.py matches the WM-POL-017 checker except for this model ID.
The coordinator can run it outside the sandbox and review source-verification.csv.
The frozen pre-check HTTP report remains embedded in audit-evidence-pack.json;
if a later coordinator check replaces source-http-checks.json, the old freeze
will intentionally no longer match that live report. Preserve the frozen pack.

Only this research run and its publication folder were written. Shared stream,
status, registry and supplement integration is reserved for the coordinator.
No Git command, deployment, server, SSH or external-system operation was run.
The requested branch was accepted as supplied; Git branch verification was
omitted under the explicit no-Git instruction.

Validation used:
C:/Users/archi/.cache/codex-runtimes/codex-primary-runtime/dependencies/python/python.exe
with PYTHONDONTWRITEBYTECODE=1 and the same read-only PYTHONPATH dependency copy
used by WM-POL-017:
R:/02_PROJECTS/02_Meta_Models_Platforms/Ver.cy/current/archives/codex-sessions/enterprise-vercy-apple-google-openai-2026-09-21/work/pydeps
No repository tool was changed and no dependency was installed.
''',encoding='utf-8')
(HERE/'LOG-ROW.md').write_text('| 2026-10-07 | WM-LIV-017 local publication | complete | Sequence 312 Pedigree / Biological Lineage packaged at publications/wm-liv-017-pedigree-biological-lineage as a noncanonical reviewable draft. Validation valid; zero critical conflicts. 9 primary sources, 6 bundles, 12 layers, 12 findings, 36 questions, 12 artifacts and 6 proposed local functions. Codex source-grounded research, separate frozen no-tools self-audit, local adjudication and synthesis completed. Claude and Grok skipped with zero attempts under the single-provider waiver. Pattern boundary, typed subject identity, qualified descent assertions and evidence preserve external masters. Independent-review, source/version, adoption-profile, executable-conformance and specialized-biology holds remain. Direct HTTP unattempted under owner-reported sandbox restriction; all statuses unmeasured, coordinator checker supplied. Shared bookkeeping reserved for the coordinator. |\n',encoding='utf-8')
print(json.dumps(dict(valid=True,critical_conflicts=0,counts=validation['counts'],publication=str(PACKAGE),holds=len(manifest['publication_holds']))))
