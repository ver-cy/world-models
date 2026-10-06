"""Verify the generated local package and write model-only handoff files."""
import csv
import hashlib
import json
import re
from datetime import datetime, timezone
from pathlib import Path

HERE=Path(__file__).resolve().parent
ROOT=HERE.parents[2]
PACKAGE=ROOT/'publications/wm-liv-011-genome-genomic-assembly'
NOW=datetime.now(timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ')
def read(path):
    return json.loads(path.read_text(encoding='utf-8'))
def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()
def write(path,data):
    path.write_text(json.dumps(data,ensure_ascii=True,indent=2)+'\n',encoding='utf-8')

# Normalize the repository renderer's display punctuation within this package.
page=PACKAGE/'index.html'
content=page.read_text(encoding='utf-8')
for old,new in [('\u00b7','-'),('\u2026','...'),('\u2190','&lt;-'),('\u2013','-'),('\u2014','-'),('\u2018',"'"),('\u2019',"'"),('\u201c','"'),('\u201d','"')]:
    content=content.replace(old,new)
page.write_text(content,encoding='utf-8')
agents=PACKAGE/'AGENTS.md'
content=agents.read_text(encoding='utf-8')
content+='\n## Local package assurance\n\nThis is a locally generated noncanonical reviewable draft. Codex is the sole\nactive provider. Claude and Grok were skipped with zero attempts under the\nowner-authorized waiver. The separate no-tools Codex self-audit is not an\nindependent second-provider review.\n\nIndependent review, source/version verification, scientific and policy adoption\nprofiles, and executable instance conformance remain holds. Direct HTTP was not\nattempted under the owner-reported sandbox restriction; statuses are unmeasured.\nThe ENA AGP acceptance discrepancy is unresolved. Read the complete holds in\nspec.yaml. Package generation does not establish remote availability.\n'
agents.write_text(content,encoding='utf-8')

queue=HERE/'source-verification.csv'
with queue.open(encoding='utf-8',newline='') as handle:
    reader=csv.DictReader(handle); fields=reader.fieldnames; rows=list(reader)
for row in rows:
    row['notes']='Selected primary-document browser reading completed by Codex; not independently verified. Direct HTTP not attempted; status unmeasured. Document/version pin and substantive review remain open. See source-review.md.'
    if row['source_id']=='SRC-003':
        row['notes']+=' Current AGP acceptance discrepancy unresolved; no operational submission claim admitted.'
with queue.open('w',encoding='utf-8',newline='') as handle:
    writer=csv.DictWriter(handle,fieldnames=fields,lineterminator='\n'); writer.writeheader(); writer.writerows(rows)

result=read(HERE/'synthesis.result.json')
validation=read(HERE/'synthesis.validation.json')
adjudication=read(HERE/'adjudication.json')
manifest=read(PACKAGE/'publication.json')
spec=json.loads((PACKAGE/'spec.yaml').read_text(encoding='utf-8').split('\n',1)[1])
synthesis_hash=digest(HERE/'synthesis.result.json')
assert validation['valid'] and not adjudication['critical_conflicts']
assert manifest['model_id']==spec['metaModel']['id']=='WM-LIV-011'
assert manifest['synthesis_sha256']==spec['publication']['synthesisSha256']==synthesis_hash
assert manifest['review_state']=='reviewable-draft' and not manifest['canonical_publishable']
assert manifest['providers']==['codex'] and set(manifest['waived_providers'])=={'claude','grok'}
assert spec['structure']==result['structure'] and spec['serviceLayers']==result['service_layers']
assert spec['functions']==result['functions'] and spec['composition']==result['composition']
assert manifest['statistics']==validation['counts']
assert manifest['publication_holds']==spec['researchAdjudication']['publicationHolds']
assert all(hold in page.read_text(encoding='utf-8') for hold in manifest['publication_holds'])
freeze=read(HERE/'audit-freeze.json')
for name,expected in freeze['sha256'].items():
    assert digest(HERE/name)==expected, name
audit=read(HERE/'adjudication-run.manifest.json')
assert audit['output_sha256']==digest(HERE/'synthesis-plan.json')
assert audit['audit_memo_sha256']==digest(HERE/'no-tools-audit.md')
assert (HERE/'check_sources.py').read_text(encoding='utf-8')==(ROOT/'research/runs/wm-pol-017/check_sources.py').read_text(encoding='utf-8').replace('WM-POL-017','WM-LIV-011')
for path in PACKAGE.iterdir():
    text=path.read_text(encoding='utf-8')
    assert text.isascii(), path
    assert not re.search('[\u2010-\u2015\u2018-\u201f\u00ab\u00bb]',text), path
for path in HERE.iterdir():
    if path.suffix in ('.json','.md','.csv','.py'):
        assert not re.search('[\u2010-\u2015\u2018-\u201f\u00ab\u00bb]',path.read_text(encoding='utf-8')),path
write(HERE/'local-package.validation.json',dict(model_id='WM-LIV-011',checked_at=NOW,valid=True,critical_conflicts=0,counts=validation['counts'],synthesis_sha256=synthesis_hash,package_files={p.name:digest(p) for p in PACKAGE.iterdir()},checks=['Repository schema and semantic validation','Frozen evidence and local audit hashes','Model identity, counts, provider waiver and review state','Synthesis structure, service rules, functions and composition projection','Complete holds visible in specification, manifest and page','Generated package ASCII and allowed punctuation','Coordinator source checker matches prior implementation except model ID'],http_200_count=None,http_limitation='Not attempted under owner-reported sandbox restriction; no status measured.'))

log='| 2026-10-07 | WM-LIV-011 local publication | complete | Sequence 308 Genome / Genomic Assembly written to publications/wm-liv-011-genome-genomic-assembly as a noncanonical reviewable draft. Codex source-grounded research, separate frozen no-tools self-audit, local adjudication and synthesis completed; validation valid, zero critical conflicts. 8 sources, 6 bundles, 12 layers, 12 findings, 36 questions, 12 artifacts and 6 proposed local functions. Claude and Grok skipped with zero attempts under the owner-authorized single-provider waiver. Versioned release identity, sequence membership, coordinate conventions, method-qualified quality and scoped authority preserve external organism, sample, sequence and feature masters. Independent-review, source/version, adoption-profile and executable-conformance holds remain. Direct HTTP unattempted under the owner-reported sandbox block; statuses unmeasured and coordinator checker prepared. ENA AGP acceptance remains unresolved. Shared bookkeeping is deferred to the coordinator. |\n'
(HERE/'LOG-ROW.md').write_text(log,encoding='utf-8')
(HERE/'HANDOFF.md').write_text('''# WM-LIV-011 local publication handoff

Sequence 308 only is complete through local package generation. Owner-local
date: 2026-10-07; research and generation timestamps use 2026-10-06 UTC.

Validation is valid with zero critical conflicts: 8 primary sources, 6 bundles,
12 layers, 12 findings, 36 questions, 12 artifacts and 6 proposed local functions.
Package: publications/wm-liv-011-genome-genomic-assembly/.
Review state: reviewable-draft, noncanonical. The package includes spec.yaml,
publication.json, AGENTS.md and index.html. See local-package.validation.json.

Claude and Grok were skipped with zero attempts under the existing waiver.
Codex performed source-grounded research and a separate frozen no-tools local
self-audit. The audit used the repository adjudication schema and helpers;
the external-provider CLI was not invoked. No independent review is claimed.

The registry has no legacy alias or specification and no relation-ledger rows.
Its organism parent is reconciled as a candidate source reference, not entity
inheritance. The unreviewed supplement was read and qualified, not edited.
Assembly properties are applicable, and coordinate mapping remains external
evidence rather than an implemented conversion operation.

Holds: independent review; source and version verification; scientific and
policy adoption profiles; executable instance schemas and conformance. Advanced
graph, metagenomic and phasing profiles remain deferred. ENA documentation and a
search lead disagree about current AGP submission acceptance; this draft makes
no operational archive-acceptance claim.

Direct HTTP was not attempted under the owner-reported sandbox block. HTTP
statuses and the HTTP 200 count are unmeasured, not observed failures. The
coordinator can run check_sources.py outside the sandbox. It is identical to
the WM-POL-017 checker except for the model ID. A successful response does not
close substantive source or version holds. source-review.md records browser
evidence; source-verification.csv preserves open checks. Frozen audit hashes
refer to the pre-coordinator HTTP placeholder, so preserve that historical
snapshot in audit-evidence-pack.json if the checker overwrites the report.

Only this run and its publication folder were written. No shared checkpoint,
status, registry, supplement, site or server files were changed. No git command,
external provider pass or deployment was run. LOG-ROW.md is ready for coordinator
integration; the published lifecycle field denotes local package generation.

Validation used the bundled Python interpreter and the existing read-only
dependency copy supplied through PYTHONPATH:
R:/02_PROJECTS/02_Meta_Models_Platforms/Ver.cy/current/archives/codex-sessions/enterprise-vercy-apple-google-openai-2026-09-21/work/pydeps
PYTHONDONTWRITEBYTECODE=1 prevented imported tools from writing shared caches.
No repository tool was modified and no dependency was installed.
''',encoding='utf-8')
print(json.dumps(dict(valid=True,critical_conflicts=0,counts=validation['counts'],package=str(PACKAGE))))
