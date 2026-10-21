"""Serialize this model's locally authored research; writes only beside this file."""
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

sources = []
source_rows = [
    ('RFC 8693: OAuth 2.0 Token Exchange', 'IETF', 'https://www.rfc-editor.org/rfc/rfc8693.html', 'January 2020; sections 1.1, 4.1 and 4.4', 'standard', 'Delegation separates represented subject and current actor; nested prior actors are historical, not additional access authority.'),
    ('RFC 9396: OAuth 2.0 Rich Authorization Requests', 'IETF', 'https://www.rfc-editor.org/rfc/rfc9396.html', 'May 2023; sections 2.1, 2.2, 12 and 13', 'standard', 'Typed authorization details distinguish actions and resource locations. Combined arrays can widen permissions; requested details are not automatically granted rights.'),
    ('ODRL Information Model 2.2', 'W3C', 'https://www.w3.org/TR/odrl-model/', 'Recommendation 2018-02-15; sections 2, 2.6, 2.10 and 3', 'standard', 'Policy vocabulary for permissions, prohibitions, duties and constraints; explicit conflict strategies and application profiles. Conceptual alignment only.'),
    ('PROV-O: The PROV Ontology', 'W3C', 'https://www.w3.org/TR/prov-o/', 'Recommendation 2013-04-30; actedOnBehalfOf and qualifiedDelegation', 'ontology', 'Delegation provenance connects actors and retained responsibility. Attribution does not establish current authority or legal enforceability.'),
    ('RFC 7009: OAuth 2.0 Token Revocation', 'IETF', 'https://www.rfc-editor.org/rfc/rfc7009.html', 'August 2013; sections 2.1 and 2.2', 'standard', 'Revocation has propagation and related-token policy boundaries; endpoint acknowledgement is not evidence that every downstream effect stopped.'),
    ('RFC 7662: OAuth 2.0 Token Introspection', 'IETF', 'https://www.rfc-editor.org/rfc/rfc7662.html', 'October 2015; sections 2.2 and 4', 'standard', 'Active-state observations and cached status can become stale. Token status is distinct from a mandate and its governing conditions.'),
    ('NIST SP 800-162: Guide to Attribute Based Access Control Definition and Considerations', 'NIST', 'https://csrc.nist.gov/pubs/sp/800/162/upd2/final', 'January 2014; updated 2019-08-02; publication abstract reviewed', 'public-authority', 'Subject, object, operation and environmental attributes frame authorization context. Only the official abstract was reviewed, not the full publication.'),
    ('NIST AI RMF 1.0: AI RMF Core', 'NIST', 'https://airc.nist.gov/airmf-resources/airmf/5-sec-core/', 'AI RMF 1.0, 2023; online Core GOVERN 1-3 and MAP 1-3', 'public-authority', 'Accountable roles, purpose, contextual risk and human oversight inform proposed mandate review questions; this voluntary framework is not a mandate schema.')
]
for i, (title, org, url, version, kind, relevance) in enumerate(source_rows, 1):
    sources.append(dict(id=f'SRC-{i:03d}', title=title, organization=org, url=url, version_or_date=version, source_type=kind, primary_source=True, authority_tier=1, accessed_at=NOW, relevance=relevance))

