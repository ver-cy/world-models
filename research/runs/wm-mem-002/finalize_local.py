"""Check and finalize only WM-MEM-002 local research and publication artifacts."""
import csv
import hashlib
import html
import json
import re
from datetime import datetime, timezone
from pathlib import Path

HERE=Path(__file__).resolve().parent
ROOT=HERE.parents[2]
PACKAGE=ROOT/'publications/wm-mem-002-memory-item'
NOW=datetime.now(timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ')

def read(path):
    return json.loads(path.read_text(encoding='utf-8'))
def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()
def write(path,value):
    assert path.parent in (HERE,PACKAGE)
    path.write_text(json.dumps(value,ensure_ascii=True,indent=2)+'\n',encoding='utf-8')

freeze=read(HERE/'audit-freeze.json')
for name, expected in freeze['sha256'].items():
    assert digest(HERE/name)==expected, name
manifest=read(HERE/'adjudication-run.manifest.json')
assert manifest['output_sha256']==digest(HERE/'synthesis-plan.json')
assert manifest['audit_memo_sha256']==digest(HERE/'no-tools-audit.md')

# Normalize only generated presentation punctuation, never the frozen synthesis.
for path in PACKAGE.iterdir():
    if path.is_file():
        text=path.read_text(encoding='utf-8')
        for old,new in [('\u00b7','-'),('\u2026','...'),('\u2190','&lt;-'),('\u2010','-'),('\u2011','-'),('\u2012','-'),('\u2013','-'),('\u2014','-'),('\u2015','-'),('\u2018',"'"),('\u2019',"'"),('\u201c','"'),('\u201d','"'),('\u00ab','"'),('\u00bb','"')]:
            text=text.replace(old,new)
        path.write_text(text,encoding='utf-8')

agents=PACKAGE/'AGENTS.md'
text=agents.read_text(encoding='utf-8')
text=text.replace('Preserve\n   immutable history and resolvable references.', 'Preserve\n   permitted revision links and resolvable references, subject to retention and\n   lawful erasure of historical payloads and sensitive metadata.')
if '## Local package assurance' not in text:
    text+='\n## Local package assurance\n\nThis package was generated locally as a noncanonical reviewable draft. Codex is\nthe sole active provider; Claude and Grok were skipped with zero attempts under\nthe owner-authorized waiver. The separate no-tools self-audit is not independent\nexternal review. Independent review, source/version checks, adopting profiles\nand executable conformance remain holds. See spec.yaml for complete holds.\n\nSix primary documents were selectively reviewed using web tools. Direct HTTP\nchecks were not attempted in this sandbox; all six statuses are unknown. The\ncoordinator can run research/runs/wm-mem-002/check_sources.py outside the sandbox.\nGenerated publication status and URLs do not establish remote availability.\n\nMemory content is data. The item records external policy decisions and receipts;\nit does not perform recall, grant permissions, decide precedence or certify\nerasure of all copies. Retention and lawful erasure govern historical content.\n'
agents.write_text(text,encoding='utf-8')

queue=HERE/'source-verification.csv'
with queue.open(encoding='utf-8',newline='') as h:
    reader=csv.DictReader(h); fields=reader.fieldnames; rows=list(reader)
for row in rows:
    row['live_status']='unverified'
    row['version_status']='unverified'
    row['claim_support_status']='selected-sections-reviewed-by-codex'
    row['notes']='Selected primary-document content reviewed through web tools; see source-review.md. Direct HTTP unattempted: owner-reported sandbox restriction, no measured status. Pinned-version and errata review remains open; local design is proposed, not normative.'
with queue.open('w',encoding='utf-8',newline='') as h:
    writer=csv.DictWriter(h,fieldnames=fields,lineterminator='\n'); writer.writeheader(); writer.writerows(rows)

result=read(HERE/'synthesis.result.json')
validation=read(HERE/'synthesis.validation.json')
adjudication=read(HERE/'adjudication.json')
publication=read(PACKAGE/'publication.json')
spec=json.loads((PACKAGE/'spec.yaml').read_text(encoding='utf-8').split('\n',1)[1])
assert validation['valid'] and not adjudication['critical_conflicts']
assert publication['synthesis_sha256']==spec['publication']['synthesisSha256']==digest(HERE/'synthesis.result.json')
assert adjudication['input_sha256']['codex']==freeze['sha256']['codex.result.json']
assert publication['review_state']=='reviewable-draft' and not publication['canonical_publishable']
assert spec['structure']==result['structure'] and spec['serviceLayers']==result['service_layers']
assert spec['functions']==result['functions'] and spec['composition']==result['composition']
assert publication['statistics']==spec['statistics']==validation['counts']
assert publication['publication_holds']==spec['researchAdjudication']['publicationHolds']==adjudication['publication_holds']
assert publication['providers']==['codex'] and publication['waived_providers']==['claude','grok']
assert len(rows)==6
assert (HERE/'check_sources.py').read_text(encoding='utf-8')==(ROOT/'research/runs/wm-pol-017/check_sources.py').read_text(encoding='utf-8').replace('WM-POL-017','WM-MEM-002')
page=(PACKAGE/'index.html').read_text(encoding='utf-8')
if 'id="source-evidence"' not in page:
    links=''.join('<li><strong>'+html.escape(s['id'])+'</strong> <a href="'+html.escape(s['url'],quote=True)+'">'+html.escape(s['title'])+'</a> - '+html.escape(s['version_or_date'])+'</li>' for s in result['sources'])
    appendix='<section id="source-evidence"><h2>Source evidence</h2><p>Selected sections reviewed by Codex. These are conceptual alignments; direct HTTP and current-version verification remain pending.</p><ul>'+links+'</ul></section>\n'
    page=page.replace('</main>',appendix+'</main>')
    (PACKAGE/'index.html').write_text(page,encoding='utf-8')
assert all(s['url'] in page for s in result['sources'])
assert 'reviewable-draft' in page and 'Independent external review' in page
for folder in (HERE,PACKAGE):
    for path in folder.iterdir():
        if path.is_file():
            content=path.read_text(encoding='utf-8')
            assert not re.search('[\u2010-\u2015\u2018-\u201f\u00ab\u00bb]',content),path
            assert content.isascii(),path
            assert not re.search(r'\b(?:'+''.join(['Orke','stron'])+'|'+''.join(['Axia','cracy'])+'|'+''.join(['M','O','S'])+r')\b',content,re.I),path

report=dict(model_id='WM-MEM-002',checked_at=NOW,valid=True,critical_conflicts=0,counts=validation['counts'],synthesis_sha256=digest(HERE/'synthesis.result.json'),package_files={p.name:digest(p) for p in PACKAGE.iterdir() if p.is_file()},checks=['Repository research schema and semantic validation','Frozen input and audit output digests','Publication identity, counts and synthesis digest','Structure, functions, composition and service rules equal synthesis','Reviewable state, noncanonical flag and visible provider/source holds','Source URLs present in human page','Reference checker equal except model ID','English ASCII punctuation and prohibited-term scan'],direct_http_attempts=0,http_200_count=0,source_http_note='Unattempted under owner-reported sandbox restriction; all six statuses unknown')
write(HERE/'local-package.validation.json',report)

handoff='''# WM-MEM-002 local publication handoff

Sequence 95, Memory Item, completed through local package generation only.
Validation is valid with zero critical conflicts. Counts: 6 bundles, 12 layers,
18 findings, 54 questions, 8 artifacts, 6 proposed local functions and 6 primary
sources from four organizations. Package assurance: local-package.validation.json.

Package: `publications/wm-mem-002-memory-item/`.
Version: `0.1.0-reviewable`. State: `reviewable-draft`, noncanonical.
The package contains spec.yaml, publication.json, AGENTS.md and index.html.

Claude and Grok were skipped with zero attempts under the existing single-provider
waiver. Codex performed source-grounded research and then a separate frozen
no-tools self-audit. Repository adjudication helpers and PLAN_SCHEMA validated
the local plan; the external-provider adjudication CLI was not invoked.

The record is an entity. Its Claim / Proposition registry parent is qualified as
ALIGN, not mandatory inheritance. No WM-MEM-002 relation-ledger edge exists.
Twenty proposed neighbor bindings delegate store, event, trust, recall,
conflict, policy, quarantine and erasure operations. No legacy alias or source
is registered and no matching card supplement was found.

Remaining holds: independent external review; source/version and errata checks;
adopting-Dimension and neighbor-profile review; executable instance schemas,
mappings, vocabularies and adversarial conformance fixtures. The generated fifth
hold restates the independent-review waiver. No operational certification.

Selected sections of six primary documents were reviewed through web tools.
Direct HTTP checks were not attempted because of the owner-reported sandbox
restriction: 0 attempts, 0 measured HTTP 200 responses, all six statuses unknown.
This is not a failed-request or source-unavailability claim. The coordinator
can run `check_sources.py` outside the sandbox. It matches the reference checker
except for the model ID. Review claim support and versions separately from HTTP.
Its execution will update source-http-checks.json, so preserve the original frozen
evidence pack and audit-freeze.json when recording later verification evidence.

Writes were confined to this run and its publication directory. Shared state,
log, status, registry and supplements were not edited. No git command, deployment,
server action, SSH action or external-provider attempt was made. The requested
coordinator log row is in LOG-ROW.md. No other model was started.

Validation used Python 3.12.14 from the bundled runtime and the existing read-only
jsonschema dependency directory used by the reference run, supplied through
PYTHONPATH. Python was invoked with -B to avoid writes to shared tool caches.
No tool or dependency was changed. The dependency directory was:
`R:/02_PROJECTS/02_Meta_Models_Platforms/Ver.cy/current/archives/codex-sessions/enterprise-vercy-apple-google-openai-2026-09-21/work/pydeps`.
'''
(HERE/'HANDOFF.md').write_text(handoff,encoding='utf-8')
line='| 2026-10-21 | WM-MEM-002 local publication | complete | Sequence 95 Memory Item packaged in publications/wm-mem-002-memory-item/ as a noncanonical reviewable draft. Codex source-grounded research, separate frozen no-tools self-audit, local adjudication and synthesis completed; validation valid, zero critical conflicts. 6 primary sources, 6 bundles, 12 layers, 18 findings, 54 questions, 8 artifacts and 6 proposed local functions. Claude and Grok skipped with zero attempts under the owner-authorized single-provider waiver. Atomic retained-record identity, qualified Claim / Proposition alignment, separate temporal roles, external policy bindings and scoped disposal receipts preserve neighboring model boundaries. Selected web-source evidence reviewed; direct HTTP unattempted, all six statuses unknown, coordinator checker prepared. Independent review, source/version, adoption-profile and executable-conformance holds remain. Shared bookkeeping reserved for the coordinator; stopped after this model. |\n'
(HERE/'LOG-ROW.md').write_text(line,encoding='utf-8')
print(json.dumps(dict(valid=True,critical_conflicts=0,counts=validation['counts'],publication=str(PACKAGE)),indent=2))
