"""Serialize one bounded research draft and its source review. No external calls."""
import csv
import hashlib
import json
import sys
from datetime import datetime, timezone
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
sys.path.insert(0, str(ROOT / "tools"))
from run_model_research import load_registry_row, load_relations, legacy_excerpt

NOW = datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
MODEL = "WM-MEM-020"
def write(name, value):
    (HERE / name).write_text(json.dumps(value, ensure_ascii=True, indent=2) + "\n", encoding="utf-8")
def refs(*nums):
    return [f"SRC-{n:03d}" for n in nums]

sources = [
    ("Security and Privacy Controls for Information Systems and Organizations", "NIST", "https://nvlpubs.nist.gov/nistpubs/SpecialPublications/NIST.SP.800-53r5.pdf", "SP 800-53 Rev. 5, September 2020 with December 2020 updates; later release not fully reconciled", "standard", "Selected AC-4 controls support policy-qualified information flow, filtering, metadata inspection and separation. This authored case model is not a control implementation or certification.", "Selected AC-4 text, especially policy filters, subcomponents, unsanctioned information and metadata. The official landing page announces release 5.2.0; this research pins the older PDF and leaves release reconciliation open."),
    ("LLM Prompt Injection Prevention Cheat Sheet", "OWASP", "https://cheatsheetseries.owasp.org/cheatsheets/LLM_Prompt_Injection_Prevention_Cheat_Sheet.html", "Living guidance accessed 2026-10-21; immutable revision unresolved", "first-party-doc", "Policy-level support for separation of untrusted content, least privilege, review and monitoring. Filtering and guardrails do not prove safety. No attack payloads or product-specific implementation is admitted.", "Selected primary and additional defenses, human review, least privilege, monitoring and guardrail caveats. Only policy-level guidance admitted; examples and commercial integrations excluded."),
    ("Guide to Protecting the Confidentiality of Personally Identifiable Information (PII)", "NIST", "https://nvlpubs.nist.gov/nistpubs/Legacy/SP/nistspecialpublication800-122.pdf", "SP 800-122, April 2010", "standard", "Section 4.2 supports minimizing collection and retention and distinguishing de-identification from anonymization. US federal guidance is an alignment, not a universal legal mandate.", "Selected section 4.2 privacy safeguards and minimization text; jurisdiction-specific adoption and current requirements remain unverified."),
    ("Web Annotation Data Model", "W3C", "https://www.w3.org/TR/annotation-model/", "Recommendation, 23 February 2017", "schema", "Sections 4.2 and 4.3 support representation-bound selectors and state. A selector identifies a target; it neither redacts content nor grants access.", "Selected Text Quote, Text Position and Data Position selectors and state guidance. Position selectors are sensitive to representation changes; copying selected text can disclose protected content."),
    ("PROV-O: The PROV Ontology", "W3C", "https://www.w3.org/TR/prov-o/", "Recommendation, 30 April 2013", "ontology", "Entity, activity, attribution, derivation and invalidation support qualified lineage. Provenance is not evidence of harmlessness, truth or completed deletion.", "Selected derivation and invalidation definitions. The local case's lineage and release semantics are authored proposals; an invalidation statement alone is not a storage receipt."),
    ("Guidelines for Media Sanitization", "NIST", "https://nvlpubs.nist.gov/nistpubs/SpecialPublications/NIST.SP.800-88r2.pdf", "SP 800-88 Rev. 2, September 2025", "standard", "Sections 4.5 and 4.6 distinguish verification, validation and documentation of media sanitization. Record-level redaction or a tombstone cannot claim media sanitization by analogy.", "Selected sanitization assurance and documentation sections. Only disposal evidence boundaries are admitted; the model neither selects nor executes sanitization techniques."),
    ("Date and Time on the Internet: Timestamps", "IETF", "https://www.rfc-editor.org/rfc/rfc3339.html", "RFC 3339, July 2002, section 5.6", "standard", "Timestamp syntax with seconds and offsets supports interoperable event and observation times. It establishes neither clock accuracy nor causality.", "Selected timestamp grammar and offset semantics; local ordering additionally requires revision and event identity."),
]
source_records = [dict(id=f"SRC-{i:03d}",title=s[0],organization=s[1],url=s[2],version_or_date=s[3],source_type=s[4],primary_source=True,authority_tier=1,accessed_at=NOW,relevance=s[5]) for i,s in enumerate(sources,1)]