model = {
    'registry_id': 'vr.wm-ai-015', 'model_id': 'WM-AI-015', 'name': 'Agent Delegation Mandate', 'entry_kind': 'relationship',
    'purpose': 'Describe a versioned entrustment of bounded work to an identified agent on behalf of a principal, with authority evidence, limits, oversight and an effective interval.',
    'scope_statement': 'One identified delegation relationship and its mandate revisions. The root connects a principal, delegate and authorized work context; it records asserted terms and evidence without issuing credentials or deciding runtime access. Proposed, accepted, disputed, suspended and ended mandates remain distinguishable. This is a proposed format-neutral research model, not an executable authorization or legal instrument.',
    'in_scope': ['Mandate identity, principal and delegate references, issuing authority and acceptance evidence', 'Entrusted objective, permitted and forbidden action-resource pairs, conditions, budgets and review gates', 'Temporal validity, permitted subdelegation, revision lineage, withdrawal evidence and external execution references'],
    'out_of_scope': ['Agent identity lifecycle, capabilities, prompts, memory, tool definitions and execution plans', 'Credential issuance, identity proofing, cryptographic verification, policy evaluation, enforcement and runtime audit-trail execution', 'Automatic legal agency, universal consent rules, contracting or financial execution, and safety-critical operating instructions'],
    'boundary_notes': [
        {'neighbor': 'WM-AI-002 AI Agent', 'distinction': 'Registry parent denotes context, not type inheritance. A mandate is not an agent. Reference the delegate master and revision binding without copying its lifecycle or capabilities.', 'source_refs': refs(1,4)},
        {'neighbor': 'WM-AI-004 AI Inference / Agent Run', 'distinction': 'Runs supply observed activity and evidence references. Many runs can cite a mandate revision; a run does not prove authorization or own mandate terms.', 'source_refs': refs(4,8)},
        {'neighbor': 'WM-AI-005 Prompt / Agent Configuration and WM-AI-017 Tool Description', 'distinction': 'Instructions and advertised tool capabilities do not grant authority. Bind versions by reference; untrusted content cannot amend mandate scope.', 'source_refs': refs(2,7)},
        {'neighbor': 'WM-AI-016 Agent Handoff Message', 'distinction': 'A handoff carries task or context references. It neither creates a mandate nor implies permission to subdelegate.', 'source_refs': refs(1,4)},
        {'neighbor': 'Credential, policy decision and approval record masters', 'distinction': 'This model records binding and evidence references only. A mandate may exist without a token; a valid token or approval document alone does not establish all mandate conditions.', 'source_refs': refs(2,5,6,7)}
    ]
}

# All questions and grouping are proposed design, not quotations or claimed standard fields.
bundles = []
def bundle(key, name, description, rationale, source_ids):
    result = dict(id=key, name=name, description=description, rationale=rationale, source_refs=refs(*source_ids), layers=[])
    bundles.append(result)
    return result

def finding(parent, key, layer_name, name, description, source_ids, questions, data, artifact):
    rr = refs(*source_ids)
    node = dict(id=key, name=name, description=description, source_refs=rr,
        questions=[dict(id=f'{key}-q{i:02d}', text=q, kind=k, answer_data=a.split('|')) for i,(q,k,a) in enumerate(questions,1)],
        data_elements=[dict(id=f'{key}-data{i:02d}', name=n, description=d, value_kind=k, cardinality=c, required=c in ('1','1..n'), source_refs=rr) for i,(n,d,k,c) in enumerate(data,1)],
        artifacts=[dict(id=f'{key}-artifact', name=artifact, description='Versioned evidence view for ' + name.lower() + '; reference authoritative records and restrict sensitive payloads. Not a credential or execution command.', media_or_form=['Structured record', 'Human-readable view'], serial=True, identity_strategy='Authoritative master-system identifier plus immutable revision; otherwise governed IRI, then Dimension-assigned UUID. Sequence is a display label, never identity.', source_refs=rr)],
        inline_only_rationale=None)
    parent['layers'].append(dict(id=key+'-layer', name=layer_name, description=description, source_refs=rr, findings=[node]))

b = bundle('mandate-parties','Mandate and parties','Identify the entrustment and the parties without collapsing their roles.','A delegation relationship needs its own identity and accountable role bindings.',[1,4,8])
finding(b,'mandate-identity','Mandate identity','Stable mandate and revision','Keep relationship identity separate from a document revision, runtime session or token identifier.',[1,4],[
    ('Which master identifier denotes this mandate across revisions?', 'identity', 'mandate_id|master_system|revision_id'),
    ('What kind of entrustment does the declared profile classify this as?', 'classification', 'mandate_class|profile_ref|classification_reason'),
    ('Which principal and delegate master records participate in this relationship?', 'relationship', 'principal_ref|delegate_ref|identity_binding_evidence'),
    ('Which identity or authority changes require a new mandate rather than a revision?', 'lifecycle', 'continuity_rule|supersedes_ref|change_basis')],
    [('Mandate identifier','Stable relationship identity, distinct from revision and token IDs.','identifier','1'),('Revision identifier','Immutable revision in its master namespace.','identifier','1'),('Party bindings','Principal and delegate references with issuer-qualified identifiers and binding evidence.','object','1')], 'Mandate identity record')
