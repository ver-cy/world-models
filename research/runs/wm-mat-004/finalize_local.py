"""Verify and document only the authorized model run and local package."""
import csv
import hashlib
import json
import re
from datetime import datetime, timezone
from pathlib import Path
HERE=Path(__file__).resolve().parent
ROOT=HERE.parents[2]
PACKAGE=ROOT/'publications/wm-mat-004-material-batch-lot'
def read(p):
    return json.loads(p.read_text(encoding='utf-8'))
def digest(p):
    return hashlib.sha256(p.read_bytes()).hexdigest()
def write(p,v):
    p.write_text(json.dumps(v,ensure_ascii=True,indent=2)+'\n',encoding='utf-8')

# Generated presentation punctuation only; frozen evidence and synthesis stay intact.
page=PACKAGE/'index.html'
body=page.read_text(encoding='utf-8')
for old,new in [('\u00b7','-'),('\u2026','...'),('\u2190','&lt;-'),('\u2013','-'),('\u2014','-'),('\u2018',"'"),('\u2019',"'"),('\u201c','"'),('\u201d','"')]:
    body=body.replace(old,new)
page.write_text(body,encoding='utf-8')
agents=PACKAGE/'AGENTS.md'
body=agents.read_text(encoding='utf-8')
if '## Local package assurance' not in body:
    body+='\n## Local package assurance\n\nThis is a locally generated reviewable draft, not canonical. Codex is the sole\nactive provider. Claude and Grok were skipped under the owner-authorized waiver;\nthe separate local no-tools self-audit is not independent external review.\n\nIndependent review, source/version verification, sector applicability and\nexecutable conformance remain holds. Direct HTTP was not attempted under the\nowner-declared sandbox block; zero HTTP 200 responses were measured. The EPCIS\nURL/PDF revision discrepancy remains open. Full holds are in spec.yaml. Local\npackage generation does not establish remote availability.\n'
    agents.write_text(body,encoding='utf-8')

queue=HERE/'source-verification.csv'
with queue.open(encoding='utf-8',newline='') as f:
    reader=csv.DictReader(f); fields=reader.fieldnames; rows=list(reader)
for row in rows:
    row['notes']='Selected browser text reviewed by Codex; not independent review. Direct HTTP not attempted under owner-declared sandbox block. Coordinator checker pending; current version and applicability unresolved. '+('EPCIS URL 2.0.1 versus PDF Release 2.0 discrepancy remains.' if row['source_id']=='SRC-001' else 'See source-review.md for section limits.')
with queue.open('w',encoding='utf-8',newline='') as f:
    writer=csv.DictWriter(f,fieldnames=fields,lineterminator='\n'); writer.writeheader(); writer.writerows(rows)

result=read(HERE/'synthesis.result.json')
validation=read(HERE/'synthesis.validation.json')
adj=read(HERE/'adjudication.json')
manifest=read(PACKAGE/'publication.json')
spec=json.loads((PACKAGE/'spec.yaml').read_text(encoding='utf-8').split('\n',1)[1])
assert validation['valid'] and not adj['critical_conflicts']
assert manifest['model_id']==spec['model']['model_id']=='WM-MAT-004'
assert manifest['synthesis_sha256']==spec['publication']['synthesisSha256']==digest(HERE/'synthesis.result.json')
assert manifest['review_state']=='reviewable-draft' and not manifest['canonical_publishable']
assert spec['structure']==result['structure'] and spec['serviceLayers']==result['service_layers']
assert manifest['statistics']==validation['counts']==spec['statistics']
assert manifest['publication_holds']==spec['researchAdjudication']['publicationHolds']==adj['publication_holds']
assert manifest['providers']==['codex'] and set(manifest['waived_providers'])=={'claude','grok'}
freeze=read(HERE/'audit-freeze.json')
for name,expected in freeze['sha256'].items():
    assert digest(HERE/name)==expected, name
original=(ROOT/'research/runs/wm-pol-017/check_sources.py').read_text(encoding='utf-8')
assert (HERE/'check_sources.py').read_text(encoding='utf-8')==original.replace('WM-POL-017','WM-MAT-004')
for folder in (HERE,PACKAGE):
    for p in folder.iterdir():
        if p.is_file():
            text=p.read_text(encoding='utf-8')
            assert not re.search('[\u2010-\u2015\u2018-\u201f\u00ab\u00bb]',text),p
            assert text.isascii(),p