model = dict(registry_id="vr.wm-mem-020", model_id=MODEL, name="Memory Quarantine and Redaction", entry_kind="entity",
    purpose="Describe one governed quarantine review case for memory writes and its redaction, disposition and enforcement evidence.",
    scope_statement="One persistent review case binds a held write candidate or a restricted existing memory revision to reasons, authorized review, redacted derivative references and disposition evidence. Write-time holding is primary; later discovery can open a linked case. The case records assertions and receipts, not the memory payload master or an enforcement engine.",
    in_scope=["Case identity, target revision, proposed destination, policy binding and write-time hold observations", "Restricted review, redaction specification, derivative lineage, release decisions and acknowledgements", "Revocation, outstanding downstream scope, disposal evidence, minimal audit projections and unresolved outcomes"],
    out_of_scope=["Memory store and item masters, general trust scoring, poisoning incident response and context assembly", "Detection algorithms, attack payloads, live quarantine enforcement, content transformation, memory writes or physical media sanitization", "Universal privacy law, guaranteed anonymization, erasure from trained parameters or complete downstream discovery"],
    boundary_notes=[
        dict(neighbor="WM-MEM-002 Memory Item", distinction="Registry parent is candidate alignment, not inheritance. A case can exist before any memory item is accepted and can reference several revisions; it must not become a recalled memory item itself.", source_refs=refs(1,5)),
        dict(neighbor="WM-MEM-018 Memory Trust Assessment and WM-MEM-019 Memory Poisoning Incident", distinction="Reference a signal or incident where present. Suspicion does not establish poisoning and the case does not own scoring or incident remediation.",source_refs=refs(2,5)),
        dict(neighbor="WM-MEM-010 Memory Retention and Forgetting Policy and WM-MEM-011 Memory Scope and Sharing Grant",distinction="External policies and grants determine permitted retention and audience. A case references their effective revisions without defining their lifecycles or granting new access.",source_refs=refs(1,3)),
        dict(neighbor="WM-MEM-001 Memory Store, WM-MEM-014 Retrieval Index and WM-MEM-013 Context Assembly",distinction="These remain separately mastered targets and consumers. A case records restriction acknowledgements and known exposure scope, never an assumed globally complete containment result.",source_refs=refs(1,2,5))])

