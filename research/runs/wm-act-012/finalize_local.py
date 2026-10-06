"""Normalize and verify only the WM-ACT-012 package; write local handoff."""
import csv
import hashlib
import json
import re
from datetime import datetime, timezone
from pathlib import Path

HERE=Path(__file__).resolve().parent
ROOT=HERE.parents[2]
PACKAGE=ROOT/'publications/wm-act-012-extraction-operation'
NOW=datetime.now(timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ')

def read(path):
    return json.loads(path.read_text(encoding='utf-8'))
def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()
def write(path,value):
    path.write_text(json.dumps(value,ensure_ascii=True,indent=2)+'\n',encoding='utf-8')

page=PACKAGE/'index.html'
content=page.read_text(encoding='utf-8')
for old,new in [('\u00b7','-'),('\u2026','...'),('\u2190','&lt;-'),('\u2192','-&gt;'),('\u2013','-'),('\u2014','-'),('\u2018',"'"),('\u2019',"'"),('\u201c','"'),('\u201d','"'),('\u00ab','"'),('\u00bb','"')]:
    content=content.replace(old,new)
page.write_text(content,encoding='utf-8')
agents=PACKAGE/'AGENTS.md'
text=agents.read_text(encoding='utf-8')
if '## Local package assurance' not in text:
    text+='\n## Local package assurance\n\nThis local package is a noncanonical reviewable draft. Codex is the sole active\nprovider. Claude and Grok were skipped with zero attempts under the owner\nwaiver. The separate local no-tools self-audit is not independent review.\n\nIndependent external review, source/version verification, qualified sector and\njurisdiction profiles, and executable conformance remain holds. Direct HTTP\nchecks were not attempted in the restricted sandbox; zero HTTP 200 responses\nwere measured. The coordinator checker and selected browser evidence are in\nthe research run. Read all holds in spec.yaml before using this model.\n\nThis package generation establishes no remote availability. Proposed functions\noperate on local evidence only and do not authorize or execute extraction.\n'
    agents.write_text(text,encoding='utf-8')

queue=HERE/'source-verification.csv'
with queue.open(encoding='utf-8',newline='') as f:
    reader=csv.DictReader(f); fields=reader.fieldnames; rows=list(reader)
for row in rows:
    row['live_status']='unverified'
    row['version_status']='unverified'
    row['claim_support_status']='selected-concepts-reviewed-by-codex'
    row['notes']='Selected browser content inspected; see source-review.md for exact admitted scope. No independent review. Direct HTTP unattempted under owner-reported sandbox restriction; coordinator checker prepared. Current version and applicability remain held.'
with queue.open('w',encoding='utf-8',newline='') as f:
    writer=csv.DictWriter(f,fieldnames=fields,lineterminator='\n');writer.writeheader();writer.writerows(rows)

result=read(HERE/'synthesis.result.json')
validation=read(HERE/'synthesis.validation.json')
adjudication=read(HERE/'adjudication.json')
manifest=read(PACKAGE/'publication.json')
spec=json.loads((PACKAGE/'spec.yaml').read_text(encoding='utf-8').split('\n',1)[1])
synthesis_hash=digest(HERE/'synthesis.result.json')
assert validation['valid'] and not adjudication['critical_conflicts']
assert manifest['model_id']==spec['metaModel']['id']=='WM-ACT-012'
assert manifest['synthesis_sha256']==spec['publication']['synthesisSha256']==synthesis_hash
assert manifest['review_state']=='reviewable-draft' and not manifest['canonical_publishable']
assert manifest['providers']==['codex'] and set(manifest['waived_providers'])=={'claude','grok'}
assert manifest['statistics']==validation['counts']==spec['statistics']
assert spec['structure']==result['structure'] and spec['serviceLayers']==result['service_layers']
assert spec['functions']==result['functions'] and spec['composition']==result['composition']
assert manifest['publication_holds']==spec['researchAdjudication']['publicationHolds']
for hold in manifest['publication_holds']:
    assert hold in content, 'Human page missing publication hold'
for name,expected in read(HERE/'audit-freeze.json')['sha256'].items():
    assert digest(HERE/name)==expected, 'Frozen input changed: '+name
assert (HERE/'check_sources.py').read_text(encoding='utf-8')==(ROOT/'research/runs/wm-pol-017/check_sources.py').read_text(encoding='utf-8').replace('WM-POL-017','WM-ACT-012')
for file in PACKAGE.iterdir():
    if file.is_file():
        text=file.read_text(encoding='utf-8')
        assert not re.search('[\u2010-\u2015\u2018-\u201f\u00ab\u00bb]',text),file
        assert text.isascii(), (file, sorted(set(c for c in text if ord(c)>127)))
report={'model_id':'WM-ACT-012','sequence':234,'checked_at':NOW,'valid':True,'critical_conflicts':0,'counts':validation['counts'],'synthesis_sha256':synthesis_hash,'package_files':{p.name:digest(p) for p in PACKAGE.iterdir() if p.is_file()},'checks':['Repository schema and semantic validation','Repository adjudication PLAN_SCHEMA and frozen input hashes','Publication identity, counts and synthesis digest','Projected structure, functions, composition and service rules equal synthesis','Reviewable state, noncanonical flag, waiver and visible holds','ASCII package punctuation','Coordinator checker identical to example except model ID'],'http_attempt_count':0,'http_200_count':0,'http_limitation':'No direct HTTP requests attempted under owner-reported sandbox block; browser review is separate.'}
write(HERE/'local-package.validation.json',report)
(HERE/'HANDOFF.md').write_text('''# WM-ACT-012 local publication handoff

Sequence 234 Extraction Operation is complete through local package generation.
Validation is valid with zero critical conflicts: 8 sources, 7 bundles, 14
layers, 14 findings, 56 questions, 14 artifacts and 7 proposed local functions.

Package: `publications/wm-act-012-extraction-operation/` with `spec.yaml`,
`publication.json`, `AGENTS.md` and the human-facing `index.html`.
Research state is `reviewable-draft`, noncanonical. The publication lifecycle
label is a local distribution convention, not a claim of remote availability.
See `local-package.validation.json` for package checks and digests.

Claude and Grok were skipped with zero attempts under the owner override and
existing waiver. Codex authored the source-grounded result and then performed
a separate frozen no-tools self-audit. The repository adjudication schema and
helpers were used locally; the Claude-launching CLI was not invoked.

The legacy K10 specification and unreviewed supplement were read and reconciled.
Campaign identity, rights versus data access, resource versus site, conditional
limits, unauthorized evidence, output measurement, safety and residual duties
have explicit boundaries. The relation ledger has no rows for this model;
neighbor bindings remain candidates. The supplement and registry are unchanged.

Independent review, source/version verification, qualified sector/jurisdiction
profiles and executable conformance remain holds. Selected browser evidence
for all 8 admitted sources is documented in source-review.md. UNFC retrieval
failed and CRIRSCO was not reviewed; neither is admitted as conformance evidence.
Direct HTTP checks were not attempted under the owner-reported sandbox block:
0 requests, 0 measured HTTP 200 responses. Run `check_sources.py` outside the
sandbox and review the claim/version queue; a successful GET alone does not
close the source hold. The checker matches wm-pol-017 except for model ID.

Only this run and publication directory were written. Shared checkpoint,
log, status, registry, supplement and site files were not updated. No Git
command, provider attempt, deployment or server action was performed.
The coordinator owns batch integration. `LOG-ROW.md` contains the proposed row.
No further model was started.

Validation environment:
`C:/Users/archi/.cache/codex-runtimes/codex-primary-runtime/dependencies/python/python.exe`
with `PYTHONDONTWRITEBYTECODE=1` and the existing read-only dependency copy:
`R:/02_PROJECTS/02_Meta_Models_Platforms/Ver.cy/current/archives/codex-sessions/enterprise-vercy-apple-google-openai-2026-09-21/work/pydeps`.
No dependency was installed and no shared tool was modified.
''',encoding='utf-8')
(HERE/'LOG-ROW.md').write_text('| 2026-10-06 | WM-ACT-012 local publication | complete | Sequence 234 Extraction Operation written to publications/wm-act-012-extraction-operation as a noncanonical reviewable draft. Validation valid; zero critical conflicts. 8 primary sources, 7 bundles, 14 layers, 14 findings, 56 questions, 14 artifacts and 7 proposed local functions. Codex source-grounded research and separate frozen no-tools self-audit completed; Claude and Grok skipped with zero attempts under the owner waiver. Legacy K10 and unreviewed supplement reconciled with distinct campaign identity, conditional authority and limits, evidence-qualified outputs and externally accepted residual duties. Direct HTTP unattempted under sandbox restriction; coordinator checker supplied. Independent-review, source/version, specialist-profile and executable-conformance holds remain. Shared batch integration reserved for coordinator. |\n',encoding='utf-8')
print(json.dumps({'valid':True,'critical_conflicts':0,'counts':validation['counts'],'package':str(PACKAGE)}))