report=dict(model_id='WM-MAT-004',checked_at=datetime.now(timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ'),valid=True,critical_conflicts=0,counts=validation['counts'],synthesis_sha256=digest(HERE/'synthesis.result.json'),package_files={p.name:digest(p) for p in PACKAGE.iterdir() if p.is_file()},checks=['Repository research schema and semantic validation','Frozen evidence digests unchanged after no-tools audit','Local plan validates against repository adjudication PLAN_SCHEMA','Publication identity, counts, synthesis digest and projections match','Reviewable noncanonical state and all provider/source/profile/conformance holds visible','Run and package use ASCII punctuation','Source checker matches example except model ID'],http_attempted_count=0,http_200_count=0,http_limitation='Direct HTTP not attempted under owner-declared sandbox block; browser evidence reviewed separately',shared_state_updates=False,deployment_attempted=False,git_commands_run=False)
write(HERE/'local-package.validation.json',report)
(HERE/'HANDOFF.md').write_text('''# WM-MAT-004 local publication handoff

Exactly queue sequence 319 is complete through local publication generation.
Validation is valid with zero critical conflicts: 7 primary sources from 5
organizations, 6 bundles, 12 layers, 12 findings, 36 questions, 12 artifacts and
6 proposed local functions. Package version: 0.1.0-reviewable.

Package: publications/wm-mat-004-material-batch-lot/.
Review state: reviewable-draft, noncanonical. The package has spec.yaml,
publication.json, AGENTS.md and index.html. See local-package.validation.json.
Generated remote URLs are intended catalogue locations, not verified live URLs.

Claude and Grok were skipped under the owner override and existing waiver.
Codex authored source-grounded research, froze its evidence, and performed a
separate no-tools semantic self-audit. The repository adjudication helpers and
PLAN_SCHEMA validated the local plan; its external-provider CLI was not invoked.
Comparison, synthesis and research validation completed with repository tools.

Independent-review, source/version, sector-profile and executable-conformance
holds remain. The synthesis tool adds its standard waiver hold, giving five
manifest hold entries across those four categories. The EPCIS URL includes
2.0.1 but its retrieved PDF labels itself Release 2.0, June 2022.

Direct HTTP checks were NOT RUN under the owner-declared sandbox block: zero
attempts, zero measured HTTP 200 responses, no response hashes. Seven admitted
documents were accessible via browser text; selected evidence and limitations
are documented in source-review.md. Run check_sources.py outside the sandbox
and review its results; HTTP success alone does not close substantive holds.
The checker matches the example implementation with only the model ID changed.

The registry has no legacy alias or specification reference, and the inspected
relationship ledger has no model-specific row. The unreviewed card supplement
was reconciled as a lead and was not changed. New neighbor bindings remain
optional proposals rather than registry edits.

Only this run and publication folder were written. No shared checkpoint, status,
registry, supplement or site files were updated. No deployment, server access
or git command was attempted. The coordinator owns shared updates and commits.
LOG-ROW.md supplies the requested standalone row. Stop after this model.

Validation used the bundled Python interpreter and the existing read-only
jsonschema dependency copy at:
R:/02_PROJECTS/02_Meta_Models_Platforms/Ver.cy/current/archives/codex-sessions/enterprise-vercy-apple-google-openai-2026-09-21/work/pydeps
PYTHONDONTWRITEBYTECODE=1 prevented tool-import cache writes. No dependency was
installed and no repository tool was modified.
''',encoding='utf-8')
(HERE/'LOG-ROW.md').write_text('| 2026-10-07 | WM-MAT-004 local publication | complete | Sequence 319 Material Batch / Lot written to publications/wm-mat-004-material-batch-lot as a noncanonical reviewable draft. Codex source-grounded research and separate frozen no-tools self-audit completed; validation valid, zero critical conflicts. 7 sources, 6 bundles, 12 layers, 12 findings, 36 questions, 12 artifacts and 6 proposed local functions. Claude and Grok skipped under the owner-authorized waiver. Lot identity, quantity basis, packaging versus transformation, sample inference, scoped disposition and expiry/retest distinctions preserved. Direct HTTP not attempted under the owner-declared sandbox block: zero measured HTTP 200 responses; coordinator checker prepared. Independent-review, source/version, sector-profile and conformance holds remain, including the EPCIS URL/PDF revision discrepancy. Shared files unchanged; stopped after this model. |\n',encoding='utf-8')
print(json.dumps(dict(valid=True,critical_conflicts=0,counts=validation['counts'],package=str(PACKAGE),holds=len(adj['publication_holds']))))