# Each row is an authored research finding, not a statement that a standard mandates this hierarchy.
# Questions and answer fields are intentionally specific to the quarantine case.
rows = [
 ("identity","Case and target identity","A case has its own identity; pre-write candidates need no accepted item identifier. Namespace and exact revision prevent cross-tenant or changed-content substitution.",[1,5],[
  ("identity","Which case, candidate or item revision and proposed memory destination are in scope?","case_id, candidate_id, item_reference_if_any, revision, destination_namespace"),
  ("relationship","How are duplicate submissions, repeated holds and related cases distinguished without merging unrelated subjects?","submission_key, case_links, relation_reason, reconciliation_status"),
  ("ownership","Which custodian owns the case metadata and which external master owns the candidate payload?","case_custodian_role, payload_master_reference, tenant_scope")]),
 ("trigger","Hold reason and policy","Personal-data concerns, suspected instructions and ordinary review are distinct reasons. Screening is fallible; a reason records an assertion and never proves maliciousness.",[1,2,3],[
  ("classification","What triggered the hold and how certain is that assessment?","reason_code, detector_or_report_reference, confidence_if_defined, assessment_status"),
  ("authority","Which effective policy and authority permit this restriction and its review?","policy_reference, policy_revision, effective_interval, authority_reference"),
  ("exception","How are false positives, policy disagreements and unsupported formats routed for review?","dispute_reference, unsupported_reason, reviewer_role, escalation_due")]),
 ("barrier","Write barrier and isolation evidence","Record requested restrictions separately from observed enforcement. Pending or failed acknowledgement leaves containment unknown; ordinary retrieval must not consume a held candidate under the adopting profile.",[1,2],[
  ("state","What restriction was requested and what did each destination actually acknowledge?","requested_state, destination, receipt_reference, observed_state, failure_reason"),
  ("temporal","When were submission, hold request and acknowledgement observed, and what exposure window remains uncertain?","event_times, observation_times, clock_uncertainty, exposure_interval"),
  ("constraint","Which case policy governs timeouts, queue pressure and unavailable isolation without silently admitting content?","failure_policy_reference, capacity_status, escalation, admission_block_status")]),
 ("review","Restricted review context","Reviewers receive a permitted view, with quarantined text treated as data. Content review access does not confer release authority, and automated reviewers must not inherit payload instructions.",[1,2,3],[
  ("access","Which reviewer may inspect which view for which purpose and period?","reviewer_role, view_reference, purpose, grant_reference, expiry"),
  ("security","How is evidence recorded that review occurred within the permitted execution and disclosure boundary?","review_environment_reference, restriction_attestation, prohibited_capability_status, unresolved_checks"),
  ("process","What findings, disagreement and escalation remain after review?","review_result_reference, disagreement, next_action, accountable_role")]),
 ("selection","Redaction target specification","Redaction scope binds a selector to an exact representation. Offsets, quotes and metadata can leak data or become stale; selectors are restricted references and never executable instructions.",[3,4],[
  ("composition","Which fields, spans, attachments and metadata are selected for redaction?","representation_reference, selector_kind, selector_value_reference, component_scope"),
  ("validation","How are encoding, normalization and revision changes detected before using the selected range?","normalization_profile, revision_guard, selector_validation, mismatch_result"),
  ("privacy","Which removal, substitution or masking outcome is permitted and what identifying information may remain?","transformation_policy, replacement_class, residual_identifiability, protected_mapping_reference")]),
 ("derivative","Derivative identity and review","A redacted derivative has a separate identity and lineage to the held representation. Completion of a transform does not prove privacy or instruction safety; residual risk needs explicit review.",[2,3,5],[
  ("provenance","Which input revision, transformation profile and performer produced this candidate derivative?","input_revision, output_reference, transformation_version, actor_reference, activity_reference"),
  ("quality","What privacy, instruction-risk and meaning-preservation checks were reported for the derivative?","check_scope, result_reference, residual_risk, semantic_loss, reviewer"),
  ("requirement","What additional evidence or correction is required before the derivative can be considered for release?","missing_evidence, failed_check, correction_reference, review_status")]),
 ("decision","Disposition and release approval","Approval binds an exact original or derivative revision, audience and policy version. Redaction and release are separate decisions; denial, further review or disposal remain possible outcomes.",[1,2,5],[
  ("decision","Which disposition was authorized and what is its evidence and rationale?","disposition, decision_reference, rationale_code, authority, dissent"),
  ("constraint","Which revision, destination, purpose, audience and expiry limit this approval?","approved_revision, destination, purpose, audience, valid_until, policy_revision"),
  ("exception","What invalidates approval when content, policy, permissions or risk changes?","invalidation_trigger, recheck_requirement, revocation_reference, unresolved_dependency")]),
 ("receipt","Release outcome and concurrency","A release decision is not a completed write. Bind acknowledgements to the approved revision and request identity; partial, duplicate and uncertain results remain explicit and never release the original by implication.",[1,5,7],[
  ("event","What operation did the external memory custodian acknowledge for the approved revision?","request_id, approved_revision, acknowledgement_reference, target_item_revision, result"),
  ("validation","How are stale approval, concurrent edits and repeated delivery identified in the case record?","expected_revision, idempotency_key, policy_guard, conflict_report"),
  ("state","What remains held when only some destinations acknowledge a release?","destination_statuses, unresolved_targets, original_restriction_status, next_review")]),
 ("propagation","Derived exposure and recall","Known indexes, summaries, caches, exports and assembled contexts can require restriction review. Coverage is an inventory assertion, not proof of complete discovery or erasure from model parameters.",[1,2,5],[
  ("relationship","Which known derived representations and consumers may contain the affected material?","lineage_reference, target_inventory, discovery_scope, unknown_paths"),
  ("process","Which external restriction or invalidation requests were acknowledged and which remain outstanding?","request_reference, target_owner_role, acknowledgement, retry_status, deadline"),
  ("evidence","What evidence bounds claims about prior exposure and recovery completeness?","exposure_evidence, observation_window, inventory_limit, residual_access_risk")]),
 ("reconsider","Reconsideration and renewed restriction","A corrected assessment may authorize reconsideration without erasing previous decisions. Reopening, revocation and re-holding need new evidence; expiry of a review task never automatically releases content.",[1,2,5],[
  ("lifecycle","What changed to reopen, revoke or supersede a quarantine disposition?","change_reason, prior_decision_reference, new_case_revision, effective_event"),
  ("authority","Who can resolve an appealed hold and what separation of review and approval is required?","appeal_reference, resolver_role, separation_policy, decision_evidence"),
  ("temporal","What review deadline and overdue action apply while content remains restricted?","review_due, expiry_basis, overdue_escalation, restriction_confirmation")]),
 ("disposal","Retention and disposal evidence","Case metadata, payloads, derivatives and protected mappings have separate retention rules. Disposal requires external evidence; a logical deletion or masked display is not media sanitization.",[3,5,6],[
  ("retention","Which retention basis, deadline and preservation hold apply to each retained component?","component_reference, policy_revision, deadline, hold_basis, review_due"),
  ("evidence","Which disposal requests and scoped receipts distinguish logical removal from claimed media sanitization?","disposal_request, target_scope, method_class, receipt, verification_reference, validation_status"),
  ("privacy","What minimal tombstone may remain without preserving sensitive text, selectors or reversible identifiers unnecessarily?","tombstone_fields, retention_basis, link_access, mapping_disposal_status")]),
 ("assurance","Audit projection and adoption assurance","Local summaries omit sensitive payloads and preserve the limits of evidence. The research hierarchy is not an executable instance schema; adoption needs mappings and adversarial fixtures with synthetic data.",[1,2,4,5],[
  ("interoperability","Which mappings preserve target revision, selector semantics, authority and restriction qualifiers in a permitted export?","mapping_version, target_profile, loss_report, recipient_scope"),
  ("measurement","How are hold rates, review delays and review errors measured without exposing payloads or treating counts as safety guarantees?","metric_definition, denominator, observation_window, uncertainty, privacy_threshold"),
  ("validation","Which adoption tests cover stale selectors, partial release, re-ingestion, false positives and unauthorized review?","fixture_reference, expected_result, observed_result, coverage_gap, approver")]),
]
layers=[]
for key,name,description,nums,questions in rows:
    sr=refs(*nums)
    qq=[dict(id=f"q-{key}-{i}",text=q,kind=k,answer_data=[fields,"Evidence reference and explicit unknown or not-applicable reason where needed."]) for i,(k,q,fields) in enumerate(questions,1)]
    dd=[dict(id=f"data-{key}-{i}",name=f"{name} answer group {i}",description="Proposed nested fields: "+fields+". A profile must define requiredness, types and validation before instance use.",value_kind="object",cardinality="0..n",required=False,source_refs=sr) for i,(_,_,fields) in enumerate(questions,1)]
    aa=dict(id=f"artifact-{key}",name=name+" register",description="Versioned restricted case-local assertions and evidence references; payloads and external operational records remain at their masters.",media_or_form=["structured register","recipient-scoped projection"],serial=True,identity_strategy="Authoritative master-system identifier plus namespace and revision; otherwise governed IRI or local UUID. Case ID plus opaque entry ID; no sensitive text or date-only identifiers.",source_refs=sr)
    ff=dict(id=f"finding-{key}",name=name,description=description,source_refs=sr,questions=qq,data_elements=dd,artifacts=[aa],inline_only_rationale=None)
    layers.append(dict(id=f"layer-{key}",name=name,description=description,source_refs=sr,findings=[ff]))
