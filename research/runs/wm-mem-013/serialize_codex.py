"""Serialize source-grounded proposals for WM-MEM-013 only; no network calls."""
import csv
import hashlib
import json
from datetime import datetime, timezone
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
NOW = datetime.now(timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ')

def write(name, value):
    (HERE / name).write_text(json.dumps(value, ensure_ascii=True, indent=2) + '\n', encoding='utf-8')

def refs(*numbers):
    return [f'SRC-{n:03d}' for n in numbers]

source_defs = [
    ('MCP Resources', 'MCP', 'https://modelcontextprotocol.io/specification/2025-06-18/server/resources', '2025-06-18', 'standard', 'Resource identity, content forms and advisory annotations motivate explicit input membership and source bindings.'),
    ('MCP Sampling', 'MCP', 'https://modelcontextprotocol.io/specification/2025-06-18/client/sampling', '2025-06-18', 'standard', 'Client control and sampling message forms motivate invocation binding and visible final assembly; not a universal input budget specification.'),
    ('PROV-O: The PROV Ontology', 'W3C', 'https://www.w3.org/TR/prov-o/', 'Recommendation 2013-04-30', 'ontology', 'Entity, activity, derivation and attribution provide conceptual provenance alignment; they do not certify truth or authorization.'),
    ('Web Annotation Data Model', 'W3C', 'https://www.w3.org/TR/annotation-model/', 'Recommendation 2017-02-23', 'standard', 'Selectors and resource states motivate version-qualified source spans. Character positions, bytes and token positions are distinct.'),
    ('LLM Prompt Injection Prevention Cheat Sheet', 'OWASP', 'https://cheatsheetseries.owasp.org/cheatsheets/LLM_Prompt_Injection_Prevention_Cheat_Sheet.html', 'Living guidance, selected sections reviewed 2026-10-21; immutable revision pending', 'first-party-doc', 'Policy-level separation of instructions and data, least privilege and defense in depth; labels alone do not enforce a trust boundary.'),
    ('RFC 3339: Date and Time on the Internet: Timestamps', 'IETF', 'https://www.rfc-editor.org/rfc/rfc3339', 'July 2002, sections 4 and 5', 'standard', 'Explicit offsets and seconds for assembly observations; time ordering and uncertainty require additional local rules.'),
    ('RFC 8785: JSON Canonicalization Scheme', 'RFC Editor', 'https://www.rfc-editor.org/rfc/rfc8785', 'June 2020, Informational independent-stream RFC', 'standard', 'Optional deterministic JSON representation for integrity comparison. This is not a mandatory storage format or an Internet Standards Track specification.'),
    ('OpenTelemetry semantic conventions for generative AI client inference', 'OpenTelemetry', 'https://raw.githubusercontent.com/open-telemetry/semantic-conventions-genai/main/docs/gen-ai/client-inference.md', 'Development document, main observed 2026-10-21; immutable revision pending', 'first-party-doc', 'Separate requested limits, reported usage and cached or modality subsets; telemetry is evidence to reconcile, not proof of exact effective context.'),
]
sources = [dict(id=f'SRC-{i:03d}', title=t, organization=o, url=u, version_or_date=v, source_type=k, primary_source=True, authority_tier=2 if i in (5,7,8) else 1, accessed_at=NOW, relevance=r) for i,(t,o,u,v,k,r) in enumerate(source_defs,1)]

neighbors = [
    ('WM-AI-004', 'AI Inference / Agent Run', 'Reference the intended invocation and observed dispatch receipt. Registry parent is not ratified subtype inheritance: an assembly is an input aggregate, not the execution, output, tool loop or cost ledger.', refs(2,3,8)),
    ('WM-MEM-002', 'Memory Item', 'Source memory keeps its identity and lifecycle. Assembly membership captures a version-qualified projection; copying it does not create new authoritative memory.', refs(1,3)),
    ('WM-MEM-007', 'Memory Recall Event', 'Reference retrieval candidate batches and ranks when present. This model records inclusion decisions for available candidates, not querying or ranking the corpus.', refs(1,3)),
    ('WM-MEM-008', 'Memory Consolidation', 'Transient assembly transformation records do not own durable merging, memory retirement or consolidation policy.', refs(3,4)),
    ('WM-MEM-009', 'Memory Conflict and Precedence Rule', 'Reference the rule and recorded conflict disposition. A similarity score, recency or slot position cannot establish authority or truth.', refs(3,5)),
    ('WM-MEM-010', 'Memory Retention and Forgetting Policy', 'Reference an applicable disposal policy for assembly copies; source-memory erasure remains externally executed.', refs(3,5)),
    ('WM-MEM-011', 'Memory Scope and Sharing Grant', 'Reference recipient, purpose and tenant authorization decisions; this model cannot grant access or infer it from readability.', refs(1,5)),
    ('WM-MEM-014', 'Retrieval Index', 'Index configuration and refresh remain external; snapshot and retrieval references may qualify a candidate batch.', refs(1,3)),
    ('WM-MEM-015', 'Retrieval Passage', 'Passage masters retain segmentation and source lineage. The assembly records only the included representation, selector and placement.', refs(3,4)),
    ('WM-MEM-016', 'Answer Grounding', 'Inclusion is not evidence of causal use or answer support. Claim-to-source grounding and answer evaluation remain external.', refs(3,8)),
    ('WM-MEM-017', 'Context Policy', 'Reference policy revision and decision evidence. Rule definition, precedence governance and enforcement remain external.', refs(2,5)),
    ('WM-MEM-018', 'Memory Trust Assessment', 'Reference a qualified assessment with its scope and validity, without generating a new trust score.', refs(3,5)),
    ('WM-MEM-020', 'Memory Quarantine and Redaction', 'Reference authorized redaction or quarantine outcomes and resulting representations. The assembly does not release quarantined memory or implement the redaction service.', refs(3,5)),
]
model = dict(registry_id='vr.wm-mem-013', model_id='WM-MEM-013', name='Context Assembly', entry_kind='aggregate',
    purpose='Record the selected, ordered and transformed inputs prepared for one model invocation, their source lineage, budget accounting and visibility limits.',
    scope_statement='A versioned input aggregate with locally owned membership, placement, transformation and accounting records. A sealed revision describes the observable assembly at a declared capture boundary for one intended invocation. Preparation, dispatch and runtime-reported effective context are distinct assertions. An assembly may be rejected, empty under a permitted profile, partially observable or never dispatched. All hierarchy and operation details are proposed local design informed by the cited specifications, not requirements imposed by those specifications.',
    in_scope=['Assembly and revision identity, invocation binding, custody and referenced policy decisions', 'Candidate dispositions, source states, permitted transformations, ordered content blocks and representation details', 'Budget estimates and measurements, overflow outcomes, sealing evidence, recipient projections and retention of assembly copies'],
    out_of_scope=['Memory store and item lifecycle, retrieval algorithms and index construction, durable memory consolidation', 'Policy definition or enforcement, trust scoring, access grants, redaction execution and incident management', 'Model execution, output quality, answer grounding, tool execution, hidden internal state reconstruction and universal token accounting'],
    boundary_notes=[dict(neighbor=f'{i} {n}', distinction=d, source_refs=s) for i,n,d,s in neighbors])

# Each tuple is a distinct finding with four decision-oriented questions.
defs = [
('identity','Assembly identity and capture boundary',
 'Identify a single invocation-bound aggregate and its revision. A prepared payload is not proof of dispatch or of the runtime effective input. Missing hidden material is recorded as unknown, never as empty.', refs(2,3,8), [
 ('identity','Which master identifier and revision distinguish this assembly from its invocation and earlier assemblies?','assembly_id; revision_id; master_namespace; invocation_ref; predecessor_ref'),
 ('classification','At which capture boundary and observation level is the context represented?','capture_stage; observer; visibility_scope; unavailable_components; observation_basis'),
 ('relationship','Which intended invocation or retry is bound to this assembly revision?','invocation_ref; attempt_ref; binding_time; reuse_or_derivation_basis'),
 ('ownership','Which accountable role maintains the assembly and its disclosure decisions?','custodian_role; tenant_ref; purpose; authority_ref')]),
('policy','Policy and authority bindings',
 'Record version-pinned decision references for permitted input roles, purposes and recipients. Content priority is advisory; trusted status requires external authority. A conflicting or expired mandatory decision blocks sealing.', refs(1,2,5), [
 ('authority','Which policy revision authorizes this assembly for its recipient and purpose?','policy_ref; policy_revision; decision_ref; recipient_scope; effective_interval'),
 ('access','Which current grant permits each selected source representation to cross the declared boundary?','membership_id; grant_ref; tenant_scope; destination_scope; recheck_time; decision'),
 ('security','How is untrusted source content kept distinct from authorized instructions in this assembly?','origin_role; assigned_role; trust_assessment_ref; permitted_role_mapping; unresolved_role_conflicts'),
 ('exception','What happens when mandatory policy bindings conflict or cannot be resolved?','conflict_refs; external_disposition_ref; blocking_reason; responsible_role; resolution_state')]),
('sources','Source identity and representation',
 'Bind every member to a source version or an explicitly unavailable provenance state, including direct user input and local templates. A URI is a locator, not immutable content. A digest identifies bytes under a declared method, not their trustworthiness.', refs(1,3,4,7), [
 ('provenance','Which source version or direct-input event produced each candidate representation?','candidate_id; source_master_ref; source_revision; input_event_ref; locator; unknown_reason'),
 ('composition','Which exact portion and representation of a source was made available to the assembler?','representation_ref; media_type; selector_type; selector_units; start; end; source_state'),
 ('evidence','What evidence binds a captured representation to its claimed source?','capture_ref; digest_algorithm; digest_scope; digest_value; attribution; verification_state'),
 ('validation','How are unresolved selectors or changed source versions represented without silent substitution?','resolution_state; observed_version; expected_version; mismatch_reason; blocked_or_qualified_disposition')]),
('freshness','Temporal validity and freshness',
 'Separate source effective time, source modification time, retrieval time and assembly observation time. Freshness is a policy judgment with a reference, not an inference from the latest timestamp. Unknown clock precision remains visible.', refs(1,3,6), [
 ('temporal','Which source effective and observation times apply at the assembly cutoff?','effective_start; effective_end; source_modified_at; retrieved_at; assembly_cutoff; time_basis'),
 ('quality','Which external freshness decision permits a source whose age or validity is uncertain?','freshness_policy_ref; decision_ref; age_measurement; validity_state; uncertainty'),
 ('event','Which source updates or grant revocations occurred between selection and sealing?','change_notice_ref; recheck_at; affected_members; resulting_revision_or_refusal'),
 ('exception','How is an unavailable or stale source handled when its content is required?','required_member_ref; fallback_policy_ref; authorized_substitute_ref; refusal_reason')]),
('selection','Candidate inclusion and omission',
 'Record the considered candidate set and its known completeness, then distinguish inclusion, exclusion, deferral and unavailable content. Ranking and deduplication reasons are inputs from a declared policy or retrieval event; they do not prove truth. Omission logs must not leak denied payloads.', refs(1,3,5), [
 ('decision','Why was each considered candidate included or excluded from this assembly?','candidate_id; disposition; reason_code; policy_decision_ref; considered_set_scope'),
 ('relationship','Which recall event or manual selection supplied the candidate set and ranking evidence?','candidate_batch_ref; recall_ref; manual_selection_ref; ranking_method_ref; rank; score_semantics'),
 ('constraint','Which required members and dependency groups must survive selection together?','mandatory_members; dependency_groups; exclusion_constraints; completeness_state'),
 ('privacy','Which omission details can be retained without revealing restricted source content?','permitted_metadata; redaction_ref; opaque_candidate_ref; audit_scope; withholding_reason')]),
('transform','Transformation lineage and losses',
 'Record assembly-local derivations such as excerpting, summarization, normalization and authorized redaction results. Preserve input-to-output lineage and disclosed loss. Summary content remains derived evidence and cannot silently replace its sources or acquire higher authority.', refs(3,4,5), [
 ('process','Which ordered transformations produced the representation selected for inclusion?','transformation_id; method_ref; method_version; input_refs; output_ref; order; actor_ref'),
 ('quality','Which source qualifications or contrary assertions were lost or preserved by a transformation?','loss_report; preserved_qualifications; contradictory_source_refs; reviewer_ref; fidelity_state'),
 ('security','Which external decision authorizes using a redacted or quarantined derivative?','redaction_decision_ref; permitted_derivative_ref; quarantine_state_ref; scope; unresolved_reason'),
 ('provenance','Can each included derivative be traced to all of its inputs without claiming deterministic regeneration?','derivation_edges; missing_input_refs; method_parameters_ref; reproducibility_limits; random_state_availability')]),
('layout','Order roles and dependency preservation',
 'Record logical sequence and role mapping separately from the final serialization. Order is semantically significant. Tool declarations, calls and results are inert input records here; preserve their linkage and required grouping under the selected interface profile.', refs(2,3,5), [
 ('composition','What is the exact sequence of included members at the capture boundary?','ordered_membership_ids; slot_ids; role; grouping; sequence_basis'),
 ('requirement','Which message or tool-related dependencies must the assembly preserve?','call_result_refs; declaration_refs; dependency_profile; required_groups; unresolved_links'),
 ('interoperability','How does the target interface map logical roles and ordering into its representation?','binding_profile; binding_version; role_mapping; serialized_order; loss_report'),
 ('validation','Which placement changes require a new revision and renewed authority checks?','changed_slots; changed_roles; expected_revision; required_rechecks; revision_reason')]),
('content','Content forms and opaque state',
 'Represent text, structured data, images, audio and externally referenced state with their own media and measurement basis. A description or transcript is a separate derivative. Hidden runtime additions and opaque cache handles constrain what the assembly can claim to reconstruct.', refs(1,2,4,8), [
 ('classification','Which content forms and encodings occur in the assembled input?','membership_id; media_type; encoding; language; modality; representation_ref'),
 ('measurement','How are lengths or extents measured for each content form?','measure_value; unit; measurement_method; coordinate_basis; resolution_or_duration; uncertainty'),
 ('state','Which cached or remotely retained context components are referenced but not locally visible?','opaque_state_ref; cache_binding_ref; visibility_state; expiry; permission_recheck; unknown_extent'),
 ('exception','What limits prevent reconstructing the runtime input from this visible assembly?','hidden_component_categories; adapter_changes; missing_payloads; reconstruction_level; limitation_reason')]),
('budget','Budget profile and accounting basis',
 'Use an adopting profile to define capacity, counting units and reserved output allowance. Record tokenizer and serializer versions, modality accounting and measurement uncertainty. Generation limits, input estimates, runtime reported usage and billed units are different quantities; no universal conversion is asserted.', refs(2,8), [
 ('constraint','Which capacity and output reserve apply to the declared target profile?','profile_ref; capacity_by_unit; output_reserve; fixed_overhead; reserve_semantics; effective_version'),
 ('measurement','Which counting method produced each input estimate or measured count?','tokenizer_ref; tokenizer_version; serializer_version; modality_method; value; unit; method; uncertainty'),
 ('validation','Which total reconciles member counts with wrappers and shared overhead without double counting?','per_member_counts; overhead_components; total_input; subset_relations; reconciliation_residual'),
 ('quality','Which counts are estimated, runtime reported or billing-derived rather than directly measured?','count_origin; measurement_scope; observation_ref; cached_subset_basis; confidence; comparability_limits')]),
('fit','Overflow and admission outcome',
 'For compatible additive units under a declared profile, compare final input plus reserved output plus any overhead not already counted with capacity. Do not sum incomparable modalities or subtract cached tokens merely because billing differs. Recount after any transformation; unknown mandatory budgets block a fit claim.', refs(2,5,8), [
 ('validation','Does the final serialized representation fit every applicable budget constraint?','final_count; reserve; uncounted_overhead; capacity; inequality_result; uncertainty_margin; profile_rule'),
 ('decision','Which authorized reduction or refusal follows an overflow?','overflow_amount; reduction_policy_ref; removed_members; transformation_refs; refusal_reason; decision_ref'),
 ('requirement','Which protected instructions or dependencies prohibit otherwise possible truncation?','protected_groups; mandatory_policy_refs; minimum_content; invalid_cut_reason; disposition'),
 ('process','Was the modified assembly recounted and rechecked before being marked ready?','prior_revision; new_revision; recount_ref; dependency_check; authority_recheck; ready_or_blocked')]),
('seal','Sealed revision and delivery evidence',
 'Seal the observable assembly with a defined digest scope and immutable revision reference. Record dispatch and receipt only from external evidence. Runtime acceptance or token usage cannot prove all included members were attended to or used in an answer. A failed attempt remains a record.', refs(3,7,8), [
 ('lifecycle','Which checks allow the assembly to move from prepared to sealed or rejected?','state; check_results; blockers; sealed_revision; actor_ref; transition_evidence'),
 ('evidence','Which serialized artifact and integrity method identify the sealed input representation?','payload_ref; manifest_ref; digest_scope; canonicalization_profile; digest_value; integrity_result'),
 ('event','What external evidence distinguishes dispatch, acceptance and failure for this revision?','dispatch_ref; receipt_ref; error_ref; observed_at; runtime_reported_input_ref; unknown_state'),
 ('relationship','How is a retry or reused context linked without claiming equivalent runtime behavior?','attempt_ref; source_assembly_ref; reused_components; changed_profile; reauthorization_ref; equivalence_limits')]),
('continuity','Disclosure retention and acceptance limits',
 'Provide recipient-scoped local projections and assembly-copy disposal evidence without changing source masters. Reproducibility is bounded by available representations, pinned methods and permissions. Tombstones and digests can themselves be sensitive and require a retention basis.', refs(3,5,7,8), [
 ('retention','Which policy governs retention and erasure of assembly payloads and their derived metadata?','retention_policy_ref; payload_schedule; metadata_schedule; hold_ref; deletion_authority; disposal_evidence_ref'),
 ('access','Which recipient projection can disclose lineage without exposing denied payloads or identifiers?','recipient_scope; permitted_fields; opaque_refs; redaction_report; access_decision_ref'),
 ('interoperability','Which mapping and loss report accompany an exported assembly representation?','export_profile; mapping_version; ordered_member_mapping; unsupported_fields; integrity_scope; refusal_conditions'),
 ('validation','Which adversarial acceptance cases and unresolved implementation gaps limit operational use?','fixture_set_ref; expected_outcomes; executed_results_ref; unresolved_gaps; review_status')]),
]
bundle_defs = [
 ('boundary','Identity and governing context','Make the aggregate, invocation and external authority distinguishable.'),
 ('origin','Source provenance and time','Keep the included source representation and its temporal qualifications traceable.'),
 ('selection','Selection and derivation','Explain membership decisions and information changes without owning retrieval or durable memory.'),
 ('representation','Ordered input representation','Preserve semantic order, content forms and limits of visibility.'),
 ('capacity','Budget and admission','Expose the counting basis and reasons for acceptance or refusal.'),
 ('assurance','Sealing and controlled continuity','Bind the final visible representation to evidence and govern its local copies.'),
]
bundles=[]
for bi,(bk,bn,bd) in enumerate(bundle_defs):
    layers=[]
    for key,name,description,sr,qs in defs[bi*2:bi*2+2]:
        questions=[]
        elements=[]
        for qi,(kind,text,fields) in enumerate(qs,1):
            answer=fields.split('; ')
            questions.append(dict(id=f'{key}-q{qi}',text=text,kind=kind,answer_data=answer))
            elements.append(dict(id=f'{key}-data{qi}',name=f'{name} - {kind} record',description='Candidate structured answer group: '+fields+'. Preserve unknown, withheld and not-applicable states with reasons. Nested executable schemas are deferred.',value_kind='object',cardinality='0..n' if qi>1 else '1',required=qi==1,source_refs=sr))
        artifact=dict(id=f'{key}-artifact',name=name+' record',description='Assembly-owned evidence projection containing the declared answer groups, revision and access labels. Payload capture is conditional on authority; metadata-only representation must state reconstruction limits.',media_or_form=['structured record','human-readable projection'],serial=True,identity_strategy='Authoritative master-system record identifier, then governed IRI, then locally assigned UUID; revision and assembly reference are explicit. Time and digest are attributes, not identity substitutes.',source_refs=sr)
        finding=dict(id=f'{key}-finding',name=name,description=description,source_refs=sr,questions=questions,data_elements=elements,artifacts=[artifact],inline_only_rationale=None)
        layers.append(dict(id=f'{key}-layer',name=name,description=description,source_refs=sr,findings=[finding]))
    sr=sorted(set(x for l in layers for x in l['source_refs']))
    bundles.append(dict(id=f'{bk}-bundle',name=bn,description=bd,rationale='Proposed local grouping grounded in selected open specifications; profile validation and conformance remain separate gates.',source_refs=sr,layers=layers))

function_defs = [
 ('register-assembly','Register an assembly revision','Record a new local aggregate for an intended invocation and capture boundary.', ['invocation reference','master namespace','custodian and purpose','capture profile'], ['assembly and revision references or refusal'], ['Create an assembly record only; no inference or retrieval is performed'], refs(2,3)),
 ('record-membership','Record membership dispositions','Attach source-qualified candidate inclusion and omission evidence with minimum permitted metadata.', ['candidate batch references','source representations','policy decision references','expected revision'], ['membership ledger or refusal'], ['Create local membership records; do not query sources or modify memory'], refs(1,3,5)),
 ('record-derivation','Record an assembly derivation','Link supplied transformation results to inputs with ordering and loss evidence.', ['input references','transformation evidence','output representation','loss report'], ['derivation ledger or refusal'], ['Record a local derivation; do not execute redaction or consolidate durable memory'], refs(3,4,5)),
 ('assess-budget','Assess a declared assembly budget','Apply only a pinned local accounting profile to supplied final-representation measurements; refuse a fit claim for missing or incomparable mandatory values.', ['final representation reference','counting profile','measurements and uncertainty','capacity and reserves'], ['reconciliation and fit assessment or blocked report'], ['Create a local assessment; no universal tokenizer, billing reconciliation or runtime acceptance is implemented'], refs(2,8)),
 ('seal-assembly','Seal an observable assembly','Validate local completeness, dependencies, current authorization evidence and budget assessment before binding a revision to supplied integrity evidence.', ['expected revision','membership and placement records','current policy evidence','fit assessment','payload or metadata capture record'], ['sealed manifest or rejection with blockers'], ['Freeze the local revision; dispatch, inference and external authority changes remain outside this operation'], refs(3,5,7,8)),
 ('project-assembly','Prepare a recipient projection','Create a local authorized view with redaction, mapping losses and reconstruction limits.', ['sealed revision','recipient authorization','target mapping profile','retention policy'], ['local projection and loss report or refusal'], ['Create a local artifact only; no transmission, access expansion or source deletion'], refs(3,5,7)),
]
functions=[dict(id=k,name=n,description='Proposed operation, not implemented. '+d,inputs=i,outputs=o,preconditions=['Verified accountable role, tenant, purpose and recipient scope', 'Current source and policy evidence; unresolved required authority causes refusal', 'Expected revision and idempotency key for mutation; mismatch causes refusal'],effects=e,source_refs=s) for k,n,d,i,o,e,s in function_defs]
composition=[dict(target=i,relation='REFERENCE',purpose='Candidate binding, not a mandatory runtime dependency. '+d,required=False,source_refs=s) for i,n,d,s in neighbors]
composition += [dict(target=t,relation='ALIGN',purpose=p,required=False,source_refs=refs(s)) for t,p,s in [
 ('MCP 2025-06-18','Conceptual resources and sampling mapping; not a required transport or complete context audit format.',1),
 ('PROV-O 2013-04-30','Conceptual derivation and attribution mapping; no truth or authorization inference.',3),
 ('Web Annotation Data Model 2017-02-23','Optional source selectors with version-qualified representation states.',4),
 ('RFC 8785','Optional JSON digest profile only when its data constraints are met; other bindings declare their own byte rules.',7),
 ('OpenTelemetry GenAI client inference','Development telemetry alignment; pin an immutable revision before implementing a mapping.',8)]]

service = dict(
 dimension=dict(owner_package_requirements=['Accountable assembly custodian role and tenant namespace', 'Pinned capture, interface, counting and authorization profiles with decision authorities', 'Retention and disclosure schedule for payloads, lineage, hashes and withheld metadata', 'Explicit handling of unknown effective context and externally owned source records'],namespace_guidance='Use an adopting-Dimension namespace for assembly, revision and membership IDs. Preserve external master identifiers; do not embed timestamps or commercial ownership names in IDs.',registry_links=['vr.wm-mem-013','WM-AI-004','WM-MEM-017']),
 canon_and_patch=dict(canonicalization_rules=['Preserve member order, roles, media types, source revisions and uncertainty states in every binding.', 'Declare digest scope as raw payload bytes, serialized manifest bytes or a pinned canonical profile; never label a regular serializer RFC 8785 compliant without tests.'],patch_rules=['Draft updates require expected revision and authority checks; sealed content changes create a successor revision.', 'A policy, recipient, source, tokenizer, wrapper or role change invalidates dependent fit and sealing evidence until rechecked.'],compatibility_rules=['Reject a projection that loses mandatory order, authority, budget units or source provenance.', 'Pin external mappings and report unsupported fields; no source specification requires this hierarchy.']),
 artifact_rules=dict(identity_priority=['Authoritative master-system identifier','Governed global identifier or IRI','UUID or ULID allocated by the adopting Dimension'],timestamp_rule='Use RFC 3339 with seconds and explicit offset or Z. Distinguish source effective time, assembly event time and observation or ingestion time; retain precision and clock uncertainty.',serial_naming_rule='Use stable artifact ID plus explicit revision; timestamps and content hashes are metadata. Serial records identify sequence and predecessor separately.',integrity_rule='Store digest algorithm, scope and encoding plus verification state. A valid digest proves neither provenance truth, disclosure authority nor delivery. Sensitive hashes require access and retention controls.'),
 policies=['Default deny across tenants, roles and destinations; source readability alone does not authorize inclusion or reuse.', 'Treat retrieved content and tool results as untrusted data unless an external policy explicitly authorizes a role; formatting is not security enforcement.', 'Do not retain secrets or personal payloads merely for reproducibility; obey the approved minimal evidence profile and record loss of reconstructability.', 'Required policy, dependency or budget gaps block readiness; an intentionally empty assembly needs explicit profile authorization.', 'Referenced policy engines, source masters and execution systems retain their operational authority. Dangerous subjects remain at policy level.'],
 crud=dict(read=['Authorize lineage metadata and payload access independently; record the requested view and disclose limitations.'],create=['Bind the new assembly to intended invocation, custodian, capture boundary and current profile decisions.'],update=['Use optimistic concurrency and idempotency; create a successor for changes to a sealed revision and recheck dependent evidence.'],delete=['Retire assembly copies under the external retention policy and authorized disposal service; observe valid holds and collect disposal evidence.', 'Remove payloads and sensitive metadata when authorized; keep only permitted minimal tombstones. Deleting an assembly does not delete referenced source memory or erase already disclosed copies.']),
 roles=[dict(name=n,responsibilities=r) for n,r in [
 ('Assembly custodian',['Maintains identity, declared scope and retention decisions within delegated authority.']),
 ('Assembly preparer',['Records permitted source membership, placement and supplied derivation evidence.']),
 ('Policy decision authority',['Owns external authorization and exception decisions; cannot infer authority from rank or context position.']),
 ('Validation reviewer',['Reviews budget accounting, lineage and sealed revision evidence; reports limits and blocked checks.']),
 ('Authorized consumer',['Uses only the permitted projection and preserves uncertainty and source-master boundaries.'])]],
 access=dict(default_rule='Deny unless the current tenant, purpose, recipient and content-specific grant permit the requested view; recheck at sealing and later reuse.',scopes=['bundle','layer','finding','artifact'],exceptions=['Document time-limited, purpose-specific exceptions through an external authorized decision; unknown authority is not an exception.'],audit_requirements=['Reference external access audit records with actor, purpose, time, revision, decision and view scope; this model does not own the general audit system.', 'Avoid logging denied source content or secrets in omissions and failure reports.']),
 agents_bootstrap=dict(filename='AGENTS.md',required_fields=['Name','Type','Specification URL','Storage type URL','Interface URL','Processes URL'],read_order=['Adopting Dimension policies and authority scope','AGENTS.md','spec.yaml and publication holds','Pinned source-master and profile references','Current assembly revision and permitted artifacts']))

checks = [
 ('identity','covered','Assembly, revision, membership and invocation identities are distinct.'),
 ('lifecycle','covered','Prepared, blocked, sealed, rejected and superseded local states preserve external dispatch evidence.'),
 ('relationships','covered','Candidate sibling references retain source, policy and runtime ownership.'),
 ('temporal','covered','Effective, retrieved, modified and observed times remain distinct with uncertainty.'),
 ('provenance','covered','Version-qualified selectors and derivation edges preserve lineage and its gaps.'),
 ('ownership','covered','Role-based custodian and external master ownership are explicit.'),
 ('validation','covered','Local structural questions and proposed admission checks are defined; executable acceptance is a gap.'),
 ('access','covered','Recipient, purpose and tenant checks apply to metadata, payloads and reuse.'),
 ('retention and deletion','covered','Assembly copies follow an external policy; source erasure and prior disclosure remain distinct.'),
 ('interoperability','covered','Optional mappings preserve role, sequence, lineage and declared losses.'),
 ('direct properties','covered','Media, order, count basis, capacity, status and capture visibility are abstract-object properties.'),
 ('recognition and observation','covered','Capture boundary and evidence differentiate a prepared artifact from runtime effective input.'),
 ('capabilities and actions','covered','Six proposed local operations have preconditions and effects; no execution authority is implied.'),
 ('physical properties','not-applicable','The aggregate has no intrinsic mass or geometry; source media extents are representation properties.'),
 ('token and modality accounting','covered','Estimates, reported usage, subsets, reserves and incomparable units stay separate.'),
 ('instance conformance','gap','Nested schemas, executable profile adapters and operational adversarial fixtures are not implemented.'),
 ('independent external review','gap','Claude and Grok skipped under the single-provider waiver; local self-audit is not independent review.'),
 ('source verification','gap','Selected web-service content reviewed. Direct HTTP checks unattempted under the owner-reported block; immutable pins for living guidance remain pending.')]
coverage=dict(claim='Source-grounded proposed structure for an invocation-bound context assembly, with eight open primary sources and explicit capture, policy and accounting limits. Reviewable draft only; runtime behavior, complete source verification and independent review are not established.',confidence='medium',checklist=[dict(dimension=d,status=s,notes=n) for d,s,n in checks],known_omissions=['Executable nested instance schemas, target-specific tokenizers and multimodal counting adapters', 'Immutable revision pins for living OWASP and OpenTelemetry documents and comprehensive errata review', 'Operational acceptance fixtures for opaque state, changing grants, empty context, truncation and nondeterministic transformations', 'Hidden runtime context and causal use of inputs cannot be reconstructed from this local record alone'],conflicts=[],regional_assumptions=['No universal retention period, jurisdictional entitlement, language encoding or model capacity is assumed; adopting profiles must be reviewed.', 'This is a technical context record, not a compliance certificate or permission to process sensitive data.'],adversarial_checks=['A high-priority resource does not become an authorized instruction.', 'Retrieval success or context inclusion does not prove answer grounding.', 'Do not subtract cached subsets from total input merely to satisfy capacity.', 'Reject stale grants and source-version mismatches at sealing; preserve the failed attempt.', 'A metadata-only snapshot cannot claim full payload replay; hashes may also be sensitive.', 'Never silently truncate protected instructions or break message dependencies to make a budget fit.'])
result=dict(schema_version='1.0.0',model=model,sources=sources,structure=dict(bundles=bundles),functions=functions,composition=composition,service_layers=service,coverage=coverage)
write('codex.result.json',result)
write('codex.manifest.json',dict(model_id='WM-MEM-013',provider='codex',status='complete',method='Local source-grounded research with selected web-service evidence; no external provider pass',completed_at=NOW,result='codex.result.json',result_sha256=hashlib.sha256((HERE/'codex.result.json').read_bytes()).hexdigest()))
write('provider-attempts.json',dict(model_id='WM-MEM-013',sequence=99,policy='single-provider-waiver',policy_path='research/provider-policy.json',recorded_at=NOW,providers=[dict(provider=p,status='skipped',attempt_count=0,result_admitted=False,reason='Explicit owner override: do not attempt external passes; existing single-provider waiver applies.') for p in ('claude','grok')],active_provider='codex',independent_external_review=False))
with (ROOT/'planning/VERCY-UNIFIED-MEGA-REGISTRY.csv').open(encoding='utf-8-sig',newline='') as f:
    registry=next(row for row in csv.DictReader(f) if row['model_id']=='WM-MEM-013')
with (ROOT/'planning/VERCY-MODEL-RELATIONS.csv').open(encoding='utf-8-sig',newline='') as f:
    relations=[row for row in csv.DictReader(f) if row['source_model_id']=='WM-MEM-013' or row['target_model_id']=='WM-MEM-013']
write('registry-context.json',dict(registry=registry,relations=relations,legacy_alias=registry['legacy_alias'],supplement_present=(ROOT/'card-supplements/wm-mem-013-context-assembly.json').exists(),queue_sequence=99))
(HERE/'codex.prompt.md').write_text('# Local research boundary\n\nExactly WM-MEM-013, sequence 99. Touch only this run and its publication package. External providers skipped under the existing waiver. No shared bookkeeping or remote operations.\n\n## Registry context\n\n'+json.dumps(registry,ensure_ascii=True,indent=2)+'\n\n## Known relations\n\n'+json.dumps(relations,ensure_ascii=True,indent=2)+'\n\nNo explicit relation-ledger rows found. Registry parent WM-AI-004 is reviewed as a reference candidate, not automatic inheritance. Sibling proposals use registry names and purposes without claiming pre-existing relation authority.\n\n## Previous-version material (non-authoritative)\n\nNo legacy_alias, existing specification or matching card supplement found. Registry provenance text is not evidence that external providers reviewed this run.\n\n## Machine-gate preflight\n\nApply the research schema, semantic validator and separate frozen no-tools audit. Preserve independent-review and source-verification holds.\n',encoding='utf-8')
checker=(ROOT/'research/runs/wm-pol-017/check_sources.py').read_text(encoding='utf-8').replace('WM-POL-017','WM-MEM-013')
(HERE/'check_sources.py').write_text(checker,encoding='utf-8')
write('source-http-checks.json',dict(model_id='WM-MEM-013',method='Not executed in sandbox under explicit owner-reported direct HTTP restriction; coordinator should run check_sources.py outside sandbox.',source_count=len(sources),attempt_count=0,http_200_count=0,sources=[dict(source_id=s['id'],url=s['url'],status='not-attempted-sandbox-restriction',http_status=None,checked_at=None) for s in sources]))
print('Serialized WM-MEM-013: 8 sources, 6 bundles, 12 layers, 12 findings, 48 questions, 12 artifacts, 6 functions.')
