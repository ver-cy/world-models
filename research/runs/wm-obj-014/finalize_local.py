"""Verify the local package and write handoff only in this model's two folders."""
import csv
import hashlib
import json
import re
import sys
from datetime import datetime, timezone
from pathlib import Path

HERE=Path(__file__).resolve().parent
ROOT=HERE.parents[2]
PACKAGE=ROOT/'publications/wm-obj-014-furniture-fixture'
sys.path.insert(0,str(ROOT/'tools'))
from validate_model_research import validate

def read(path):
    return json.loads(path.read_text(encoding='utf-8'))
def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()
def write(path,value):
    path.write_text(json.dumps(value,ensure_ascii=True,indent=2)+'\n',encoding='utf-8')

# Normalize generated display punctuation without modifying the frozen synthesis.
page=PACKAGE/'index.html'
content=page.read_text(encoding='utf-8')
for old,new in [('\u00b7','-'),('\u2026','...'),('\u2190','&lt;-'),('\u2013','-'),('\u2014','-'),('\u2018',"'"),('\u2019',"'"),('\u201c','"'),('\u201d','"')]:
    content=content.replace(old,new)
page.write_text(content,encoding='utf-8')
agents=PACKAGE/'AGENTS.md'
content=agents.read_text(encoding='utf-8')
if '## Local package assurance' not in content:
    content+='\n## Local package assurance\n\nThis is a local, noncanonical reviewable draft. Codex is the sole active\nprovider. Claude and Grok were skipped under the owner-authorized waiver. The\nseparate local no-tools self-audit is not independent external review.\n\nIndependent review, source/version verification, qualified applicability and\nexecutable conformance remain holds. Direct HTTP was not attempted under the\nowner-reported sandbox block; no HTTP status was measured. Selected content\nfrom all eight admitted sources was available through the web tool. See\n`spec.yaml` for full publication holds. Local package generation does not\nestablish remote availability.\n'
    agents.write_text(content,encoding='utf-8')
queue=HERE/'source-verification.csv'
with queue.open(encoding='utf-8',newline='') as f:
    reader=csv.DictReader(f);fields=reader.fieldnames;rows=list(reader)
for row in rows:
    row['notes']='Selected content reviewed by Codex through web tool; not independently verified. Direct HTTP not attempted under owner-reported sandbox block; no status measured. See source-review.md. Coordinator must verify URL, pinned version and applicability.'
with queue.open('w',encoding='utf-8',newline='') as f:
    writer=csv.DictWriter(f,fieldnames=fields,lineterminator='\n');writer.writeheader();writer.writerows(rows)

result=read(HERE/'synthesis.result.json')
validation=validate(result,'WM-OBJ-014')
recorded=read(HERE/'synthesis.validation.json')
adj=read(HERE/'adjudication.json')
manifest=read(PACKAGE/'publication.json')
spec=json.loads((PACKAGE/'spec.yaml').read_text(encoding='utf-8').split('\n',1)[1])
assert validation==recorded and validation['valid'] and not adj['critical_conflicts']
assert manifest['model_id']==spec['metaModel']['id']=='WM-OBJ-014'
assert manifest['synthesis_sha256']==spec['publication']['synthesisSha256']==digest(HERE/'synthesis.result.json')
assert manifest['review_state']=='reviewable-draft' and not manifest['canonical_publishable']
assert manifest['providers']==['codex'] and set(manifest['waived_providers'])=={'claude','grok'}
assert spec['structure']==result['structure'] and spec['serviceLayers']==result['service_layers']
assert spec['functions']==result['functions'] and spec['composition']==result['composition']
assert manifest['statistics']==validation['counts']
assert all(h in spec['researchAdjudication']['publicationHolds'] for h in manifest['publication_holds'])
assert all(h in (PACKAGE/'index.html').read_text(encoding='utf-8') for h in manifest['publication_holds'])
freeze=read(HERE/'audit-freeze.json')
assert all(digest(HERE/name)==sha for name,sha in freeze['sha256'].items())
audit=read(HERE/'adjudication-run.manifest.json')
assert audit['output_sha256']==digest(HERE/'synthesis-plan.json') and not audit['independent_external_review']
assert (HERE/'check_sources.py').read_text(encoding='utf-8')==(ROOT/'research/runs/wm-pol-017/check_sources.py').read_text(encoding='utf-8').replace('WM-POL-017','WM-OBJ-014')
for file in PACKAGE.iterdir():
    assert file.is_file(),file
    content=file.read_text(encoding='utf-8')
    assert content.isascii() and not re.search('[\u2010-\u2015\u2018-\u201f\u00ab\u00bb]',content),file