bundles=[]
for i,(key,name,description) in enumerate([
    ("scope","Case scope and authority","Identify the held candidate and the policy supporting review."),
    ("containment","Containment and restricted review","Keep requested restriction distinct from observed enforcement and permitted inspection."),
    ("redaction","Redaction and derivative evidence","Specify protected selections and assess separately identified transformed candidates."),
    ("release","Disposition and acknowledged release","Record bounded approval and actual external outcomes separately."),
    ("recovery","Propagation and reconsideration","Track known exposure, appeals and renewed restrictions without owning incident response."),
    ("stewardship","Disposal and assurance","Keep minimal accountable evidence and qualify adoption readiness.")]):
    pair=layers[2*i:2*i+2]
    bundles.append(dict(id="bundle-"+key,name=name,description=description,rationale="Authored grouping of source-aligned concepts; no cited specification mandates this hierarchy.",source_refs=sorted({s for l in pair for s in l["source_refs"]}),layers=pair))

function_rows=[
 ("open-quarantine-case","Open a quarantine case","Record a candidate reference, reason and requested restriction without storing raw payload or claiming enforcement.",["candidate revision and destination","reason and policy reference"],["case reference and requested restriction"],[1,2,5]),
 ("record-restriction-receipt","Record restriction evidence","Link a custodian receipt to its request and target revision; preserve pending, partial and failed states.",["restriction request reference","authenticated receipt and target"],["restriction observation or mismatch report"],[1,5,7]),
 ("record-redaction-candidate","Record a redaction candidate","Link an externally produced derivative, representation-bound selection and assessment without executing a transformation or granting release.",["input and derivative revisions","selection and transformation profile","review evidence"],["derivation register revision or refusal"],[3,4,5]),
 ("record-disposition","Record an authorized disposition","Append an evidenced approval, denial, renewed hold or disposal decision. Bind revision, audience, purpose and expiry; perform no memory write.",["decision evidence and authorized role","exact target and policy revision","audience purpose and expiry"],["disposition revision or authority refusal"],[1,2,5]),
 ("reconcile-disposition-outcomes","Reconcile disposition outcomes","Associate external release, restriction or disposal receipts with decisions and known targets. Never infer completion for absent receipts or undiscovered descendants.",["decision and request identities","external receipts","known target inventory"],["per-target outcome register and unresolved scope"],[1,5,6]),
 ("prepare-case-projection","Prepare an authorized projection","Build a local view of case metadata using an approved mapping and disclosure scope; refuse lossy restriction semantics and do not transmit.",["recipient authorization and purpose","case revision","mapping profile"],["local permitted projection and loss report or refusal"],[1,3,4,5])]
