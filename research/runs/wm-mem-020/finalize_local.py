"""Verify and finish only this run and its local publication package."""
import hashlib
import html
import json
import re
import sys
from datetime import datetime, timezone
from pathlib import Path
HERE=Path(__file__).resolve().parent
ROOT=HERE.parents[2]
PACKAGE=ROOT/"publications/wm-mem-020-memory-quarantine-and-redaction"
sys.path.insert(0,str(ROOT/"tools"))
from validate_model_research import validate
def read(p): return json.loads(p.read_text(encoding="utf-8"))
def digest(p): return hashlib.sha256(p.read_bytes()).hexdigest()
def write(n,v): (HERE/n).write_text(json.dumps(v,ensure_ascii=True,indent=2)+"\n",encoding="utf-8")
result=read(HERE/"synthesis.result.json")
validation=validate(result,"WM-MEM-020")
adjudication=read(HERE/"adjudication.json")
assert validation["valid"] and not adjudication["critical_conflicts"]
manifest=read(PACKAGE/"publication.json")
spec=json.loads((PACKAGE/"spec.yaml").read_text(encoding="utf-8").split("\n",1)[1])
assert manifest["synthesis_sha256"]==spec["publication"]["synthesisSha256"]==digest(HERE/"synthesis.result.json")
assert manifest["review_state"]=="reviewable-draft" and not manifest["canonical_publishable"]
assert manifest["providers"]==["codex"] and manifest["waived_providers"]==["claude","grok"]
assert manifest["statistics"]==validation["counts"]
for old,new in [("model","model"),("sources","sources"),("structure","structure"),("functions","functions"),("composition","composition"),("service_layers","serviceLayers"),("coverage","coverage")]:
    assert result[old]==spec[new],old
assert manifest["publication_holds"]==spec["researchAdjudication"]["publicationHolds"]==adjudication["publication_holds"]
page=PACKAGE/"index.html"
content=page.read_text(encoding="utf-8")
for old,new in [("\u00b7","-"),("\u2026","..."),("\u2190","&lt;-"),("\u2013","-"),("\u2014","-"),("\u2018","'"),("\u2019","'"),("\u201c",'"'),("\u201d",'"')]:
    content=content.replace(old,new)
page.write_text(content,encoding="utf-8")
assert all(h in html.unescape(content) for h in manifest["publication_holds"])
agents=PACKAGE/"AGENTS.md"
content=agents.read_text(encoding="utf-8")
content=content.replace("Preserve\n   immutable history and resolvable references.","Preserve\n   policy-permitted history and resolvable references under the case retention rules.")
if "## Local package assurance" not in content:
    content+="\n## Local package assurance\n\nThis is a locally generated, noncanonical reviewable draft. Generation does not establish remote availability. The sole provider is Codex; Claude and Grok were skipped with zero attempts. The separate local no-tools audit is not independent review.\n\nCase history, selectors, hashes, mappings and evidence references remain subject to minimization and lawful retention. History preservation never requires indefinite raw payload storage. A case assertion or approved disposition does not execute a restriction, write, redaction or deletion.\n\nOpen holds:\n\n"+"\n".join("- "+h for h in manifest["publication_holds"])+"\n"
agents.write_text(content,encoding="utf-8")
for p in PACKAGE.iterdir():
    text=p.read_text(encoding="utf-8")
    assert text.isascii(),p
    assert not re.search("[\u2010-\u2015\u2018-\u201f\u00ab\u00bb]",text),p
for n,expected in read(HERE/"audit-freeze.json")["sha256"].items():
    assert digest(HERE/n)==expected,n