finding(b,'authority-basis','Entrusting authority','Authority and acceptance evidence','Distinguish principal, issuer, delegate, approver and accountable reviewer; claims of authority require supporting references.',[1,4,8],[
    ('Who may issue this mandate on the principal\'s behalf and under which authority reference?', 'authority', 'issuer_ref|principal_ref|authority_basis_ref|verification_state'),
    ('What evidence records the delegate\'s acceptance or refusal of the stated revision?', 'evidence', 'acceptance_ref|accepted_revision|acceptance_state|observed_at'),
    ('Who remains accountable for reviewing the entrusted work and its effects?', 'ownership', 'accountable_role|reviewer_ref|responsibility_scope'),
    ('How is disputed or missing authority represented before the mandate can be relied on?', 'exception', 'dispute_ref|unknown_reason|reliance_block|resolution_owner')],
    [('Authority evidence','Issuer, authority basis, approval and verification state; identity authentication alone is insufficient.','object','1'),('Acceptance evidence','Optional evidence while proposed; acceptance requirements depend on the adopting profile.','reference','0..n'),('Accountability binding','Role-based owner and reviewer references, with no commercial owner embedded in the model.','object','1')], 'Entrustment evidence record')

b = bundle('entrusted-scope','Entrusted work and scope','Record why work was entrusted and the action-resource limits.','Purpose and scope must remain more precise than an instruction or advertised capability.',[2,3,8])
finding(b,'purpose-outcome','Purpose and outcomes','Entrusted objective','Describe the intended result and completion criteria without importing the task plan or claiming success.',[3,8],[
    ('What bounded objective is entrusted to the delegate?', 'definition', 'objective|purpose_ref|excluded_objectives'),
    ('Which deliverables and acceptance criteria define completion of this entrustment?', 'requirement', 'deliverable_refs|acceptance_criteria|acceptance_owner'),
    ('Which task or case references supply context without transferring their ownership?', 'composition', 'work_context_refs|reference_versions|boundary_notes'),
    ('Which ambiguity in the objective requires clarification before consequential work?', 'decision', 'ambiguity|clarification_owner|pause_condition')],
    [('Entrusted objective','Purpose and intended result stated independently of tool commands.','text','1'),('Completion criteria','Candidate criteria and authorized acceptance role; results remain externally evidenced.','object','1'),('Work context references','Optional separately mastered tasks or cases.','reference','0..n')], 'Entrusted objective record')
finding(b,'action-scope','Action and resource boundaries','Permitted and prohibited work','Represent explicit action-resource pairs and exclusions. Missing scope is unknown, not unrestricted.',[2,3,7],[
    ('Which exact action-resource pairs are within this mandate?', 'constraint', 'allowed_pairs|resource_refs|action_vocabulary'),
    ('Which prohibitions still apply even when a broad objective suggests an action?', 'security', 'prohibited_pairs|restriction_basis|governing_policy_refs'),
    ('Which recipient, tenant or resource audience limits apply to each permission?', 'access', 'audience_refs|tenant_ref|recipient_limits'),
    ('How will a binding avoid unintended combinations when projecting paired permissions?', 'interoperability', 'mapping_profile|pair_preservation_rule|loss_report_ref')],
    [('Permission pairs','Proposed collection of action, resource and audience tuples, not a Cartesian expansion of unrelated arrays.','collection','1..n'),('Explicit exclusions','Prohibitions and policy references; empty means no exclusions recorded, not universal permission.','collection','0..n')], 'Scope matrix')

b = bundle('conditions-oversight','Conditions and oversight','Bind resource limits, obligations and human decision points to the mandate.','Conditions narrow entrusted work and identify when the delegate must stop for review.',[3,7,8])
finding(b,'constraints-budget','Conditions and limits','Bounded resources and context','Proposed profile conditions can include expenditure, count, duration, data purpose and operating context; enforcement is external.',[2,3,7],[
    ('Which resource ceilings apply and what units and aggregation windows define them?', 'measurement', 'limit_value|unit_or_currency|window|aggregation_scope|budget_master_ref'),
    ('Which time, location, data-use or environmental conditions restrict the entrusted work?', 'spatial', 'condition_expression|jurisdiction_or_location_ref|context_source|purpose_limit'),
    ('Which duties must be satisfied before a permission may be exercised?', 'requirement', 'duty_refs|satisfaction_evidence_ref|ordering_rule'),
    ('What happens when a budget observation is stale, a unit is unknown or concurrent delegates share a ceiling?', 'exception', 'freshness_limit|unknown_rule|reservation_authority_ref|stop_condition')],
    [('Limit definitions','Ceiling, unit, aggregation scope and period; no balance or reservation engine is owned here.','collection','0..n'),('Contextual conditions','Conditions and external evidence source, including explicit unknown handling.','collection','1..n'),('Duty references','Optional prerequisite evidence references; the responsible process performs the duty.','reference','0..n')], 'Mandate conditions record')