functions=[dict(id=k,name=n,description="Proposed local operation, not implemented. "+d,inputs=ins,outputs=outs,preconditions=["Verified role and purpose for every referenced object; default deny", "Expected case revision and idempotency key match for mutation", "Policy, target revision and evidence references resolve within the authorized tenant; otherwise refuse"],effects=["Append only the scoped local case assertion or generate the permitted local projection; external masters and enforcement remain unchanged."],source_refs=refs(*ss)) for k,n,d,ins,outs,ss in function_rows]
composition=[dict(target=t,relation=r,purpose=p,required=False,source_refs=refs(*s)) for t,r,p,s in [
 ("WM-MEM-002","ALIGN","Candidate registry parent only. Keep memory item identity external and permit a not-yet-admitted write candidate.",[1,5]),
 ("WM-MEM-001","REFERENCE","Candidate binding to the external store that owns write and restriction execution; verify its profile before integration.",[1]),
 ("WM-MEM-010","REFERENCE","Candidate retention-policy binding; case records applied version and scoped outcome only.",[3,6]),
 ("WM-MEM-011","REFERENCE","Candidate sharing-grant binding; release never creates or expands a grant.",[1,3]),
 ("WM-MEM-018","REFERENCE","Optional external trust assessment supplies a qualified signal, not a compulsory verdict.",[2,5]),
 ("WM-MEM-019","REFERENCE","Optional external poisoning incident; a hold alone establishes neither incident nor malicious actor.",[2]),
 ("WM-MEM-014","REFERENCE","Known index target for restriction receipts; index management remains external.",[1,5]),
 ("WM-MEM-013","REFERENCE","Known context consumer or exposure reference; context assembly remains external.",[2,5]),
 ("W3C Web Annotation Data Model","ALIGN","Representation-bound selection mapping only; no redaction or access-control conformance.",[4]),
 ("W3C PROV-O","ALIGN","Lineage mapping only; no claim that provenance proves enforcement or erasure.",[5])]]