report=dict(model_id='WM-OBJ-014',sequence=337,checked_at=datetime.now(timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ'),valid=True,critical_conflicts=0,counts=validation['counts'],synthesis_sha256=digest(HERE/'synthesis.result.json'),package_files={p.name:digest(p) for p in PACKAGE.iterdir()},checks=['Research schema and semantic gate','Frozen audit evidence and validated plan binding','Publication identity, counts and synthesis digest','Structure, services, functions and composition projection equality','Visible waiver and holds; noncanonical reviewable state','ASCII package punctuation','Coordinator checker matches exemplar except model ID'],http_status_measured=False,http_200_count=0,http_limitation='Direct HTTP not attempted under owner-reported sandbox restriction; selected web-tool content reviewed separately.')
write(HERE/'local-package.validation.json',report)
(HERE/'HANDOFF.md').write_text('''# WM-OBJ-014 local publication handoff

Exactly model WM-OBJ-014, Furniture / Fixture, queue sequence 337 is complete
through local package generation. Validation is valid with zero critical
conflicts: 8 sources, 6 bundles, 12 layers, 12 findings, 48 questions, 12
artifacts and 6 proposed local functions. See local-package.validation.json.

Package: publications/wm-obj-014-furniture-fixture/ with spec.yaml,
publication.json, AGENTS.md and index.html. Review state is reviewable-draft,
noncanonical. No remote availability was tested or claimed.

Claude and Grok were skipped with zero attempts under the existing waiver.
Codex performed source-grounded research, a separate frozen no-tools self-audit,
local PLAN_SCHEMA adjudication, deterministic synthesis and validation. The
Claude-launching adjudication CLI was not invoked; its helpers and schema were
used locally. Source review and the supplement reconciliation are documented.
The registry has no legacy alias, existing specification or incident relation
rows. Its subtype-profile and uncertain product-type suggestion were reconciled
as an occurrence entity profile with proposed, unpinned generic-item and type
bindings. The supplement and shared registry were not edited.

Holds: independent external review, source/version verification, qualified
applicability review and executable conformance. Five hold strings represent
these four categories because synthesis adds its standard waiver reminder.
All eight admitted URLs provided selected readable web-tool content. Direct
HTTP was not attempted under the owner-reported sandbox restriction, so no
HTTP status was measured. check_sources.py is the example checker with only
the model ID changed; the coordinator can run it outside the sandbox. This
will overwrite source-http-checks.json; preserve the frozen original report
in the audit pack and record the later check as post-audit evidence. HTTP 200
does not by itself close source/version or applicability holds.

Only this model run and its publication folder were written. No Git commands,
server access, deployment or shared checkpoint updates were performed.
LOG-ROW.md is ready for the coordinator to integrate. No other model was started.
Branch was read from .git/HEAD without running Git; it named
feat/mega-model-registry. A clean-tree check was intentionally not attempted
because parallel work is expected and the owner prohibited Git commands.

Validation used the bundled Python interpreter with PYTHONDONTWRITEBYTECODE=1
and the existing read-only dependency copy via PYTHONPATH:
R:/02_PROJECTS/02_Meta_Models_Platforms/Ver.cy/current/archives/codex-sessions/enterprise-vercy-apple-google-openai-2026-09-21/work/pydeps
No dependency was installed and no repository tool was modified. UTC evidence
timestamps fall on 2026-10-06; the local research date is 2026-10-07 in Nicosia.
''',encoding='utf-8')
(HERE/'LOG-ROW.md').write_text('| 2026-10-07 | WM-OBJ-014 local publication | complete | Sequence 337 Furniture / Fixture written to publications/wm-obj-014-furniture-fixture as a noncanonical reviewable draft. Codex source-grounded research, separate frozen no-tools self-audit, local adjudication and synthesis completed; validation valid, zero critical conflicts. 8 sources, 6 bundles, 12 layers, 12 findings, 48 questions, 12 artifacts and 6 proposed local functions. Claude and Grok skipped with zero attempts under the owner-authorized single-provider waiver. Occurrence/type boundary, modular parts, qualified geometry, attachment, scoped safety evidence and bounded recall matches preserve external masters. Independent-review, source/version, applicability-profile and executable-conformance holds remain. Direct HTTP not attempted under owner-reported sandbox restriction; no status measured, coordinator checker supplied. Shared bookkeeping deferred to the coordinator. |\n',encoding='utf-8')
for file in HERE.iterdir():
    if file.is_file():
        content=file.read_text(encoding='utf-8')
        assert content.isascii() and not re.search('[\u2010-\u2015\u2018-\u201f\u00ab\u00bb]',content),file
print(json.dumps({'valid':True,'critical_conflicts':0,'counts':validation['counts'],'package':str(PACKAGE),'holds':len(manifest['publication_holds'])}))
