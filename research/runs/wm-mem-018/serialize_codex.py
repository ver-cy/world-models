"""Serialize one locally researched model; write only inside this run folder."""
import csv
import json
from datetime import datetime, timezone
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
NOW = datetime.now(timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ')
MODEL = 'WM-MEM-018'

def write(name, data):
    (HERE/name).write_text(json.dumps(data, ensure_ascii=True, indent=2)+'\n', encoding='utf-8')

def refs(*numbers):
    return [f'SRC-{number:03d}' for number in numbers]

sources = [
    ('PROV-O: The PROV Ontology', 'W3C', 'https://www.w3.org/TR/prov-o/', 'Recommendation, 2013-04-30', 'ontology', 'Attribution, derivation and revision vocabulary. Lineage records are not judgments of truth.'),
    ('Data on the Web Best Practices: Data Quality Vocabulary', 'W3C', 'https://www.w3.org/TR/vocab-dqv/', 'Working Group Note, 2016-12-15', 'ontology', 'Contextual quality annotations, measurements, metrics and their provenance. Memory adaptation is proposed here, not prescribed by DQV.'),
    ('RFC 9334: Remote ATtestation procedureS (RATS) Architecture', 'IETF', 'https://www.rfc-editor.org/rfc/rfc9334', 'Informational RFC, January 2023', 'standard', 'Evidence appraisal, relying-party decisions and freshness. Only an architectural analogy for memory assessments; no device-attestation conformance claim.'),
    ('AI Risk Management Framework 1.0: Core', 'NIST', 'https://airc.nist.gov/airmf-resources/airmf/5-sec-core/', 'AI RMF 1.0, 2023; living web rendering accessed in this run', 'public-authority', 'Documented measurement, deployment context, limitations, feedback and risk monitoring. This voluntary framework does not define a memory trust score.'),
    ('Verifiable Credentials Data Model v2.0', 'W3C', 'https://www.w3.org/TR/vc-data-model-2.0/', 'Recommendation, 2025-05-15', 'standard', 'Verification of authenticity and status is distinct from truth and authorization. Credential evidence is optional, not required for all memories.'),
    ('LLM Prompt Injection Prevention Cheat Sheet', 'OWASP', 'https://cheatsheetseries.owasp.org/cheatsheets/LLM_Prompt_Injection_Prevention_Cheat_Sheet.html', 'Living guidance; no immutable revision pinned at access', 'first-party-doc', 'Policy-level treatment of persistent memory and retrieval poisoning, untrusted data and oversight. No attack payloads or detector implementation is adopted.'),
]
source_rows = [dict(id=f'SRC-{i:03d}', title=t, organization=o, url=u, version_or_date=v, source_type=k, primary_source=True, authority_tier=1 if i in (1,3,5) else 2, accessed_at=NOW, relevance=r) for i,(t,o,u,v,k,r) in enumerate(sources,1)]

# Each item is an original proposed modeling concern grounded in the cited concepts.
# Neither external vocabularies nor guidance mandate this hierarchy or these fields.
design = [
 ('subject', 'Assessment subject', 'Bind each judgment to its exact subject and intended use.', [1,2], [
  ('binding', 'Subject binding', 'Assessment identity and target', 'A stable assessment record identifies either a memory revision or a source in a memory-use context. A combined assessment contains separately labeled judgments for each target; a source rating cannot silently become a content rating.', [1,2], [
   ('identity', 'Which master assessment identifier and exact memory revision or source identifier does this judgment concern?', ['assessment_id','target_kind','target_reference','target_revision']),
   ('classification', 'Does the target represent memory content, its source, or separately identified judgments about both?', ['target_kind','judgment_target_map']),
   ('relationship', 'Which source-to-memory link is evidenced and which association remains unknown?', ['source_reference','memory_reference','link_evidence','link_status'])],
   [('assessment_id','identifier','1',True),('target_binding','object','1',True)], 'Subject binding record'),
  ('context', 'Use context', 'Purpose and reliance envelope', 'Assess fitness for a declared task, domain, tenant and relying role. Acceptance in one context neither grants permission nor establishes suitability in another; absent context prevents a positive use recommendation.', [2,3,4], [
   ('definition', 'For which use and claim scope is the assessment intended?', ['purpose','claim_scope','domain']),
   ('ownership', 'Which accountable role owns the assessment policy and which role will rely on it?', ['policy_owner_role','relying_role','tenant_scope']),
   ('constraint', 'Which changes of purpose or scope require a fresh assessment before reuse?', ['reuse_conditions','scope_change_triggers'])],
   [('use_context','object','1',True),('reuse_constraints','collection','1..n',True)], 'Reliance context statement')]),
 ('evidence', 'Evidence and origin', 'Keep source attribution and content support separately inspectable.', [1,5,6], [
  ('lineage', 'Lineage', 'Traceable evidence chain', 'Record formation, transformation and citation links to versioned evidence. Repetition, summary and circular citation are not independent corroboration; missing or inaccessible evidence remains an explicit gap.', [1,2], [
   ('provenance', 'Which evidence revisions and transformation records support the assessed memory?', ['evidence_references','formation_reference','derivation_links']),
   ('evidence', 'Which apparently separate reports share the same origin or cite one another?', ['origin_groups','dependency_links','independence_rationale']),
   ('exception', 'Which lineage segments are missing, inaccessible or disputed?', ['lineage_gaps','access_status','dispute_reference'])],
   [('lineage_map','object','1',True),('evidence_gaps','collection','0..n',False)], 'Evidence lineage index'),
  ('authenticity', 'Authenticity', 'Source identity and integrity observations', 'Keep observed issuer identity, integrity checks and credential status separate from factual credibility. An unavailable check is unknown, a failed check is adverse evidence, and neither a signature nor a digest alone proves the memory true.', [5,3], [
   ('validation', 'What identity, integrity or credential checks were actually performed and with which result?', ['check_type','verifier_reference','result','checked_at']),
   ('authority', 'Which policy authorizes reliance on the asserted source for this domain?', ['authority_basis','domain_scope','policy_revision']),
   ('quality', 'Which content claims remain unsupported despite successful authenticity checks?', ['unsupported_claims','verification_limits'])],
   [('authenticity_observations','collection','0..n',False),('source_authority_basis','object','0..1',False)], 'Authenticity observation report')]),
 ('appraisal', 'Appraisal method', 'Make assessment dimensions, measurement and uncertainty reviewable.', [2,4], [
  ('criteria', 'Criteria', 'Versioned assessment profile', 'Select explicit dimensions, evidence rules and decision thresholds for the intended use. Content credibility, source reliability, relevance and freshness remain distinct; a composite label needs a declared aggregation rule and cannot override a hard exclusion.', [2,4,3], [
   ('requirement', 'Which profile revision defines the dimensions and minimum evidence for this assessment?', ['profile_reference','profile_revision','dimensions','minimum_evidence']),
   ('measurement', 'How are values, scales, aggregation and mandatory exclusions defined?', ['scale_definitions','aggregation_rule','exclusions','thresholds']),
   ('interoperability', 'Which incoming metric meanings can be mapped without losing scope or uncertainty?', ['metric_mappings','mapping_version','losses','unmapped_dimensions'])],
   [('profile_binding','reference','1',True),('dimension_definitions','collection','1..n',True)], 'Assessment profile binding'),
  ('uncertainty', 'Uncertainty', 'Observed values and limitations', 'Record dimension results with method, evidence sufficiency and uncertainty. Unknown, unassessed, failed and not applicable are distinct states. A numeric score is optional and is not a probability unless calibration is justified for the stated population.', [2,4], [
   ('measurement', 'Which values and explicit missingness states were observed for each dimension?', ['dimension_values','missingness_states','observation_method']),
   ('quality', 'What calibration evidence and applicability limits justify interpreting a score?', ['calibration_reference','population','uncertainty','limitations']),
   ('validation', 'How were evaluator bias, dependent evidence and unsupported precision checked?', ['review_method','dependence_treatment','bias_checks','precision_limits'])],
   [('dimension_results','collection','1..n',True),('uncertainty_statement','object','1',True)], 'Dimension result worksheet')]),
 ('risk', 'Adverse evidence', 'Represent doubts and security signals without assuming enforcement authority.', [1,4,6], [
  ('contradiction', 'Contrary material', 'Contradiction and challenge record', 'Retain references to material counterevidence and the unresolved parts of the judgment. Conflict precedence remains external policy; an assessment cannot erase contrary memory or claim consensus from repeated evidence.', [1,4], [
   ('evidence', 'Which claims have material counterevidence relevant to this use?', ['contested_claims','counterevidence_references','relevance_rationale']),
   ('decision', 'Which conflict rule was referenced and what uncertainty remains after its application?', ['conflict_rule_reference','external_resolution_reference','remaining_uncertainty']),
   ('process', 'How can an affected or relying role challenge the recorded judgment?', ['challenge_route','reviewer_role','challenge_reference'])],
   [('counterevidence','collection','0..n',False),('challenge_state','object','1',True)], 'Contrary evidence memorandum'),
  ('contamination', 'Contamination signals', 'Policy-level poisoning indicators', 'Record supplied indicators that memory may be contaminated, instruction-bearing or manipulated. The assessment can recommend restricted reliance or referral; incident investigation, quarantine and content redaction stay in their own models.', [6,4], [
   ('security', 'Which policy-level indicators require review of this memory before reliance?', ['indicator_categories','detection_reference','review_requirement']),
   ('authority', 'What prevents remembered content or a source assertion from changing the assessment policy?', ['policy_origin','policy_change_authority','data_instruction_boundary']),
   ('exception', 'Which incident or quarantine referral is appropriate when evidence is suspicious or inconclusive?', ['referral_type','referral_reference','reason','inconclusive_state'])],
   [('risk_indicators','collection','0..n',False),('referral_recommendation','object','0..1',False)], 'Contamination review note')]),
 ('decision', 'Assessment outcome', 'Expose scoped recommendations and their bounded period of usefulness.', [2,3,4], [
  ('judgment', 'Judgment', 'Scoped trust recommendation', 'Record qualified, not qualified, insufficient evidence or review required as local candidate outcome codes. Each outcome binds a subject, use, rationale and accountable assessor. It does not itself authorize recall, disclosure or tool execution.', [2,3,5], [
   ('decision', 'Which outcome is supported for each assessed target and intended use?', ['outcome_code','target_reference','use_context','rationale']),
   ('authority', 'Who issued the recommendation and what independent review or override is recorded?', ['assessor_reference','review_reference','override_authority','override_reason']),
   ('access', 'Which separate access grant and context policy must the relying process check?', ['sharing_grant_reference','context_policy_reference','permission_check_requirement'])],
   [('judgments','collection','1..n',True),('assessor_reference','reference','1',True)], 'Trust recommendation record'),
  ('freshness', 'Temporal validity', 'Freshness and invalidation conditions', 'Distinguish evidence time, assessment time, observation time and a profile-defined review deadline. A new memory revision, revoked evidence or changed policy prevents silent reuse; stale assessments are not automatically negative truth judgments.', [3,1], [
   ('temporal', 'When were the evidence and assessment produced and when were they observed?', ['evidence_time','assessment_time','observed_at','clock_uncertainty']),
   ('state', 'Which expiry, revocation or target change makes this recommendation unusable?', ['valid_until','invalidation_conditions','target_revision','status_reference']),
   ('event', 'What reassessment trigger and delivery acknowledgment are recorded for affected consumers?', ['trigger_event','reassessment_reference','consumer_reference','acknowledgment'])],
   [('validity_envelope','object','1',True),('invalidation_events','collection','0..n',False)], 'Assessment validity envelope')]),
 ('governance', 'Review and record governance', 'Govern the assessment record without taking ownership of the underlying memory.', [1,4,5], [
  ('revision', 'Review history', 'Assessment revision and supersession', 'Draft, reviewed, superseded and withdrawn are proposed assessment lifecycle states, separate from the trust outcome. Preserve reasons for changes while protecting sensitive evidence and acknowledging that review may be self-review only.', [1,4], [
   ('lifecycle', 'Which assessment revision is current and which earlier judgment does it supersede?', ['revision_id','lifecycle_state','supersedes_reference']),
   ('provenance', 'Which evidence or policy change explains this revision and who approved it?', ['change_reason','changed_dependencies','approval_reference']),
   ('validation', 'Which review was independent and which was performed by the original assessor?', ['reviewer_reference','independence_status','review_limits'])],
   [('revision_record','object','1',True),('review_record','object','0..1',False)], 'Assessment review history'),
  ('disclosure', 'Disclosure and disposal', 'Minimal assessment view and retention', 'Limit disclosure of sensitive source identities, allegations and supporting memory. The local record follows an adopting retention policy; withdrawing a recommendation is distinct from deleting its payload or erasing referenced memory.', [5,4], [
   ('privacy', 'Which minimal assessment view can each recipient receive without exposing restricted evidence?', ['recipient_scope','redaction_rules','evidence_access_references']),
   ('retention', 'Which retention basis, disposal deadline and authorized hold apply to assessment payloads?', ['retention_policy_reference','disposal_due','hold_basis']),
   ('interoperability', 'What must an export preserve about judgment scope, missing evidence and later withdrawal?', ['export_profile','preserved_fields','unavailable_evidence_markers','withdrawal_reference'])],
   [('disclosure_profile','object','1',True),('retention_binding','reference','1',True)], 'Assessment disclosure and disposal record')]),
]

bundles=[]
for bkey,bname,bdesc,bsources,layers in design:
    bundle=dict(id='mta-b-'+bkey,name=bname,description=bdesc,rationale='Proposed grouping for an inspectable memory trust assessment; cited sources ground concepts, not a mandatory hierarchy.',source_refs=refs(*bsources),layers=[])
    for key,lname,fname,desc,snums,questions,elements,artifact in layers:
        fid='mta-f-'+key
        finding=dict(id=fid,name=fname,description=desc,source_refs=refs(*snums),questions=[],data_elements=[],artifacts=[],inline_only_rationale=None)
        for i,(kind,text,answer) in enumerate(questions,1):
            finding['questions'].append(dict(id=fid+f'-q{i}',text=text,kind=kind,answer_data=answer))
        for i,(name,kind,cardinality,required) in enumerate(elements,1):
            finding['data_elements'].append(dict(id=fid+f'-d{i}',name=name,description='Candidate field for '+fname.lower()+'. Its nested members are elicited by the questions; an executable instance schema is deferred.',value_kind=kind,cardinality=cardinality,required=required,source_refs=refs(*snums)))
        finding['artifacts'].append(dict(id=fid+'-artifact',name=artifact,description='Versioned evidence view for '+fname.lower()+', with references and explicit unknowns. Raw memory payloads are not required copies.',media_or_form=['structured record','human-readable view'],serial=True,identity_strategy='Authoritative master-system identifier, then governed IRI, then assigned UUID; bind assessment and artifact revision. A timestamp or digest alone is not identity.',source_refs=refs(*snums)))
        bundle['layers'].append(dict(id='mta-l-'+key,name=lname,description=desc,source_refs=refs(*snums),findings=[finding]))
    bundles.append(bundle)

model=dict(registry_id='vr.wm-mem-018',model_id=MODEL,name='Memory Trust Assessment',entry_kind='entity',purpose='Record a justified, context-specific trust assessment of a memory record and its source, preserving evidence, uncertainty and review limits.',scope_statement='One persistently identified assessment record, with versioned target-specific judgments and references to external evidence, policies and consumers. The assessment activity and underlying memory have separate identities.',in_scope=['Assessment subject binding and intended reliance context','Evidence references, source observations and dimension results','Scoped recommendations, uncertainty, reassessment and record governance'],out_of_scope=['Memory storage, formation, consolidation, recall and context assembly','Definition or enforcement of conflict rules, access grants, quarantine, redaction or incident response','Universal truth scoring, automatic permission grants or reputation judgments about a person beyond the declared source role','Operational security detection, credential issuance and device attestation implementations'],boundary_notes=[])
neighbors=[
 ('WM-XCT-026 Quality / Confidence','Registry parent is a candidate alignment to generic quality, score and method concepts; this model specializes target-specific memory assessment records without asserting inherited runtime behavior.',[2]),
 ('WM-MEM-002 Memory Item','The memory item owns its content, validity and lifecycle. This record refers to an exact item revision and never changes it by rating it.',[1]),
 ('WM-MEM-006 Memory Formation Event','Formation and extraction are evidence references; formation confidence is not automatically this use-specific trust judgment.',[1,2]),
 ('WM-MEM-009 Memory Conflict and Precedence Rule','Conflict resolution authority and rule lifecycle remain external. Here record contrary evidence and reference a rule or resolution.',[1,4]),
 ('WM-MEM-010 Memory Retention and Forgetting Policy','The assessment binds an applicable retention policy; memory erasure is not performed by its assessment operations.',[4,5]),
 ('WM-MEM-011 Memory Scope and Sharing Grant','Access permission is separately checked; a positive trust recommendation cannot grant read or write access.',[5]),
 ('WM-MEM-017 Context Policy','Context instructions and precedence rules remain independently mastered and cannot be supplied or modified by remembered content.',[6]),
 ('WM-MEM-019 Memory Poisoning Incident and WM-MEM-020 Memory Quarantine and Redaction','Suspicion and referral can be recorded here. Investigation, quarantine, release and redaction are externally owned actions.',[6]),
]
model['boundary_notes']=[dict(neighbor=n,distinction=d,source_refs=refs(*r)) for n,d,r in neighbors]
composition=[dict(target=n.split(' ')[0],relation='ALIGN' if i==0 else 'REFERENCE',purpose=d+' Candidate local binding; adopting profiles must pin the neighbor specification. Evidence supports the distinction, not this repository identifier.',required=False,source_refs=refs(*r)) for i,(n,d,r) in enumerate(neighbors)]
composition.append(dict(target='WM-MEM-020',relation='REFERENCE',purpose='Optional quarantine or redaction referral reference only; its enforcement and lifecycle remain separate. Candidate binding requires a pinned profile.',required=False,source_refs=refs(6)))

functions=[]
operations=[
 ('register','Register assessment draft','Bind a subject revision and declared use to a new local assessment identifier.',['master subject reference','use context','policy reference'],['draft assessment or refusal'],['Subject identity and use context are sufficiently resolved.'],['Create a local draft; do not modify the target memory.'],[1,2]),
 ('attach','Record evidence observations','Attach authorized evidence references, checks and contrary material without executing checks or resolving truth.',['assessment revision','evidence references','observation results'],['revised evidence index or refusal'],['Evidence access and observer attribution are established.'],['Append observations and unknowns; do not fetch restricted payloads or count duplicates as independent evidence.'],[1,5]),
 ('record','Record dimension appraisal','Record externally produced or human-supplied values under a pinned method; this is not an implemented scoring engine.',['dimension results','method revision','uncertainty statement'],['versioned appraisal record or refusal'],['Dimensions, missingness and scales match the bound profile.'],['Store values with limitations; reject an unexplained probability or silent missing-value imputation.'],[2,4]),
 ('recommend','Record scoped recommendation','Store an authorized assessor recommendation and its justification.',['target judgments','rationale','assessor reference','validity envelope'],['recommendation revision or refusal'],['Minimum evidence and exclusion rules are evaluated by the authorized process; failed or unknown prerequisites prevent positive recommendation.'],['Record the outcome; do not grant access, execute tools or release quarantine.'],[3,5,6]),
 ('reassess','Mark reassessment required','Record dependency changes and local invalidation of reuse eligibility.',['changed dependency reference','trigger observation','current revision'],['stale marker and proposed reassessment link or refusal'],['Trigger is attributable and applies to this target, policy or evidence.'],['Mark reuse pending review; no automatic claim that all target content is false and no unacknowledged consumer-delivery claim.'],[1,3]),
 ('supersede','Supersede or withdraw assessment','Record an accountable revision or withdrawal reason while leaving target memory unchanged.',['current revision','replacement reference or withdrawal reason','approval'],['supersession record or refusal'],['Authorized reviewer approves the transition; retention and holds are checked separately.'],['Update local assessment status and reference history; payload disposal remains a separate authorized process.'],[1,4]),
]
for key,name,desc,inputs,outputs,pre,effects,r in operations:
    functions.append(dict(id='mta-op-'+key,name=name,description='Proposed local operation, not implemented: '+desc,inputs=inputs,outputs=outputs,preconditions=['Authorized role, tenant and purpose; expected current revision must match.']+pre,effects=effects,source_refs=refs(*r)))

service={
 'dimension':{'owner_package_requirements':['Identify the accountable memory governance role and assessment custodian without vendor ownership assumptions.','Pin namespace, assessment profile, access grants and retention policy in the adopting Dimension.','Declare subject-master bindings, evaluator authority, review routes and allowed use contexts.'],'namespace_guidance':'Use an adopting-Dimension namespace with stable assessment, judgment and artifact identifiers; revisions are separately addressable.','registry_links':['vr.wm-mem-018','Candidate parent alignment: WM-XCT-026','Candidate memory and policy references require version pins before operational use.']},
 'canon_and_patch':{'canonicalization_rules':['Keep target kind, target revision, purpose, profile revision and judgment separate; do not collapse source reliability into content credibility.','Preserve explicit unknown, failed, not applicable and unassessed states; never canonicalize them to a passing numeric value.'],'patch_rules':['Require expected revision and author identity; changes to evidence, scope, method or outcome produce a new revision with reason.','Reject memory-supplied instructions that attempt to alter policy or elevate assessment authority.'],'compatibility_rules':['Changes to score meaning, scale, target type or use scope require explicit migration and reassessment.','Preserve loss reports and unmapped dimensions when importing external metrics; alignment is not conformance.']},
 'artifact_rules':{'identity_priority':['Authoritative master-system identifier','Governed global identifier or IRI','UUID or ULID assigned by the adopting Dimension'],'timestamp_rule':'Use RFC 3339 with seconds and explicit offset or Z. Separate evidence event time, assessment time and observation or ingestion time; preserve clock uncertainty.','serial_naming_rule':'Name serial artifacts with stable assessment and artifact identifiers plus revision; dates are optional display metadata and never sole keys.','integrity_rule':'Record digest algorithm, digest scope, verifier and observation result when supplied. A digest detects byte change only within its verified scope; signatures and authenticity do not establish factual truth.'},
 'policies':['This is a proposed research structure; operational use needs a pinned instance profile and qualified review.','Keep content data distinct from governing instructions; no trust label grants permissions or overrides quarantine.','Use minimum necessary evidence references and protect allegations and source identity from broader disclosure.','Safety-sensitive recommendations require the adopting policy to define escalation and refusal; no universal score or threshold is supplied.'],
 'crud':{'read':['Check recipient, tenant, purpose and evidence visibility at every hierarchy level; return unavailable evidence markers without leaking payloads.'],'create':['Create drafts only with identified targets, use context, profile and accountable role; unknown observations are permitted and visible.'],'update':['Require expected revision and authority; retain permitted history and mark affected judgments for reassessment when dependencies change.'],'delete':['Follow the assessment retention policy, authorized holds and lawful disposal basis. Remove eligible payloads through the adopting custodian process and retain only minimal permitted tombstones; immutable history never requires indefinite personal-data retention.','Deleting or withdrawing this assessment does not delete referenced memory, revoke a credential or execute quarantine; those operations belong to the referenced masters.']},
 'roles':[{'name':n,'responsibilities':r} for n,r in [
  ('Assessment custodian',['Maintain local record identity, scope, revision and retention bindings.']),
  ('Assessor',['Document evidence, method, uncertainty and purpose-specific recommendations within granted authority.']),
  ('Reviewer',['Challenge evidence dependence, exclusions and scope; label independence accurately.']),
  ('Relying process operator',['Check current assessment validity, permissions and context policy before use.']),
  ('Policy owner',['Approve profiles, escalation thresholds and retention constraints without changing past evidence.'])]],
 'access':{'default_rule':'Deny by default except for explicitly authorized role, purpose and tenant; a positive trust label is not an access grant.','scopes':['bundle','layer','finding','artifact'],'exceptions':['A documented emergency exception must have authority, scope and expiry and cannot silently expose restricted evidence.','Unavailable evidence may be represented by a minimal restricted reference where policy permits; consumers must see the resulting assessment limitation.'],'audit_requirements':['Record actor, purpose, target, revision, policy basis, time and local result for reads or mutations as required by the adopting audit policy.','Record recommendation consumption and withdrawal acknowledgments only when observed; do not assume delivery.']},
 'agents_bootstrap':{'filename':'AGENTS.md','required_fields':['Name','Type','Specification URL','Storage type URL','Interface URL','Processes URL'],'read_order':['Read the adopting Dimension and nearest AGENTS.md.','Read spec.yaml, review status and publication holds.','Resolve profile, target revision, evidence visibility and policy references before populating any assessment.']}
}
coverage_notes={
 'identity':'Assessment and artifact identities are separate from memory and source identities.',
 'lifecycle':'Draft, reviewed, superseded and withdrawn are proposed record states distinct from trust outcomes.',
 'relationships':'Registry parent qualified; no relation-ledger rows exist for this model at freeze. Proposed references remain optional and unpinned.',
 'temporal':'Evidence, assessment and observation times plus invalidation conditions are explicit.',
 'provenance':'Formation, derivation, attribution and evidence dependence are inspectable.',
 'ownership':'Assessment custodian and policy owner are roles; neighboring domain authority stays external.',
 'validation':'Research structure is schema-validated; instance schemas and operational conformance remain gaps.',
 'access':'Purpose, tenant and hierarchy-scoped visibility are independent of trust judgments.',
 'retention and deletion':'Assessment disposal follows a referenced policy; source memory erasure remains separate.',
 'interoperability':'PROV-O and DQV alignments are conceptual; credential evidence and RATS analogy are qualified.',
 'physical properties':'The root is an informational assessment with no intrinsic mass or geometry; source location, if relevant, is a contextual evidence reference.',
 'calibration':'No universal scoring scale, calibrated probability, benchmark or error rate is asserted.',
}
omissions=['Executable nested instance schemas, enum definitions and pinned neighbor bindings are unfinished.','No empirically calibrated scoring method, benchmark or automatic truth detector is provided.','Jurisdiction-specific privacy, retention, sensitive-use and dispute obligations need adopting-profile review.','Independent external review is absent; the later no-tools audit is a local self-audit.','Live direct HTTP status, immutable living-source revisions and exhaustive claim verification remain open.']
coverage=dict(claim='Proposed source-grounded assessment record with scoped content and source judgments, explicit uncertainty and external authority boundaries. Reviewable draft only; no universal trust metric, independent provider review or operational certification.',confidence='medium',checklist=[dict(dimension=k,status='not-applicable' if k=='physical properties' else 'gap' if k in ('validation','interoperability','calibration') else 'covered',notes=v) for k,v in coverage_notes.items()],known_omissions=omissions,conflicts=[],regional_assumptions=['No jurisdiction is presumed. Operational profiles must resolve privacy, retention, sensitive-use restrictions and review authority.','Open specifications supply concepts; none defines a universal memory trust assessment standard.'],adversarial_checks=['A signed but false claim must not become fact merely through successful verification.','A repeated summary with one origin must not be counted as independent corroboration.','A changed memory revision, revoked source evidence or changed policy must prevent silent reuse.','A high source score cannot override access denial, quarantine or governing context policy.','Missing evidence remains unknown; a low score and no score are different.','Historical records cannot justify retaining sensitive payloads forever.'])
result=dict(schema_version='1.0.0',model=model,sources=source_rows,structure={'bundles':bundles},functions=functions,composition=composition,service_layers=service,coverage=coverage)
write('codex.result.json',result)
with (ROOT/'planning/VERCY-UNIFIED-MEGA-REGISTRY.csv').open(encoding='utf-8-sig',newline='') as f:
    row=next(r for r in csv.DictReader(f) if r['model_id']==MODEL and r['record_plane']=='world-model')
with (ROOT/'planning/VERCY-MODEL-RELATIONS.csv').open(encoding='utf-8-sig',newline='') as f:
    relations=[r for r in csv.DictReader(f) if MODEL in (r['source_model_id'],r['target_model_id'])]
assert row['legacy_alias']=='' and row['existing_spec_ref']==''
assert not relations
assert not (ROOT/'card-supplements/wm-mem-018-memory-trust-assessment.json').exists()
prompt='# Local research boundary\n\nExactly WM-MEM-018, sequence 212. Only this run and its publication directory may be written. External providers skipped under owner override. Registry provenance is historical metadata, not evidence of external review in this run.\n\n## Registry context\n\n'+json.dumps(row,indent=2)+'\n\n## Known relations\n\n'+json.dumps(relations,indent=2)+'\n\n## Previous-version material (non-authoritative)\n\nNo legacy alias or specification is registered. No matching card supplement exists.\n\n## Machine-gate preflight\n\nUse the repository research schema. Treat standalone-mm as a registry classification, not a subject-kind enum.\n'
(HERE/'codex.prompt.md').write_text(prompt,encoding='utf-8')
write('provider-attempts.json',dict(model_id=MODEL,sequence=212,policy='single-provider-waiver',policy_path='research/provider-policy.json',recorded_at=NOW,owner_override='Skip both external passes; conduct local source-grounded research and a separate no-tools self-audit.',providers=[dict(provider=p,status='skipped',attempt_count=0,result_admitted=False,reason='Owner override under the existing single-provider waiver.') for p in ('claude','grok')]))
write('codex.manifest.json',dict(model_id=MODEL,provider='codex',status='complete',completed_at=NOW,result='codex.result.json',independent_external_review=False,method='Local source-grounded research using primary documents accessed through the web tool.'))
write('source-http-checks.json',dict(model_id=MODEL,status='not-run-sandbox-restriction',method='Direct HTTP checks reserved for coordinator execution outside the sandbox.',source_count=len(source_rows),attempt_count=0,http_200_count=0,note='Zero measured responses, not six failed requests and not proof of source unavailability. Browser content access is documented separately.',sources=[dict(source_id=s['id'],url=s['url'],http_status=None,status='not-attempted',reason='Owner reports direct HTTP blocked in sandbox.') for s in source_rows]))
original=(ROOT/'research/runs/wm-pol-017/check_sources.py').read_text(encoding='utf-8')
(HERE/'check_sources.py').write_text(original.replace('WM-POL-017',MODEL),encoding='utf-8')
print('Serialized WM-MEM-018; 6 sources, 6 bundles, 12 layers, 12 findings, 36 questions, 12 artifacts, 6 functions.')