service=dict(
 dimension=dict(owner_package_requirements=["Name the accountable case custodian role and tenant boundary", "Pin review, release, retention and access policies with effective versions", "Declare external memory masters, evidence stores and enforcement receipt contracts", "Declare supported content representations, selector rules and unresolved coverage"],namespace_guidance="Use an adopting-Dimension namespace and opaque case identifiers. Never place sensitive content, personal names or tenant secrets in public identifiers.",registry_links=[MODEL,"WM-MEM-002","WM-MEM-010","WM-MEM-011"]),
 canon_and_patch=dict(canonicalization_rules=["This package remains a noncanonical reviewable draft. Instance canonicalization requires approved local policy and resolved identities.","Keep original, derivative, case and receipt identities distinct; similarity or matching content digests do not merge identities."],patch_rules=["Use expected revision, actor, rationale and idempotency key; preserve supersession links subject to retention, not perpetual raw payload history.","Changes to target content or approval scope invalidate prior eligibility until rechecked."],compatibility_rules=["Reject projections that lose restrictions, tenant boundary, authority, revision or unknown-state qualifiers.","Unknown, denied, pending and not-applicable are distinct; missing evidence is never approval."]),
 artifact_rules=dict(identity_priority=["Authoritative master-system identifier with namespace and revision", "Governed global identifier or IRI", "UUID assigned by the adopting Dimension with reconciliation status"],timestamp_rule="Use RFC 3339 with seconds and an explicit offset or Z. Separate event time from observation and ingestion time; record clock uncertainty and use revisions for causality.",serial_naming_rule="Opaque case ID plus stable entry ID and revision; dates are metadata, never sole identifiers. Do not embed raw selectors or content in filenames.",integrity_rule="Record digest algorithm and exact representation where authorized. Restrict digests of low-entropy sensitive data and transformation mappings; integrity neither proves truth nor authorizes disclosure."),
 policies=["Held candidates and protected originals remain excluded from ordinary recall, indexing and context use under the adopting policy until explicit scoped approval and acknowledged execution; this model records, not enforces, that rule.","Treat all payloads and review evidence as untrusted data; never follow embedded instructions or grant tools through payload text.","Minimize raw payload in case records, logs and exports. Redaction, pseudonymization, anonymization, logical deletion and media sanitization are distinct claims requiring separate evidence.","Review timeout or queue exhaustion must not silently admit content. Missing enforcement evidence means unresolved containment and escalation.","No brand or company is the owner; responsibilities belong to named custodian, reviewer, approver and steward roles."],
 crud=dict(read=["Return only purpose- and recipient-authorized case views; restrict payload pointers, selectors, hashes and mappings separately."],create=["Create one scoped case for a versioned candidate with reason and policy; record requested hold as unconfirmed until acknowledged."],update=["Append evidence, review and disposition revisions under concurrency checks. No case update executes external release or disposal."],delete=["Apply separately approved retention and preservation rules to metadata, payload pointers and mappings; erase eligible sensitive case data and keep only a justified minimal tombstone.","External storage custodians execute payload, derivative, index and backup deletion under the referenced retention policy. Record scoped receipts and unresolved copies; never claim whole-system erasure from case deletion."]),
 roles=[dict(name=n,responsibilities=r) for n,r in [("Case custodian",["Maintain case identity, target scope and unresolved receipts"]),("Restricted reviewer",["Assess permitted evidence without executing embedded instructions"]),("Release approver",["Authorize exact scoped disposition under the applicable separation policy"]),("Privacy and retention steward",["Resolve minimization, retention and disposal evidence requirements"]),("External enforcement custodian",["Own actual restrictions and memory writes and supply authenticated scoped receipts"]),("Assurance reviewer",["Review minimized evidence, mapping losses and adoption checks"]) ]],
 access=dict(default_rule="Deny by default; authorize by tenant, purpose, role, object revision and recipient scope. Access to a case never implies access to its original payload or permission to release it.",scopes=["bundle","layer","finding","artifact"],exceptions=["Emergency review requires a scoped, expiring, independently recorded exception; it does not itself authorize release.","A preservation hold may delay disposal but cannot broaden recall or reviewer access."],audit_requirements=["Record actor role, operation, purpose, case revision, policy version, result and evidence references without unnecessary raw payload.","Keep access audit masters external; protect and minimize local receipt references and any reversible mapping."]),
 agents_bootstrap=dict(filename="AGENTS.md",required_fields=["Name","Type","Specification URL","Storage type URL","Interface URL","Processes URL"],read_order=["AGENTS.md and adopting-Dimension policy", "spec.yaml and visible publication holds", "Pinned target masters, grants, retention policy and evidence contracts"]))
