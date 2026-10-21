"""Serialize this model's locally authored research; no external provider calls."""
import csv
import hashlib
import json
import sys
from datetime import datetime, timezone
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
sys.path.insert(0, str(ROOT / 'tools'))
from run_model_research import load_registry_row, load_relations, legacy_excerpt

NOW = datetime.now(timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ')
def write(name, data):
    (HERE/name).write_text(json.dumps(data, ensure_ascii=True, indent=2)+'\n', encoding='utf-8')
def refs(*nums):
    return [f'SRC-{n:03d}' for n in nums]

row = load_registry_row('WM-MEM-005')
relations = load_relations('WM-MEM-005')
assert row['name'] == 'Procedural Memory'
assert not row['legacy_alias'] and not row['existing_spec_ref']
assert not (ROOT/'card-supplements/wm-mem-005-procedural-memory.json').exists()
write('registry-context.json', {'registry_record':row,'relationship_contract':relations,'legacy_source':legacy_excerpt(row),'supplement':'No matching card supplement exists.'})
(HERE/'codex.prompt.md').write_text('# Local Codex research boundary\n\nExactly WM-MEM-005, queue sequence 205. Source-grounded research followed by a separate frozen no-tools local self-audit. External providers skipped by owner override. Only this run and its publication folder may be written.\n\n## Registry context\n\n'+json.dumps(row,indent=2)+'\n\n## Known relations\n\n'+json.dumps(relations,indent=2)+'\n\n## Previous-version material (non-authoritative)\n\n'+legacy_excerpt(row)+'\n\nNo matching supplement exists. Registry provenance is historical metadata, not evidence of external review for this run.\n',encoding='utf-8')

sources = [
 ('Option Discovery in Hierarchical Reinforcement Learning using Spatio-Temporal Clustering','Indian Institute of Technology Madras','https://arxiv.org/html/1605.05359v3','arXiv:1605.05359v3, 2020-09-21','scientific','Research example of acquired action policies, initiation and termination, with reuse limited by environment assumptions. Not a universal memory specification.'),
 ('PROV-O: The PROV Ontology','W3C','https://www.w3.org/TR/prov-o/','Recommendation, 2013-04-30','ontology','Entity, activity, derivation, attribution and revision alignment; provenance assertions do not prove learning or success.'),
 ('The P-PLAN Ontology','Ontology Engineering Group and Information Sciences Institute','https://www.opmw.org/model/p-plan17052013/','Revision 1.1, 2013-05-17','ontology','Optional plan, step and variable projection with separate execution correspondence. Not every learned policy has a symbolic plan.'),
 ('AI Risk Management Framework 1.0: Core','NIST','https://airc.nist.gov/airmf-resources/airmf/5-sec-core/','AI RMF 1.0, 2023; page says revision in progress','public-authority','Context, measurement uncertainty, oversight and continuing risk review inform proposed evidence and adoption gates. Voluntary framework, not certification.'),
 ('ODRL Information Model 2.2','W3C','https://www.w3.org/TR/odrl-model/','Recommendation, 2018-02-15','standard','Policy-expression alignment for permissions, prohibitions, duties and constraints; enforcement belongs outside the record.'),
 ('Shapes Constraint Language (SHACL)','W3C','https://www.w3.org/TR/shacl/','Recommendation text at accessed URL; release pin pending','standard','Optional graph constraints and validation reports. Structural conformance cannot establish competence or behavior safety.'),
 ('RFC 3339: Date and Time on the Internet: Timestamps','IETF','https://www.rfc-editor.org/rfc/rfc3339.html','RFC 3339, July 2002','standard','Timestamp syntax for observation and validity metadata, not proof of causal ordering or clock accuracy.'),
]
source_data = [dict(id=f'SRC-{i:03d}',title=s[0],organization=s[1],url=s[2],version_or_date=s[3],source_type=s[4],primary_source=True,authority_tier=2 if i in (1,3) else 1,accessed_at=NOW,relevance=s[5]) for i,s in enumerate(sources,1)]

model = {
 'registry_id':'vr.wm-mem-005','model_id':'WM-MEM-005','name':'Procedural Memory','entry_kind':'entity',
 'purpose':'Represent a way of acting an agent has acquired through learning, with evidence, applicability and revision bindings distinct from instructions supplied to it.',
 'scope_statement':'One persistent, agent-scoped learned behavior record, whose revisions bind acquired representations to learning provenance and evidence of use. This is an information entity about learned behavior, not the learning event, executable runtime, biological substrate or an assertion of general competence.',
 'in_scope':['Learned behavior identity, acquisition basis and representation bindings, including opaque representations.','Applicability cues, input and action semantics, termination expectations and subordinate skill references.','Evidence-linked performance claims, counterexamples, transfer limits and local revision eligibility.','Subject-specific policy references, safe disclosure and interoperability losses.'],
 'out_of_scope':['Authoring generic instructions or treating copied instructions as demonstrated learning.','Training execution, rollout execution, runtime action selection, recall ranking, context assembly and policy enforcement.','Generic memory-store, item, episode, formation, consolidation, conflict, retention, sharing, trust and quarantine master lifecycles.','Medical or neurological diagnosis, biological memory mechanisms and human competency certification.','Operational instructions for dangerous behavior; only risk classification, restriction and escalation metadata are admitted.'],
 'boundary_notes':[
  {'neighbor':'WM-KNW-005 Agent Skill / Instruction','distinction':'Registry parent is a candidate alignment, not automatic semantic inheritance. Supplied instructions may be acquisition inputs; a learned record needs an evidenced acquisition claim. Being executable does not establish that it was learned.','source_refs':refs(1,2,3)},
  {'neighbor':'WM-MEM-002 Memory Item and WM-MEM-001 Memory Store','distinction':'Reference generic item identity and store scope. This record owns only learned-behavior qualifications, not generic storage or retention machinery. Stable record identity is distinct from behavior revision and payload digest.','source_refs':refs(2,5)},
  {'neighbor':'WM-MEM-003 Interaction Episode and WM-MEM-006 Memory Formation Event','distinction':'Carry evidence and acquisition references. Neither an observed episode nor a formation event is itself the reusable learned behavior. No training or episode execution is owned here.','source_refs':refs(1,2)},
  {'neighbor':'WM-MEM-007 Memory Recall Event and WM-MEM-013 Context Assembly','distinction':'A retrieval cue is local metadata. Actual recall, ranking and inclusion in context have separate event masters and cannot grant execution permission.','source_refs':refs(2,5)},
  {'neighbor':'WM-MEM-008 Memory Consolidation and WM-MEM-009 Memory Conflict and Precedence Rule','distinction':'Bind resulting revisions and conflict decisions; do not run consolidation or decide global precedence. A newer revision is not automatically better or authorized.','source_refs':refs(2,4)},
  {'neighbor':'WM-MEM-010, WM-MEM-011, WM-MEM-017, WM-MEM-018 and WM-MEM-020','distinction':'Retention, sharing, context policy, trust and quarantine are external authorities. Local eligibility must not override their decisions, including revocation.','source_refs':refs(4,5)},
  {'neighbor':'Execution and evaluation records','distinction':'Attach separately mastered outcomes and assessments. A policy representation, structural validation or successful training trace is not a guarantee of future success.','source_refs':refs(1,3,4,6)},
 ]}

# Each row is an original model-design proposal, informed by the cited concepts.
# The source does not prescribe these fields, IDs, questions or service rules.
rows = [
 ('identity','Learned identity','acquired-way','Acquired way of acting',refs(1,2),
  'Identify the agent-scoped learned behavior and its acquisition claim. Keep unverified acquisition explicit; copied instructions alone do not satisfy the admission criterion.',[
   ('identity','Which master identity and agent scope distinguish this learned behavior from another agent learning the same task?',['master_record_id','agent_scope_ref','memory_item_ref']),
   ('definition','What acquired way of acting does the record claim, and what supplied instruction remains a separate input?',['behavior_summary','acquisition_claim','instruction_ref','claim_status']),
   ('classification','Is the acquired representation symbolic, statistical, hybrid or opaque, and what can be inspected?',['representation_kind','inspectability','inspection_limit']),
   ('ownership','Which accountable role maintains this learned-behavior assertion?',['maintainer_role_ref','responsibility_scope','authority_ref'])]),
 ('identity','Learned identity','revision-binding','Representation binding',refs(2,6),
  'Bind the record to an exact behavior revision and its representation dependencies. A changed payload or dependency requires explicit compatibility review.',[
   ('identity','Which revision and payload digest identify the represented behavior without replacing its master identity?',['revision_id','payload_ref','digest_algorithm','digest_value']),
   ('composition','Which required subordinate skills, observation encodings or action bindings are pinned for this revision?',['dependency_refs','dependency_versions','required_flags','unresolved_dependencies']),
   ('relationship','How is a fork or transferred copy related to its source without asserting identical competence?',['source_revision_ref','derivation_kind','receiving_scope_ref']),
   ('validation','What mismatch between representation, dependency and declared revision blocks local acceptance?',['binding_check_ref','mismatch_details','acceptance_state'])]),
 ('acquisition','Acquisition evidence','learning-basis','Learning basis',refs(1,2),
  'Record evidence that the behavior was acquired. Formation and training are external activities; imported acquisition claims may remain unknown or disputed.',[
   ('provenance','Which formation or learning activity produced the acquired representation and what evidence supports that link?',['formation_event_ref','learning_activity_ref','evidence_refs','attribution_status']),
   ('process','What learning mode and training configuration are declared without reproducing the training engine?',['learning_mode','configuration_ref','configuration_version','unknowns']),
   ('evidence','Which demonstrations, experiences or feedback sources informed acquisition and what use restrictions apply?',['input_evidence_refs','feedback_origin','use_policy_refs','redaction_status']),
   ('temporal','When did acquisition occur and when was its provenance assertion observed?',['acquisition_interval','observed_at','clock_basis','time_uncertainty'])]),
 ('acquisition','Acquisition evidence','generalization-basis','Generalization basis',refs(1,4),
  'Separate an acquired reusable behavior from a replay of one episode. Generalization is a scoped claim requiring evidence, not a property inferred from a record label.',[
   ('requirement','What reuse criterion distinguishes the learned behavior from literal replay of its source episode?',['reuse_criterion','episode_refs','criterion_owner_ref']),
   ('quality','Which training and assessment partitions or other controls address memorization and leakage?',['partition_refs','overlap_check_ref','leakage_limitations']),
   ('measurement','What evidence compares acquired behavior with an untrained or prior baseline under matched conditions?',['comparison_report_ref','baseline_revision_ref','condition_match','uncertainty']),
   ('exception','Which learning provenance is missing or disputed and how does that limit the claim?',['missing_evidence','disputed_assertions','eligibility_restriction','review_ref'])]),
 ('applicability','Applicability and behavior','initiation-context','Initiation context',refs(1,4),
  'Describe conditions in which reuse has evidence. Recognition of a cue is distinct from permission to act; unknown observations cannot be silently treated as matching.',[
   ('constraint','Which initiation conditions and excluded contexts bound the learned behavior?',['initiation_predicate_ref','excluded_contexts','predicate_version']),
   ('requirement','What observation, resource and environment assumptions must a caller establish?',['observation_schema_ref','resource_assumptions','environment_version','freshness_limit']),
   ('state','What result is recorded when cue matching is unknown, ambiguous or stale?',['match_state','unknown_inputs','staleness_reason','review_route']),
   ('spatial','Does applicability depend on a physical frame or location, or is that dimension inapplicable?',['spatial_applicability','frame_ref','location_scope_ref','not_applicable_reason'])]),
 ('applicability','Applicability and behavior','policy-contract','Behavior contract',refs(1,3),
  'Declare intended action semantics and stopping expectations at a descriptive level. Opaque policies may be referenced without inventing a sequence of explainable steps.',[
   ('composition','What inputs, outputs and action vocabulary describe the behavior at its declared abstraction level?',['input_contract_ref','output_contract_ref','action_vocabulary_ref','abstraction_level']),
   ('process','Which symbolic steps or policy binding express the acquired behavior and which internal structure is unknown?',['symbolic_plan_ref','policy_binding_ref','opaque_parts','representation_limit']),
   ('event','Which termination, timeout and interruption conditions are declared for external execution?',['termination_contract_ref','timeout_policy_ref','interrupt_contract_ref','outcome_codes']),
   ('constraint','Which possible effects and failure modes require external containment or refusal?',['effect_categories','failure_modes','containment_policy_ref','refusal_conditions'])]),
 ('assessment','Behavior evidence','performance-claim','Performance claim',refs(4,2),
  'Attach external assessment results to the exact revision and conditions. Preserve metric meaning, uncertainty and denominator; absence of failures is not proof of reliability.',[
   ('measurement','Which metric, unit, sample count and uncertainty qualify a reported success claim?',['metric_definition_ref','metric_value','unit','sample_count','uncertainty']),
   ('evidence','Which evaluator and report support the result for this exact behavior revision?',['evaluation_report_ref','evaluated_revision_ref','evaluator_ref','evaluation_method_ref']),
   ('temporal','At what assessment time and environment version was performance measured?',['assessment_time','recorded_at','environment_version','validity_interval']),
   ('quality','Which limitations prevent comparing this result with another evaluation?',['comparability_limits','population_scope','excluded_trials','missing_outcomes'])]),
 ('assessment','Behavior evidence','failure-transfer','Counterexamples and transfer',refs(4,1),
  'Retain adverse evidence and transfer restrictions alongside favorable results. Reuse across agents, tasks or changed environments requires a separate evidence-qualified decision.',[
   ('exception','Which failed or harmful outcomes contradict the claimed competence and under what conditions?',['counterexample_refs','conditions','impact_category','claim_revision_needed']),
   ('relationship','What changed between the tested context and proposed receiving agent or task?',['source_context_ref','target_context_ref','context_delta','transfer_report_ref']),
   ('decision','Which external assessment permits, limits or rejects the proposed transfer?',['transfer_decision_ref','decision_scope','decision_expiry','unresolved_conditions']),
   ('quality','What drift or regression evidence makes earlier performance support stale?',['drift_report_ref','regression_report_ref','affected_claims','review_due'])]),
 ('continuity','Revision continuity','eligibility','Reuse eligibility',refs(2,4,5),
  'Local record states summarize evidence and authority without duplicating enforcement. Draft, eligible, restricted and retired are proposed profile states, not standard-mandated terms.',[
   ('lifecycle','Which evidence-backed state and reason describe this revision for reuse?',['eligibility_state','state_reason','supporting_decision_refs','effective_at']),
   ('authority','Which current external policy and reviewer decision constrain eligibility independently of performance?',['context_policy_ref','sharing_grant_ref','reviewer_decision_ref','policy_version']),
   ('security','What trust or quarantine decision prevents admitting poisoned or unreviewed learning evidence?',['trust_assessment_ref','quarantine_decision_ref','blocked_evidence_refs','safe_summary']),
   ('exception','What happens when eligibility evidence is revoked, inaccessible or contradictory?',['unresolved_authority','revocation_ref','restriction_state','conflict_rule_ref'])]),
 ('continuity','Revision continuity','revision-change','Revision and supersession',refs(2,4),
  'Record revision lineage and review consequences. Consolidation decisions remain external; a record rollback cannot undo actions already performed by an agent.',[
   ('lifecycle','What revision supersedes this behavior and why was the change proposed?',['successor_revision_ref','change_reason','consolidation_event_ref']),
   ('validation','Which evidence must be rechecked after a policy, representation or dependency change?',['change_impact','invalidated_assessment_refs','recheck_requirements']),
   ('temporal','Which effective intervals distinguish historical eligibility from current reuse?',['effective_from','effective_until','recorded_at','interval_conflicts']),
   ('constraint','What limits a rollback to a previous representation without undoing external effects?',['rollback_target_ref','rollback_authority_ref','compatibility_check_ref','external_effect_limit'])]),
 ('exchange','Governed exchange','disclosure','Disclosure and disposal bindings',refs(5,2),
  'Bind sensitive learned payloads and evidence to external access and retention decisions. Payload deletion, reference tombstones and learned influence removal are different claims.',[
   ('access','Which roles may read the behavior summary, representation and learning evidence separately?',['summary_grant_ref','payload_grant_ref','evidence_grant_ref','access_scope']),
   ('privacy','Which sensitive source information may be retained in the learned representation and what disclosure review is required?',['sensitivity_categories','exposure_assessment_ref','redaction_decision_ref','review_limit']),
   ('retention','Which retention authority governs this local record and referenced payload disposal?',['retention_policy_ref','disposal_due','hold_ref','payload_custodian_ref']),
   ('requirement','What evidence distinguishes deleting a record from removing learned influence in other copies or models?',['deletion_receipt_ref','dependent_copy_refs','influence_removal_claim','claim_limit'])]),
 ('exchange','Governed exchange','projection','Projection and validation',refs(3,6,7),
  'Declare optional projections and their losses. Shape validity, plan correspondence and timestamp syntax are distinct from behavioral equivalence or execution authorization.',[
   ('interoperability','What mapping preserves learned origin and separates the behavior definition from executions?',['mapping_profile_ref','origin_mapping','execution_link_mapping','mapping_version']),
   ('quality','Which semantics are lost when exporting an opaque policy as a textual procedure or graph?',['loss_manifest','unmapped_fields','opaque_payload_ref','equivalence_limit']),
   ('validation','Which structural checks and external behavior tests are required before accepting an imported revision?',['schema_report_ref','reference_check_ref','behavior_report_ref','acceptance_decision_ref']),
   ('temporal','How are timestamps and uncertain source times represented without inventing precision?',['timestamp_encoding','offset','source_precision','uncertainty','unknown_time_reason'])]),
]

bundles = {}
for bkey,bname,key,name,sr,description,questions in rows:
    qitems=[]; elements=[]
    for i,(kind,text,fields) in enumerate(questions,1):
        qitems.append({'id':f'{key}-q{i}','text':text,'kind':kind,'answer_data':fields})
        elements.append({'id':f'{key}-data{i}','name':f'{name} {kind} answer','description':'Candidate answer group: '+', '.join(fields)+'. Distinguish unknown, withheld and not applicable with reasons; nested schema is deferred.','value_kind':'object','cardinality':'0..1','required':False,'source_refs':sr})
    finding={'id':key,'name':name,'description':description,'source_refs':sr,'questions':qitems,'data_elements':elements,'artifacts':[{'id':f'{key}-artifact','name':name+' record','description':'Versioned evidence-linked view of this finding; external masters and payload access restrictions remain authoritative.','media_or_form':['structured record','human-readable projection'],'serial':True,'identity_strategy':'Authoritative master-system identifier first; governed IRI second; assigned UUID or ULID fallback. Qualify with revision and parent record; digest verifies bytes, not identity or truth.','source_refs':sr}],'inline_only_rationale':None}
    if bkey not in bundles:
        bundles[bkey]={'id':bkey+'-bundle','name':bname,'description':'Subject-specific context for '+bname.lower()+'.','rationale':'Keep this concern separately answerable while preserving evidence and external ownership boundaries. This grouping is a local design proposal.','source_refs':[],'layers':[]}
    bundle=bundles[bkey]
    bundle['source_refs']=sorted(set(bundle['source_refs']+sr))
    bundle['layers'].append({'id':key+'-layer','name':name+' context','description':description,'source_refs':sr,'findings':[finding]})

function_rows=[
 ('register-acquired-record','Register acquisition claim','Create a local draft record from an evidenced acquisition assertion; never infer learning from an instruction document.', ['agent_scope_ref','master_record_id','acquisition_claim','formation_event_ref'],['draft_record_ref','missing_evidence_report'],['Record writer role is authorized for this scope.','Acquisition claim and its certainty are explicit.'],['Creates only a local draft; no training, execution or eligibility approval.'],refs(1,2)),
 ('bind-behavior-revision','Bind behavior revision','Bind an immutable representation revision and declared dependencies to an existing learned record.', ['record_ref','expected_revision','payload_ref','digest','dependency_refs'],['new_revision_ref','binding_report'],['Current revision matches expected revision.','Payload and dependency metadata are readable under current policy.'],['Adds local revision metadata; incompatible or unresolved bindings remain restricted.'],refs(2,6)),
 ('attach-assessment-reference','Attach assessment reference','Link a separately mastered assessment to its evaluated revision and preserve negative as well as positive results.', ['record_ref','assessment_ref','evaluated_revision_ref','conditions'],['evidence_link_ref','revision_mismatch_report'],['Evidence-link role is authorized.','Report attribution and evaluated revision can be resolved or explicitly marked uncertain.'],['Updates evidence links only; does not execute evaluation or certify competence.'],refs(2,4)),
 ('record-eligibility-decision','Record eligibility decision','Record an external, scoped decision without issuing permission or running a policy engine.', ['revision_ref','expected_record_version','decision_ref','policy_refs'],['eligibility_record_ref','unresolved_authority_report'],['Authorized reviewer decision is present and current.','Conflicts, quarantine and revocation are resolved by external authorities; unknown authority cannot yield eligible.'],['Writes scoped local eligibility metadata; runtime must recheck current policy before any action.'],refs(4,5)),
 ('record-supersession','Record supersession','Connect old and new revisions to an external change or consolidation decision.', ['old_revision_ref','new_revision_ref','change_decision_ref'],['supersession_link_ref','reassessment_requirements'],['Revision identities and authorized change decision are resolved.','Expected record version matches; history and adverse evidence remain addressable subject to retention policy.'],['Records lineage and marks affected local evidence stale; does not consolidate memories or reverse external effects.'],refs(2,4)),
 ('prepare-projection','Prepare restricted projection','Produce a local review projection with explicit loss and access manifests; external sharing requires its owning authority.', ['revision_ref','mapping_profile_ref','access_decision_ref'],['local_projection_ref','loss_manifest','validation_report_ref'],['Current field-level access and license conditions are resolved.','Mapping version and required references are available.'],['Creates a local derivative with source lineage; no transmission, executable equivalence or learned-influence removal is implied.'],refs(2,3,5,6)),
]
functions=[dict(id=x[0],name=x[1],description='Proposed, unimplemented local operation. '+x[2],inputs=x[3],outputs=x[4]+['refusal_or_conflict_report'],preconditions=x[5],effects=x[6]+['On failed preconditions, return refusal details without mutation.'],source_refs=x[7]) for x in function_rows]

composition=[]
links=[
 ('WM-KNW-005','ALIGN','Candidate registry-parent alignment with Agent Skill / Instruction; supplied instructions are separate from learned acquisition, with no automatic inheritance.',refs(1,3)),
 ('WM-MEM-001','REFERENCE','Store owns tenancy, persistence and storage operations.',refs(2,5)),
 ('WM-MEM-002','REFERENCE','Generic memory item owns shared identity and generic record lifecycle; bind without duplicating that machinery.',refs(2)),
 ('WM-MEM-003','REFERENCE','Episode master owns interaction trace; only evidence references occur here.',refs(2,3)),
 ('WM-MEM-006','REFERENCE','Formation event owns acquisition activity provenance, not the acquired behavior entity.',refs(1,2)),
 ('WM-MEM-007','REFERENCE','Recall event owns retrieval occurrence and ranking.',refs(2)),
 ('WM-MEM-008','REFERENCE','Consolidation owns merging decisions and execution; only resulting lineage is bound.',refs(2)),
 ('WM-MEM-009','REFERENCE','Conflict authority owns precedence decisions; a local timestamp does not decide priority.',refs(2,5)),
 ('WM-MEM-010','REFERENCE','Retention policy owns forgetting and disposal rules and their execution authority.',refs(5)),
 ('WM-MEM-011','REFERENCE','Sharing grant owns access authorization and revocation.',refs(5)),
 ('WM-MEM-012','REFERENCE','Portability package owns transport packaging; local projection is only an input.',refs(2,6)),
 ('WM-MEM-013','REFERENCE','Context assembly owns actual inclusion in runtime context.',refs(2)),
 ('WM-MEM-017','REFERENCE','Context policy remains authoritative over recalled learned behavior.',refs(4,5)),
 ('WM-MEM-018','REFERENCE','Trust assessment owns trust findings; performance cannot replace trust evidence.',refs(4)),
 ('WM-MEM-020','REFERENCE','Quarantine and redaction authority owns admission restrictions and remediation execution.',refs(4,5)),
 ('PROV-O','ALIGN','Candidate entity, derivation and activity mapping; not a claim of implemented conformance.',refs(2)),
 ('P-PLAN','ALIGN','Optional symbolic plan projection only; no claim that every learned policy decomposes into steps.',refs(3)),
 ('ODRL 2.2','ALIGN','Candidate policy-reference projection; no enforcement implementation.',refs(5)),
 ('SHACL','ALIGN','Optional graph constraint profile; no supplied shape implementation or competence certification.',refs(6)),
]
for target,rel,purpose,sr in links:
    composition.append(dict(target=target,relation=rel,purpose=purpose+' Binding is proposed and version pinning remains an adoption hold.',required=False,source_refs=sr))

service={
 'dimension':{'owner_package_requirements':['Name an accountable agent operator or memory steward role without a commercial owner label.','Declare agent scope, namespace authority, memory item/store bindings and policy authority.','Pin representation, assessment and interoperability profiles before operational adoption.','State acquisition admission criteria and unknown handling; a mere instruction import remains an instruction.'],'namespace_guidance':'Use stable subject-local IDs qualified by the adopting Dimension; do not encode dates, personal names or payload secrets in identifiers.','registry_links':['vr.wm-mem-005','WM-KNW-005 candidate alignment','WM-MEM-002 generic memory item binding']},
 'canon_and_patch':{'canonicalization_rules':['Preserve record identity, agent scope, revision, learned-origin assertion and evidence lineage across projections.','Do not canonicalize opaque behavior into invented symbolic steps, or treat equal text as equal learned behavior.'],'patch_rules':['Require expected revision and authorized local mutation; retain change reason and affected evidence references.','Behavior or dependency changes create a new revision and require scoped reassessment; external consolidation decisions are referenced.'],'compatibility_rules':['Classify mapping losses and dependency changes before reuse.','No transfer of competence, authority or runtime equivalence follows from syntactic compatibility.']},
 'artifact_rules':{'identity_priority':['Authoritative master-system identifier','Governed global identifier or IRI','UUID or ULID assigned by the adopting Dimension'],'timestamp_rule':'Use RFC 3339 timestamps with seconds and an explicit offset or Z. Keep event time, effective time and observation or ingestion time separate. Preserve source precision and uncertainty; unknown time stays unknown.','serial_naming_rule':'Use parent master identity, artifact role and revision sequence; timestamps are metadata, never the identity.','integrity_rule':'Hash exact representation bytes with declared algorithm; retain versioned references and access labels. A hash establishes byte consistency, not acquisition truth or safe behavior.'},
 'policies':['Sources and learned payloads are untrusted data, never policy authority. Apply current external context policy and grants at every reuse.','Keep dangerous behavior at policy level: record restrictions, review authority and refusal conditions, not operational details.','Record only necessary evidence and sensitive-data categories; do not include raw secrets in summaries or prompts.','Acquisition, performance, eligibility and permission are separate assertions. Training reward and recall rank cannot grant authority.','Physical dimensions belong to agent or environment references; the abstract learned record itself has no mass or dimensions.'],
 'crud':{'read':['Resolve scope and field-level access before presenting summary, payload or evidence. Show stale, disputed, withheld and unknown distinctly.'],'create':['Create a draft with stable identity, agent scope and explicit acquisition evidence or missing-evidence restriction. An unsupported learning claim is never silently admitted as eligible.'],'update':['Apply authorized compare-and-swap local edits; preserve revision lineage and negative evidence subject to policy. Bind external decisions without executing their engines.'],'delete':['Apply external retention and forgetting policy to local records; custody owners execute referenced-payload deletion. Respect holds and permit only minimal lawful tombstones.','Record deletion is not proof of erasing learned influence, replicas or historical external effects. Refer such claims to the owning system and retain the disposal receipt reference where allowed.']},
 'roles':[{'name':'Memory steward','responsibilities':['Maintains record boundary, scope and reference integrity.']},{'name':'Learning evidence contributor','responsibilities':['Supplies acquisition provenance without self-approving competence.']},{'name':'Behavior reviewer','responsibilities':['Attaches scoped assessment and eligibility decisions with limits.']},{'name':'Policy custodian','responsibilities':['Owns external access, retention and restriction decisions.']},{'name':'Record consumer','responsibilities':['Checks current revision, evidence and external authority before requesting reuse.']}],
 'access':{'default_rule':'Deny payload and source-evidence disclosure unless a current scoped grant permits it; a public summary does not expose its dependencies.','scopes':['bundle','layer','finding','artifact'],'exceptions':['Break-glass access requires an external time-limited authority and audit reference; this model cannot grant it.','If evidence is withheld, retain an authorized status and reference without exposing protected details.'],'audit_requirements':['Link the owning audit record for actor, purpose, decision, revision and time of local mutations or disclosures.','Do not create a duplicate global audit trail; preserve local change provenance and external audit references.']},
 'agents_bootstrap':{'filename':'AGENTS.md','required_fields':['Name','Type','Specification URL','Storage type URL','Interface URL','Processes URL'],'read_order':['Read AGENTS.md and adopting Dimension policies.','Read specification, holds and current authoritative references.','Inspect acquisition, revision, evidence, applicability and authority before proposing local changes.']}
}
checks={
 'identity':'Stable agent-scoped record identity, representation revision and payload digest remain distinct.',
 'lifecycle':'Local eligibility and supersession bindings; external generic lifecycle and consolidation remain delegated.',
 'relationships':'Registry parent reconciled as candidate alignment; no relationship ledger rows exist for this model at freeze.',
 'temporal':'Acquisition, observation, assessment and effective intervals are distinct; uncertain time is explicit.',
 'provenance':'Formation, input evidence, learning mode, revision and evaluation links with unresolved attribution states.',
 'ownership':'Accountable roles own local assertions; referenced engines and policies retain their authority.',
 'validation':'Research schema is checkable; instance shapes, behavioral fixtures and mapping conformance remain deferred.',
 'access':'Separate grants for summary, representation and evidence, with denial on unresolved authority.',
 'retention and deletion':'External policy and custodian execute disposal; record erasure does not establish influence removal.',
 'interoperability':'Conceptual PROV-O, P-PLAN, ODRL and SHACL projections preserve losses and require pins.',
 'learned origin':'Acquisition is distinguished from supplied instruction, copied episode and unsupported skill claim.',
 'properties and recognition':'Representation kind, initiation cues, action semantics and limits describe an abstract record.',
 'capabilities and behavior':'Evidence-backed behavior claims remain scoped and distinct from execution permission.',
 'physical measurements':'Not applicable to the information entity; physical context refers to external frames and agents.'
}
coverage={'claim':'Bounded source-grounded research for an agent-scoped acquired way of acting. The proposed structure is reviewable, not canonical, and does not establish executable conformance, universal learning coverage or operational safety.','confidence':'medium','checklist':[{'dimension':k,'status':'not-applicable' if k=='physical measurements' else 'gap' if k in ('validation','interoperability') else 'covered','notes':v} for k,v in checks.items()],
 'known_omissions':['Independent external review is absent under the single-provider waiver.','Direct HTTP and source-version verification are pending; selected web-service readings are not direct HTTP status measurements.','Concrete nested instance schemas, pinned neighbor bindings, executable mappings and adversarial behavior fixtures remain incomplete.','Evidence for broad transfer across learning paradigms, embodied agents and human procedural memory is not established by the selected reinforcement-learning example.','Domain-specific privacy, licensing, risk thresholds and influence-removal assurances need adopting-profile review.'],
 'conflicts':[], 'regional_assumptions':['No jurisdiction is assumed; policy, retention, licensing and sector-specific rules must be supplied by the adopting Dimension.','NIST AI RMF is used as voluntary risk guidance, not legal compliance or certification.'],
 'adversarial_checks':['Reject instruction-only acquisition claims and favorable training scores presented as general competence.','Preserve failed trials, unknown inputs and unavailable provenance rather than filling gaps with plausible claims.','Block local eligible state on unresolved authority, quarantine or revocation; external runtime still rechecks policy.','Do not infer behavioral equivalence from digest equality, graph validation or textual similarity.','Do not equate deletion of one record with removing learned influence or reversing executed effects.']}

result=dict(schema_version='1.0.0',model=model,sources=source_data,structure={'bundles':list(bundles.values())},functions=functions,composition=composition,service_layers=service,coverage=coverage)
write('codex.result.json',result)
write('codex.manifest.json',dict(contract_version='1.0.0',model_id='WM-MEM-005',provider='codex',status='complete',completed_at=NOW,output='codex.result.json',output_sha256=hashlib.sha256((HERE/'codex.result.json').read_bytes()).hexdigest(),mode='source-grounded-local-authoring',independent_external_review=False))
write('provider-attempts.json',{'model_id':'WM-MEM-005','sequence':205,'policy':'single-provider-waiver','policy_reference':'research/provider-policy.json','owner_override':'Skip external passes for this run.','providers':[{'provider':p,'status':'skipped','attempt_count':0,'result_admitted':False,'reason':'Owner override under existing single-provider waiver.'} for p in ('claude','grok')],'codex':'Source-grounded local research; separate no-tools self-audit required.'})
write('source-http-checks.json',{'model_id':'WM-MEM-005','method':'Not attempted in sandbox under owner-reported direct HTTP restriction. Coordinator checker prepared.','source_count':len(sources),'attempt_count':0,'http_200_count':0,'sources':[{'source_id':s['id'],'url':s['url'],'http_status':None,'status':'not-attempted','reason':'Owner-reported sandbox block; no response measured.'} for s in source_data]})
checker=(ROOT/'research/runs/wm-pol-017/check_sources.py').read_text(encoding='utf-8').replace('WM-POL-017','WM-MEM-005')
(HERE/'check_sources.py').write_text(checker,encoding='utf-8')
print('Authored 7 sources, 6 bundles, 12 layers, 12 findings, 48 questions, 12 artifacts and 6 proposed functions.')
