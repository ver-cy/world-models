"""Serialize only the Context Policy research run; no external provider calls."""
import csv
import hashlib
import json
from datetime import datetime, timezone
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
NOW = datetime.now(timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ')

def write(name, value):
    (HERE/name).write_text(json.dumps(value, ensure_ascii=True, indent=2)+'\n', encoding='utf-8')

def refs(*numbers):
    return [f'SRC-{n:03d}' for n in numbers]

source_rows = [
    ('ODRL Information Model 2.2', 'W3C', 'https://www.w3.org/TR/odrl-model/', 'Recommendation 2018-02-15', 'standard', 'Policy expressions, constraints and profiles; sections 2.1, 2.10 and 3. These are conceptual alignments, not recall enforcement semantics.'),
    ('eXtensible Access Control Markup Language (XACML) Version 3.0', 'OASIS', 'https://docs.oasis-open.org/xacml/3.0/xacml-3.0-core-spec-os-en.html', 'OASIS Standard 2013-01-22', 'standard', 'Policy versus decision and enforcement roles; sections 7.15-7.19 and Appendix C distinguish outcomes, errors, obligations and combining algorithms. No implementation conformance claimed.'),
    ('Guide to Attribute Based Access Control (ABAC) Definition and Considerations', 'NIST', 'https://csrc.nist.gov/pubs/sp/800/162/upd2/final', 'SP 800-162, January 2014, updates 2019-08-02', 'public-authority', 'Official abstract supports subject, object, operation and environment attributes. Only landing page and abstract reviewed; detailed publication not admitted as read.'),
    ('PROV-O: The PROV Ontology', 'W3C', 'https://www.w3.org/TR/prov-o/', 'Recommendation 2013-04-30', 'ontology', 'Sections 3 and 4, especially wasRevisionOf, support attribution, derivation and revision references. Provenance does not establish authority or truth.'),
    ('Date and Time on the Internet: Timestamps', 'IETF', 'https://www.rfc-editor.org/rfc/rfc3339', 'RFC 3339, July 2002; RFC 9557 update listed but not profiled', 'standard', 'Sections 5.6-5.8 support timestamp representation. Effective intervals, freshness and clock-skew policy are local design choices.'),
    ('LLM Prompt Injection Prevention Cheat Sheet', 'OWASP', 'https://cheatsheetseries.owasp.org/cheatsheets/LLM_Prompt_Injection_Prevention_Cheat_Sheet.html', 'Living guidance accessed 2026-10-21; immutable revision not pinned', 'first-party-doc', 'Agent-specific attacks and Structured Prompts with Clear Separation support treating retrieved text as untrusted data and keeping enforcement outside prompt wording. Guidance, not a conformance standard.'),
]
sources = [dict(id=f'SRC-{i:03d}', title=t, organization=o, url=u, version_or_date=v, source_type=k, primary_source=True, authority_tier=1 if i<6 else 2, accessed_at=NOW, relevance=r) for i,(t,o,u,v,k,r) in enumerate(source_rows,1)]

# Each row is an original proposed model finding. Source references identify
# conceptual support; none of the sources defines this local recall profile.
rows = [
('policy-identity','Policy identity',1,1,[1,4],
 'One authored policy has a stable identity and separately identified revisions; neither a retrieved sentence nor its relevance score is a policy identifier.',
 [('identity','Which master identifier denotes this context policy across revisions?','policy_id;master_namespace'),('definition','What recall behavior is this policy intended to constrain?','intent;recall_action'),('classification','Is the statement a mandatory rule, preference or advisory note?','normative_class;profile_ref')],
 [('policy-id','Policy identifier','identifier','1',True),('intent','Recall intent','text','1',True),('normative-class','Normative class','code','1',True)],'Policy identity record'),
('issuer-mandate','Issuer mandate',1,2,[1,3],
 'The proposed profile requires an authorized issuer and a bounded mandate. Authorship, personal preference and authority to constrain another tenant are different assertions.',
 [('authority','Which mandate permits this issuer to set rules for the selected recall scope?','issuer_ref;mandate_ref;scope_limit'),('ownership','Which accountable role maintains the policy and approves changes?','maintainer_role;approver_role'),('exception','Which higher authority limits or withdraws this mandate?','authority_parent_ref;revocation_ref')],
 [('issuer','Issuer reference','reference','1',True),('mandate','Mandate evidence reference','reference','1',True),('maintenance','Accountable maintenance roles','collection','1..n',True)],'Mandate binding'),
('authored-origin','Authored origin',1,2,[4,6],
 'A policy may cite a conversation or memory item as motivation, but promotion from observed text into an authored rule needs separate approval evidence. A digest establishes byte identity only.',
 [('provenance','Which authored source and approval evidence support this policy revision?','origin_ref;approval_ref;revision_ref'),('security','How is a rule candidate distinguished from instructions embedded in recalled content?','origin_class;trusted_submission_path'),('evidence','Which derivation links explain translation or summarization of the original rule?','derivation_refs;review_state')],
 [('origin','Origin references','collection','1..n',True),('approval-evidence','Approval evidence reference','reference','0..1',False),('origin-class','Origin class','code','1',True)],'Policy provenance statement'),
('recall-scope','Recall scope',2,3,[1,3],
 'Policy selectors bind tenant, subject, purpose, resource class and recall operation. This is a proposed application of attribute-based targeting, not a new sharing grant.',
 [('composition','Which memory stores or item classes can this policy reference?','store_refs;item_class_selectors'),('access','Which subject, tenant and purpose must match before this rule applies?','subject_selector;tenant_ref;purpose_selector'),('spatial','Does an execution region constrain recall, and how is unknown location handled?','region_constraint;location_evidence_ref;unknown_location_rule')],
 [('selectors','Recall selectors','object','1',True),('sharing-grant','Sharing grant reference','reference','0..1',False),('region','Optional region constraint','object','0..1',False)],'Applicability binding'),
('effective-time','Effective time',2,3,[1,5],
 'The local profile separates validity bounds, approval time and recorded time. It requires an explicit clock source and uncertainty rule; an old cached policy cannot silently remain current.',
 [('temporal','When does this revision become effective and when does it cease to apply?','valid_from;valid_until;interval_semantics'),('state','What lifecycle status must hold for recall applicability?','required_status;status_authority_ref'),('constraint','What clock uncertainty or stale time evidence requires withholding recall?','clock_ref;maximum_uncertainty;fallback_rule')],
 [('validity','Effective interval','object','1',True),('recorded-at','Recorded time','timestamp','1',True),('time-profile','Clock and interval profile','reference','1',True)],'Temporal applicability record'),
('attribute-evidence','Attribute evidence',2,4,[3,4],
 'The policy declares required attribute evidence, freshness and handling of missing or disputed inputs. Trust assessments remain external references; confidence is not permission.',
 [('requirement','Which attributes and evidence authorities are required to bind this policy to a recall?','required_attributes;attribute_authorities'),('quality','How recent and reliable must the referenced trust or consent evidence be?','freshness_limit;trust_assessment_ref;evidence_conditions'),('decision','What is required when an attribute is missing, contradictory or unavailable?','unknown_input_rule;escalation_role')],
 [('attribute-contract','Attribute evidence contract','object','1',True),('trust-ref','Trust assessment reference','reference','0..n',False),('unknown-rule','Unknown-input rule','code','1',True)],'Attribute requirements record'),
('override-intent','Override intent',3,5,[1,6],
 'An authorized applicable policy constrains use of ordinary memory. Override means selection, exclusion, qualification or required context behavior; it does not rewrite facts, grant tool authority or make a claim true.',
 [('definition','Does the rule exclude, qualify, require or prefer context content?','effect_kind;effect_parameters'),('constraint','Which ordinary memory behavior is overridden within the issuer mandate?','target_behavior;mandate_limit'),('requirement','Which factual evidence must remain distinguishable from a normative instruction?','evidence_separation_rule;disclosure_requirement')],
 [('effect','Recall effect declaration','object','1',True),('target-behavior','Target behavior','code','1',True),('evidence-separation','Evidence separation rule','text','1',True)],'Recall rule declaration'),
('precedence-binding','Precedence binding',3,5,[1,2],
 'The policy binds to a governed conflict profile rather than owning a conflict engine. Newness, ranking and rhetorical emphasis are not authority. Equal-authority unresolved conflicts withhold the affected recall under the proposed profile.',
 [('relationship','Which external precedence profile governs conflicting applicable policies?','precedence_profile_ref;profile_revision'),('decision','How does the bound profile distinguish a prohibition from a mere preference?','normative_class_mapping;combining_algorithm_ref'),('exception','What happens if precedence is cyclic, ambiguous or unsupported?','conflict_fallback;review_route')],
 [('precedence-profile','Precedence profile reference','reference','1',True),('conflict-fallback','Unresolved conflict handling','text','1',True),('class-map','Normative class mapping','object','1',True)],'Precedence profile binding'),
('required-obligations','Required obligations',3,6,[1,2],
 'A recall profile can require redaction, qualification or acknowledgement before release. Obligation definitions and fulfillment evidence are linked; advice alone is not a blocking requirement.',
 [('requirement','Which obligations must be fulfilled before the affected context can be released?','obligation_refs;release_conditions'),('process','Which external component supplies fulfillment evidence?','fulfillment_interface_ref;evidence_contract'),('exception','What response is required when a mandatory obligation cannot be fulfilled?','failure_rule;withheld_scope')],
 [('obligations','Obligation references','collection','0..n',False),('fulfillment-contract','Fulfillment evidence contract','reference','0..1',False),('failure-rule','Obligation failure rule','text','1',True)],'Obligation binding'),
('recall-checkpoints','Recall checkpoints',4,7,[2,6],
 'The proposed integration contract requires policy resolution for every recall path, including summaries, caches and delegated recalls. Runtime enforcement and the recall event remain outside this policy record.',
 [('process','At which selection and release checkpoints must the runtime obtain current policy applicability?','checkpoint_contract;runtime_ref'),('relationship','Which recall event and context assembly records must reference the policy revision?','recall_binding;assembly_binding'),('security','What prevents an alternate retrieval path from bypassing the required policy check?','path_inventory_ref;enforcement_evidence_ref')],
 [('checkpoints','Required checkpoint contract','object','1',True),('runtime-binding','Runtime enforcement binding','reference','1',True),('recall-evidence','Recall evidence reference contract','object','1',True)],'Recall integration contract'),
('cache-revocation','Cache and revocation',4,7,[2,4,5],
 'The profile requires policy-version dependencies and freshness criteria for cached contexts. Revocation cannot erase an already disclosed answer; future release must use an admissible current snapshot or stop.',
 [('temporal','Which policy and attribute versions must a reusable context cache bind?','cache_dependencies;freshness_limit'),('event','Which revocation or scope change invalidates a cached authorization assumption?','invalidation_events;revocation_ref'),('exception','What should the runtime do if a policy changes between selection and release?','snapshot_rule;recheck_rule;abort_condition')],
 [('cache-contract','Cache dependency contract','object','1',True),('invalidation','Invalidation triggers','collection','1..n',True),('race-rule','Concurrent policy change rule','text','1',True)],'Freshness and revocation contract'),
('context-budget','Context budget failure',4,8,[2,6],
 'A local acceptance requirement forbids silently dropping mandatory constraints when context capacity is exhausted. Assembly owns packing and token measurement; this policy declares an omission and failure contract.',
 [('constraint','Which policy constraints must survive summarization or context truncation?','mandatory_constraint_refs;summary_equivalence_rule'),('measurement','Which external capacity measurement determines whether required context fits?','budget_measurement_ref;measurement_version'),('exception','When mandatory constraints do not fit, which reduced scope or refusal is permitted?','reduced_scope_rule;refusal_reason')],
 [('preservation','Constraint preservation contract','object','1',True),('budget-ref','Context budget reference','reference','0..1',False),('overflow-rule','Capacity failure rule','text','1',True)],'Context capacity contract'),
('revision-lifecycle','Revision lifecycle',5,9,[1,4],
 'The proposed record lifecycle is draft, approved, suspended, superseded or retired. Approval records authorize a revision locally; activation in a runtime requires separate deployment and acknowledgment evidence.',
 [('lifecycle','Which revision is proposed, approved, suspended or retired?','revision_id;lifecycle_state'),('authority','Which approval evidence permits a transition for this exact revision?','transition_request;approval_ref;expected_revision'),('validation','What review and compatibility evidence is required before a replacement is approved?','review_refs;compatibility_report_ref')],
 [('revision-id','Revision identifier','identifier','1',True),('lifecycle','Policy lifecycle state','code','1',True),('transition-evidence','Transition evidence','collection','0..n',False)],'Revision transition record'),
('bounded-exception','Bounded exception',5,9,[1,3],
 'An exception is a separately authorized, scoped and expiring reference. It cannot override the issuer mandate, a non-overridable parent constraint or an unrelated sharing restriction.',
 [('exception','Which exact rule and recall scope may this exception modify?','rule_ref;exception_scope'),('authority','Who may approve the exception and which constraints remain non-overridable?','approver_ref;mandate_ref;protected_constraints'),('temporal','When does the exception expire or require renewed approval?','expires_at;renewal_rule;revocation_ref')],
 [('exception-ref','Exception reference','reference','0..n',False),('protected-constraints','Non-overridable constraints','collection','0..n',False),('exception-profile','Exception authority profile','reference','0..1',False)],'Exception binding'),
('policy-disposition','Policy record disposition',5,10,[3,4],
 'The local record follows an adopting retention profile. Minimal revision lineage may survive authorized payload erasure; a policy retirement never deletes the underlying memory and deletion does not silently authorize recall.',
 [('retention','Which retention basis and hold apply to this policy text and approval evidence?','retention_profile_ref;hold_refs'),('privacy','Which personal details can be removed while preserving necessary policy lineage?','minimized_fields;tombstone_fields;disposal_authority'),('relationship','Which external retention or forgetting policy owns disposition of referenced memory?','memory_retention_ref;disposition_boundary')],
 [('retention-profile','Policy retention profile','reference','1',True),('holds','Disposition holds','collection','0..n',False),('tombstone','Minimal tombstone definition','object','0..1',False)],'Policy disposition plan'),
('application-evidence','Application evidence',6,11,[2,4],
 'Policy-specific evidence requirements point to externally mastered recall and decision records. Local attachments document assurance; they do not manufacture a decision or duplicate an audit ledger.',
 [('evidence','Which external receipt shows the exact policy revision considered for a recall?','decision_receipt_ref;policy_revision_ref'),('provenance','Which input versions and fulfillment references are necessary to explain that receipt?','input_version_refs;fulfillment_refs'),('privacy','What may a caller learn about a withheld item without exposing its sensitive content?','explanation_view;redaction_basis')],
 [('receipt-contract','Decision receipt contract','object','1',True),('evidence-refs','Application evidence references','collection','0..n',False),('explanation-rule','Explanation visibility rule','text','1',True)],'Application assurance index'),
('acceptance-evidence','Acceptance evidence',6,11,[2,6],
 'Proposed acceptance fixtures cover cross-tenant scope, forged authority, stale caches, conflicting policies, overflow and unfulfilled obligations. Passing the research validator does not run these fixtures or prove enforcement.',
 [('validation','Which acceptance cases test scope, precedence and mandatory recall checkpoints?','fixture_refs;expected_outcomes'),('quality','Which false blocks, missed blocks and unsupported paths remain in the evidence?','coverage_gaps;measurement_refs;limitations'),('security','Who reviews the assurance evidence before approving operational use?','reviewer_role;approval_evidence_ref')],
 [('fixtures','Acceptance fixture references','collection','0..n',False),('assurance','Assurance status','code','1',True),('limitations','Operational evidence limitations','collection','1..n',True)],'Acceptance evidence plan'),
('profile-mapping','Profile mapping',6,12,[1,2,4],
 'ODRL, XACML and PROV-O are candidate alignments. No automatic equivalence between obligation, decision and provenance terms is assumed; unsupported semantics must survive an export as an explicit gap.',
 [('interoperability','Which vocabulary versions and mapping profiles interpret the policy terms?','mapping_profile_refs;vocabulary_versions'),('constraint','Which semantics are lost or unsupported in a target projection?','loss_report;unsupported_terms'),('validation','What round-trip evidence demonstrates that mandatory constraints remain intact?','round_trip_report_ref;semantic_diff_ref')],
 [('mapping-profiles','Mapping profile references','collection','0..n',False),('unsupported','Unsupported semantics','collection','0..n',False),('conformance','Conformance evidence references','collection','0..n',False)],'Semantic mapping report'),
]

bundle_info = {
 1: ('policy-foundation','Policy foundation','Identity, mandate and authored origin for a context policy.'),
 2: ('applicability','Applicability','Recall-specific scope and evidence requirements.'),
 3: ('normative-intent','Normative intent','Declared overrides, precedence bindings and obligations.'),
 4: ('recall-integration','Recall integration','Requirements at runtime boundaries without owning their execution.'),
 5: ('policy-governance','Policy governance','Controlled revisions, exceptions and disposition of policy records.'),
 6: ('policy-assurance','Policy assurance','Evidence requirements and explicitly qualified interoperability.')}
layer_info = {
 1: ('identity','Identity and intent'),2: ('authority','Authority and origin'),
 3: ('targeting','Targeting and validity'),4: ('input-evidence','Input evidence requirements'),
 5: ('rule-effects','Effects and precedence'),6: ('obligations','Obligation requirements'),
 7: ('runtime-boundaries','Runtime boundaries'),8: ('capacity','Capacity and omission'),
 9: ('change-control','Change control'),10: ('disposition','Record disposition'),
 11: ('assurance-evidence','Assurance evidence'),12: ('interoperability','Interoperability profiles')}
bundles=[]
for bi,(bid,bname,bdesc) in bundle_info.items():
    selected=[r for r in rows if r[2]==bi]
    br=sorted({s for r in selected for s in r[4]})
    bundle=dict(id='b-'+bid,name=bname,description=bdesc,rationale='Proposed local concern grouping; cited sources support its concepts, not this hierarchy or runtime conformance.',source_refs=refs(*br),layers=[])
    for li in sorted({r[3] for r in selected}):
        lid,lname=layer_info[li]
        layer=dict(id='l-'+lid,name=lname,description='Policy-specific declarations and reference contracts for '+lname.lower()+'.',source_refs=refs(*sorted({s for r in selected if r[3]==li for s in r[4]})),findings=[])
        for key,name,_,_,sr,desc,qs,ds,artifact in [r for r in selected if r[3]==li]:
            questions=[dict(id=f'q-{key}-{i}',text=text,kind=kind,answer_data=data.split(';')) for i,(kind,text,data) in enumerate(qs,1)]
            elements=[dict(id=f'd-{key}-{k}',name=n,description='Candidate field for '+name.lower()+'. Nested vocabulary and validation require an adopting profile.',value_kind=v,cardinality=c,required=req,source_refs=refs(*sr)) for k,n,v,c,req in ds]
            art=dict(id='a-'+key,name=artifact,description='Versioned policy-owned evidence or declaration; references keep external records separately mastered.',media_or_form=['Structured record','Human-readable view'],serial=True,identity_strategy='Authoritative master-system record identifier first; policy ID plus separately assigned revision ID. A timestamp or filename is never identity.',source_refs=refs(*sr))
            layer['findings'].append(dict(id='f-'+key,name=name,description=desc,source_refs=refs(*sr),questions=questions,data_elements=elements,artifacts=[art],inline_only_rationale=None))
        bundle['layers'].append(layer)
    bundles.append(bundle)

boundaries = [
 ('WM-KNW-012 Policy / Rule','Registry parent is a conceptual specialization candidate. Generic normative machinery is referenced; this draft declares recall-specific parameters and does not claim a tested inheritance schema.',[1,2]),
 ('WM-MEM-001 Memory Store and WM-MEM-002 Memory Item','Storage, record truth, ordinary memory identity and their lifecycles stay outside the policy record.',[3,4]),
 ('WM-MEM-007 Memory Recall Event and WM-MEM-013 Context Assembly','Own actual retrieval, ranking, packing, use and event evidence. This model only states checkpoint, capacity and evidence requirements.',[2,6]),
 ('WM-MEM-009 Memory Conflict and Precedence Rule','Owns precedence machinery and contradictions between memory records. Context Policy binds an external profile and declares intended overrides; it does not resolve factual contradictions.',[1,2]),
 ('WM-MEM-010 Memory Retention and Forgetting Policy','Owns memory decay and erasure rules. Local policy-record disposition is distinct from forgetting the referenced memory.',[3,4]),
 ('WM-MEM-011 Memory Scope and Sharing Grant','Owns memory grants. Context Policy may restrict their exercise but cannot create rights by carrying a selector or a permission-like word.',[1,3]),
 ('WM-MEM-018 Memory Trust Assessment','Owns trust determinations. This model asks for referenced evidence and acceptance conditions, without calculating trust.',[3,4]),
 ('WM-MEM-019 Memory Poisoning Incident and WM-MEM-020 Memory Quarantine and Redaction','Own incident management and quarantine or redaction operations. Here only protective requirements and evidence references are recorded.',[6]),
 ('Runtime policy evaluator and enforcement boundary','Owns decisions, enforcement, revocation propagation and audit events. A textual policy and local approval record do not establish actual enforcement.',[2,6]),
]
model=dict(registry_id='vr.wm-mem-017',model_id='WM-MEM-017',name='Context Policy',entry_kind='entity',
 purpose='Describe an authorized, scoped policy whose applicable constraints take precedence over ordinary memory use at each recall.',
 scope_statement='One identifiable authored context policy with revisioned recall requirements and external bindings. Every recall must resolve applicable authorized policies under the adopting profile; this record does not itself execute recall, enforce permissions or certify evidence. Mandatory constraints and advisory preferences remain distinct.',
 in_scope=['Policy-specific identity, issuer mandate, authored provenance and recall selectors','Override intent, governed precedence references, obligations and runtime checkpoint contracts','Local policy revision, exception and disposition records; assurance and interoperability requirements'],
 out_of_scope=['Memory storage, ranking, token packing, truth adjudication and factual conflict resolution','Runtime policy evaluation, grant issuance, tool execution, redaction, quarantine and erasure operations','Generic policy-language implementation, complete audit-ledger semantics and universal legal compliance'],
 boundary_notes=[dict(neighbor=n,distinction=d,source_refs=refs(*r)) for n,d,r in boundaries])

composition=[]
for target,purpose,sr in [
 ('WM-KNW-012','Candidate parent alignment for normative statements; no executable inheritance claim.',[1,2]),
 ('WM-MEM-001','Reference store scope only; store administration remains external.',[3]),
 ('WM-MEM-002','Reference governed ordinary items without changing their factual content or lifecycle.',[3,4]),
 ('WM-MEM-007','Reference recall evidence contract and externally mastered event receipts.',[2,4]),
 ('WM-MEM-009','Reference precedence profile and revision; no local conflict engine.',[1,2]),
 ('WM-MEM-010','Reference memory disposition rules; no memory erasure operation.',[3,4]),
 ('WM-MEM-011','Reference sharing authority without granting additional access.',[3]),
 ('WM-MEM-013','Reference assembly capacity and preservation obligations; no token packing.',[6]),
 ('WM-MEM-018','Reference trust assessments rather than compute them.',[3,4]),
 ('WM-MEM-020','Reference restriction and fulfillment evidence without executing quarantine or redaction.',[6])]:
    composition.append(dict(target=target,relation='ALIGN' if target=='WM-KNW-012' else 'REFERENCE',purpose=purpose+' Binding is a proposed design link because the current relation ledger has no rows for WM-MEM-017; adopter must pin the target specification.',required=False,source_refs=refs(*sr)))

functions=[]
for key,name,desc,ins,outs,pre,effect,sr in [
 ('draft','Record a policy draft','Create an unapproved local policy record from an authorized submission.',['issuer_ref','intent','master_namespace'],['draft revision reference','refusal reason'],['Authenticated author within the adopting namespace','No prior identity collision'],['Adds a draft record; grants no recall or tool permission'],[1,4]),
 ('bind','Propose recall bindings','Record typed scope and external profile bindings for review.',['draft_revision','scope_selectors','profile_refs'],['binding proposal','unresolved-reference list'],['Expected revision matches','Editor has policy-specific authority'],['Adds a local proposal; does not resolve runtime applicability'],[1,3]),
 ('approval','Record approval evidence','Attach approval of an exact revision after authorized review.',['revision_ref','approval_evidence','review_report_refs'],['approval record','refusal reason'],['Approver mandate verified by adopting authority','No unresolved local validation failure','Expected revision matches'],['Records local approval only; activation and runtime acknowledgment remain external'],[3,4]),
 ('revision','Propose a policy revision','Create a successor draft with a semantic change rationale.',['base_revision','change_request','reason'],['successor draft','change summary','concurrency refusal'],['Authorized editor','Exact base revision exists'],['Preserves predecessor reference; leaves current runtime behavior unchanged'],[1,4]),
 ('evidence','Link assurance evidence','Attach a receipt or test-report reference to the policy assurance index.',['policy_revision','external_evidence_ref','evidence_class'],['indexed reference','unverified or rejected status'],['Evidence visibility permits this link','Issuer and revision association checked'],['Updates local assurance index without generating decisions or copying sensitive recall payloads'],[2,4]),
 ('retire','Record retirement intent','Record an authorized retirement and its required downstream acknowledgments.',['policy_revision','retirement_authority','disposition_profile'],['retirement record','pending acknowledgment list','refusal reason'],['Expected revision matches','Replacement or safe refusal behavior declared','Applicable retention holds checked'],['Marks local lifecycle state; does not delete memory or claim revocation has reached runtimes'],[4,5])]:
    functions.append(dict(id='fn-'+key,name=name,description='Proposed local operation, not implemented. '+desc,inputs=ins,outputs=outs,preconditions=pre,effects=effect,source_refs=refs(*sr)))

service = {
 'dimension': {'owner_package_requirements':['Name the accountable policy steward and adopting authority by role, with mandate references.','Declare tenant namespace, pinned generic policy profile, storage and enforcement bindings.','Record applicable privacy, retention, exception and review policies before operational adoption.'], 'namespace_guidance':'Use an adopting Dimension namespace for policy IDs and stable local node IDs. Do not derive authority or tenancy from a display name.', 'registry_links':['vr.wm-mem-017','WM-KNW-012 parent alignment candidate','WM-MEM-007 and WM-MEM-013 runtime evidence boundaries']},
 'canon_and_patch': {'canonicalization_rules':['Keep policy identity distinct from revision identity, receipt identity and content digest.','Preserve typed effects, normative class, explicit unknowns and original evidence references; normalization must not invent permission.'], 'patch_rules':['Require expected revision and authorized change rationale; material scope, authority or effect changes create a new reviewed revision.','Do not overwrite a prior approved policy in place or silently activate a replacement.'], 'compatibility_rules':['Version all target profiles and declare unsupported vocabulary.','Treat broadened scope, changed precedence or weakened obligations as potentially incompatible; require explicit review and external activation evidence.']},
 'artifact_rules': {'identity_priority':['Authoritative master-system identifier','Governed global identifier or IRI','Dimension-assigned UUID or ULID'], 'timestamp_rule':'Use RFC 3339 timestamps with seconds and an explicit offset or Z. Distinguish effective time, event time and observation or ingestion time. Require a profile for clock uncertainty and interval endpoints.', 'serial_naming_rule':'Use policy ID, artifact role and revision ID in names; timestamps may aid navigation but never establish identity.', 'integrity_rule':'Record digest algorithm and covered bytes for evidence artifacts. A digest is neither issuer authentication nor policy authority. Protect evidence references and minimize retained payloads.'},
 'policies':['All subject rules here are proposed recall-profile design; cited standards do not certify this hierarchy or implementation.','Resolve applicable authorized policy before ordinary memory use at every recall path; a missing current policy binding or unresolved mandatory constraint requires withholding the affected recall under this proposed profile.','An empty applicable-policy set is distinct from an unavailable set. Only a governed base profile may permit ordinary recall when applicability is known and no rule applies.','Context policy cannot expand sharing grants, override a higher authority outside its mandate, convert a preference to a prohibition or rewrite factual evidence.','Dangerous content is represented only as policy restrictions, reviewer roles and evidence references. No operational attack procedure is stored.','Protect instruction and data boundaries at external enforcement points; neither delimiters nor policy labels prove enforcement.','Single-provider reviewable draft only: external review, source/version verification and executable conformance remain open.'],
 'crud': {'read':['Authorize views at bundle, layer, finding and artifact scope; conceal sensitive policy text and withheld-memory details where required.'], 'create':['Allow authorized authors to create drafts with master identity, origin class, mandate and typed scope. Missing operational bindings remain explicit gaps.'], 'update':['Require expected revision, recorded approval evidence and a new revision for material change; keep lifecycle approval separate from runtime activation.'], 'delete':['Retire or supersede policy records before authorized payload deletion. Apply the adopting retention profile, holds and minimal lawful tombstones; do not retain personal payloads indefinitely merely for provenance.','The policy repository custodian executes local disposition under adopted authority. WM-MEM-010 and the memory custodian own referenced-memory retention and erasure; policy deletion grants no new recall access.']},
 'roles':[{'name':n,'responsibilities':rs} for n,rs in [
 ('Policy steward',['Maintains policy identity, purpose, scope and evidence references.']),('Approving authority',['Verifies mandate and approves exact revisions and bounded exceptions.']),('Runtime integrator',['Binds external evaluation and enforcement points and supplies activation or revocation acknowledgments.']),('Assurance reviewer',['Reviews scope, conflict, capacity and injection-resistance evidence without asserting untested conformance.']),('Record custodian',['Applies authorized policy-record retention, minimization and access controls.'])]],
 'access': {'default_rule':'Deny access or mutation unless an adopting authority grants the specific purpose and scope. Policy visibility does not authorize recall execution.', 'scopes':['bundle','layer','finding','artifact'], 'exceptions':['Require a separately authorized, scoped, time-bounded exception; protected parent constraints remain binding.'], 'audit_requirements':['Reference externally mastered evidence of actor, mandate, exact revision, change reason and result.','Log sufficient metadata to explain scope and refusal without copying withheld memory or secret policy content; apply retention limits.']},
 'agents_bootstrap': {'filename':'AGENTS.md','required_fields':['Name','Type','Specification URL','Storage type URL','Interface URL','Processes URL'],'read_order':['Read adopting Dimension authority, access and retention policy.','Read this specification, review holds and pinned policy/precedence bindings.','Resolve policy revisions and external runtime/evidence contracts before proposing changes.']}}

checklist = [
 ('identity','covered','Stable authored policy and revision identities; no identity by date or relevance score.'),
 ('lifecycle','covered','Local policy states and evidence; runtime activation and revocation remain externally evidenced.'),
 ('relationships','covered','Explicit candidate neighbor boundaries; relation ledger currently has no matching rows.'),
 ('temporal','covered','Validity, observation and cache freshness requirements; clock profile remains adopter-specific.'),
 ('provenance','covered','Origin, approval and revision evidence are distinguished from truth and authority.'),
 ('ownership','covered','Role-based stewardship and mandate references; no commercial owner assumptions.'),
 ('validation','gap','Research schema validated separately; nested instance schemas and runtime fixtures are not implemented.'),
 ('access','covered','Tenant and purpose binding, restrictive defaults and authorized views.'),
 ('retention and deletion','covered','Policy records follow adopting retention; memory erasure remains delegated.'),
 ('interoperability','gap','Conceptual ODRL, XACML and PROV-O alignment only; loss and round-trip evidence required.'),
 ('recognition and observation','covered','Authored policy recognized by issuer, mandate, class and provenance; recalled wording alone is insufficient.'),
 ('direct properties','covered','Normative class, scope, effect, status and validity are policy properties; physical dimensions do not apply.'),
 ('capabilities and behavior','covered','Proposed local record functions have preconditions and effects; operational enforcement is external.'),
 ('physical measurements','not-applicable','Abstract policy has no mass or geometry; region and capacity are external applicability inputs.'),
 ('context and evidence','covered','Every-recall checkpoints and linked receipts preserve the policy/evidence distinction.')]
coverage = dict(claim='Proposed source-grounded structure for an authored context policy that constrains ordinary memory use at recall. Selected primary evidence supports the concepts; this is neither a complete policy engine nor a universal standard. Independent review and runtime conformance remain open.',confidence='medium',checklist=[dict(dimension=d,status=s,notes=n) for d,s,n in checklist],known_omissions=['Independent external review absent under the owner waiver.','Direct HTTP checks not attempted because the owner reports a sandbox block; coordinator must run check_sources.py. Browser content access is not measured direct HTTP success.','Current errata, immutable OWASP revision, licensing and complete source-version verification remain open. NIST evidence is limited to its official abstract.','Executable nested schemas, pinned neighbor specifications and tested ODRL/XACML mappings remain incomplete.','No implementation, runtime test, distributed revocation guarantee, complete consent regime or jurisdiction-specific legal profile is supplied.'],conflicts=[],regional_assumptions=['Technology-neutral design; NIST concepts are not treated as universal law.','Authority, consent, residency, retention and emergency exceptions require an adopting jurisdiction and organizational profile.'],adversarial_checks=['A highly ranked or recent memory cannot self-promote into an approved policy.','Unknown policy availability differs from a verified empty applicable set; neither is automatically a permit.','Scope mismatch, stale approval and contradictory mandatory rules must not be repaired by widening authority.','Cached summaries, delegated recalls and capacity overflow require explicit runtime checkpoint evidence.','Retirement does not prove revocation propagation, and withholding recall does not prove erasure.','No operational security procedure or executable attack payload is included.'])
result=dict(schema_version='1.0.0',model=model,sources=sources,structure={'bundles':bundles},functions=functions,composition=composition,service_layers=service,coverage=coverage)
write('codex.result.json',result)
write('codex.manifest.json',dict(contract_version='1.0.0',model_id='WM-MEM-017',provider='codex',status='complete',completed_at=NOW,method='Local source-grounded research; web content reviewed; no external provider pass',result_sha256=hashlib.sha256((HERE/'codex.result.json').read_bytes()).hexdigest()))
write('provider-attempts.json',dict(model_id='WM-MEM-017',sequence=100,recorded_at=NOW,policy='single-provider-waiver',policy_path='research/provider-policy.json',owner_override='Skip both external passes for this run; perform local Codex research and a separate no-tools self-audit.',providers=[dict(provider=p,status='skipped',attempt_count=0,result_admitted=False,reason='Explicit owner override under the existing single-provider waiver') for p in ['claude','grok']]))
with (ROOT/'planning/VERCY-UNIFIED-MEGA-REGISTRY.csv').open(encoding='utf-8-sig',newline='') as f:
    registry=next(r for r in csv.DictReader(f) if r['model_id']=='WM-MEM-017')
with (ROOT/'planning/VERCY-MODEL-RELATIONS.csv').open(encoding='utf-8-sig',newline='') as f:
    relations=[r for r in csv.DictReader(f) if r['source_model_id']=='WM-MEM-017' or r['target_model_id']=='WM-MEM-017']
assert not registry['legacy_alias'] and not registry['existing_spec_ref'] and not relations
assert not (ROOT/'card-supplements/wm-mem-017-context-policy.json').exists()
write('registry-input.json',registry)
write('relations-input.json',relations)
prompt='# Local research boundary\n\nExactly WM-MEM-017, sequence 100. Owner override permits writes only to this run and its publication folder.\n\n## Registry context\n\n'+json.dumps(registry,indent=2)+'\n\n## Known relations\n\n'+json.dumps(relations)+'\n\n## Previous-version material (non-authoritative)\n\nNo legacy alias or specification is registered. No matching card supplement exists. Registry provenance is an unverified historical label, not external review evidence for this run.\n\n## Machine-gate preflight\n\nUse research/model-research.schema.json, repository validation and a separate frozen local audit. All inferred neighbor links are candidate references.\n'
(HERE/'codex.prompt.md').write_text(prompt,encoding='utf-8')
checker=(ROOT/'research/runs/wm-pol-017/check_sources.py').read_text(encoding='utf-8').replace('WM-POL-017','WM-MEM-017')
(HERE/'check_sources.py').write_text(checker,encoding='utf-8')
write('source-http-checks.json',dict(model_id='WM-MEM-017',status='not-run-sandbox-restriction',attempt_count=0,http_200_count=0,source_count=len(sources),note='Owner reports direct HTTP is blocked. No direct requests were attempted and no HTTP status was measured. Coordinator can run check_sources.py outside the sandbox.',sources=[dict(source_id=s['id'],url=s['url'],http_status=None,status='not-attempted') for s in sources]))
print('Serialized Context Policy: 6 bundles, 12 layers, 18 findings, 54 questions, 6 sources.')