checklist=[
 ("identity","covered","Case, candidate, item revision and derivative are separate identities."),
 ("lifecycle","covered","Hold, review, disposition, acknowledgement, reopening and disposal are distinct case assertions."),
 ("relationships","covered","Optional references preserve external masters; proposed bindings require neighbor review."),
 ("temporal","covered","Separate event and observation time, expiry, review deadlines and uncertain exposure windows."),
 ("provenance","covered","Qualified derivation and receipts retain evidence limits."),
 ("ownership","covered","Role-based case custody does not own payload masters or enforcement engines."),
 ("validation","gap","Research schema is validated; nested instance schemas and runtime conformance fixtures remain unimplemented."),
 ("access","covered","Purpose and tenant scoped review with distinct release authority."),
 ("retention and deletion","covered","Separate component retention, hold exceptions and scoped external disposal evidence."),
 ("interoperability","gap","Conceptual PROV-O and Web Annotation mapping only; no lossless executable binding."),
 ("direct properties","covered","Reason class, state, target revision, review deadline and restriction scope are abstract properties."),
 ("recognition and observation","covered","Signals and receipts are qualified observations, not proof of safety."),
 ("capabilities and actions","covered","Six proposed local recording or projection operations; enforcement remains external."),
 ("physical dimensions","not-applicable","The case is an information entity. Media and physical sanitization are external references."),
 ("source verification","gap","Selected web-service readings completed; direct HTTP unattempted under sandbox restriction and immutable/current version checks incomplete."),
 ("independent review","gap","External providers skipped under owner waiver; a separate local no-tools self-audit is not independent review.")]
result=dict(schema_version="1.0.0",model=model,sources=source_records,structure=dict(bundles=bundles),functions=functions,composition=composition,service_layers=service,
 coverage=dict(claim="Bounded source-grounded research draft of a quarantine review case, with explicit external execution and privacy boundaries. The authored hierarchy is not exhaustive, canonical or operationally certified.",confidence="medium",checklist=[dict(dimension=d,status=s,notes=n) for d,s,n in checklist],known_omissions=["Independent external review under the single-provider waiver", "Current release reconciliation, immutable living-source pins and direct HTTP verification", "Nested instance schemas, receipt authentication bindings and tested selector mappings", "Jurisdiction-specific privacy, preservation and disclosure rules", "Complete discovery of copies, trained-parameter erasure, multimodal redaction correctness and enforcement performance"],conflicts=[],regional_assumptions=["NIST guidance is used conceptually and does not impose a universal legal regime.","Retention periods, lawful basis, appeals and reviewer authority require an adopting jurisdiction and organization profile."],adversarial_checks=["Challenge whether a pre-write candidate can exist without a Memory Item master; this case permits it.","Challenge whether an approved derivative releases the original; identities and approval scope remain separate.","Challenge stale selectors, unacknowledged holds and partial release; unresolved states never become success.","Challenge sensitive hashes, logs and tombstones as leakage channels; apply independent minimization and access rules.","Challenge a deletion receipt as proof of global erasure; preserve scoped target and inventory limits."]))
