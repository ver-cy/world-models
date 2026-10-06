"""Serialize this model's locally authored research; never mutate shared files."""
import csv
import hashlib
import json
from datetime import datetime, timezone
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
NOW = datetime.now(timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ')
MODEL = 'WM-XCT-030'

def write(name, data):
    (HERE/name).write_text(json.dumps(data, ensure_ascii=True, indent=2)+'\n', encoding='utf-8')

def refs(*ids):
    return [f'SRC-{i:03d}' for i in ids]

bibliography = [
    ('WebSub', 'World Wide Web Consortium', 'https://www.w3.org/TR/2026/REC-websub-20260602/', 'Recommendation 2026-06-02', 'standard', 'Sections 1, 5, 7 and 8: subscription identity, verified intent, leases and distribution security.'),
    ('RFC 8030: Generic Event Delivery Using HTTP Push', 'Internet Engineering Task Force', 'https://www.rfc-editor.org/rfc/rfc8030', 'RFC 8030, December 2016', 'standard', 'Sections 4-8: transport resources, TTL, urgency, replacement, receipts and endpoint privacy.'),
    ('MQTT Version 5.0', 'OASIS', 'https://docs.oasis-open.org/mqtt/mqtt/v5.0/os/mqtt-v5.0-os.html', 'OASIS Standard, 7 March 2019', 'standard', 'Sections 3.8, 4.6 and 4.7: subscription options, ordering and topic filters; protocol-specific alignment only.'),
    ('RFC 8639: Subscription to YANG Notifications', 'Internet Engineering Task Force', 'https://www.rfc-editor.org/rfc/rfc8639', 'RFC 8639, September 2019', 'standard', 'Sections 2-4 and 7: configured and dynamic subscriptions, filters, replay, state changes and authorization.'),
    ('RFC 8058: Signaling One-Click Functionality for List Email Headers', 'Internet Engineering Task Force', 'https://www.rfc-editor.org/rfc/rfc8058', 'RFC 8058, January 2017', 'standard', 'Sections 1, 3 and 6: authenticated one-click unsubscribe profile and distinction from link prefetch.'),
    ('Push API', 'World Wide Web Consortium', 'https://www.w3.org/TR/2026/WD-push-api-20261005/', 'Working Draft 2026-10-05; unstable, not a Recommendation', 'first-party-doc', 'Sections 3.4-4 and 7: push subscription, permission, endpoint refresh and deactivation. Draft evidence only.'),
    ('Web Content Accessibility Guidelines (WCAG) 2.2', 'World Wide Web Consortium', 'https://www.w3.org/TR/2024/REC-WCAG22-20241212/', 'Recommendation 2024-12-12', 'standard', 'Success criterion 2.2.4, level AAA: user control of interruptions with an emergency exception. Does not define a notification scheduler.'),
    ('RFC 5545: Internet Calendaring and Scheduling Core Object Specification (iCalendar)', 'Internet Engineering Task Force', 'https://www.rfc-editor.org/rfc/rfc5545', 'RFC 5545, September 2009', 'standard', 'Sections 3.2.19 and 3.3.5: timezone references and local date-time semantics; alignment for proposed quiet-window profiles.'),
    ('CloudEvents specification', 'Cloud Native Computing Foundation', 'https://raw.githubusercontent.com/cloudevents/spec/v1.0.2/cloudevents/spec.md', 'Repository release v1.0.2; wire specversion 1.0', 'standard', 'Context attributes id, source, type, subject, time and dataschema: event references and correlation, not delivery guarantees.'),
]
sources = [dict(id=f'SRC-{i:03d}', title=s[0], organization=s[1], url=s[2], version_or_date=s[3], source_type=s[4], primary_source=True, authority_tier=1 if s[4]=='standard' else 2, accessed_at=NOW, relevance=s[5]) for i,s in enumerate(bibliography,1)]

# Each row contains individually authored questions and candidate answer fields.
# These are research proposals informed by the sources, not normative source text.
findings = [
 ('attachment', 'Host attachment and scoped identity', (1,4,6),
  'Proposed mixin attachment to a host with zero or more interest entries. Keep host, local entry and transport subscription keys distinct; endpoint replacement need not replace the host preference.',
  [('identity','Which host and authoritative namespace identify this notification-interest entry?', ['host_ref','entry_id','master_namespace']),
   ('classification','Is the entry a human preference, a program subscription or a configured organizational interest?', ['subscriber_kind','profile_ref']),
   ('relationship','Which subscriber and receiver identities are bound here, and can they differ?', ['subscriber_ref','receiver_refs','delegation_ref']),
   ('validation','What evidence distinguishes a continuing local interest from a new transport subscription?', ['binding_history','continuity_decision','transport_ids'])],
  [('entry-id','identifier','1',True,'Host-scoped stable key, resolved with the master namespace.'),('binding-history','collection','0..n',False,'Versioned local-to-transport mappings; endpoint URLs are sensitive references, not universal identity.')],
  'Attachment and binding record'),
 ('authority', 'Intent, permission and content entitlement', (1,4,6),
  'Record separate evidence for requesting notifications, controlling a receiver and accessing event content. An opt-in or browser permission cannot by itself establish every authorization or legal basis.',
  [('authority','Who may create or change this interest on behalf of the subscriber?', ['actor_ref','delegation_ref','authority_evidence']),
   ('evidence','Which intent confirmation applies to this exact receiver and requested scope?', ['confirmation_ref','confirmed_scope','confirmed_at']),
   ('access','Which external authorization decision permits the receiver to see the selected event content?', ['access_decision_ref','policy_revision','decision_expiry']),
   ('exception','How is an administratively configured interest distinguished from a voluntary user preference?', ['creation_basis','profile_authority','user_control_limits'])],
  [('authority-links','collection','1..n',True,'References to scoped intent, delegation and access evidence; legal interpretation remains external.'),('permission-state','code','0..1',False,'Observed channel permission with observation time and origin scope.')],
  'Authority binding assessment'),
 ('event-scope', 'Event vocabulary and subject scope', (3,4,9),
  'Bind the interest to a publisher namespace, event class or stream and a pinned schema. Event facts remain in their master; a notification can summarize or reference them without becoming the occurrence.',
  [('definition','Which event vocabulary defines what this interest can select?', ['vocabulary_ref','vocabulary_revision','event_types']),
   ('composition','Which source, stream and subject references delimit the selection scope?', ['source_ref','stream_ref','subject_refs']),
   ('spatial','If location is a filter operand, which spatial reference and disclosure policy govern it?', ['spatial_operand_ref','spatial_system_ref','location_access_ref']),
   ('interoperability','How are unknown event types or incompatible schema revisions handled?', ['schema_ref','unsupported_type_policy','migration_ref'])],
  [('scope-binding','object','1',True,'Source namespace, vocabulary revision and optional subject constraints; not a copy of event payloads.'),('schema-ref','reference','0..1',False,'Pinned event schema or declared unknown value.')],
  'Event scope mapping'),
 ('filter', 'Filter expression and matching contract', (3,4,9),
  'Store a versioned selector with its language and evaluator reference. Matching and authorization are distinct. Wildcards, absent attributes and shared-group fan-out cannot be silently translated across protocols.',
  [('requirement','Which filter language and version interpret the stored selector?', ['language_ref','language_version','expression','evaluator_ref']),
   ('constraint','What is the declared result when a required attribute is absent, malformed or unknown?', ['missing_value_policy','invalid_value_policy','unknown_result_policy']),
   ('process','Does the binding request per-receiver fan-out, shared-group delivery or suppression of self-originated events?', ['fanout_mode','group_ref','self_event_policy']),
   ('quality','Which positive and negative examples demonstrate the intended match boundary?', ['fixture_refs','expected_match_results','reviewer_ref'])],
  [('selector','object','1',True,'Expression, dialect, revision and evaluator binding; never execute untrusted expressions during inspection.'),('filter-fixtures','collection','0..n',False,'References to examples with match, no-match or unknown expectations.')],
  'Selector review record'),
 ('channel', 'Receiver channel and endpoint binding', (1,2,6),
  'Bind delivery preferences to channel capabilities and protected endpoint references. Identity verification and a past successful contact are evidence with a time limit, not proof of permanent reachability.',
  [('relationship','Which channel binding maps this interest to a receiver endpoint?', ['channel_profile','endpoint_ref','receiver_ref','origin_scope']),
   ('security','Which proof and policy authorize the endpoint without exposing capability URLs or secret material?', ['verification_ref','secret_handle','endpoint_policy_ref']),
   ('temporal','When was reachability last observed and when must that evidence be refreshed?', ['observed_at','valid_until','health_evidence_ref']),
   ('exception','Which authorized fallback applies when the endpoint is unavailable or rotated?', ['fallback_binding_ref','fallback_authority_ref','rotation_ref'])],
  [('channel-binding','object','1..n',True,'Channel profile, private endpoint handle, receiver and origin scope.'),('endpoint-observation','reference','0..n',False,'References to dated channel observations; no network probing is a model operation.')],
  'Protected channel binding record'),
 ('presentation', 'Presentation and interruption controls', (6,7),
  'Proposed human-facing preferences include language, modality and content previews. The channel renderer owns display; the mixin records requested settings and evidence of support. Machine-only profiles may mark these fields inapplicable.',
  [('classification','Which human-facing or machine-only presentation profile applies?', ['presentation_profile','applicability_reason']),
   ('requirement','Which language, modality and assistive presentation preferences are requested?', ['language_preferences','modality_preferences','accessibility_profile_ref']),
   ('privacy','Which event details may appear in shared-device or lock-screen previews?', ['preview_policy_ref','redaction_profile_ref','device_context_ref']),
   ('validation','Which requested interruption controls are actually supported by the selected channel?', ['requested_controls','supported_controls','unsupported_control_disposition'])],
  [('presentation-preferences','object','0..1',False,'Requested language, modality and preview policy with explicit applicability.'),('support-evidence','reference','0..n',False,'Channel capability or accessibility review references; not an accessibility certification.')],
  'Presentation preference assessment'),
 ('schedule', 'Cadence, quiet windows and bounded batching', (7,8),
  'Proposed optional scheduling parameters express immediate, digest or quiet-window preferences. A pinned scheduling service resolves recurrence and civil-time ambiguity; these sources do not prescribe a universal batching policy.',
  [('temporal','Which timezone definition and recurrence policy give the quiet window its meaning?', ['timezone_ref','timezone_version','window_definition','ambiguity_policy']),
   ('process','When should selected events be immediate, delayed or summarized into a digest?', ['cadence_mode','digest_interval','max_delay','scheduler_ref']),
   ('constraint','What happens when a digest exceeds its size or age limit?', ['item_limit','age_limit','overflow_disposition']),
   ('decision','Which policy resolves a conflict between a recipient preference and an organizational schedule?', ['precedence_policy_ref','resolution_ref','effective_schedule_revision'])],
  [('schedule-preference','object','0..1',False,'Civil-time window or cadence, units, timezone and ambiguity policy.'),('batch-limits','object','0..1',False,'Proposed item and duration limits with overflow behavior; execution stays in the scheduler.')],
  'Schedule preference revision'),
 ('urgency', 'Urgency, expiry and override limits', (2,7),
  'Keep requested urgency, message freshness and subscription lease separate. A proposed emergency override requires a scoped policy and authority reference; high priority alone cannot establish authority to interrupt.',
  [('classification','Which urgency vocabulary and channel mapping apply to this interest?', ['urgency_vocabulary_ref','requested_urgency','channel_mapping_ref']),
   ('temporal','What maximum useful age limits a notification after its triggering event?', ['freshness_duration','age_anchor','expiry_policy_ref']),
   ('authority','Who may authorize an interruption override for a defined emergency class?', ['override_policy_ref','authorized_role','emergency_class_ref']),
   ('exception','What disposition applies when quiet hours would delay a notification beyond its useful lifetime?', ['delay_expiry_disposition','escalation_ref','decision_evidence'])],
  [('urgency-preference','object','0..1',False,'Urgency and freshness parameters, including duration units and time anchor.'),('override-ref','reference','0..1',False,'External authorized policy, not an executable emergency response or safety guarantee.')],
  'Urgency and freshness contract'),
 ('activation', 'Requested and confirmed lifecycle state', (1,4,6),
  'Track desired changes separately from externally confirmed activation, suspension or expiry. Lifecycle labels are profile-defined; a request acknowledgment does not necessarily mean the subscription is active.',
  [('state','What are the desired and observed subscription states under the selected profile?', ['desired_state','observed_state','state_profile','observed_at']),
   ('lifecycle','Which confirmation or rejection establishes the outcome of an activation request?', ['request_ref','outcome_ref','confirmation_method','rejection_reason']),
   ('temporal','Which accepted lease or validity interval governs renewal and expiry?', ['requested_lease','accepted_lease','lease_anchor','expires_at']),
   ('provenance','Which actor and evidence justify the latest state assertion?', ['actor_ref','evidence_ref','event_time','recorded_at'])],
  [('state-assertion','object','1',True,'Separate desired and observed states with profile, evidence and timestamp.'),('lease','object','0..1',False,'Requested and accepted validity; never infer a perpetual lease from missing evidence.')],
  'Subscription state assertion'),
 ('withdrawal', 'Withdrawal, suspension and endpoint replacement', (1,5,6),
  'Record unsubscribe or pause intent, local suppression preference and remote acknowledgment separately. A local stop request cannot retract already delivered content or guarantee that all in-flight messages have stopped.',
  [('lifecycle','Which entry, receiver, topic or list is the withdrawal intended to affect?', ['withdrawal_scope','request_ref','requested_at']),
   ('security','Which evidence separates an authorized unsubscribe action from a prefetched link or forged request?', ['intent_evidence_ref','channel_method','validation_result_ref']),
   ('event','Which acknowledgment establishes remote withdrawal and what remains in flight?', ['remote_outcome_ref','effective_at','in_flight_disposition','uncertainty']),
   ('constraint','Which renewal, resume or replacement request may proceed after a stop request without reviving it silently?', ['revision_precondition','new_authority_ref','replacement_binding','resume_policy_ref'])],
  [('stop-intent','object','0..n',False,'Scoped stop request and local desired suppression, separate from observed remote state.'),('replacement-links','collection','0..n',False,'Supersession links for transport bindings; no unauthorized endpoint reuse or automatic reactivation.')],
  'Withdrawal and replacement record'),
 ('replay', 'Replay, duplicates and overlap preferences', (3,4,9),
  'Declare retained-history and overlap preferences while keeping broker logs and deduplication execution external. A replay may be incomplete, and multiple subscriptions can select the same event.',
  [('temporal','What requested replay interval and available-history boundary apply?', ['requested_start','requested_stop','available_start','replay_capability_ref']),
   ('identity','Which event identity and scope are used to recognize duplicate selections?', ['event_identity_profile','source_namespace','event_id','deduplication_scope']),
   ('constraint','Should overlapping interests generate separate notifications, collapse them or defer the decision?', ['overlap_policy_ref','collapse_scope','unknown_overlap_disposition']),
   ('evidence','Which evidence reports replay completion, a gap or an unavailable retained history?', ['completion_ref','gap_ref','history_limit_ref','observed_at'])],
  [('history-preference','object','0..1',False,'Requested replay range, retained-content option and observed support.'),('overlap-policy','reference','0..1',False,'Pinned correlation or deduplication policy; no universal exactly-once claim.')],
  'History and overlap assessment'),
 ('outcomes', 'Delivery evidence and bounded failure policy', (2,3,4),
  'Reference delivery attempts, failures and channel receipts without owning their execution. Acceptance, transport receipt, rendering and human acknowledgment are different assertions; some may remain unknown.',
  [('evidence','What delivery evidence is available and which stage does each assertion actually prove?', ['attempt_refs','receipt_refs','evidence_stage','observed_at']),
   ('measurement','Which latency or failure measure is meaningful with its clock anchors, denominator and sample window?', ['metric_name','unit','time_anchors','sample_window','denominator']),
   ('exception','Which external retry or escalation policy handles failures within expiry and rate limits?', ['retry_policy_ref','retry_budget','expiry_limit','escalation_authority_ref']),
   ('quality','Which gaps prevent a claim that the subscriber received or acted on the information?', ['missing_evidence','clock_uncertainty','human_ack_ref','assurance_limit'])],
  [('outcome-refs','collection','0..n',False,'References to attempts and receipts with their assertion scope; no embedded transport state machine.'),('failure-policy-ref','reference','0..1',False,'Approved delivery-service policy; no execution authority follows from the link.')],
  'Delivery evidence index'),
 ('continuity', 'Revision provenance and data minimization', (1,2,6),
  'Proposed governance preserves preference provenance while limiting sensitive endpoint and interest data. Retirement, withdrawal and erasure have different effects; repository history is not a mandate for indefinite retention.',
  [('ownership','Which role owns the local preference record and which master owns its referenced endpoints?', ['local_steward_role','master_refs','responsibility_boundary']),
   ('provenance','What evidence and prior revision explain a changed topic, endpoint or preference?', ['prior_revision','change_reason','authority_ref','evidence_refs']),
   ('retention','Which retention schedule and lawful hold determine disposal of interest and endpoint data?', ['retention_policy_ref','hold_ref','disposal_due','disposal_owner']),
   ('privacy','What minimal suppression or tombstone evidence may remain without retaining unnecessary personal data?', ['minimal_record_profile','purpose_ref','expiry_rule','erasure_evidence_ref'])],
  [('revision-provenance','object','1',True,'Revision, actor role, authority reference and change reason; history access is restricted.'),('retention-binding','reference','1',True,'Adopting-Dimension policy governs preservation, lawful disposal and external execution.')],
  'Preference revision and disposition assessment'),
 ('mapping', 'Profile interoperability and conformance limits', (1,2,3,4,5,6,9),
  'A format-neutral profile maps local meanings to a chosen protocol without declaring protocols interchangeable. Unsupported fields and semantic loss require an explicit disposition before operational use.',
  [('interoperability','Which exact protocol, version and optional capabilities implement the selected profile?', ['protocol_ref','version','capability_set','binding_revision']),
   ('validation','Which conformance fixtures cover pending activation, withdrawal races, expiry and duplicate delivery?', ['fixture_refs','expected_results','test_run_ref','unverified_cases']),
   ('exception','Which local preferences cannot be represented by the target binding?', ['unsupported_fields','loss_report','rejection_or_degradation_decision']),
   ('requirement','Which dependencies must be resolved before the proposed model operations are enabled?', ['required_bindings','authority_checks','review_holds','activation_gate'])],
  [('binding-profile','object','1',True,'Protocol revision, option set, field mapping and loss report.'),('conformance-evidence','collection','0..n',False,'Executable evidence references; absent evidence remains an explicit operational hold.')],
  'Binding conformance assessment'),
]

groups = [
 ('interest', 'Interest attachment and authority', 'Identify the host-attached interest and the basis for managing it.', [0,1]),
 ('selection', 'Event selection contract', 'Express what is selected without owning event facts or the matching engine.', [2,3]),
 ('receiver', 'Receiver and presentation preferences', 'Bind a protected channel and describe supported recipient preferences.', [4,5]),
 ('timing', 'Timing and interruption preferences', 'Separate optional scheduling and urgency from execution and safety authority.', [6,7]),
 ('lifecycle', 'Subscription control evidence', 'Track desired and confirmed state through activation and withdrawal.', [8,9]),
 ('assurance', 'History and delivery assurance', 'Record replay limits, duplicate preferences and correctly scoped delivery evidence.', [10,11]),
 ('governance', 'Continuity and interoperability', 'Govern sensitive records and qualify profile mappings before operational use.', [12,13]),
]
bundles=[]
for key,name,description,indices in groups:
    layers=[]
    for n in indices:
        fkey,fname,sids,desc,questions,elements,artifact=findings[n]
        sr=refs(*sids)
        finding=dict(id='finding-'+fkey,name=fname,description=desc,source_refs=sr,
            questions=[dict(id=f'question-{fkey}-{i}',text=q[1],kind=q[0],answer_data=q[2]) for i,q in enumerate(questions,1)],
            data_elements=[dict(id=f'data-{fkey}-{e[0]}',name=e[0],description=e[4],value_kind=e[1],cardinality=e[2],required=e[3],source_refs=sr) for e in elements],
            artifacts=[dict(id='artifact-'+fkey,name=artifact,description='Proposed governed evidence projection for '+fname.lower()+'. Store references instead of duplicating target-owned records; restrict sensitive fields.',media_or_form=['Structured record','Human review projection'],serial=True,identity_strategy='Authoritative master-system identifier first; governed IRI second; Dimension-issued UUID or ULID third. Stable identity plus separate revision and time metadata.',source_refs=sr)],inline_only_rationale=None)
        layers.append(dict(id='layer-'+fkey,name=fname,description='Context for '+fname.lower()+'. Candidate fields require a binding-specific nested schema.',source_refs=sr,findings=[finding]))
    bundles.append(dict(id='bundle-'+key,name=name,description=description,rationale='Proposed reusable context concern for host-attached notification interests, preserving subject and execution boundaries.',source_refs=sorted(set(s for l in layers for s in l['source_refs'])),layers=layers))

composition_specs=[
 ('WM-REC-003','REFERENCE','Candidate optional Message binding: notification payloads, message identity and message lifecycle stay message-owned.',(2,9)),
 ('WM-ACT-015','REFERENCE','Candidate optional Occurrence / Event binding: point to triggering facts without reproducing event identity or lifecycle.',(4,9)),
 ('WM-XCT-002','REFERENCE','Candidate optional Access Contract / Consent binding: retain scoped authority references, never infer entitlement or legal consent from a subscription.',(1,4,6)),
 ('WM-PER-014','REFERENCE','Candidate optional Preference / Personal Profile binding: use only selected notification preferences and preserve general profile ownership.',(6,7)),
 ('WM-KNW-013','REFERENCE','Candidate optional rule binding: pin selector or precedence rule and operands; evaluator execution and generic rule lifecycle remain external.',(3,4)),
 ('WM-XCT-004','REFERENCE','Candidate optional Access Audit binding: reference access evidence without implementing or redefining an audit trail.',(4,6)),
 ('WebSub Recommendation 2026-06-02','ALIGN','Conceptual topic, callback, confirmation and lease mapping; requires independently tested adapter.',(1,)),
 ('MQTT Version 5.0','ALIGN','Conceptual topic-filter and subscription-option mapping; no end-to-end exactly-once guarantee.',(3,)),
 ('RFC 8639','ALIGN','Optional configured or dynamic notification subscription profile; network-management rules are not universal.',(4,)),
 ('RFC 8030 and Push API Working Draft 2026-10-05','ALIGN','Optional web push profile with protected endpoint and permission evidence; draft API support is not assumed.',(2,6)),
 ('RFC 8058','ALIGN','Optional one-click email withdrawal profile, distinct from arbitrary link retrieval and other channel methods.',(5,)),
 ('CloudEvents v1.0.2','ALIGN','Event envelope references and correlation only; source plus event id is scoped identity, not a delivery contract.',(9,)),
]

service={
 'dimension':{'owner_package_requirements':['Owner designated by the adopting Dimension as a role, never a brand or company name.','Declare host namespace, local interest master, transport bindings and their responsible roles.','Pin privacy, retention, access, scheduling and channel profiles before enabling operations.','Declare whether a profile is human-facing, machine-only or configured by organizational authority.'], 'namespace_guidance':'Use an owner-controlled namespace for host, local entry and artifact identities. Keep transport keys and sensitive endpoint handles in separately scoped bindings.', 'registry_links':['vr.wm-xct-030','Candidate references require version-pinned bindings; no global relation update is implied.']},
 'canon_and_patch':{'canonicalization_rules':['Preserve protocol case sensitivity, unknown values and distinctions between absent, false, denied and unobserved.','Keep local entry identity stable through revisions; transport replacement has its own identity and continuity evidence.'], 'patch_rules':['Require current revision and role-scoped authority for each change; reject stale writes and record the reason.','Record stop intent before considering resume or renewal; never overwrite a stop with a delayed activation observation.'], 'compatibility_rules':['Changing topic scope, receiver, precedence or authority requires an explicit migration review.','Lossy protocol projections cannot silently discard quiet windows, expiry, privacy controls or withdrawal state.']},
 'artifact_rules':{'identity_priority':['Authoritative master-system identifier in its namespace','Governed global identifier or IRI','UUID or ULID issued by the adopting Dimension'], 'timestamp_rule':'Time values use RFC 3339 with seconds and an explicit offset or Z. Record event time, effective time and observation or ingestion time separately. Recurring civil-time preferences also require a timezone definition and ambiguity policy.', 'serial_naming_rule':'Stable artifact key plus separate revision. Dates, addresses, endpoint URLs and filenames are not the sole identity.', 'integrity_rule':'Record digest, media type, issuer, retrieval context and revision where available. A digest proves byte continuity only, not delivery, authority or truth. Do not hash exposed capability tokens into public identifiers.'},
 'policies':['These are proposed local information operations, not implemented delivery functions. A binding may act only under separately established authority.','Treat interests, recipient endpoints, selectors and preview content as potentially sensitive. Publish no credentials or capability URLs.','Recheck external access and permission evidence under the applicable profile before dispatch; a stored match cannot authorize disclosure.','Emergency overrides require a defined class, authorized role and reviewable rationale; keep hazardous-subject handling at policy level.','Apply minimization to copies and history; preserve only justified evidence under a scoped retention policy.'],
 'crud':{'read':['Resolve host and record authority before reading; redact endpoint handles, event payloads and sensitive interest expressions according to scope.'], 'create':['Create a host-attached draft with stable identity, subscriber reference, proposed scope and authority evidence; draft creation does not subscribe a remote endpoint.'], 'update':['Use optimistic concurrency and attributable patches; separate requested state from observed remote facts and preserve supersession links.'], 'delete':['Retire local interests separately from remote unsubscribe and personal-data erasure. A Dimension-designated retention and disposal service executes deletion, checks holds and records minimal lawful tombstones; do not retain private endpoints indefinitely.']},
 'roles':[{'name':n,'responsibilities':[r]} for n,r in [('Dimension steward','Own the profile, namespace and risk acceptance; approve schema and semantic migrations.'),('Subscriber or authorized delegate','Express scoped preferences and withdrawal intent within evidenced authority.'),('Notification record custodian','Maintain revisions, evidence references and restricted access; never infer remote state from intent.'),('Channel operator','Own endpoint verification, dispatch, retries and receipt semantics in the external delivery service.'),('Privacy and access reviewer','Review data minimization, permission scope, disclosure and retention exceptions.'),('Conformance reviewer','Assess binding loss, fixtures, failures and unsupported protocol features.')]],
 'access':{'default_rule':'Deny by default; permit only purpose-bound access to the subscriber or authorized role. Endpoint capabilities, secrets and event payloads remain protected references.', 'scopes':['bundle','layer','finding','artifact'], 'exceptions':['Break-glass access or emergency override requires explicit scoped authority, expiry and recorded review; urgency alone is insufficient.','Recipient self-service access is limited to owned or delegated interests and cannot expose other receivers.'], 'audit_requirements':['Reference attributable access and mutation evidence with actor, purpose, object revision and time; external audit storage owns trail semantics.','Report missing evidence, stale permissions and unresolved recipients; redact tokens from logs and exports.']},
 'agents_bootstrap':{'filename':'AGENTS.md','required_fields':['Name','Type','Specification URL','Storage type URL','Interface URL','Processes URL'], 'read_order':['Read AGENTS.md and this specification, including publication holds.','Resolve the host, Dimension policy and pinned composition bindings before using candidate fields.','Inspect authority, evidence, current revision and unsupported features before proposing a change.']}
}

function_specs=[
 ('draft-interest','Draft an interest attachment','Create a reviewable local proposal for a scoped host attachment.', ['host_ref','subscriber_ref','scope_binding','authority_refs'],['draft_entry','validation_issues'],['A local draft is stored; no network subscription or delivery occurs.'],(1,4)),
 ('revise-preferences','Revise local delivery preferences','Prepare a versioned local change with explicit schedule, channel and presentation support gaps.', ['entry_id','expected_revision','preference_patch','authority_ref'],['new_revision_or_conflict','unsupported_preferences'],['Only the governed local preference record changes; channel and schedule execution remain external.'],(6,7,8)),
 ('record-state','Record a subscription state observation','Attach externally supplied activation, lease, rejection or suspension evidence to its exact binding.', ['entry_id','transport_binding','evidence_ref','observed_at','expected_revision'],['state_assertion_or_rejection','unresolved_state_conflicts'],['Add a scoped observation; do not turn a request acknowledgment into confirmed activation.'],(1,4,6)),
 ('record-withdrawal','Record withdrawal intent','Record the requested stop scope and identify the required external acknowledgment.', ['entry_id','stop_scope','authority_evidence','expected_revision'],['withdrawal_record','external_handoff_requirements'],['Set local desired stop state with evidence; no remote unsubscribe, deletion or recall is executed.'],(1,5,6)),
 ('link-outcome','Link delivery evidence','Index supplied channel evidence under a stated assertion stage without claiming human receipt.', ['entry_id','event_ref','attempt_or_receipt_ref','evidence_stage'],['evidence_link_or_rejection','assurance_gaps'],['Store references and limits; do not deliver, retry, replay or run a matching engine.'],(2,4,9)),
 ('assess-binding','Assess a proposed profile mapping','Compare required preference meanings with documented binding capabilities and supplied fixtures.', ['profile_revision','mapping_ref','capability_evidence','fixture_results'],['loss_report','unverified_cases','operational_hold_recommendation'],['Produce a local review record; no conformance certificate or runtime activation is issued.'],(1,3,4,9)),
]
functions=[dict(id='function-'+k,name=n,description=d+' Proposed and unimplemented.',inputs=inp,outputs=out+['Refusal or unresolved-evidence result'],preconditions=['Authorized local role and declared purpose.','Resolvable scoped references and current revision; otherwise refuse or report unknown.'],effects=effects,source_refs=refs(*sids)) for k,n,d,inp,out,effects,sids in function_specs]

checklist=[
 ('identity','covered','Host attachment, local key and external transport identity are distinct.'),
 ('lifecycle','covered','Desired and observed activation, withdrawal, expiry and replacement are separated.'),
 ('relationships','covered','Event, message, permission, rule and personal profile masters remain external; bindings are candidates.'),
 ('temporal','covered','Lease, event freshness, quiet windows, replay and observation time have separate anchors.'),
 ('provenance','covered','State observations and preference changes carry attributable evidence and revisions.'),
 ('ownership','covered','Role-based Dimension stewardship and channel custody are explicit.'),
 ('validation','gap','Research schema can be validated; nested instance schemas and executable profile fixtures remain to be built.'),
 ('access','covered','Intent, channel permission and event entitlement are distinct; endpoint capabilities are restricted.'),
 ('retention and deletion','covered','Disposal policy and minimal lawful suppression evidence are profile-dependent, not perpetual history.'),
 ('interoperability','gap','Standards alignments are conceptual; protocol translation and optional feature support need tests.'),
 ('direct properties','covered','Filter scope, channel, urgency, state and timing are nonphysical properties.'),
 ('physical measurement','not-applicable','The mixin is informational; physical properties belong to referenced subjects.'),
 ('recognition and observation','covered','Evidence stages and distinguishing identifiers prevent conflation with messages or commercial subscriptions.'),
 ('capabilities and behavior','covered','Local proposal and evidence operations have preconditions, refusal outputs and limited effects.'),
 ('regional applicability','gap','Privacy, communications law, mandatory notices and sector-specific emergency rules require qualified adoption review.'),
]
result=dict(schema_version='1.0.0', model=dict(registry_id='vr.wm-xct-030',model_id=MODEL,name='Notification / Subscription',entry_kind='mixin',purpose='Describe host-attached event interests, subscription control evidence and delivery preferences with explicit authority and channel limits.',scope_statement='A reusable information mixin attached to an identified host. Each interest entry carries scoped identity, selection and preference configuration, plus references to subscription and delivery evidence. It does not itself operate a notification service.',in_scope=['Host attachment and local interest identity, subscriber and receiver references.','Event selection parameters, channel preferences, timing, urgency and withdrawal intent.','Evidence of confirmed subscription state, delivery limits, profile mappings and record governance.'],out_of_scope=['Paid service subscriptions, billing, entitlement products and contract lifecycle.','Event truth, event registers, message payload lifecycle and recipient identity masters.','Network dispatch, subscription protocol execution, matching engines, scheduling, deduplication, replay, retries and enforcement.','Generic consent adjudication, legal service of notices, safety-critical alert certification and audit-trail implementation.'],boundary_notes=[dict(neighbor=t,distinction=p,source_refs=refs(*s)) for t,rel,p,s in composition_specs[:6]]+[dict(neighbor='Mixin versus standalone subscription entity',distinction='The registry mixin classification is retained. Local interest entries have keys only within a host attachment; independently managed transport subscriptions are referenced entities, not a new root owned by this mixin.',source_refs=refs(1,4,6))]),sources=sources,structure={'bundles':bundles},functions=functions,composition=[dict(target=t,relation=rel,purpose=p,required=False,source_refs=refs(*s)) for t,rel,p,s in composition_specs],service_layers=service,coverage=dict(claim='Proposed source-grounded notification-interest mixin spanning user and program subscriptions. Reviewed selected primary technical sources; legal profiles, direct HTTP verification, executable bindings and independent review remain open.',confidence='medium',checklist=[dict(dimension=d,status=s,notes=n) for d,s,n in checklist],known_omissions=['No independent second-provider review; local self-audit cannot replace it.','No executable instance schemas, matching engine, scheduler, protocol adapter or tested conformance fixtures.','Direct HTTP checks were not attempted because the owner reports sandbox blocking; no measured HTTP status or body digest is available. Browser retrieval is documented separately.','No legal, jurisdictional, channel-specific marketing or safety-critical emergency compliance conclusion.','Quiet-hour precedence, batching, multi-device behavior, shared subscriptions and mandatory notices need adoption-specific profiles.'],conflicts=[],regional_assumptions=['Technical standards provide protocol examples, not a universal legal regime.','Permission, intent verification and a lawful processing basis are distinct concepts; local qualified review supplies legal applicability.'],adversarial_checks=['A pending activation response must not defeat a newer stop intent.','Endpoint ownership or control must not be treated as event-content authorization.','Transport receipt and protocol QoS must not become proof of human reading or global exactly-once effects.','Unknown selector semantics, clock ambiguity or unsupported preferences must produce a visible gap rather than silent delivery.','Endpoint rotation and replay must not revive cancelled interests or leak one subscriber data to another.']))
write('codex.result.json',result)
write('codex.manifest.json',dict(contract_version='1.0.0',model_id=MODEL,provider='codex',status='complete',completed_at=NOW,output='codex.result.json',output_sha256=hashlib.sha256((HERE/'codex.result.json').read_bytes()).hexdigest(),mode='source-grounded-local-authoring',independent_external_review=False))
write('provider-attempts.json',dict(model_id=MODEL,sequence=217,policy='single-provider-waiver',policy_ref='research/provider-policy.json',recorded_at=NOW,owner_override='2026-10-06: skip external providers; local Codex research and separate no-tools audit.',providers=[dict(provider=p,status='skipped',attempt_count=0,result_admitted=False,reason='Owner instruction under the existing single-provider waiver.') for p in ('claude','grok')]))
with (ROOT/'planning/VERCY-UNIFIED-MEGA-REGISTRY.csv').open(encoding='utf-8-sig',newline='') as f:
    registry=next(r for r in csv.DictReader(f) if r['model_id']==MODEL)
with (ROOT/'planning/VERCY-MODEL-RELATIONS.csv').open(encoding='utf-8-sig',newline='') as f:
    relations=[r for r in csv.DictReader(f) if MODEL in (r['source_model_id'],r['target_model_id'])]
assert not registry.get('legacy_alias') and not registry.get('existing_spec_ref') and not relations
prompt='# Local Codex research boundary\n\nExactly WM-XCT-030, sequence 217. Only this run and its publication package may be written. External providers skipped by owner instruction; no shared updates or external actions.\n\n## Registry context\n\n'+json.dumps(registry,indent=2)+'\n\n## Known relations\n\n'+json.dumps(relations)+'\n\nThe ledger contains no incoming or outgoing rows for this model. All proposed composition links are candidates and require pinned adoption bindings.\n\n## Previous-version material (non-authoritative)\n\nNo legacy alias or previous specification is registered. The 2026-10-06 unreviewed card supplement was read only as a lead; see boundary-design.md for reconciliation.\n\n## Machine-gate preflight\n\nUse research/model-research.schema.json and repository validators. Preserve source and independent-review holds.\n'
(HERE/'codex.prompt.md').write_text(prompt,encoding='utf-8')
http=dict(model_id=MODEL,method='Not run locally: direct HTTP checks are blocked according to the owner instruction. check_sources.py is prepared for coordinator execution outside the sandbox.',source_count=len(sources),http_200_count=0,attempted_count=0,sources=[dict(source_id=s['id'],url=s['url'],checked_at=None,http_status=None,status='not-attempted-sandbox-restriction') for s in sources])
write('source-http-checks.json',http)
print('Serialized WM-XCT-030: 9 sources, 7 bundles, 14 layers, 14 findings, 56 questions, 14 artifacts, 6 functions.')