finding(b,'oversight-gates','Review and escalation','Human review requirements','Specify review gates and escalation roles at policy level; an escalation cannot itself expand authority.',[3,8],[
    ('Which proposed effects require an authorized reviewer before proceeding?', 'decision', 'review_trigger|effect_class|reviewer_role|approval_ref'),
    ('What exact mandate revision and proposed action must a review decision bind?', 'validation', 'mandate_revision|action_digest_or_ref|review_validity|review_scope'),
    ('Which unavailable-reviewer or emergency conditions require pause or refusal?', 'exception', 'unavailable_rule|emergency_policy_ref|refusal_reason'),
    ('Where are incidents, complaints or conflicting instructions referred for resolution?', 'process', 'escalation_owner|case_ref|stop_rule|resolution_ref')],
    [('Review gate definitions','Triggers, authorized reviewer, binding requirements and validity; no automatic approval from silence.','collection','1..n'),('Escalation references','External incident and review process references; dangerous matters remain policy-only.','reference','0..n')], 'Oversight schedule')

b = bundle('delegation-chain','Delegation and authority bindings','Record subdelegation limits and credential mappings without creating authority by copying context.','The chain of entrustment is separate from historical actor claims and technical access.',[1,2,4,6])
finding(b,'subdelegation','Subdelegation conditions','Permitted onward entrustment','A child mandate is a distinct relationship. Proposed attenuation rules require explicit permission and evidence of no widening.',[1,3,4],[
    ('Does this mandate explicitly allow onward delegation and to which delegate class?', 'authority', 'subdelegation_allowed|eligible_delegate_refs|authority_evidence_ref'),
    ('Which parent revision and depth or expiry bounds must a child mandate preserve?', 'relationship', 'parent_mandate_ref|parent_revision|maximum_depth|child_interval'),
    ('What evidence supports that a proposed child does not widen scope, budget or duties?', 'validation', 'attenuation_review_ref|scope_comparison_ref|shared_budget_ref|unresolved_terms'),
    ('How are cycles, missing ancestors and parent withdrawal handled without treating actor history as permission?', 'security', 'chain_status|cycle_check_ref|parent_status_source|reliance_rule')],
    [('Subdelegation rule','Default is not allowed until explicit authority is recorded; this is a proposed adoption rule.','object','1'),('Parent mandate binding','Absent for a root mandate; referenced parents are separately versioned.','reference','0..1'),('Child mandate references','Optional independently governed children, never embedded authority expansion.','reference','0..n')], 'Delegation lineage record')
finding(b,'credential-binding','Technical authorization alignment','Mandate to credential references','Record external authorization bindings and discrepancies; never store bearer secrets or equate capability with permission.',[1,2,6,7],[
    ('Which external grant or credential reference is bound to this mandate revision?', 'interoperability', 'grant_ref|credential_metadata_ref|issuer|binding_profile|mandate_revision'),
    ('Which evidence distinguishes the current actor from the represented principal?', 'identity', 'current_actor_ref|represented_subject_ref|binding_evidence'),
    ('What authorization decision reference shows the actual allowed subset for a proposed action?', 'evidence', 'decision_ref|requested_scope_ref|granted_scope_ref|decision_time'),
    ('What prevents a handoff, prompt or credential refresh from silently widening the mandate?', 'constraint', 'renewal_rule|mapping_version|scope_change_review_ref|handoff_ref')],
    [('Authorization references','Non-secret references to external grant, decision and credential metadata only.','reference','0..n'),('Binding profile','Versioned mapping and loss report; unresolved semantics block reliance.','object','0..1')], 'Authorization binding record')

b = bundle('validity-change','Validity and change','Record effective intervals, change decisions and withdrawal observations.','Mandate state and downstream enforcement are separate and can diverge.',[3,5,6])
finding(b,'effective-validity','Time and state','Mandate effectiveness','Keep asserted status, effective interval and observation freshness distinct. Missing expiry is unresolved unless a profile explicitly governs it.',[3,6],[
    ('When does this mandate revision become effective and when must it stop being relied on?', 'temporal', 'effective_from|effective_until|timezone_offset|expiry_basis'),
    ('What evidence supports the asserted state as proposed, active, suspended, ended or disputed?', 'state', 'asserted_state|state_basis_ref|effective_time|observed_at'),
    ('Which prerequisites and approvals must be current for reliance at a particular time?', 'requirement', 'prerequisite_refs|approval_validity|status_freshness_rule'),
    ('How are clock uncertainty, missing status and offline operation handled?', 'quality', 'clock_uncertainty|maximum_status_age|offline_policy_ref|reliance_block')],
    [('Effectiveness assertion','State, time interval, basis and observation timestamps; descriptive, not a runtime verdict.','object','1'),('Freshness rule','Maximum tolerable observation age and unknown-state handling in the adopting profile.','object','1')], 'Validity assertion record')
