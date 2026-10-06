"""Serialize the completed local no-tools audit and validate its frozen inputs."""
import hashlib
import json
import sys
from datetime import datetime, timezone
from pathlib import Path

HERE=Path(__file__).resolve().parent
ROOT=HERE.parents[2]
sys.path.insert(0,str(ROOT/"tools"))
from adjudicate_model_research import PLAN_SCHEMA
from jsonschema import Draft202012Validator

def read(name):
    return json.loads((HERE/name).read_text(encoding="utf-8"))
def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()
def write(name,value):
    (HERE/name).write_text(json.dumps(value,ensure_ascii=True,indent=2)+"\n",encoding="utf-8")

freeze=read("audit-freeze.json")
for name,expected in freeze["sha256"].items():
    assert digest(HERE/name)==expected, f"Frozen evidence changed: {name}"
assert digest(ROOT/"tools/adjudicate_model_research.py")==freeze["adjudication_tool_sha256"]
decisions=[
    ("Persistent legal-right boundary","accepted","An entity can retain identity while title, extent and reported status change. The record explicitly distinguishes asserted legal existence from local record existence; it is neither the work nor a portfolio. Registry standalone-mm does not dictate the research subject kind."),
    ("Registered and unregistered origins","accepted with profile limits","No required registration artifact or single universal origin sequence remains. Identity and origin questions preserve unknown and not-applicable states. The legacy mandatory application and constitutive registration links are rejected."),
    ("Territorial grouping and partial interests","qualified","Regional scope can belong to one profiled right, while separate territorial rights and separable interests retain typed links and evidence for identity decisions. No global application or family number becomes a worldwide right."),
    ("Extent and classifications","accepted","Claims, descriptions and representations remain operative evidence references. Classes are explicitly indexing aids. Questions seek the applicable limitation and use context instead of treating a code or ownership match as permission."),
    ("Subject and material ownership","accepted","Separately mastered subject and version references avoid importing work, software or copy lifecycle. Overlapping interests are linked rather than collapsed. Physical properties belong to the subject, not to the abstract legal right."),
    ("Joint and disputed title","accepted","Party roles, recorded holder, asserted holder, partial scope and instruction authority remain distinct. Mandatory holder assertions can explicitly carry unknown or contested states; they do not force invention of a known owner."),
    ("Licensing, assignments and moral interests","bounded","Instrument references preserve different asserted legal effects without executing contracts. The SPDX binding identifies text only. Detailed moral-right transfer limits and termination calculations remain visible profile gaps, not universal rules."),
    ("Continuity and retrospective effects","accepted","Origin and continuity questions separate legal effect from observation time, allow partial effects and retain prior assertions. A missed reminder, local deletion or nominal expiry does not automatically determine legal cessation or public-domain status."),
    ("Register observations and disputes","accepted","Evidence is attributed and currency-qualified; negative searches and unavailable sources remain inconclusive. Allegations, challenges, decisions and finality are separated, and court or office processes remain external."),
    ("Confidential-information profile","limited","The model asks for restricted evidence of secrecy conditions and does not supply a complete trade-secret regime. It must not be read as establishing the same exclusivity or registration lifecycle as a patent. Broader legal-profile review remains a hold."),
    ("Local operations and authority","accepted as proposed only","Every function is expressly unimplemented, role- and revision-gated, and capable of refusal. Effects are limited to local evidence, review or projection records; no grant, renewal, transfer, payment, enforcement or remote publication is authorized by these functions."),
    ("Record privacy and continuity","accepted with external policy dependency","The service layers reconcile evidence history with retention, lawful payload disposal and minimal tombstones. They do not impose indefinite retention or vest every disclosure decision in the right holder. Execution remains with designated external systems."),
    ("Composition and external alignments","qualified","The frozen relation ledger is empty. Proposed optional neighbor bindings retain master ownership and require version pins at adoption. ST.96, SPDX and PROV-O are conceptual alignments, so the legacy conformance assertion and wildcard imports are not admitted."),
    ("Evidence assurance and publication state","held","The 12 admitted sources provide selected browser evidence from six named organizations, not complete current-law verification. No direct HTTP request was attempted and no HTTP status was measured. The separate local self-audit is not independent provider review; source, review, profile and implementation holds prevent canonical promotion."),
]
holds=[
    "Independent external review is absent. Claude and Grok were skipped with zero attempts under the explicit owner override and existing single-provider waiver. The separate local Codex no-tools self-audit is not independent second-provider review.",
    "Source and version verification remains incomplete. Twelve official pages provided selected browser evidence, but direct HTTP checks were not attempted under the owner-reported sandbox block and no HTTP status was measured. The coordinator must run check_sources.py and review current versions, content and claim support; HTTP 200 alone does not close this hold.",
    "Qualified jurisdiction and right-type profile review is required before operational use. Current law, territorial effects, title, authority, moral and related rights, exceptions, term, maintenance, remedies, confidentiality and data-retention rules are not universally determined by this draft.",
    "Executable nested instance schemas, pinned neighbor bindings, tested exchange mappings, legal calendars and adversarial conformance fixtures remain incomplete. All six functions are proposed local record operations, not implemented legal or enforcement services.",
]
plan={"base_provider":"codex","confidence":"medium","coverage_claim":"Source-grounded proposed context for one evidence-qualified intellectual property right, with selected international guidance, US examples and European patent provisions. The separate frozen no-tools local self-audit found no critical conflict. Independent review, source/version verification, qualified legal profiles and executable conformance remain holds; this is a noncanonical reviewable draft.","boundary_decision":{"entry_kind":"entity","status":"accepted","rationale":decisions[0][2]},"add_findings":[],"add_functions":[],"merge_service_layers":True,"decisions":[dict(concept=c,disposition=d,rationale=r) for c,d,r in decisions],"critical_conflicts":[],"publication_holds":holds,"deferred_research":["Verify admitted source responses and legal consolidation versions outside the sandbox, then review each claim against adopting law.","Develop jurisdiction and right-type profiles, especially detailed moral and related rights, geographical indications, plant varieties, collective regimes, priority, exhaustion and compulsory licensing.","Implement nested instance schemas and pinned neighbor mappings; test unregistered rights, disputed partial title, territorial divergence, retroactive changes, stale records and confidential evidence without irreversible side effects.","Restore independent external review before canonical or publishable-draft promotion."]}
Draft202012Validator(PLAN_SCHEMA).validate(plan)
write("synthesis-plan.json",plan)
memo=f"""# Separate local no-tools adversarial audit

- Model: WM-KNW-003, sequence 252
- Auditor: Codex local self-audit, not an independent external provider
- Frozen result SHA-256: {freeze['sha256']['codex.result.json']}
- Frozen evidence-pack SHA-256: {freeze['sha256']['audit-evidence-pack.json']}
- Mode: separate semantic assessment after freeze, with no browsing, commands,
  file reads or other tools during assessment and no new factual sources
- Outcome: accepted as a noncanonical reviewable draft; zero critical conflicts

The assessment covered all 12 findings and 48 questions, six functions, 14
composition links, eight service sections and the declared omissions. The
serialization step follows the assessment and validates the plan against the
repository adjudication schema; it is not an external provider pass.

The strongest boundary challenge is whether an asserted right record is a
legal right or merely a claim about one. The scope expressly separates local
record creation from legal existence and carries evidence states. Continuity
across holders and observations supports entity as the research subject kind.
The subject, document, application, contract and case remain separate masters.

The main legacy errors have been resolved: registration is not universal,
application links are not one-to-one, classes are not the whole scope, and
register custody is not title or universal disclosure authority. A territorial
group does not become a worldwide right. Joint and partial ownership and
unknown holders can be expressed without inventing ownership facts.

The questions preserve use-specific limitations, uncertainty, moral-interest
gaps and external legal review. An SPDX label proves neither an actual grant
nor the grantor's authority. Rights over the subject and a physical copy remain
distinct. No date calculator or automatic public-domain determination is
present. Retroactive and partial changes preserve old observation history.

Trade-secret evidence must remain confidential and profile-dependent. This
limited profile cannot establish patent-like exclusivity or a universal right
to prevent every use. The source-backed questions and explicit legal-profile
hold are sufficient for a reviewable context model, not operational advice.

All proposed functions operate on local records only, with authority, revision
preconditions and refusal outcomes. Record access differs from IP permission.
Retention can require protected payload erasure and minimal lawful continuity;
the model does not mandate perpetual sensitive-data retention.

Schema validity does not close missing nested schemas, profile completeness,
mapping tests or neighbor version pins. Selected browser text cannot certify
current law or direct HTTP status. No direct source requests were attempted.
Twelve sources from six organizations are a primary evidence base, not twelve
verified-current legal regimes. No source or fact was added during this audit.

The plan records 14 dispositions and four distinct categories of publication
hold. Independent review must remain absent rather than being inferred from
this separate local phase or the unreviewed supplement's author metadata.
"""
(HERE/"no-tools-audit.md").write_text(memo,encoding="utf-8")
write("adjudication-run.manifest.json",{"contract_version":"1.0.0","model_id":"WM-KNW-003","provider":"codex","provider_model":"local Codex self-audit","provider_mode":"single-provider-waiver","active_providers":["codex"],"waived_providers":["claude","grok"],"started_at":freeze["frozen_at"],"completed_at":datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),"tools_enabled":[],"status":"complete","return_code":0,"input_sha256":digest(HERE/"audit-evidence-pack.json"),"output":"synthesis-plan.json","output_sha256":digest(HERE/"synthesis-plan.json"),"audit_memo":"no-tools-audit.md","audit_memo_sha256":digest(HERE/"no-tools-audit.md"),"independent_external_review":False,"method":"Separate local no-tools semantic assessment followed by serialization, freeze checks and PLAN_SCHEMA validation from tools/adjudicate_model_research.py. The Claude-launching CLI was not invoked."})
print("Frozen evidence intact; completed local audit plan valid against repository PLAN_SCHEMA.")
