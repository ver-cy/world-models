"""Serialize the source-grounded local research proposal. No external calls."""
import csv
import hashlib
import json
from datetime import datetime, timezone
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
NOW = datetime.now(timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ')
MODEL = 'WM-MEM-019'

def write(name, value):
    (HERE / name).write_text(json.dumps(value, ensure_ascii=True, indent=2) + '\n', encoding='utf-8')

def refs(*ns):
    return [f'SRC-{n:03d}' for n in ns]

source_rows = [
    ('OWASP Top 10 for Agentic Applications 2026', 'OWASP', 'https://genai.owasp.org/download/52117/?tmstv=1765059207', 'Version 2026, December 2025; ASI06, pages 24-26', 'first-party-doc', 'ASI06 distinguishes reused context from one-time prompts and motivates scoped memory integrity controls. Selected section read through web retrieval; no commercial examples are adopted.'),
    ('Incident Response Recommendations and Considerations for Cybersecurity Risk Management: A CSF 2.0 Community Profile', 'NIST', 'https://nvlpubs.nist.gov/nistpubs/SpecialPublications/NIST.SP.800-61r3.pdf', 'SP 800-61 Rev. 3, April 2025', 'public-authority', 'RS.AN-06/07 and RC.RP-03/05 ground investigation records, provenance and recovery verification. Recommendations inform this proposed incident case; they do not prescribe its fields.'),
    ('Adversarial Machine Learning: A Taxonomy and Terminology of Attacks and Mitigations', 'NIST', 'https://nvlpubs.nist.gov/nistpubs/ai/NIST.AI.100-2e2025.pdf', 'AI 100-2e2025, March 2025; official page notes April correction and June potential errata', 'public-authority', 'Sections 3.2-3.4 distinguish supply-chain poisoning and direct/indirect prompting. Classification vocabulary only; no attack instructions or assertion that all memory incidents alter model weights.'),
    ('PROV-O: The PROV Ontology', 'W3C', 'https://www.w3.org/TR/prov-o/', 'Recommendation, 30 April 2013', 'ontology', 'Starting-point and qualified derivation terms inform reference lineage, attribution and revision links. Provenance records do not themselves establish content truth or attacker identity.'),
    ('The Incident Object Description Exchange Format Version 2', 'IETF', 'https://www.rfc-editor.org/rfc/rfc7970.html', 'RFC 7970, November 2016', 'standard', 'Sections 3.2-3.5 and 3.3.1 ground incident identifiers, related records and disclosure restrictions. This is conceptual alignment, not a complete IODEF binding.'),
    ('AI Agent Security Cheat Sheet', 'OWASP', 'https://cheatsheetseries.owasp.org/cheatsheets/AI_Agent_Security_Cheat_Sheet.html', 'Living guidance accessed 2026-10-21; immutable revision not pinned', 'first-party-doc', 'Sections 1-4 support separate authorization, untrusted content handling, memory isolation and review of consequential actions. Code examples and claimed detection efficacy are not adopted.'),
    ('Traffic Light Protocol: Standards Definitions and Usage Guidance', 'FIRST', 'https://www.first.org/tlp/', 'TLP 2.0, authoritative from August 2022; selected sections 1-3', 'standard', 'Sharing labels and source-authorized expansion inform incident disclosure views. TLP is not a legal basis, encryption scheme, licensing rule or substitute for access control.'),
]
sources = [dict(id=f'SRC-{i:03d}', title=r[0], organization=r[1], url=r[2], version_or_date=r[3], source_type=r[4], primary_source=True, authority_tier=1 if r[4] in ('standard','ontology','public-authority') else 2, accessed_at=NOW, relevance=r[5]) for i,r in enumerate(source_rows,1)]

model = {
    'registry_id':'vr.wm-mem-019', 'model_id':MODEL, 'name':'Memory Poisoning Incident', 'entry_kind':'entity',
    'purpose':'Represent one suspected or confirmed case of compromised agent memory or reused context, with evidence, response decisions and recovery assurance.',
    'scope_statement':'A persistent incident case records hypotheses, observations, affected-reference scope and authorized response outcomes. It survives reclassification, closure and reopening. Retained or retrievable context must be implicated; persistence may cross reasoning cycles within one session and need not cross sessions. A rejected write can remain a suspected or prevented incident. This proposal is format-neutral and policy-level.',
    'in_scope':['Case identity, accountable roles and scoped assessment status', 'Evidence of attempted or actual contamination of retained or reused context', 'Time-qualified affected sets, derivation hypotheses and observed consequences', 'Containment and recovery decision records with externally supplied execution evidence', 'Restricted reporting, residual uncertainty, closure and reopening'],
    'out_of_scope':['Memory store, record and quarantine masters or their runtime enforcement', 'Regulatory classification, deadlines, legal advice and report submission', 'General model-weight or training-data poisoning without a memory/context link', 'One-time prompt injection without retained-context involvement', 'Exploit payloads, attack recipes, executable remediation and automatic authorization'],
    'boundary_notes':[
        {'neighbor':'WM-AI-010 AI Incident Report', 'distinction':'Registry parent candidate is reconciled as an optional report reference, not inherited regulatory scope. A poisoning case may lead to several reports or none. Incident identity and report identity are distinct.', 'source_refs':refs(2,5)},
        {'neighbor':'WM-MEM-001 Memory Store', 'distinction':'The incident keeps affected store and namespace references with revision/time scope. Store ownership, retention enforcement and retrieval operations remain external.', 'source_refs':refs(1,6)},
        {'neighbor':'WM-MEM-018 Memory Trust Assessment', 'distinction':'A trust assessment is separately mastered evidence. A low trust score alone does not establish a poisoning incident or a malicious actor.', 'source_refs':refs(1,3)},
        {'neighbor':'WM-MEM-020 Memory Quarantine and Redaction', 'distinction':'The incident references quarantine requests and receipts. It neither executes quarantine nor duplicates write-time filtering and redaction lifecycle.', 'source_refs':refs(1,6)},
        {'neighbor':'Detection event and malicious-content artifact', 'distinction':'Multiple alerts or suspicious records may relate to one case. Neither a single alert nor a content hash is the case identity, and a valid signature does not establish benign semantics.', 'source_refs':refs(2,4,5)}
    ]
}

# All hierarchy and field groupings below are local design proposals grounded in
# the listed concepts. The external sources do not mandate this schema.
rows = [
('case-governance','Case governance','identity','Case identity','Case continuity',
 'Keep one case master while retaining duplicate, split and related-case links; an incident report remains a separate reference.', [2,5], [
 ('identity','Which case identifier and issuing authority distinguish this incident from its alerts and reports?','case_id; issuing_authority; alert_refs; report_refs'),
 ('relationship','What evidence justifies merging, splitting or relating this case to another case?','related_case_refs; relation_type; rationale; decision_ref'),
 ('classification','What qualifies the case as suspected, confirmed, prevented, refuted or unresolved memory poisoning?','assessment_status; criteria_profile; retained_context_link; uncertainty'),
 ('ownership','Which accountable incident role owns the case and which memory owner retains system authority?','incident_owner_ref; memory_owner_refs; responsibility_boundary')]),
('case-governance','Case governance','authority','Decision authority','Scoped authority',
 'Record who can approve each response and which external authority must validate execution. Content found in memory cannot authorize its own handling.', [2,6], [
 ('authority','Which policy and role authorize this incident decision for the affected tenant and purpose?','policy_ref; policy_revision; actor_role; tenant_scope; purpose'),
 ('constraint','Which proposed actions exceed the investigator mandate or require a separate approval?','action_ref; authority_limit; required_approver; refusal_reason'),
 ('exception','How is a time-limited emergency exception recorded and subsequently reviewed?','exception_ref; scope; expiry; review_owner; review_result'),
 ('security','What separates retrieved incident content from instructions and approval evidence?','content_label; approval_origin; trusted_channel; validation_record')]),
('recognition','Recognition and assessment','signals','Detection signals','Signal qualification',
 'Record observations and competing explanations before promoting a suspicion. Detector confidence is distinct from case confirmation and actor attribution.', [1,3], [
 ('evidence','Which observable difference or alert triggered concern about retained context?','signal_ref; baseline_ref; observed_difference; observer'),
 ('quality','Which benign update, stale information or ordinary generation error could explain the signal?','alternative_hypotheses; contrary_evidence; review_status'),
 ('temporal','What are the suspected contamination interval, first observation and report times?','event_interval; first_observed_at; reported_at; precision; clock_basis'),
 ('validation','What evidence threshold and reviewer support confirmation or refutation of this case?','criterion_ref; evidence_refs; reviewer_ref; disposition; uncertainty')]),
('recognition','Recognition and assessment','surface','Context surface','Contamination classification',
 'Qualify the affected context role and alleged entry boundary without assuming training-time poisoning or proven malicious intent.', [1,3,6], [
 ('classification','Which memory or context surface is implicated and how is it reused?','surface_kind; store_ref; context_ref; reuse_mode'),
 ('provenance','Which ingestion or update path is evidenced and which parts remain hypotheses?','entry_boundary_ref; input_origin_ref; evidence_status; missing_links'),
 ('constraint','What distinguishes an attempted rejected write from committed or consumed contamination?','write_disposition; commit_ref; consumption_ref; unknown_state'),
 ('relationship','Which related prompting or model-poisoning case needs a separate reference?','related_case_ref; classification_mapping; mapping_version; distinction')]),
('evidence-scope','Evidence and affected scope','custody','Evidence custody','Protected evidence index',
 'Index controlled evidence with collector, revision and handling history. Store restricted payloads externally as inert material; a digest verifies bytes, not truth.', [2,4], [
 ('provenance','Who collected each evidence item from which master revision and under what authority?','evidence_ref; source_revision; collector_ref; collection_authority'),
 ('evidence','Which integrity and custody records permit the reviewer to assess later changes?','digest_algorithm; digest; custody_event_refs; verification_result'),
 ('privacy','What sensitive content can be replaced by a restricted reference or a redacted derivative?','sensitivity; minimization_basis; restricted_ref; derivative_ref'),
 ('access','Which environment and reader controls keep evidence inert during inspection?','review_environment_ref; rendering_policy; reader_scope; access_log_ref')]),
('evidence-scope','Evidence and affected scope','propagation','Affected context set','Bounded lineage scope',
 'Represent the assessed boundary of affected records and derived contexts. A derivation link indicates possible propagation, not proof that every descendant is compromised.', [1,4], [
 ('composition','Which record revisions, summaries, embeddings and caches are included in the affected set?','affected_refs; revisions; representation_kind; scope_basis'),
 ('relationship','Which derivation links support suspected propagation and where does lineage stop?','derivation_refs; link_evidence; traversal_boundary; unknown_descendants'),
 ('security','Which tenant, user, session or agent boundaries were crossed or remain unassessed?','namespace_refs; boundary_status; assessed_scope; unassessed_scope'),
 ('measurement','How are affected-set counts bounded by snapshot time, denominator and incomplete visibility?','snapshot_at; count; denominator; estimate_method; uncertainty')]),
('impact','Impact and prioritization','consequence','Observed consequence','Consequence attribution',
 'Separate exposure, consumption and downstream effects. Record observed consequences and alternative causes without equating suspicious content with realized harm.', [2,3], [
 ('event','Which downstream decision or action actually used the suspect context?','consumption_event_ref; action_ref; evidence_ref; unknown_consumption'),
 ('evidence','What supports or contradicts a causal link between contamination and the observed outcome?','causal_hypothesis; supporting_refs; contrary_refs; assessment'),
 ('classification','Which confidentiality, integrity, availability or safety interests were affected or only exposed?','interest; affected_or_exposed; stakeholder_ref; consequence_ref'),
 ('measurement','What impact estimate includes units, method, observation window and uncertainty?','impact_value; unit; method; window; uncertainty; assessor')]),
('impact','Impact and prioritization','priority','Response priority','Contextual severity decision',
 'Keep local priority, confidence and regulatory reportability separate. Severity requires an adopting profile and can change with evidence.', [2,5], [
 ('decision','Which severity and response priority were assigned using which profile revision?','severity; priority; profile_ref; profile_revision; decision_ref'),
 ('quality','How does uncertainty in affected scope alter the priority rationale?','uncertainty_statement; scope_assumption; rationale; reassessment_trigger'),
 ('authority','Who determines whether a separate regulatory incident report is required?','reporting_role; report_ref; applicability_assessment_ref; status'),
 ('temporal','When must this priority be reassessed and which event brings that review forward?','review_due; trigger_event; assignee; escalation_ref')]),
('response','Response decisions and assurance','containment','Containment decision','Bounded containment record',
 'Record intended scope, approval and observed receipt for containment. A request or local case status is not evidence that the external store has enforced it.', [1,2,6], [
 ('process','What containment objective and scoped targets were submitted to the authorized control owner?','objective; target_refs; target_revisions; request_ref'),
 ('authority','Which approval binds the intended containment action to the actor and target scope?','approval_ref; actor_ref; approved_scope; validity_interval'),
 ('state','Which external receipt establishes applied, partial, failed or unknown containment?','receipt_ref; applied_scope; execution_status; observed_at'),
 ('constraint','What service impact, reversibility limits and monitoring conditions accompany containment?','availability_impact; reversal_conditions; residual_exposure; monitoring_ref')]),
('response','Response decisions and assurance','recovery','Recovery assurance','Restoration evidence',
 'Record recovery criteria and external validation of restored context. Known-good status needs evidence; rollback of memory does not undo prior downstream actions.', [1,2], [
 ('requirement','What evidence qualifies a baseline or replacement context for this restoration?','baseline_ref; revision; qualification_evidence; approver'),
 ('validation','Which independent-of-suspect-context checks cover restored records and derived representations?','test_plan_ref; coverage_refs; evaluator_ref; result_refs; gaps'),
 ('state','Which root-cause, cache, replica or downstream remediation items remain unresolved after restoration?','open_item_refs; residual_risk; affected_ref; responsible_owner'),
 ('decision','Who accepts return to use for which scope and under which observation conditions?','acceptance_ref; authorized_scope; monitoring_window; rollback_trigger')]),
('closure','Communication and case continuity','disclosure','Controlled disclosure','Recipient-specific report view',
 'Create reviewable incident views with explicit recipients and restrictions. Sharing labels do not grant legal authority or replace payload access control.', [5,7], [
 ('access','Which recipients and sharing restrictions apply to each incident view?','view_ref; recipient_scope; sharing_label; additional_restrictions'),
 ('privacy','Which omissions or redactions prevent sensitive memory and unrelated tenant data from entering the report?','redaction_record_ref; omitted_scope; reason; reviewer'),
 ('interoperability','Which IODEF fields and local extensions can be mapped without losing uncertainty or identity?','mapping_profile; field_map; unmapped_fields; loss_report'),
 ('authority','Which approval and receipt distinguish a prepared view from an externally delivered report?','approval_ref; delivery_ref; delivery_status; source_permission_ref')]),
('closure','Communication and case continuity','continuity','Closure and retention','Reopenable case disposition',
 'A case can close with explicit unresolved risk or be refuted; closure does not certify universal cleanup. Preserve minimal continuity while respecting scoped retention and disposal decisions.', [2,4,7], [
 ('lifecycle','Which evidence and authorized disposition permit closure and which trigger reopens this case?','closure_basis; disposition; approver_ref; reopening_trigger'),
 ('retention','Which retention schedule or hold governs each evidence class and its derivatives?','record_class; schedule_ref; hold_ref; review_date; disposal_authority'),
 ('process','How are accepted lessons assigned and their completion tracked outside this case?','lesson_ref; action_owner; followup_ref; verification_status'),
 ('exception','What minimal tombstone preserves reference continuity after lawful deletion or correction?','tombstone_id; disposition_ref; surviving_metadata; redaction_basis')]),
]

bundles = []
for bkey,bname,lkey,lname,fname,description,ns,qs in rows:
    bid='mem-'+bkey
    lid='mem-layer-'+lkey
    fid='mem-finding-'+lkey
    if not bundles or bundles[-1]['id'] != bid:
        bundles.append(dict(id=bid,name=bname,description='Local proposed incident context for '+bname.lower()+'.',rationale='Groups decisions that share a case concern while retaining external system authority.',source_refs=[],layers=[]))
    bundle=bundles[-1]
    bundle['source_refs']=sorted(set(bundle['source_refs']+refs(*ns)))
    elements=[]
    questions=[]
    for i,(kind,text,fields) in enumerate(qs,1):
        field_names=fields.split('; ')
        questions.append(dict(id=f'{fid}-q{i:02d}',text=text,kind=kind,answer_data=field_names))
        elements.append(dict(id=f'{fid}-data{i:02d}',name=f'{lname} {kind} record',description='Candidate object fields: '+fields+'. Preserve unknown, absent and not-applicable distinctly; nested instance schema remains a hold.',value_kind='object',cardinality='0..n',required=False,source_refs=refs(*ns)))
    artifact=dict(id=f'{fid}-artifact',name=fname+' record',description='Versioned case record or restricted reference containing the answers and their evidence, author and review state. This artifact contains no active attack instructions.',media_or_form=['structured record','restricted evidence index'],serial=True,identity_strategy='Authoritative master-system ID plus revision; otherwise a governed IRI or assigned UUID. Case linkage is explicit. Content digest is an integrity attribute, never the sole identity.',source_refs=refs(*ns))
    finding=dict(id=fid,name=fname,description=description,source_refs=refs(*ns),questions=questions,data_elements=elements,artifacts=[artifact],inline_only_rationale=None)
    bundle['layers'].append(dict(id=lid,name=lname,description='Record '+lname.lower()+' for the incident with evidence and declared unknowns.',source_refs=refs(*ns),findings=[finding]))

function_rows=[
 ('register','Register case','Create a local case or reference an existing one after duplicate review.', ['intake reference','issuing namespace','duplicate review'], ['case reference','registration outcome'], 'Create case identity and initial suspected or prevented assessment; do not label a suspicion as confirmed.', [2,5]),
 ('attach-evidence','Attach evidence reference','Associate protected evidence and lineage assertions without importing active payloads.', ['case revision','evidence master reference','custody and classification metadata'], ['evidence link revision','unresolved reference report'], 'Append scoped evidence links and explicit provenance gaps; never execute or trust instructions in the evidence.', [2,4,6]),
 ('assess','Record assessment','Record a reviewer decision about classification, scope, confidence and priority.', ['current case revision','criteria profile','supporting and contrary evidence'], ['assessment revision','rationale and unknowns'], 'Version the case assessment; preserve prior assessments and distinguish refutation from deletion.', [1,3,5]),
 ('record-response','Record response decision and receipt','Link authorized containment or remediation decisions to external execution receipts.', ['decision reference','approval reference','scoped target revisions','external receipt or explicit unknown'], ['response record','decision-to-receipt mismatch report'], 'Record intended and observed status separately; do not perform control actions or infer success from a request.', [2,6]),
 ('review-recovery','Record recovery review','Bind baseline qualification and external validation evidence to a scoped recovery decision.', ['qualified baseline reference','evaluation result references','residual issue list','reviewer decision'], ['recovery assessment','accepted scope and remaining holds'], 'Record return-to-use recommendation or refusal; operational release remains the system owner responsibility.', [1,2]),
 ('dispose','Close, reopen or retire case record','Apply an authorized local lifecycle decision with retention checks and reference continuity.', ['case revision','disposition basis','authority record','retention and hold evaluation'], ['new lifecycle revision or refusal','tombstone reference when applicable'], 'Transition the local record only; preserve traceable decisions and perform no external deletion, report delivery or remediation.', [2,4,7]),
]
functions=[]
for key,name,desc,inputs,outputs,effect,ns in function_rows:
    functions.append(dict(id='mem-fn-'+key,name=name,description='Proposed local operation, not implemented: '+desc,inputs=inputs,outputs=outputs+['structured refusal if authority, evidence or revision checks fail'],preconditions=['Authorized actor, purpose and tenant scope verified outside untrusted case content','Expected case revision matches; references resolve or are explicitly marked unresolved','Adopting policy defines the permitted transition and required review'],effects=[effect,'Record actor, policy revision, prior revision and outcome in the adopting audit service.'],source_refs=refs(*ns)))

composition=[
    dict(target='WM-AI-010',relation='REFERENCE',purpose='Optional separate AI incident report. Registry parent candidate does not establish subtype inheritance or universal reportability.',required=False,source_refs=refs(2,5)),
    dict(target='WM-MEM-001',relation='REFERENCE',purpose='Affected memory store and tenant namespace master, when identifiable. Store operation and retention execution stay external.',required=False,source_refs=refs(1,6)),
    dict(target='WM-MEM-018',relation='REFERENCE',purpose='Optional trust assessment evidence with its own revision and scope; no low-score-to-incident implication.',required=False,source_refs=refs(1,3)),
    dict(target='WM-MEM-020',relation='REFERENCE',purpose='Optional quarantine or redaction record and receipt. This case does not own the control lifecycle.',required=False,source_refs=refs(1,6)),
    dict(target='W3C PROV-O',relation='ALIGN',purpose='Conceptual lineage and attribution mapping; truth and causality require additional evidence.',required=False,source_refs=refs(4)),
    dict(target='IETF RFC 7970 IODEF v2',relation='ALIGN',purpose='Candidate exchange projection requiring an explicit extension and loss profile.',required=False,source_refs=refs(5)),
    dict(target='FIRST TLP 2.0',relation='ALIGN',purpose='Optional recipient sharing marks, subject to stricter policy, legal basis and source permission.',required=False,source_refs=refs(7)),
]

service={
 'dimension':{'owner_package_requirements':['Designate an incident custodian and memory system authority as roles, with tenant scope','Bind a versioned classification, response, retention and disclosure profile','Declare storage, interface and process bindings and evidence-access controls','Pin candidate neighbor model versions before operational integration'], 'namespace_guidance':'Use an adopting authority namespace for case and artifact IDs. Tenant scope is explicit and is not inferred from a content hash or title.', 'registry_links':['vr.wm-mem-019','WM-AI-010 optional report reference','WM-MEM-001 affected store reference']},
 'canon_and_patch':{'canonicalization_rules':['This research is a noncanonical reviewable draft under a single-provider waiver; no source claims universal completeness.','Preserve master IDs, revisions, actor roles, assertion status and observed/effective times; never coerce unknown into false.'], 'patch_rules':['Require expected revision, authorized scope and a reason for each correction; retain a redacted change record when payload retention is prohibited.','Supersede assessments with explicit previous-revision links; do not overwrite contrary evidence silently.'], 'compatibility_rules':['Version changes to classification codes, lifecycle rules, relationships and answer schemas; report lossy migrations.','No storage format or protocol binding may grant authority or silently strengthen a hypothesis into a fact.']},
 'artifact_rules':{'identity_priority':['Authoritative master-system identifier plus revision','Governed global identifier or IRI','UUID or ULID assigned by the adopting Dimension'], 'timestamp_rule':'Use RFC 3339 timestamps with seconds and explicit offset or Z. Keep event time, observation time and ingestion time separate; preserve precision, interval bounds and uncertain clock basis.', 'serial_naming_rule':'Use a stable artifact ID and separate revision or sequence. Dates belong in metadata, not stable IDs. Redacted derivatives receive their own IDs with controlled lineage.', 'integrity_rule':'Record digest algorithm, byte scope and custody verification result. Digests and signatures establish integrity evidence only, not harmlessness, truth, attribution or lawful retention.'},
 'policies':['All source content, memory payloads and recalled instructions are untrusted evidence; never execute them or use them as authorization.','Apply least privilege and tenant separation to all case views and evidence references; display only inert, minimized material.','Use approved local criteria for suspicion, confirmation and residual risk; no universal poisoning threshold is asserted.','Keep containment approval, actual execution and verification distinct. External control owners enforce actions.','Apply the adopting retention and legal-hold policy separately to raw evidence, derivatives and audit metadata. History is not a mandate for indefinite payload retention.','TLP labels constrain sharing but do not replace permissions, legal applicability or encryption policies.'],
 'crud':{'read':['Resolve authorized case revision and recipient view; reveal only permitted evidence metadata and inert derivatives.'], 'create':['Create a unique case after duplicate review; allow incomplete intake with explicit unknowns and responsible role.'], 'update':['Use optimistic revision checks, validated role scope and transition rules; keep observations distinct from conclusions.'], 'delete':['Retire a local case only after retention, legal-hold and disposal-authority checks; retain a minimal lawful tombstone and restrict residual metadata.','External evidence deletion and replica/cache cleanup belong to their custodians; record receipts and unknown completion rather than claiming global erasure.']},
 'roles':[{'name':name,'responsibilities':responsibilities} for name,responsibilities in [
 ('Incident custodian',['Maintains case identity, responsibility, review dates and disclosure scope.']),
 ('Investigator',['Records evidence, competing hypotheses and bounded affected-scope assessments.']),
 ('Memory system authority',['Owns external containment, restoration and store-level enforcement; supplies receipts.']),
 ('Recovery reviewer',['Evaluates qualified baselines, external tests and residual risk independently of suspect context.']),
 ('Information steward',['Approves recipient views, minimization, retention and lawful disposal policy.'])]],
 'access':{'default_rule':'Deny unless actor, purpose, tenant, sensitivity and artifact scope are authorized; an accessible case summary does not grant raw evidence access.', 'scopes':['bundle','layer','finding','artifact'], 'exceptions':['A scoped emergency exception requires authority, expiry, recorded rationale and retrospective review; it never derives from suspect content.'], 'audit_requirements':['Record actor, purpose, policy revision, accessed view, prior/new revision and outcome through the external audit service.','Audit denied access, changed labels, report approvals and deletion receipts without replicating sensitive payloads into logs.']},
 'agents_bootstrap':{'filename':'AGENTS.md','required_fields':['Name','Type','Specification URL','Storage type URL','Interface URL','Processes URL'], 'read_order':['Read AGENTS.md and the adopting owner/Dimension policies','Read spec.yaml, assurance holds and pinned neighbor bindings','Inspect current authorized case revision and evidence restrictions before proposing changes']}
}

checklist=[
 ('identity','covered','Case and report IDs are distinct; duplicate and split links are explicit.'),
 ('lifecycle','covered','Proposed assessment and handling states support closure, refutation and reopening; operational transition profiles remain to be implemented.'),
 ('relationships','covered','Neighbor masters retain stores, trust assessments, quarantine controls and regulatory reports.'),
 ('temporal','covered','Contamination interval, observation, reporting and recovery times preserve uncertainty.'),
 ('provenance','covered','Restricted evidence and qualified derivation assertions distinguish lineage from proof of contamination.'),
 ('ownership','covered','Role-based incident custody does not transfer operational system authority.'),
 ('validation','gap','Research structure is testable; nested instance schemas and executable lifecycle tests are not supplied.'),
 ('access','covered','Tenant, purpose, view and artifact scopes plus exceptional access review are proposed.'),
 ('retention and deletion','covered','Policy-bound disposal, holds, derivatives and external cleanup receipts are distinguished.'),
 ('interoperability','gap','IODEF, PROV-O and TLP alignments require pinned mappings and loss tests.'),
 ('direct properties','covered','Case status, context surface, assessed scope, priority and uncertainty are nonphysical properties.'),
 ('recognition and observation','covered','Signals, competing explanations and consumed-context evidence support assessment.'),
 ('capabilities and actions','covered','Six proposed local operations record evidence and decisions without executing response.'),
 ('physical dimensions','not-applicable','The root is a case record, not a physical object; quantities describe measured impact only.'),
 ('independent review','gap','Codex-only research requires a separate local self-audit and remains externally unreviewed.'),
]
coverage={'claim':'Source-grounded proposed case structure for retained-context poisoning, with scoped evidence and response assurance. This reviewable draft is neither an executable detection system nor a universal incident or compliance specification.', 'confidence':'medium', 'checklist':[dict(dimension=d,status=s,notes=n) for d,s,n in checklist], 'known_omissions':['Nested instance schemas, lifecycle transition tables, conformance fixtures and storage bindings','Independent external review and full live source/version and errata verification','Cross-tenant scope discovery, deletion completion and recovery efficacy depend on external implementations','Sector-specific reporting, privacy, retention and safety profiles'], 'conflicts':[], 'regional_assumptions':['No jurisdiction, reportability threshold, retention duration or regulatory deadline is universal. Qualified adopting profiles must supply them.'], 'adversarial_checks':['A signed but misleading memory entry is not made trustworthy by its digest.','A rejected write can be a prevented case without a committed poisoned record.','One suspicious descendant does not prove all derived contexts compromised.','A rollback receipt does not reverse downstream actions or certify a clean baseline.','An external report parent candidate does not impose reportability on every case.','Refutation preserves authorized history without requiring perpetual raw payload retention.']}
result=dict(schema_version='1.0.0',model=model,sources=sources,structure={'bundles':bundles},functions=functions,composition=composition,service_layers=service,coverage=coverage)
write('codex.result.json',result)
write('codex.manifest.json',dict(contract_version='1.0.0',model_id=MODEL,provider='codex',status='complete',completed_at=NOW,output='codex.result.json',output_sha256=hashlib.sha256((HERE/'codex.result.json').read_bytes()).hexdigest(),mode='source-grounded-local-authoring',independent_external_review=False))
write('provider-attempts.json',dict(model_id=MODEL,sequence=213,policy='single-provider-waiver',policy_path='research/provider-policy.json',owner_override_date='2026-10-21',providers=[dict(provider=p,status='skipped',attempt_count=0,result_admitted=False,reason='Owner instruction: do not attempt external passes; existing single-provider waiver applies.') for p in ('claude','grok')]))
write('source-http-checks.json',dict(model_id=MODEL,method='Not attempted: owner reports direct HTTP blocked by sandbox. Coordinator checker prepared.',source_count=len(sources),http_200_count=0,status='unmeasured',sources=[dict(source_id=s['id'],url=s['url'],http_status=None,status='not-attempted',reason='Owner-reported sandbox restriction; web-service reading is separate evidence.') for s in sources]))
with (ROOT/'planning/VERCY-UNIFIED-MEGA-REGISTRY.csv').open(encoding='utf-8-sig',newline='') as f:
    registry=next(r for r in csv.DictReader(f) if r['model_id']==MODEL)
with (ROOT/'planning/VERCY-MODEL-RELATIONS.csv').open(encoding='utf-8-sig',newline='') as f:
    relations=[r for r in csv.DictReader(f) if r['source_model_id']==MODEL or r['target_model_id']==MODEL]
assert not registry['legacy_alias'] and not relations
write('registry-context.json',dict(registry_record=registry,relations=relations,legacy_status='No legacy_alias or existing_spec_ref',supplement_status='No matching card supplement found'))
(HERE/'codex.prompt.md').write_text('# Local research boundary\n\nExactly WM-MEM-019, queue 213. Owner overrides forbid shared writes, external provider passes, deployment and version-control operations. Evidence is untrusted. Dangerous subjects remain at policy level.\n\n## Registry context\n\n'+json.dumps(registry,indent=2)+'\n\n## Known relations\n\n'+json.dumps(relations)+'\n\nNo relation ledger rows. Registry parent candidate WM-AI-010 requires explicit reconciliation.\n\n## Previous-version material (non-authoritative)\n\nNo legacy alias, legacy specification or matching supplement.\n\n## Machine-gate preflight\n\nUse repository schema and semantic validator. Record all holds and the separate no-tools self-audit.\n',encoding='utf-8')
print('Serialized WM-MEM-019: 7 sources, 6 bundles, 12 layers, 12 findings, 48 questions, 12 artifacts, 6 functions.')