finding(b,'amend-withdraw','Amendment and withdrawal','Revision and termination evidence','Record changes and end-of-authority decisions without claiming that credentials, running work or past effects were undone.',[4,5,6],[
    ('Who authorized an amendment, suspension, renewal or withdrawal and for which effective time?', 'authority', 'change_actor_ref|decision_ref|change_type|effective_at'),
    ('Which predecessor revision does the change supersede and how are conflicting edits detected?', 'lifecycle', 'predecessor_revision|expected_revision|conflict_record_ref'),
    ('Which downstream systems or child mandates require notification and what acknowledgements exist?', 'event', 'notification_targets|notice_refs|acknowledgement_refs|propagation_unknowns'),
    ('Which work or effects remain in flight after withdrawal and who owns stopping or remedying them?', 'process', 'inflight_run_refs|stop_decision_ref|remedy_owner|unconfirmed_effects')],
    [('Change record','Versioned change decision and its effective and recorded times.','object','1'),('Propagation evidence','Optional external notification and status evidence; lack of acknowledgement stays unknown.','reference','0..n')], 'Mandate change record')

b = bundle('evidence-assurance','Evidence and assurance','Link observation evidence and profile review without claiming operational compliance.','Review needs traceable assertions, limited disclosure and visible uncertainty.',[4,6,7,8])
finding(b,'evidence-accountability','Evidence and disclosure','Mandate evidence index','Reference execution and review evidence while retaining source, observation time and recipient-specific disclosure rules.',[4,6,8],[
    ('Which run or decision evidence cites the mandate revision used at the time?', 'provenance', 'run_refs|decision_refs|mandate_revision|assertion_source'),
    ('Which observed departures from the mandate are confirmed, disputed or still unknown?', 'quality', 'departure_ref|assessment_state|contrary_evidence_refs|review_owner'),
    ('Who may see the principal, scope and evidence fields for a stated purpose?', 'privacy', 'recipient_role|purpose|field_restrictions|redacted_view_ref'),
    ('Which retention, hold and disposal rules apply to mandate evidence and references?', 'retention', 'retention_policy_ref|hold_ref|disposal_authority|tombstone_rule')],
    [('Evidence references','Evidence master IDs and revisions with author and observed time; a digest establishes integrity, not truth.','reference','0..n'),('Disclosure and retention bindings','Profile policies for payload minimization, holds and minimal lawful continuity.','object','1')], 'Mandate evidence index')
finding(b,'profile-assurance','Profile and conformance','Adoption limits and mapping review','Pin the adopting profile, mapping versions and unresolved tests; a machine-valid research document is not an executable mandate schema.',[2,3,7,8],[
    ('Which profile defines vocabulary, conflict precedence and unknown handling for this mandate?', 'classification', 'profile_ref|profile_version|conflict_strategy|unknown_rule'),
    ('Which mappings preserve meaning and which extensions or losses remain unresolved?', 'interoperability', 'mapping_refs|unsupported_terms|loss_report_ref|extension_namespace'),
    ('What evidence tests expired, disputed, stale, over-budget and revoked-parent cases?', 'validation', 'fixture_refs|expected_outcomes|test_report_refs|unverified_cases'),
    ('Which legal, sector or safety assumptions still need qualified review before use?', 'constraint', 'applicability_assumptions|qualified_reviewer|open_holds|review_due')],
    [('Adoption profile','Required before operational use; profile governs trust, conflict rules and local semantics.','reference','1'),('Conformance evidence','Optional references to future instance tests, mappings and review decisions.','reference','0..n')], 'Profile assurance record')

