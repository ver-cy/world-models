"""Verify and finish only WM-KNW-019 local research and publication files."""
import csv
import hashlib
import html
import json
import re
from datetime import datetime, timezone
from pathlib import Path

HERE=Path(__file__).resolve().parent
ROOT=HERE.parents[2]
PACKAGE=ROOT/'publications/wm-knw-019-mathematical-computational-model'
NOW=datetime.now(timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ')

def read(path):
    return json.loads(path.read_text(encoding='utf-8'))

def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()

def write(path,value):
    path.write_text(json.dumps(value,ensure_ascii=True,indent=2)+'\n',encoding='utf-8')

# Normalize generated presentation punctuation without changing frozen research.
page=PACKAGE/'index.html'
content=page.read_text(encoding='utf-8')
for old,new in [('\u00b7','-'),('\u2026','...'),('\u2190','&lt;-'),('\u2013','-'),('\u2014','-'),('\u2018',"'"),('\u2019',"'"),('\u201c','"'),('\u201d','"')]:
    content=content.replace(old,new)
page.write_text(content,encoding='utf-8')
agents=PACKAGE/'AGENTS.md'
content=agents.read_text(encoding='utf-8')
if '## Local package assurance' not in content:
    content+='\n## Local package assurance\n\nThis is a locally generated, noncanonical reviewable draft. Codex is the sole\nactive research provider. Claude and Grok were skipped with zero attempts\nunder the owner-authorized waiver. The separate frozen local no-tools self-audit\nis not independent external review.\n\nIndependent review, source/version verification, specialist use profiles and\nexecutable conformance remain holds. Direct HTTP checks were not attempted\nunder the owner-reported sandbox restriction; all eight statuses are unmeasured.\nSelected web retrieval evidence is documented in the research run.\n\nAll functions are proposed local dossier operations. Referencing software,\nexperiments, simulations or trained artifacts does not grant execution or\nconsequential-use authority. Read the complete holds in spec.yaml.\n\nPublication status describes the generated distribution package, not remote\navailability or canonical approval.\n'
    agents.write_text(content,encoding='utf-8')

queue=HERE/'source-verification.csv'
with queue.open(encoding='utf-8',newline='') as handle:
    reader=csv.DictReader(handle); fields=reader.fieldnames; rows=list(reader)
for row in rows:
    row['notes']='Direct HTTP unattempted under owner-reported sandbox restriction; status and body hash unmeasured. Selected claim support reviewed locally, not independently; see source-review.md. '
    row['notes']+=('SBML release-page evidence only; full normative core unavailable in this review.' if row['source_id']=='SRC-006' else 'Selected primary content available through web retrieval; current version, errata, rights and full conformance remain open.')
with queue.open('w',encoding='utf-8',newline='') as handle:
    writer=csv.DictWriter(handle,fieldnames=fields,lineterminator='\n'); writer.writeheader(); writer.writerows(rows)

# Remove the serialization BOM from the adapted helper only.
helper=HERE/'record_adjudication.py'
helper.write_text(helper.read_text(encoding='utf-8-sig'),encoding='utf-8')

result=read(HERE/'synthesis.result.json')
validation=read(HERE/'synthesis.validation.json')
adjudication=read(HERE/'adjudication.json')
manifest=read(PACKAGE/'publication.json')
spec=json.loads((PACKAGE/'spec.yaml').read_text(encoding='utf-8').split('\n',1)[1])
freeze=read(HERE/'audit-freeze.json')
for name,expected in freeze['sha256'].items():
    assert digest(HERE/name)==expected, name
assert validation['valid'] and not adjudication['critical_conflicts']
assert manifest['synthesis_sha256']==spec['publication']['synthesisSha256']==digest(HERE/'synthesis.result.json')
assert manifest['review_state']=='reviewable-draft' and not manifest['canonical_publishable']
assert manifest['statistics']==validation['counts']==spec['statistics']
for local,projected in [('structure','structure'),('functions','functions'),('composition','composition'),('service_layers','serviceLayers')]:
    assert result[local]==spec[projected]
assert manifest['publication_holds']==spec['researchAdjudication']['publicationHolds']
page_text=html.unescape(page.read_text(encoding='utf-8'))
assert all(hold in page_text for hold in manifest['publication_holds'])
assert manifest['providers']==['codex'] and set(manifest['waived_providers'])=={'claude','grok'}
assert (HERE/'check_sources.py').read_text(encoding='utf-8')==(ROOT/'research/runs/wm-pol-017/check_sources.py').read_text(encoding='utf-8').replace('WM-POL-017','WM-KNW-019')
for folder in [HERE,PACKAGE]:
    for path in folder.iterdir():
        if path.is_file():
            text=path.read_text(encoding='utf-8')
            assert not re.search('[\u2010-\u2015\u2018-\u201f\u00ab\u00bb]',text),path
            assert text.isascii(),path

write(HERE/'local-package.validation.json',dict(model_id='WM-KNW-019',checked_at=NOW,valid=True,critical_conflicts=0,counts=validation['counts'],review_state='reviewable-draft',canonical=False,synthesis_sha256=digest(HERE/'synthesis.result.json'),package_files={p.name:digest(p) for p in PACKAGE.iterdir() if p.is_file()},checks=['Repository schema and semantic validation','Frozen audit inputs intact and local plan validated against PLAN_SCHEMA','Publication counts, content projections and synthesis digest agree','Provider waiver and full holds visible in specification, manifest and human page; bootstrap assurance present','ASCII-only punctuation','Coordinator source checker matches completed example except model ID'],http_attempted_count=0,http_200_count=0,http_limitation='All direct HTTP statuses unmeasured; owner-reported sandbox restriction. Selected web source evidence reviewed separately.'))

(HERE/'HANDOFF.md').write_text('''# WM-KNW-019 local publication handoff

Queue sequence 307 only is complete through local package generation.
Validation is valid, with zero critical conflicts: 8 primary sources,
7 bundles, 14 layers, 14 findings, 42 questions, 14 artifacts and 7 proposed
local functions. Review state is reviewable-draft and noncanonical.

Package: `publications/wm-knw-019-mathematical-computational-model/`.
Files: spec.yaml, publication.json, AGENTS.md and index.html.
See local-package.validation.json for digest and projection checks.

Codex performed source-grounded research and a separate frozen no-tools
self-audit. Claude and Grok were skipped with zero attempts. The local plan
was checked against the repository adjudication schema and its frozen-context
and compact-result helpers were used. The external-provider CLI was not run.

The registry has no legacy alias or previous specification. The unreviewed
supplement was reconciled as a lead, with abstract, hybrid, reproducibility,
property and execution claims qualified. It was not edited.

Holds: independent external review; source/version/errata/rights verification;
specialist mathematical and use-risk profiles; nested schemas, pinned neighbor
bindings, executable mappings and conformance fixtures. The generated package
does not authorize execution or consequential use.

Direct HTTP checks were not attempted under the owner-reported sandbox block.
All eight response statuses and body hashes are unmeasured; zero measured HTTP
200 responses is not a failed-source count. Selected web content was reviewed,
with SBML admission restricted to the release page. The coordinator can run
check_sources.py outside the sandbox; its code matches WM-POL-017 except model ID.
Transport success alone will not close the substantive source holds.

No git command, deployment, server action or shared-file edit was performed.
STATE.json, shared LOG.md, status.csv, registry, supplement and other models
were left to the coordinator. LOG-ROW.md contains the proposed batch log row.

Validation used the bundled Python interpreter with PYTHONDONTWRITEBYTECODE=1
and the same existing read-only dependency copy as WM-POL-017 via PYTHONPATH:
`R:/02_PROJECTS/02_Meta_Models_Platforms/Ver.cy/current/archives/codex-sessions/enterprise-vercy-apple-google-openai-2026-09-21/work/pydeps`.
No dependency installation or repository-tool modification was needed.

Research timestamps are UTC on 2026-10-06; completion falls on 2026-10-07 in
Asia/Nicosia. No other model was started.
''',encoding='utf-8')
(HERE/'LOG-ROW.md').write_text('| 2026-10-07 | WM-KNW-019 local publication | complete | Sequence 307 Mathematical / Computational Model written to publications/wm-knw-019-mathematical-computational-model as a noncanonical reviewable draft. Codex source-grounded research, separate frozen no-tools self-audit, local adjudication and synthesis completed; validation valid, zero critical conflicts. 8 primary sources, 7 bundles, 14 layers, 14 findings, 42 questions, 14 artifacts and 7 proposed local functions. Claude and Grok skipped with zero attempts under the owner-authorized single-provider waiver. Formal model, revision, encoding, implementation and run identities remain separate; parameter fitting, verification and use-specific validation are qualified evidence assertions. Independent-review, source/version, specialist-profile and executable-conformance holds remain. Direct HTTP unattempted under owner-reported sandbox restriction; all statuses unmeasured and coordinator checker prepared. Shared bookkeeping deferred to the coordinator. |\n',encoding='utf-8')
print(json.dumps(dict(valid=True,critical_conflicts=0,counts=validation['counts'],publication=str(PACKAGE),holds=len(manifest['publication_holds']))))