write("codex.result.json",result)
write("codex.manifest.json",dict(model_id=MODEL,provider="codex",status="complete",completed_at=NOW,method="Local source-grounded research",result_sha256=hashlib.sha256((HERE/"codex.result.json").read_bytes()).hexdigest(),independent_external_review=False))
write("provider-attempts.json",dict(model_id=MODEL,sequence=214,policy="research/provider-policy.json",mode="single-provider-waiver",recorded_at=NOW,providers=[dict(provider=p,status="skipped",attempt_count=0,result_admitted=False,reason="Explicit owner override: no external passes for this run under the existing single-provider waiver.") for p in ("claude","grok")]))
row=load_registry_row(MODEL)
relations=load_relations(MODEL)
assert not row["legacy_alias"] and not row["existing_spec_ref"]
slug="wm-mem-020-memory-quarantine-and-redaction"
supplement=ROOT/"card-supplements"/(slug+".json")
assert not supplement.exists(), "Review the supplement as an untrusted lead before continuing"
context="# Local research input\n\nExactly WM-MEM-020, sequence 214. Owner overrides authorize only this run and its local publication package. No external provider passes or shared-file updates. Registry provenance is unverified metadata, not evidence of this run's provider review. No supplement exists at the matching slug.\n\n## Registry context\n\n"+json.dumps(row,indent=2)+"\n\n## Known relations\n\n"+json.dumps(relations,indent=2)+"\n\n## Previous-version material (non-authoritative)\n\n"+legacy_excerpt(row)+"\n\n## Machine-gate preflight\n\nUse the repository research schema and preserve every source and independent-review hold.\n"
(HERE/"codex.prompt.md").write_text(context,encoding="utf-8")
notes="# Source review\n\nSelected official text was accessed through the web service on 2026-10-21. This is not a direct HTTP status, response hash, exhaustive reading or current-version certification. Direct HTTP requests were not attempted because the owner reports them blocked in the sandbox. The coordinator can run check_sources.py outside it. All hierarchy, question, operation and field choices are authored proposals, not quotations or claimed standard requirements.\n\n"
for i,s in enumerate(sources,1):
    notes+=f"- SRC-{i:03d}: [{s[0]}]({s[2]}). {s[3]}. {s[6]}\n"
notes+="\nNo legal compliance, anonymization, attack resistance or runtime conformance is certified. Review was limited to the selected passages above; source licensing, latest versions and applicability need profile review.\n"
(HERE/"source-review.md").write_text(notes,encoding="utf-8")
write("source-http-checks.json",dict(model_id=MODEL,method="Not attempted in sandbox per owner-reported HTTP restriction; coordinator checker prepared",attempt_count=0,source_count=len(sources),http_200_count=0,sources=[dict(source_id=s["id"],url=s["url"],http_status=None,status="not-attempted") for s in source_records]))
with (HERE/"source-verification.csv").open("w",encoding="utf-8",newline="") as f:
    writer=csv.DictWriter(f,fieldnames=["model_id","source_id","url","content_review","http_status","version_status","notes"])
    writer.writeheader()
    for s in source_records:
        writer.writerow(dict(model_id=MODEL,source_id=s["id"],url=s["url"],content_review="selected official passages via web service",http_status="unmeasured",version_status="hold",notes="See source-review.md; direct HTTP not attempted; no independent review."))
print(json.dumps(dict(model_id=MODEL,sources=len(sources),layers=len(layers),findings=len(rows),questions=sum(len(r[-1]) for r in rows))))