function_rows = [
    ('register-proposal','Register mandate proposal','Principal and delegate references; bounded objective; proposed terms','Proposed mandate revision or unresolved-reference report','Create a local proposed record only; no grant, token or executable authority is issued.',[1,4,8]),
    ('record-authority','Record authority evidence','Mandate revision; issuer basis; acceptance or refusal evidence references','Attributed authority evidence or refusal to attach unbound evidence','Attach evidence to an exact revision; do not authenticate parties or decide legal authority.',[1,4,8]),
    ('revise-terms','Propose revised terms','Expected revision; proposed scope and conditions; change rationale','New proposed revision or concurrency conflict','Retain predecessor linkage and route material scope changes to the responsible reviewer; no automatic activation.',[2,3,4]),
    ('link-child','Link proposed child mandate','Parent and child references; explicit onward-delegation basis; external attenuation review','Qualified child reference or unresolved-chain report','Record relationship evidence only; do not issue child authority or calculate enforceable permissions.',[1,3,4]),
    ('record-withdrawal','Record withdrawal evidence','Authoritative decision reference; effective time; downstream acknowledgement references','Withdrawal assertion and unresolved propagation list','Record local status evidence; do not revoke tokens, cancel runs or undo prior effects.',[5,6]),
    ('inspect-completeness','Inspect record completeness','Mandate revision; selected profile; evidence and mapping references','Missing-field, stale-evidence and unresolved-reference report','Read-only structural review; no runtime permission, legal-validity or conformance verdict.',[2,6,7,8])
]
functions = []
for key,name,inputs,outputs,effect,rr in function_rows:
    functions.append(dict(id=key,name=name,description='Proposed local record operation, not implemented by this research package.',inputs=inputs.split('; '),outputs=[outputs],preconditions=['Caller has purpose-limited record access under the adopting Dimension policy.', 'Exact mandate identity, expected revision and evidence provenance are supplied; otherwise refuse or return unknown.', 'Authority-sensitive changes require a separately authorized decision reference.'],effects=[effect,'Record attribution and revision history subject to retention and disclosure policy.'],source_refs=refs(*rr)))

composition = []
for target,purpose,rr in [
    ('WM-AI-002','Candidate reference binding to the delegate master; registry parent is not inheritance. No agent lifecycle owned here.',[1,4]),
    ('WM-AI-004','Optional execution evidence references; run planning, execution, costs and audit trail remain in the run master.',[4,8]),
    ('WM-AI-005','Optional configuration version reference. Configuration text cannot amend authority.',[2,7]),
    ('WM-AI-016','Optional handoff reference carrying mandate identity; message transfer is not delegation authorization.',[1,4]),
    ('WM-AI-017','Optional tool description reference; interface capability is separate from permitted use.',[2,7])]:
    composition.append(dict(target=target,relation='REFERENCE',purpose=purpose+' Instance profiles must resolve and pin required bindings; no runtime dependency is installed by this draft.',required=False,source_refs=refs(*rr)))
for target,purpose,rr in [('RFC 8693','Conceptual current-actor and subject mapping, not actor-history authorization.',[1]),('RFC 9396','Conceptual fine-grained authorization details mapping with pair preservation.',[2]),('ODRL 2.2','Conceptual policy terms only; conflict and unknown rules need a specified profile.',[3]),('PROV-O','Provenance alignment; provenance cannot establish current permission.',[4])]:
    composition.append(dict(target=target,relation='ALIGN',purpose=purpose+' No conformance claim.',required=False,source_refs=refs(*rr)))