original=(ROOT/"research/runs/wm-pol-017/check_sources.py").read_text(encoding="utf-8")
assert (HERE/"check_sources.py").read_text(encoding="utf-8")==original.replace("WM-POL-017","WM-MEM-020")
report=dict(model_id="WM-MEM-020",sequence=214,checked_at=datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),valid=True,critical_conflicts=0,counts=validation["counts"],review_state="reviewable-draft",synthesis_sha256=digest(HERE/"synthesis.result.json"),package_files={p.name:digest(p) for p in PACKAGE.iterdir()},checks=["Repository schema and semantic gate", "Frozen audit evidence unchanged", "Publication identity, provider state, counts and synthesis digest", "Every substantive projection equals synthesis", "Holds visible in manifest, specification, bootstrap and human card", "ASCII punctuation", "Coordinator source checker matches completed example except model ID"],direct_http_attempts=0,http_200_count=0,http_status_note="Unmeasured; checker prepared for coordinator outside sandbox")
write("local-package.validation.json",report)
(HERE/"HANDOFF.md").write_text("""# WM-MEM-020 local publication handoff

Exactly sequence 214 is complete through local package generation. Validation is valid with zero critical conflicts: 7 sources, 6 bundles, 12 layers, 12 findings, 36 questions, 12 artifacts and 6 proposed local functions.

Package: `publications/wm-mem-020-memory-quarantine-and-redaction/` with `spec.yaml`, `publication.json`, `AGENTS.md` and `index.html`. Research state is reviewable-draft and noncanonical. See local-package.validation.json.

The entity is a persistent quarantine review case. Candidate memory and derivative identities, target revision, policy, restricted review, approval and external acknowledgements remain distinct. The Memory Item registry parent is a qualified alignment. There is no registered legacy alias or specification and no matching supplement. No relationship-ledger rows were returned; sibling bindings are explicit candidates.

Claude and Grok were skipped with zero attempts under the owner override and existing provider waiver. Codex performed source-grounded research and then a separate frozen no-tools semantic self-audit. The repository adjudication helpers and plan schema were used locally; the external-provider CLI was not invoked. No second-provider review is claimed.

Holds remain for independent review; source/current-version reconciliation and immutable pins; adopting privacy, retention and authority profiles; and executable instance schemas, mappings, receipt bindings and conformance fixtures. The synthesizer also repeats the independent-review hold, giving five hold entries in four categories.

Seven sources supplied selected official passages through the web service. Direct HTTP checks were not attempted under the owner-reported sandbox restriction: zero attempts, zero measured HTTP 200, all statuses unmeasured. This does not claim source failure or complete source verification. The coordinator can run check_sources.py outside the sandbox; it matches the completed example except for this model ID. HTTP success alone does not close content or version holds. source-review.md and source-verification.csv record the remaining work.

Validation used the bundled Python interpreter with -B to prevent shared bytecode writes, and the same read-only jsonschema dependency copy as the completed example:
`R:/02_PROJECTS/02_Meta_Models_Platforms/Ver.cy/current/archives/codex-sessions/enterprise-vercy-apple-google-openai-2026-09-21/work/pydeps` via PYTHONPATH. No dependency was installed and no repository tool was changed.

Only this research run and publication folder were written. Shared state, log, status, registry and supplements were left to the coordinator. LOG-ROW.md supplies one proposed Markdown row. No git command, deployment, server access or next-model work was performed. Local manifest status published is the repository tool's package lifecycle, not a claim of remote deployment.
""",encoding="utf-8")
(HERE/"LOG-ROW.md").write_text("| 2026-10-21 | WM-MEM-020 local publication | complete | Sequence 214 Memory Quarantine and Redaction packaged in publications/wm-mem-020-memory-quarantine-and-redaction/ as a noncanonical reviewable draft. Validation valid, zero critical conflicts. 7 sources, 6 bundles, 12 layers, 12 findings, 36 questions, 12 artifacts and 6 proposed local functions. Codex source-grounded research, separate frozen no-tools self-audit, local adjudication and synthesis completed. Claude and Grok skipped with zero attempts under the owner-authorized single-provider waiver. Persistent case identity, restricted review, representation-bound selectors, derivative lineage, scoped approval and external receipts preserve master ownership and uncertain outcomes. Direct HTTP unattempted under the owner-reported sandbox restriction; statuses unmeasured, coordinator checker prepared. Independent-review, source/version, adoption-profile and executable-conformance holds remain. Shared bookkeeping reserved for the coordinator; stopped after this model. |\n",encoding="utf-8")
print(json.dumps(report,indent=2))
