"""Serialize this model's source-grounded research; no network or shared writes."""
import csv
import hashlib
import json
from datetime import datetime, timezone
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
NOW = datetime.now(timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ')

def write(name, data):
    (HERE/name).write_text(json.dumps(data, ensure_ascii=True, indent=2)+'\n', encoding='utf-8')

def refs(*numbers):
    return [f'SRC-{number:03d}' for number in numbers]

sources = []
source_rows = [
    ('MCP Tools', 'MCP', 'https://modelcontextprotocol.io/specification/2025-06-18/server/tools', '2025-06-18 selected profile; not asserted latest', 'standard', 'Tool declaration, discovery, input/output contracts, untrusted annotations and error channels.'),
    ('OpenAPI Specification v3.1.1', 'OpenAPI Initiative', 'https://spec.openapis.org/oas/v3.1.1.html', '3.1.1, 2024-10-24; selected profile, not latest', 'standard', 'Operation identity, parameter locations, response descriptions, security requirements and reference scope.'),
    ('Web of Things Thing Description 1.1', 'W3C', 'https://www.w3.org/TR/wot-thing-description11/', 'W3C Recommendation 2023-12-05', 'standard', 'Action affordances, input/output, forms, security definitions and contextual behavior declarations.'),
    ('JSON Schema Core', 'JSON Schema', 'https://json-schema.org/draft/2020-12/json-schema-core', 'Draft 2020-12 text dated 2022-06-16; not an IETF standard', 'schema', 'Dialect and resource identity, reference resolution, vocabulary support and bounded validation.'),
    ('JSON Schema Validation', 'JSON Schema', 'https://json-schema.org/draft/2020-12/json-schema-validation', 'Draft 2020-12 text dated 2022-06-16; not an IETF standard', 'schema', 'Assertions, annotations, required properties and explicit format-validation policy.'),
    ('RFC 9110: HTTP Semantics', 'IETF', 'https://www.rfc-editor.org/rfc/rfc9110.html', 'RFC 9110, June 2022', 'standard', 'HTTP-specific safe and idempotent semantics, conditional requests and response context.'),
    ('PROV-O: The PROV Ontology', 'W3C', 'https://www.w3.org/TR/prov-o/', 'W3C Recommendation 2013-04-30', 'ontology', 'Attribution, derivation, revision, generation and invalidation; conceptual provenance alignment.'),
    ('MCP Authorization', 'MCP', 'https://modelcontextprotocol.io/specification/2025-06-18/basic/authorization', '2025-06-18 selected HTTP transport profile; not asserted latest', 'standard', 'Separate transport authorization, resource audience and token handling; no credential payloads in descriptions.'),
]
for n, (title, org, url, version, kind, relevance) in enumerate(source_rows, 1):
    sources.append(dict(id=refs(n)[0], title=title, organization=org, url=url, version_or_date=version, source_type=kind, primary_source=True, authority_tier=1, accessed_at=NOW, relevance=relevance))

model = dict(
    registry_id='vr.wm-ai-017', model_id='WM-AI-017', name='Tool Description', entry_kind='entity',
    purpose='Describe one identifiable callable tool contract so an agent can assess applicability, required inputs, declared effects and authority dependencies before referring execution elsewhere.',
    scope_statement='One governed tool-description entity with separately identified revisions and optional implementation bindings. The root describes a callable capability, not an agent, invocation, server, physical tool or permission grant. The hierarchy and operations below are proposed local design, informed by selected open specifications, not their universal requirements.',
    in_scope=['Description identity, purpose, callable selection and bounded use cases.', 'Input and result contract declarations, dialects, examples, protocol bindings and error semantics.', 'Declared effects, uncertainty, risk, authority prerequisites, policy references and review evidence.', 'Description revision, provenance, discovery observations, retirement and conceptual interoperability mappings.'],
    out_of_scope=['Executable tool implementation, live invocation, scheduler, transport session, task execution or external side effects.', 'Credential issuance or storage, permission enforcement, consent decisions and authoritative access grants.', 'Agent instruction hierarchy, agent lifecycle, configuration ownership and handoff message semantics.', 'Runtime result records, audit trail masters, evaluator logic, incident handling and domain-specific safety certification.', 'Physical equipment identity or measurements; operational telemetry remains externally mastered.'],
    boundary_notes=[
        dict(neighbor='WM-AI-005 Prompt / Agent Configuration', distinction='Registry parent is a candidate contextual relationship, not accepted inheritance. A configuration may reference this description revision; configuration policy and instruction precedence stay outside this entity. No explicit relation-ledger rows exist for this model.', source_refs=refs(1,2)),
        dict(neighbor='Tool implementation and service binding', distinction='A description can have multiple reviewed bindings. Endpoint and operation references do not transfer implementation ownership or establish availability.', source_refs=refs(2,3)),
        dict(neighbor='Invocation, result and execution evidence', distinction='Contract and failure categories are local; individual arguments, outputs, execution state and side effects belong to external records.', source_refs=refs(1,6,7)),
        dict(neighbor='Authorization and policy authority', distinction='Required scopes, review gates and policy references describe prerequisites. They cannot mint permission, authenticate a caller or authorize execution.', source_refs=refs(2,8)),
        dict(neighbor='Schema resources and provenance records', distinction='Pin external schemas and evidence by identity and version. Local copies are projections with attribution, not new authoritative masters.', source_refs=refs(4,5,7)),
    ])

# Each tuple carries original design questions and candidate field names.
# These are proposed elicitation fields, not normative additions to cited standards.
items = [
('identity', 'Identity and purpose', 'identity-scope', 'Identity scope', 'descriptor-identity', 'Scoped description identity',
 'Keep the governed description ID, revision ID, protocol-local callable name and implementation reference separate. A display label is not a global identifier.', (1,2,7), [
 ('identity','Which master identifier and namespace identify this tool description independently of its callable name?', ['master_id','namespace','callable_name']),
 ('classification','What operation category and subject domain describe the tool without implying implementation inheritance?', ['operation_category','subject_domain','classification_scheme']),
 ('relationship','Which implementation or service references realize this description revision, if any?', ['implementation_refs','binding_ids','description_revision']),
 ('ownership','Which accountable role maintains the description and can approve identity changes?', ['maintainer_role','approval_policy_ref','identity_change_record'])]),
('identity', 'Identity and purpose', 'purpose-scope', 'Purpose and selection', 'selection-context', 'Applicability and limitations',
 'State the intended outcome, suitable requests and excluded uses. Selection guidance is descriptive content; it has no authority to override governing instructions.', (1,2,3), [
 ('definition','What user outcome does this callable capability support?', ['intended_outcome','capability_summary']),
 ('constraint','Which request classes are outside the documented use boundary?', ['excluded_requests','limitation_reason']),
 ('decision','Which conditions distinguish this tool from another tool with a similar name?', ['selection_conditions','alternative_refs','ambiguity_policy']),
 ('evidence','Which sanitized examples demonstrate appropriate and inappropriate selection?', ['positive_example_refs','negative_example_refs','example_review'])]),
('contract', 'Input and result contracts', 'input-contract', 'Input declaration', 'argument-contract', 'Typed arguments and schema interpretation',
 'Bind input constraints to an identified dialect and schema resource. Distinguish absent, null, default annotations, assertions and parameter serialization. Unknown vocabulary support is an explicit gap.', (2,4,5), [
 ('requirement','Which input schema, dialect and required vocabularies govern argument interpretation?', ['input_schema_ref','schema_digest','dialect_uri','required_vocabularies']),
 ('constraint','How are omitted, null and defaulted values distinguished for each parameter?', ['presence_rules','nullable_rules','default_policy']),
 ('interoperability','How are parameter location, encoding and units represented in each supported binding?', ['parameter_locations','encoding_rules','unit_conventions']),
 ('validation','Which input cases test required fields, unknown properties and boundary values?', ['input_fixture_refs','expected_verdicts','validator_profile'])]),
('contract', 'Input and result contracts', 'result-contract', 'Result declaration', 'result-semantics', 'Success and failure contract',
 'Describe successful payload forms and error channels separately. Missing output schema means no declared structural guarantee. Schema validity is not evidence that an operation succeeded or returned true information.', (1,2,5), [
 ('composition','Which structured fields, content forms and resource references can a successful result contain?', ['result_forms','output_schema_ref','resource_link_policy']),
 ('exception','How can a consumer distinguish protocol failure, tool failure, partial result and successful completion?', ['error_channels','failure_codes','partial_result_rules']),
 ('quality','What semantic evidence is needed beyond a schema-valid result?', ['semantic_checks','truth_limitations','external_evidence_refs']),
 ('privacy','Which result fields or examples require redaction or restricted disclosure?', ['sensitive_fields','redaction_profile','disclosure_class'])]),
('binding', 'Bindings and discovery', 'protocol-binding', 'Protocol binding', 'callable-binding', 'Explicit operation mapping',
 'Map the contract to a transport-specific operation without conflating a server with one tool. Preserve relative-reference bases, media types and context needed to interpret names. Binding remains optional for an abstract draft.', (2,3,4), [
 ('interoperability','Which protocol version and operation locator identify each supported callable binding?', ['protocol_version','operation_locator','base_uri']),
 ('relationship','Which schema and security references must resolve within the binding context?', ['schema_bindings','security_refs','resolution_base']),
 ('spatial','Which declared execution location or data-residency policy constrains a binding, if applicable?', ['location_declaration','residency_policy_ref','applicability_reason']),
 ('validation','Which mapping losses or unsupported extensions prevent interchangeable use of two bindings?', ['mapping_losses','unsupported_extensions','compatibility_verdict_ref'])]),
('binding', 'Bindings and discovery', 'discovery-freshness', 'Discovery observation', 'availability-context', 'Observed discovery and freshness',
 'Keep listing observations separate from description identity and runtime availability. Discovery may be paginated and context dependent; absence in one view does not prove deletion. Recheck changed material before use under the adopting policy.', (1,7), [
 ('provenance','Which source and observer produced the tool listing used for this description?', ['listing_source','observer_ref','snapshot_ref']),
 ('temporal','When was the listing observed and when does local policy require revalidation?', ['observed_at','revalidate_after','freshness_policy']),
 ('access','Which caller or visibility context limits interpretation of the observed tool list?', ['visibility_context_ref','listing_scope','redaction_state']),
 ('event','What evidence links a list-change notice to a reviewed description revision?', ['change_notice_ref','prior_revision','reviewed_revision'])]),
('behavior', 'Behavior and operational limits', 'effect-declaration', 'Declared effects', 'effect-contract', 'Effects, reversibility and trust',
 'Record claimed reads, writes, external contacts and reversibility with evidence status. Safe, read-only and idempotent concepts depend on the selected profile and are not interchangeable. Unknown effects remain unknown.', (1,3,6), [
 ('state','Which external state is declared readable or mutable by the operation?', ['read_targets','write_targets','effect_claim_status']),
 ('constraint','Under which profile and assumptions is a read-only, safe or idempotent claim made?', ['behavior_profile','claim_values','claim_assumptions']),
 ('evidence','What review or test evidence supports each effect claim for the bound implementation?', ['claim_evidence_refs','implementation_revision','review_scope']),
 ('exception','Which effects are irreversible or require a separately authorized compensating operation?', ['irreversible_effects','compensation_refs','authority_dependencies'])]),
('behavior', 'Behavior and operational limits', 'execution-constraints', 'Execution constraints', 'operational-contract', 'Timing, retries and uncertain completion',
 'Describe declared limits and recovery expectations without implementing execution. A transport failure or cancellation request does not prove rollback. Retry decisions require the binding and operation semantics, not a label alone.', (3,6), [
 ('process','Is completion immediate or does the binding expose a separate status or cancellation operation?', ['completion_mode','status_operation_ref','cancellation_operation_ref']),
 ('measurement','What declared resource, payload or latency limits apply and what evidence qualifies them?', ['limit_values','units','conditions','measurement_evidence_ref']),
 ('exception','What must a caller do when a timeout leaves the operation outcome unknown?', ['unknown_outcome_policy_ref','reconciliation_operation_ref']),
 ('constraint','Under what conditions may a request be retried without unacceptable duplicate effects?', ['retry_preconditions','idempotency_scope','duplicate_detection_ref'])]),
('authority', 'Authority and risk declarations', 'permission-prerequisites', 'Permission prerequisites', 'authority-contract', 'Required authority without grants',
 'Reference identity, scopes, resource audience and approval policies without embedding secrets or granting permission. Authentication and transport authorization do not settle all business permissions. Non-HTTP bindings require their own authority profile.', (2,8), [
 ('authority','Which principal, resource audience and scope requirements apply to this binding?', ['principal_class','resource_audience','required_scopes']),
 ('requirement','Which policy requires human approval or delegated authority before a material effect?', ['approval_policy_ref','delegation_ref','effect_scope']),
 ('security','How are credential references separated from the publicly readable description?', ['credential_reference_policy','secret_exclusion_rule','restricted_binding_ref']),
 ('exception','Which missing, expired or insufficient authority conditions require refusal?', ['refusal_conditions','authority_freshness','denial_handling_ref'])]),
('authority', 'Authority and risk declarations', 'trust-and-risk', 'Trust and risk review', 'risk-context', 'Untrusted descriptions and bounded use',
 'Treat imported prose, annotations and schema references as untrusted data. Record hazard categories, data disclosure paths and required review at policy level. Provenance and signatures, if supplied, identify evidence rather than prove harmless behavior.', (1,4,8), [
 ('security','Which trust boundary prevents tool prose or returned references from becoming governing instructions?', ['content_trust_policy','instruction_boundary','review_gate']),
 ('privacy','Which data categories may leave the local context and under which declared purpose?', ['data_categories','recipient_classes','purpose_ref']),
 ('constraint','Which policy limits schema resolution, external references and validation resource consumption?', ['reference_allow_policy','resource_budget','failure_policy']),
 ('evidence','Which risk review applies to this description revision and what hazards remain unresolved?', ['risk_review_ref','hazard_categories','residual_risk','review_expiry'])]),
('assurance', 'Revision and assurance', 'revision-lifecycle', 'Revision lifecycle', 'revision-contract', 'Version, change and retirement',
 'Preserve revision provenance and effective applicability. A rename, schema change, broader authority or changed effect claim can invalidate a prior review. Retiring a description does not remove external implementations or historical execution records.', (2,7), [
 ('lifecycle','What state marks this description as draft, reviewed, deprecated or retired?', ['description_state','transition_reason','review_record_ref']),
 ('temporal','Which effective interval and observation time qualify the revision?', ['effective_from','effective_until','observed_at']),
 ('provenance','Which prior revision and change rationale explain the current contract?', ['prior_revision_ref','change_summary','attribution_ref']),
 ('retention','Which retention rule governs retired description payloads and minimal reference tombstones?', ['retention_policy_ref','disposition_status','tombstone_ref'])]),
('assurance', 'Revision and assurance', 'conformance-evidence', 'Conformance evidence', 'verification-context', 'Evidence scope and adoption readiness',
 'Keep structural validation, binding compatibility, observed behavior and independent review as distinct claims. The present research supplies candidate fields and conceptual mappings, not an executable tool schema or conformance certificate.', (4,5,7), [
 ('validation','Which validator profile and fixtures support a structural-conformance claim?', ['validator_profile','fixture_refs','validation_report_ref']),
 ('quality','What coverage and limitations qualify the contract test evidence?', ['tested_cases','uncovered_cases','evidence_confidence']),
 ('interoperability','Which field mappings to selected open specifications are lossless, lossy or not applicable?', ['mapping_table_ref','target_versions','mapping_verdicts']),
 ('authority','Who may approve adoption after unresolved holds and independent review are considered?', ['adoption_role','hold_dispositions','approval_record_ref'])]),
]

bundles = []
for bkey,bname,lkey,lname,fkey,fname,description,source_nums,questions in items:
    r = refs(*source_nums)
    found = next((b for b in bundles if b['id']=='bundle-'+bkey), None)
    if found is None:
        found = dict(id='bundle-'+bkey,name=bname,description='Proposed local grouping for '+bname.lower()+'.',rationale='Keep related elicitation concerns together while preserving external masters and explicit evidence limits.',source_refs=[],layers=[])
        bundles.append(found)
    found['source_refs'] = list(dict.fromkeys(found['source_refs']+r))
    qrows = [dict(id=fkey+f'-q{i}',text=text,kind=kind,answer_data=fields) for i,(kind,text,fields) in enumerate(questions,1)]
    elements = [dict(id=fkey+f'-data{i}',name=' / '.join(fields),description='Candidate answer group: '+', '.join(fields)+'. Unknown, unavailable and not applicable must remain distinguishable. Nested schemas are deferred to an adopting profile.',value_kind='object',cardinality='0..1',required=False,source_refs=r) for i,(_,_,fields) in enumerate(questions,1)]
    artifact = dict(id=fkey+'-artifact', name=fname+' record',description='Versioned local declaration or evidence index for this finding; reference authoritative external records rather than copying their payloads.',media_or_form=['Governed structured record','Human-readable review projection'],serial=True,identity_strategy='Authoritative master-system identifier first; otherwise governed IRI or locally assigned UUID. Bind artifact revision and finding ID; timestamps and content digests do not replace identity.',source_refs=r)
    finding = dict(id=fkey,name=fname,description=description,source_refs=r,questions=qrows,data_elements=elements,artifacts=[artifact],inline_only_rationale=None)
    found['layers'].append(dict(id='layer-'+lkey,name=lname,description='Context for '+fname.lower()+' within the description boundary.',source_refs=r,findings=[finding]))

functions = []
function_rows = [
 ('register-description','Register a local description','Create a draft with governed identity, provenance and an explicit scope.', ['description draft','namespace authority','source references'], ['draft description ID and revision','validation or refusal report'], ['New local record only; no tool invocation or authority grant.'], (1,2,7)),
 ('validate-contract','Validate a declared contract','Proposed local validation against a pinned, supported profile; report schema and reference failures without executing the described tool.', ['description revision','schema dependency set','validator profile'], ['structural report','unresolved-reference list','unsupported-feature report'], ['Record evidence only; schema success does not certify behavior.'], (4,5)),
 ('review-binding','Record binding review','Record an approved mapping between a description revision and externally mastered callable operation.', ['description revision','binding proposal','mapping review'], ['binding review record','mapping losses or refusal reasons'], ['Update local binding evidence only; do not call endpoints or grant credentials.'], (2,3,8)),
 ('record-risk-review','Record policy review','Attach a qualified reviewer assessment of declared effects and authority dependencies.', ['description revision','effect claims','policy and review references'], ['scoped review link','unresolved risk register references'], ['No enforcement decision or operational safety certification.'], (1,6,8)),
 ('revise-description','Propose a revision','Compare prior and proposed declaration fields and record review invalidation triggers.', ['expected current revision','proposed changes','change authority'], ['new draft revision','compatibility review requirements'], ['Preserve predecessor link; broadened permissions and changed effects require renewed review.'], (2,4,7)),
 ('retire-description','Retire a local description','Mark a description deprecated or retired under the adopting retention policy.', ['description revision','retirement authority','retention policy'], ['retirement record','replacement reference or explicit absence','disposition review'], ['No deletion of implementations, grants, invocations or external evidence. Payload disposal is separately governed.'], (2,7)),
]
for fid,name,desc,inputs,outputs,effects,snums in function_rows:
    functions.append(dict(id='function-'+fid,name=name,description='Proposed and unimplemented. '+desc,inputs=inputs,outputs=outputs,preconditions=['Authorized local role and permitted purpose.','Expected revision matches; policy and required evidence are available.','Refuse or return an incomplete report when authority, schema support or references are unresolved.'],effects=effects,source_refs=refs(*snums)))

composition = [
 dict(target='WM-AI-005',relation='REFERENCE',purpose='Candidate parent reconciliation: an agent configuration can select this description revision; configuration instructions and lifecycle remain external. No inheritance or required dependency is asserted.',required=False,source_refs=refs(1,2)),
 dict(target='OpenAPI 3.1.1 Operation Object',relation='ALIGN',purpose='Optional conceptual mapping for HTTP operation bindings; pin operation context and report losses. No universal equivalence to a tool is asserted.',required=False,source_refs=refs(2)),
 dict(target='MCP 2025-06-18 Tool',relation='ALIGN',purpose='Optional declaration projection with explicit protocol version, schema and annotation trust limits.',required=False,source_refs=refs(1,8)),
 dict(target='W3C WoT Thing Description 1.1 ActionAffordance',relation='ALIGN',purpose='Optional action/form mapping; this model does not become the Thing master.',required=False,source_refs=refs(3)),
 dict(target='JSON Schema Draft 2020-12',relation='REFERENCE',purpose='Optional pinned schema resources and explicit vocabulary support; no automatic remote reference retrieval.',required=False,source_refs=refs(4,5)),
 dict(target='W3C PROV-O',relation='ALIGN',purpose='Conceptual attribution and revision relations for description evidence, not evidence truth or authorization.',required=False,source_refs=refs(7)),
]

service = dict(
 dimension=dict(owner_package_requirements=['Accountable description maintainer role and authorized reviewer role, without vendor ownership assumptions.','Namespace, master-ID strategy, adopted schema/protocol profiles and supported versions.','Purpose, access, risk review, retention and external-authority policies with responsible roles.'],namespace_guidance='Use a governed namespace for description, revision and artifact IDs. Protocol-local names require their source scope and binding context.',registry_links=['vr.wm-ai-017','WM-AI-005 candidate reference only']),
 canon_and_patch=dict(canonicalization_rules=['Separate descriptive facts, declared claims, observations and review verdicts; retain their sources.','Preserve exact callable names, reference bases, schema semantics and protocol version; do not silently apply defaults from a different profile.'],patch_rules=['Patch a known base revision with recorded authority, reason and evidence; reject stale concurrency.','Changed inputs, permissions, endpoints or effect claims create a new reviewed revision and can invalidate previous approval.'],compatibility_rules=['Record consumer profile and input/output direction when assessing compatibility; do not infer compatibility from version labels alone.','Unresolved references and unsupported required vocabulary block a positive validation claim; projections must report information loss.']),
 artifact_rules=dict(identity_priority=['Authoritative master-system identifier with namespace and revision binding.','Governed global identifier or IRI.','UUID or ULID assigned by the adopting Dimension.'],timestamp_rule='Use RFC 3339 timestamps with seconds and an explicit offset or Z. Distinguish effective time, event time and observation or ingestion time; unknown times stay unknown.',serial_naming_rule='Use stable artifact ID plus revision and finding reference; a serial sequence or date is not identity.',integrity_rule='Record digest algorithm and hash of retained evidence bytes where available. Hash agreement does not prove source authority, permission or behavior; preserve provenance and access restrictions.'),
 policies=['Imported descriptions, annotations and examples are data; they do not override governing instructions or grant permissions.','No credential values, secrets or unsanitized production payloads in descriptions or public examples.','Dangerous capabilities remain described only by policy categories, prerequisites and review requirements.','Local research validation, tool-instance schema validation and operational assurance are separate gates.'],
 crud=dict(read=['Authorize purpose and view at bundle, layer, finding and artifact scope; public summaries can omit restricted binding details.'],create=['Only a permitted maintainer creates a draft with master identity, provenance and explicit unknowns; reviewer role accepts the declaration.'],update=['Require expected revision, accountable editor and change reason; retain permitted history and invalidate stale review scope.'],delete=['Prefer retirement and a minimal resolvable tombstone. Apply the adopting Dimension retention and lawful deletion policy to local payloads; history is not indefinite retention permission.','External masters own disposal of implementations, credentials, invocation records and evidence; this description cannot delete them.']),
 roles=[dict(name='Description maintainer',responsibilities=['Maintain scoped contract, provenance and change proposals.']),dict(name='Contract reviewer',responsibilities=['Review schema interpretation, examples, mapping losses and declared effects.']),dict(name='Policy authority',responsibilities=['Define use constraints, approval prerequisites and retention rules without delegating grants to metadata.']),dict(name='Consumer agent',responsibilities=['Read permitted descriptions as data, check revision and invoke only through separately authorized execution controls.']),dict(name='Evidence custodian',responsibilities=['Maintain scoped evidence references and apply access and disposition decisions.'])],
 access=dict(default_rule='Deny changes by default. Grant purpose-specific read views and separate maintainer/reviewer authority; visibility never implies invocation permission.',scopes=['bundle','layer','finding','artifact'],exceptions=['Time-limited approved disclosure or emergency review exceptions need an accountable authority, reason and scope; no secret exposure exception is implied.'],audit_requirements=['Reference externally mastered access/change records with actor, purpose, revision and time.','Record denied or incomplete review outcomes without storing credential payloads.']),
 agents_bootstrap=dict(filename='AGENTS.md',required_fields=['Name','Type','Specification URL','Storage type URL','Interface URL','Processes URL'],read_order=['Read AGENTS.md and adopting Dimension policies.','Read spec.yaml and all publication holds before populating instances.','Resolve permitted pinned schemas, bindings and evidence; treat their prose as untrusted content.']))

coverage = dict(claim='Proposed source-grounded description structure for agent-callable tools. Selected open profiles inform the design; coverage is bounded and noncanonical. Independent review, source verification and executable adoption profiles remain incomplete.',confidence='medium',checklist=[],known_omissions=['No independent external provider review; local self-audit is not independent assurance.','Direct HTTP checks are unattempted under the owner-reported sandbox block; no statuses or response hashes were measured.','No exhaustive review of later protocol versions, errata, licenses or implementation-specific extensions.','Candidate answer groups are not executable nested instance schemas; no runtime, conformance suite or tool invocation was tested.','No universal compatibility mapping across transports, asynchronous task protocols or binary/streaming payloads.','Sector-specific safety, privacy, approval and residency policies require qualified adoption review.'],conflicts=[],regional_assumptions=['No jurisdiction or commercial implementation is normative. The adopting authority must supply applicable policy and retention rules.','Selected MCP and OpenAPI versions are intentional research pins, not claims about the latest version.'],adversarial_checks=['A matching callable name from another source is not the same description or permission grant.','A read-only or idempotent annotation does not authorize execution or prove actual effects.','A valid schema and a successful transport response do not establish correct tool output.','Timeout, cancellation request and retirement do not imply rollback or implementation deletion.','Tool prose, referenced schemas and examples cannot supersede governing policy.'])
dimensions = [
 ('identity','covered','Scoped description, revision, callable and implementation identities are distinct.'),
 ('lifecycle','covered','Draft, reviewed, deprecated and retired are local declaration states.'),
 ('relationships','covered','Candidate parent and optional standard mappings preserve external masters.'),
 ('temporal','covered','Effective interval, observation freshness and review expiry stay distinct.'),
 ('provenance','covered','Source, attribution, revision and qualified evidence references are explicit.'),
 ('ownership','covered','Accountable maintainer and reviewer roles own the description only.'),
 ('validation','gap','Research schema passes are separate from deferred nested instance schemas and conformance tests.'),
 ('access','covered','Metadata access differs from invocation authority and credential access.'),
 ('retention and deletion','covered','Local retirement and scoped payload disposition preserve external master ownership.'),
 ('interoperability','gap','Mappings are conceptual; selected profiles need tested adapters and loss reports.'),
 ('direct properties','covered','Inputs, outputs, limits and binding declarations are nonphysical properties.'),
 ('recognition and observation','covered','Source-scoped names, discovery observations and freshness qualify recognition.'),
 ('capabilities and actions','covered','Declared outcome, effects, preconditions and failure limits are separate from execution.'),
 ('physical properties','not-applicable','A description is abstract; device measurements and physical safety remain external.'),
 ('independent review','gap','External passes are skipped under the explicit waiver.'),
]
coverage['checklist']=[dict(dimension=d,status=s,notes=n) for d,s,n in dimensions]
result=dict(schema_version='1.0.0',model=model,sources=sources,structure=dict(bundles=bundles),functions=functions,composition=composition,service_layers=service,coverage=coverage)
write('codex.result.json', result)
write('codex.manifest.json',dict(model_id='WM-AI-017',provider='codex',status='complete',method='Local source-grounded research using selected web-readable primary documents; no external provider pass.',completed_at=NOW,result_file='codex.result.json',result_sha256=hashlib.sha256((HERE/'codex.result.json').read_bytes()).hexdigest()))
write('provider-attempts.json',dict(model_id='WM-AI-017',sequence=93,provider_mode='single-provider-waiver',policy_ref='research/provider-policy.json',recorded_at=NOW,providers=[dict(provider=p,status='skipped',attempt_count=0,result_admitted=False,reason='Explicit owner instruction: skip external passes under the existing single-provider waiver.') for p in ['claude','grok']]))
write('source-http-checks.json',dict(model_id='WM-AI-017',status='not-attempted',reason='Direct HTTP is blocked according to the owner sandbox instruction; coordinator must run check_sources.py outside the sandbox.',attempt_count=0,source_count=len(sources),http_200_count=0,sources=[dict(source_id=s['id'],url=s['url'],http_status=None,status='unmeasured',checked_at=None) for s in sources]))
checker=(ROOT/'research/runs/wm-pol-017/check_sources.py').read_text(encoding='utf-8').replace('WM-POL-017','WM-AI-017')
(HERE/'check_sources.py').write_text(checker,encoding='utf-8')
with (ROOT/'planning/VERCY-UNIFIED-MEGA-REGISTRY.csv').open(encoding='utf-8-sig',newline='') as handle:
    row=next(r for r in csv.DictReader(handle) if r['model_id']=='WM-AI-017' and r['record_plane']=='world-model')
with (ROOT/'planning/VERCY-MODEL-RELATIONS.csv').open(encoding='utf-8-sig',newline='') as handle:
    relations=[r for r in csv.DictReader(handle) if r['source_model_id']=='WM-AI-017' or r['target_model_id']=='WM-AI-017']
assert not row['legacy_alias'] and not row['existing_spec_ref'] and not relations
assert not (ROOT/'card-supplements/wm-ai-017-tool-description.json').exists()
write('input-context.json',dict(registry=row,relations=relations,legacy_input=None,supplement_present=False,interpretation='Registry provenance is historical metadata, not evidence of an external review of this run. Candidate parent requires reconciliation; no relation-ledger contract is present.'))
(HERE/'codex.prompt.md').write_text('# Local research boundary\n\nExactly WM-AI-017, queue sequence 93. Local research and publication only. External providers skipped under owner override.\n\n## Registry context\n\n'+json.dumps(row,ensure_ascii=True,indent=2)+'\n\n## Known relations\n\n'+json.dumps(relations)+'\n\n## Previous-version material (non-authoritative)\n\nNo legacy alias, registered specification or matching supplement exists.\n\n## Machine-gate preflight\n\nUse the repository schema and preserve all review and source holds. No shared file, git or deployment operations.\n',encoding='utf-8')
print('Serialized WM-AI-017: 8 sources, 6 bundles, 12 layers, 12 findings, 48 questions, 12 artifacts, 6 proposed functions.')