service = {
    'dimension': {'owner_package_requirements':['Identify an accountable mandate steward, authority reviewer and evidence custodian by role and master reference.','Declare trust domain, profile version, effective-time rules and authority verification responsibilities.','Declare disclosure, retention, conflict resolution and external enforcement responsibilities before operational adoption.'], 'namespace_guidance':'Separate mandate, revision, artifact and external party namespaces. Preserve issuer-qualified identifiers; no dates as identity. Local extensions require governed names and review.', 'registry_links':['vr.wm-ai-015','WM-AI-002 candidate delegate binding','Adopting Dimension profile and authority registry']},
    'canon_and_patch': {'canonicalization_rules':['Keep original evidence and normalized projections distinguishable; record profile version and mapping losses.','Preserve exact action-resource pairing, units, issuer namespaces and effective times; do not normalize away authorization distinctions.'], 'patch_rules':['Require expected revision, authorized change basis, author, rationale and affected scope; concurrent edits yield a conflict.','A principal or delegate replacement requires the profile continuity test; widening authority requires a new reviewed revision, never a silent patch.'], 'compatibility_rules':['Unknown conditions, unsupported vocabulary or unresolved policy conflicts block reliance. This is a proposed adoption rule, not a claim about every aligned standard.','Schema-valid projections do not prove equivalent permissions; require profile-specific mapping tests.']},
    'artifact_rules': {'identity_priority':['Authoritative master-system identifier','Governed global identifier or IRI','Dimension-assigned UUID or ULID'], 'timestamp_rule':'Use RFC 3339 with seconds and explicit offset or Z; preserve effective event time separately from observation and ingestion time, with uncertainty when relevant.', 'serial_naming_rule':'Use a stable mandate identifier, artifact role and revision sequence; a filename or timestamp never replaces master identity.', 'integrity_rule':'Record digest algorithm, bytes covered and origin reference for immutable revisions; external signature verification remains a referenced service. Never retain bearer tokens, private keys or credential payloads in mandate artifacts.'},
    'policies':['Mandate data is descriptive and must not be interpreted as a command to execute or an independently sufficient authorization.','Missing authority, stale status, unresolved conflicts and unsupported conditions are explicit unknowns that prevent reliance under the proposed profile.','Keep dangerous activity at policy level; adoption requires qualified sector and safety review.','No automatic subdelegation, scope expansion, approval by silence or emergency override. Record separately authorized exceptions with scope and expiry.','Minimize personal data and secret-bearing references. Retain necessary history only under an applicable policy, not indefinitely.'],
    'crud': {'read':['Authenticate purpose and recipient role; return a field-limited view with revision, evidence age and uncertainty.'], 'create':['Create a proposed mandate with stable identity, referenced parties, objective and declared unknowns; creation does not activate authority.'], 'update':['Require optimistic revision matching and evidence for authority-sensitive changes; preserve predecessor linkage and unresolved propagation state.'], 'delete':['Retire or supersede mandate records according to the adopting Dimension retention and hold policy; the designated record custodian owns payload deletion and minimal lawful tombstones. Deletion does not revoke credentials, erase external evidence or cancel effects.','Respect approved erasure or redaction of personal payloads; keep only lawful minimal reference continuity and record disposition evidence.']},
    'roles':[{'name':n,'responsibilities':[r]} for n,r in [('Principal','Identifies intended work and the basis for entrustment.'),('Authorized issuer','Provides evidence of authority to issue or change terms.'),('Delegate','References the accepted revision and reports uncertainty or departures.'),('Authority reviewer','Reviews scope, exceptions and material changes without relying solely on technical access.'),('Mandate steward','Maintains identifiers, revisions, profiles and quality.'),('Evidence custodian','Controls disclosure, retention and disposition of local evidence.')]],
    'access': {'default_rule':'Deny access unless recipient purpose and role are authorized by the adopting Dimension; access to read or edit a mandate never grants authority to perform the entrusted work.', 'scopes':['bundle','layer','finding','artifact'], 'exceptions':['Any exceptional access needs an authorized, time-limited basis and minimal disclosure; unknown authority is not an exception.'], 'audit_requirements':['Reference attributable access and change events in the external audit master, including denied attempts and redactions.','Keep reviewer decisions bound to exact mandate revisions; log evidence references without bearer secrets.']},
    'agents_bootstrap': {'filename':'AGENTS.md','required_fields':['Name','Type','Specification URL','Storage type URL','Interface URL','Processes URL'],'read_order':['Nearest owner and Dimension policies','AGENTS.md','spec.yaml and visible research holds','Pinned authority and adoption profile','Current mandate revision and evidence references']}
}
checklist = [
    ('identity','covered','Stable relationship identity and revision; distinct party and credential references.'),
    ('lifecycle','covered','Proposed, accepted, active, disputed, suspended and ended assertions; changes require evidence.'),
    ('relationships','covered','Principal, delegate, parent and child mandates, run and handoff references.'),
    ('temporal','covered','Effective interval, observation age, propagation and uncertain clocks.'),
    ('provenance','covered','Attributed evidence and revision references do not prove current authority.'),
    ('ownership','covered','Role-based stewardship and authority review; external masters retain their own functions.'),
    ('validation','gap','Research schema is provided; nested instance schema, executable semantics and fixtures remain to be developed.'),
    ('access','covered','Purpose-limited views at all four structural scopes and separation from execution authority.'),
    ('retention and deletion','covered','Profile-owned disposal, holds, redaction and minimal lawful tombstones.'),
    ('interoperability','gap','Conceptual alignments only; profile mappings and loss tests remain unimplemented.'),
    ('direct properties','covered','Purpose, permitted work, conditions, budget and effective state are nonphysical properties.'),
    ('physical measurements','not-applicable','The relationship has no mass, dimensions or physical sensing; contextual ceilings can still have units.'),
    ('recognition and observation','covered','Evidence source, observation age and unknown state are explicit.'),
    ('capabilities and actions','covered','Proposed local record operations are distinct from external delegated execution.'),
    ('authority and safety','covered','No implied onward authority or dangerous operational instructions; qualified review remains required.'),
    ('independent review','gap','Single-provider waiver; local no-tools audit cannot substitute for independent external review.'),
    ('source verification','gap','Selected web-service excerpts reviewed; direct HTTP unattempted under reported sandbox restriction and current errata not fully checked.')
]
coverage = {'claim':'Proposed source-grounded structure for one bounded agent delegation relationship. Coverage is reviewable and profile-dependent, not a universal mandate schema, legal instrument or executable authorization system.','confidence':'medium','checklist':[dict(dimension=d,status=s,notes=n) for d,s,n in checklist], 'known_omissions':['Nested instance schema, units vocabulary, mapping implementations and executable adoption tests.','Qualified jurisdiction and sector review, including authority, consent, privacy and safety requirements.','Trust establishment, budget reservation, enforcement and revocation propagation implementation remain external.','Independent external review and current source/version/errata verification.'], 'conflicts':[], 'regional_assumptions':['No jurisdiction is assumed; authority and legal effect require the adopting profile and qualified review.','NIST guidance supplies conceptual context and is not a universal legal obligation.'], 'adversarial_checks':['Challenge whether an authentic credential or valid signature proves the principal authorized the entrusted objective.','Challenge child mandates that expand scope, exceed shared ceilings or outlive withdrawn parents.','Challenge stale active status, missing clocks, concurrent edits and unacknowledged downstream withdrawal.','Challenge prompts, handoffs and historical actor claims being mistaken for authority.','Challenge Cartesian expansion of action-resource pairs, empty restrictions and unknown policy semantics.']}
result = dict(schema_version='1.0.0',model=model,sources=sources,structure={'bundles':bundles},functions=functions,composition=composition,service_layers=service,coverage=coverage)
write('codex.result.json',result)
write('codex.manifest.json',dict(contract_version='1.0.0',model_id='WM-AI-015',provider='codex',status='complete',completed_at=NOW,output='codex.result.json',output_sha256=hashlib.sha256((HERE/'codex.result.json').read_bytes()).hexdigest(),mode='source-grounded-local-authoring',independent_external_review=False))
write('provider-attempts.json',dict(model_id='WM-AI-015',sequence=92,recorded_at=NOW,policy='single-provider-waiver',policy_path='research/provider-policy.json',owner_override='Skip external passes; complete exactly this model locally.',providers=[dict(provider=p,status='skipped',attempt_count=0,result_admitted=False,reason='Owner override under the existing single-provider waiver.') for p in ('claude','grok')]))
with (ROOT/'planning/VERCY-UNIFIED-MEGA-REGISTRY.csv').open(encoding='utf-8-sig',newline='') as f:
    registry = next(r for r in csv.DictReader(f) if r['model_id']=='WM-AI-015')
with (ROOT/'planning/VERCY-MODEL-RELATIONS.csv').open(encoding='utf-8-sig',newline='') as f:
    relations = [r for r in csv.DictReader(f) if 'WM-AI-015' in r.values()]
write('registry-context.json',registry)
write('relationship-context.json',relations)
(HERE/'codex.prompt.md').write_text('# Frozen research context\n\nExactly WM-AI-015, sequence 92. No external provider attempts. Local package only; no shared writes.\n\n## Registry context\n\n'+json.dumps(registry,indent=2)+'\n\n## Known relations\n\n'+json.dumps(relations,indent=2)+'\n\nRegistry parent WM-AI-002 is reconciled as a candidate reference, not inheritance.\n\n## Previous-version material (non-authoritative)\n\nNo legacy_alias or existing_spec_ref in the registry row. No matching card supplement found.\n\n## Machine-gate preflight\n\nFollow repository schema, source grounding and visible review holds.\n',encoding='utf-8')
write('source-http-checks.json',dict(model_id='WM-AI-015',method='Not attempted in sandbox under owner-reported direct HTTP restriction; prepared checker is for coordinator execution.',source_count=len(sources),attempt_count=0,http_200_count=0,sources=[dict(source_id=s['id'],url=s['url'],checked_at=None,http_status=None,status='not-attempted',reason='Owner reports direct HTTP blocked in sandbox; no response measured.') for s in sources]))
checker=(ROOT/'research/runs/wm-pol-017/check_sources.py').read_text(encoding='utf-8').replace('WM-POL-017','WM-AI-015')
(HERE/'check_sources.py').write_text(checker,encoding='utf-8')
print('Serialized WM-AI-015 only: 8 sources, 6 bundles, 12 layers, 12 findings, 48 questions, 12 artifacts, 6 functions.')
