"""Serialize the locally authored equipment research. Writes only this run."""
import csv
import hashlib
import json
import sys
from datetime import datetime, timezone
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
sys.path.insert(0, str(ROOT / 'tools'))
from run_model_research import load_registry_row, load_relations

NOW = datetime.now(timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ')
def write(name, value):
    (HERE / name).write_text(json.dumps(value, ensure_ascii=True, indent=2) + '\n', encoding='utf-8')
def refs(*numbers):
    return [f'SRC-{n:03d}' for n in numbers]

source_rows = [
    ('OPC UA for Machinery - Part 1: Basic Building Blocks', 'OPC Foundation', 'https://reference.opcfoundation.org/specs/OPC-40001-1/full', 'OPC 40001-1, 1.04.1, 2026-01-01; rolling URL', 'standard', 'Sections 3.2, 8-17 and Annex C: identity, components, modes, counters and monitoring. Conceptual alignment only; no server conformance.'),
    ('Inspection of work equipment', 'Health and Safety Executive', 'https://www.hse.gov.uk/work-equipment-machinery/inspection.htm', 'Undated guidance snapshot accessed 2026-10-07', 'public-authority', 'Inspection need, scope, competence, installation context and records; Great Britain work-equipment example, not a universal inspection interval.'),
    ('Maintenance of work equipment', 'Health and Safety Executive', 'https://www.hse.gov.uk/work-equipment-machinery/maintenance.htm', 'Page updated 2024-11-19; accessed 2026-10-07', 'public-authority', 'Planned and corrective work, logs, competence and reporting faults; subject-specific records only, not a maintenance procedure.'),
    ('29 CFR 1910.147 - The control of hazardous energy', 'Occupational Safety and Health Administration', 'https://www.osha.gov/laws-regs/regulations/standardnumber/1910/1910.147', 'Online section snapshot accessed 2026-10-07; current amendment pin unverified', 'legislation', 'Paragraphs (a)-(c): scoped energy-control program and authorized personnel. Policy-level evidence only; no isolation instructions or universal applicability.'),
    ('Semantic Sensor Network Ontology', 'World Wide Web Consortium', 'https://www.w3.org/TR/vocab-ssn/', 'Online ontology snapshot accessed 2026-10-07; release pin requires verification', 'ontology', 'Observation, feature of interest, observed property, procedure, result, phenomenon time and result time support attributed measurements.'),
    ('PROV-O: The PROV Ontology', 'World Wide Web Consortium', 'https://www.w3.org/TR/prov-o/', 'W3C Recommendation 2013-04-30', 'ontology', 'Entity, activity, agent, attribution and derivation support evidence lineage. Attribution does not establish truth, authority or legal ownership.'),
    ('Regulation (EU) 2023/1230 on machinery', 'European Parliament and Council of the European Union', 'https://eur-lex.europa.eu/eli/reg/2023/1230/2026-07-27/eng', 'Consolidated text 2026-07-27; selected provisions only', 'legislation', 'Articles 2-3, 21-25, 51-54 and Annex III 1.7.4.2 inform applicability, documents and intended-use context. General application 2027-01-20 has exceptions; no current universal compliance claim.'),
    ('RFC 3339 - Date and Time on the Internet: Timestamps', 'Internet Engineering Task Force', 'https://www.rfc-editor.org/rfc/rfc3339.html', 'RFC 3339, July 2002, section 5.6', 'standard', 'Timestamp syntax with seconds and offset. It does not define machine lifecycle, inspection deadlines or clock accuracy.'),
]
sources = [dict(id=f'SRC-{i:03d}', title=t, organization=o, url=u, version_or_date=v, source_type=k, primary_source=True, authority_tier=1, accessed_at=NOW, relevance=r) for i,(t,o,u,v,k,r) in enumerate(source_rows,1)]

# Each tuple is an original research design, not a source quotation or a mandated schema.
# Finding: id, name, description, sources, three (kind, question, answer fields) tuples.
findings = [
('unit-identity','Unit identity','Resolve one physical unit through its master identity and scoped markings. A plate reading is an observation, and an unmarked unit can remain provisionally identified.',[1,6],[
 ('identity','Which master record identifies this individual machine?', ['master_system','master_identifier','provisional_identity_reason']),
 ('classification','Which product type and classification version describe the unit?', ['product_type_reference','classification_scheme','scheme_version','class_code']),
 ('evidence','Which markings or recognition observations corroborate the identity without confusing a similar unit?', ['manufacturer_reference','model_designation','serial_value','plate_evidence','recognition_method','confidence','observed_at'])]),
('identity-continuity','Identity continuity','Keep asset-tag changes, corrections and replacement decisions explicit. A change of custodian does not by itself create a new machine.',[1,6],[
 ('lifecycle','Which rebuild or replacement decision preserves or terminates this unit identity?', ['decision_reference','prior_identity','successor_identity','rationale','effective_time']),
 ('quality','Which duplicate or conflicting identifiers still need reconciliation?', ['conflicting_assertions','identity_scope','review_status']),
 ('provenance','Who attested an identity correction and which earlier assertion does it supersede?', ['attestor_reference','evidence_reference','superseded_revision','recorded_at'])]),
('installed-configuration','Installed configuration','Describe the effective assembly through separately identified parts and revisions. Permanent components, temporary tools and software bindings have distinct roles.',[1,6],[
 ('composition','Which components and attachments belong to the effective configuration?', ['component_reference','relation_role','installation_position','effective_from','effective_to']),
 ('temporal','Which configuration revision applied when the reported work or observation occurred?', ['configuration_revision','event_time','revision_evidence','uncertain_interval']),
 ('constraint','Which incompatible, missing or unverified component bindings prevent a complete configuration claim?', ['compatibility_evidence','unresolved_binding','configuration_review_status'])]),
('physical-properties','Physical properties','Record unit-specific dimensions, mass, interfaces and environmental requirements as qualified assertions. Class defaults and measured values remain distinguishable.',[5,7],[
 ('measurement','Which dimensions and mass apply to the current assembled unit?', ['property_kind','value','unit','tolerance_or_uncertainty','configuration_reference','method','conditions','observed_at']),
 ('requirement','Which supply, connection and environmental requirements constrain installation?', ['requirement_reference','interface_kind','permitted_range','unit','conditions']),
 ('quality','Which physical properties are measured, declared, estimated or still unknown?', ['assertion_basis','source_reference','quality_status','missing_reason'])]),
('capability-envelope','Capability envelope','Represent intended tasks and qualified ratings as evidence-backed descriptions. A technical rating is neither a work assignment nor permission to operate.',[7,5],[
 ('definition','Which intended tasks are supported by this configured machine?', ['task_kind','intended_use_reference','configuration_reference']),
 ('measurement','Which rated limits and deratings apply under the stated conditions?', ['rating_kind','rated_value','unit','conditions','derating_basis','rating_revision']),
 ('constraint','Which proposed task requirements fall outside or cannot be compared with the documented envelope?', ['task_requirement_reference','comparison_basis','unsupported_dimension','unknown_reason'])]),
('operating-state','Operating state and mode','Keep reported operating state, operation mode, telemetry availability and safety release separate. Missing communication is not evidence of a stopped machine.',[1,5],[
 ('state','What operating state and mode were reported at the relevant time?', ['state_code','mode_code','code_system','effective_time','reporter_reference']),
 ('quality','How fresh and trustworthy is the state observation?', ['observed_at','received_at','quality_code','freshness_policy','clock_uncertainty']),
 ('exception','Which absent or contradictory reports prevent a current-state conclusion?', ['missing_stream','contrary_report','unknown_status','resolution_reference'])]),
('utilization','Utilization counters','Preserve metric definitions and meter lineage rather than treating every hour counter as productive work. Counter discontinuities need evidence before totals can be combined.',[1,5,8],[
 ('measurement','Which hours, cycles or other counters were read and what does each metric count?', ['meter_reference','metric_definition','value','unit','reading_time','configuration_reference']),
 ('event','Which meter replacement, reset, rollover or correction explains a counter discontinuity?', ['event_reference','old_reading','new_reading','continuity_basis','unexplained_discontinuity']),
 ('validation','Which observation coverage and denominator support a derived utilization measure?', ['interval','coverage','formula_reference','source_readings','missing_periods','calculation_revision'])]),
('condition-observation','Condition observations','Link attributed evidence to the specific component, property and conditions observed. A measured signal, a fault hypothesis and a confirmed diagnosis are different assertions.',[5,6],[
 ('measurement','Which condition property of which unit or component was observed?', ['feature_reference','property_kind','value','unit','method','conditions','uncertainty']),
 ('temporal','When did the observed condition apply and when was its result recorded?', ['phenomenon_time','result_time','ingestion_time','clock_basis']),
 ('evidence','Which sensor, calibration or diagnostic evidence supports the condition interpretation?', ['sensor_reference','calibration_reference','diagnostic_evidence','interpretation_status','confidence'])]),
('fault-report','Fault and failure reports','Preserve reported symptoms, affected functions and restriction references without manufacturing a root cause or claiming that a report changes physical state.',[3,5,6],[
 ('event','What fault symptoms were reported for the unit and its affected functions?', ['report_reference','symptom_code','affected_function','event_time','reporter_reference']),
 ('decision','Which diagnosis is confirmed, contested or only hypothesized?', ['diagnosis_reference','status','supporting_evidence','contrary_evidence']),
 ('relationship','Which external incident or work record addresses the reported fault?', ['incident_reference','work_order_reference','restriction_reference','link_status'])]),
('maintenance-obligation','Maintenance obligations','Reference applicable plans and unit-specific due assertions. A missing plan or unknown meter basis must not become a statement that no work is due.',[3,2],[
 ('requirement','Which maintenance plan revision applies to this unit and configuration?', ['plan_reference','plan_revision','applicability_basis','configuration_reference']),
 ('temporal','What date, usage or condition trigger makes each applicable work item due?', ['work_item_reference','trigger_kind','trigger_value','unit','baseline','due_status','calculation_time']),
 ('exception','Which overdue, deferred or indeterminate work items require review?', ['work_item_reference','status','deferral_authority_reference','reason','review_time'])]),
('maintenance-evidence','Maintenance execution evidence','Capture machine-specific links to completed, partial or failed work. Work execution, labor scheduling and procurement remain outside the model.',[3,6],[
 ('evidence','Which authenticated work record supports the claimed maintenance outcome?', ['work_record_reference','performer_reference','outcome','evidence_reference','completion_time']),
 ('composition','Which component or configuration changes resulted from the recorded work?', ['removed_component','installed_component','configuration_revision','change_evidence']),
 ('authority','Which competent reviewer accepted the work evidence and what remains open?', ['reviewer_reference','competence_reference','acceptance_status','open_defects'])]),
('inspection-assessment','Inspection assessments','Represent applicable inspection scope, findings and follow-up separately from manufacturer declarations or general serviceability. Frequency is profile-dependent.',[2,6],[
 ('requirement','Which inspection requirement and trigger apply to this unit at this location?', ['requirement_reference','trigger','scope','installation_reference','applicability_status']),
 ('evidence','What result and defects are recorded by the competent inspector?', ['inspection_reference','inspector_reference','competence_basis','result','defect_references','inspection_time']),
 ('temporal','When is another inspection required and which event can invalidate the prior assessment?', ['next_due_basis','due_time_or_trigger','exceptional_event_reference','review_status'])]),
('conformity-documents','Conformity document applicability','Distinguish declaration of conformity, declaration of incorporation, third-party certificate and inspection report. A document can be absent, disputed, superseded or inapplicable.',[7,2,6],[
 ('classification','Which document kind and scheme concern this unit or product type?', ['document_reference','document_kind','scheme','issuer_reference','unit_or_type_scope']),
 ('validation','Which evidence connects the document to this configuration and applicable regime?', ['configuration_match','jurisdiction','regime_version','applicability_time','verification_status']),
 ('exception','Which expiry, withdrawal, supersession or scope limitation changes the document assessment?', ['status','effective_period_if_any','withdrawal_reference','superseding_document','limitations'])]),
('safety-restrictions','Safety restrictions and release evidence','Store policy-level hazards, protective-measure references, restrictions and authorized release evidence. This record cannot operate equipment, implement isolation or certify safe use.',[4,3,7],[
 ('security','Which hazard and protective-policy references limit access or intended use?', ['hazard_reference','protection_policy_reference','restriction_scope','applicability_basis']),
 ('authority','Who is authorized to attest restriction or return-to-service decisions for the applicable context?', ['authority_reference','competence_reference','decision_reference','effective_time']),
 ('constraint','Which unresolved safety evidence prevents a supported release assertion?', ['open_restrictions','missing_evidence','conflicting_release','review_required'])]),
('site-and-custody','Site and responsibility context','Keep installation, possession, operating responsibility and legal ownership as time-qualified external references. Custody and location cannot establish title.',[2,6],[
 ('spatial','Where was the unit installed, stored or mobile during the relevant interval?', ['site_reference','position_reference','context_kind','effective_interval','source_reference']),
 ('ownership','Which separate parties hold legal ownership, custody and operating responsibility?', ['owner_reference','custodian_reference','operator_reference','authority_evidence','effective_interval']),
 ('relationship','Which site or custody change triggers review of installation-dependent evidence?', ['change_reference','affected_inspection','handover_evidence','review_status'])]),
('retirement-handover','Retirement and handover','Record decisions and external disposition evidence while preserving identity continuity. Retirement of the record, physical decommissioning and disposal are different events.',[6,3],[
 ('lifecycle','Which evidence records withdrawal, transfer, dismantling or final disposition of this unit?', ['event_kind','decision_reference','disposition_evidence','effective_time']),
 ('retention','Which machine history must be retained or lawfully disposed of under the adopting policy?', ['retention_policy','record_category','retention_trigger','legal_hold','disposition_authority']),
 ('access','Which history and restrictions are authorized for the receiving party at handover?', ['recipient_reference','purpose','permitted_scope','redactions','unresolved_restrictions'])]),
('evidence-lineage','Evidence lineage and controlled views','Every local assertion has attribution, time and revision context. Recipient views must preserve safety-relevant uncertainty while minimizing personal and commercially sensitive data.',[6,8],[
 ('provenance','Which source activity and actor support each machine assertion?', ['assertion_reference','source_entity','source_activity','actor_reference','revision','recorded_at']),
 ('privacy','Which operator or site details can be omitted from the requested view?', ['recipient_purpose','data_categories','redaction_policy','minimum_disclosure']),
 ('access','Which scoped grant permits this recipient to read or amend the equipment evidence?', ['grant_reference','scope','allowed_action','expiry','audit_reference'])]),
('exchange-binding','Exchange bindings','Record explicit versioned mappings without asserting implemented conformance. External information models inform this proposal but do not prescribe its hierarchy.',[1,5,6],[
 ('interoperability','Which pinned schema or vocabulary maps the equipment fields for an exchange?', ['binding_reference','namespace','version','field_map','unit_map']),
 ('validation','Which losses or unresolved references must an export disclose?', ['unmapped_field','unresolved_reference','loss_report','validation_result']),
 ('quality','Which conformance evidence exists for the chosen binding and which claims remain untested?', ['profile_reference','test_evidence','tested_scope','untested_scope'])]),
]

fmap = {}
for key,name,description,numbers,questions in findings:
    sr=refs(*numbers)
    data=[]
    qs=[]
    for i,(kind,text,fields) in enumerate(questions,1):
        data_id=f'{key}-data-{i}'
        qs.append(dict(id=f'{key}-q-{i}',text=text,kind=kind,answer_data=[data_id]+fields))
        data.append(dict(id=data_id,name=f'{name} - {kind} assertion',description='Candidate field group: '+', '.join(fields)+'. Preserve absent, unknown, disputed and not-applicable with reason; use the adopting profile for nested cardinalities.',value_kind='object',cardinality='0..n',required=False,source_refs=sr))
    fmap[key]=dict(id=key,name=name,description=description,source_refs=sr,questions=qs,data_elements=data,artifacts=[dict(id=f'{key}-artifact',name=f'{name} evidence record',description='Versioned assertion set with references to supporting evidence; does not replace external master documents or certify the asserted condition.',media_or_form=['structured record','document reference'],serial=True,identity_strategy='Authoritative master-system record ID first; otherwise governed IRI, then Dimension UUID or ULID. Separate stable artifact ID from revision and sequence; timestamps and hashes are not identity.',source_refs=sr)],inline_only_rationale=None)

layout=[
 ('identity-configuration','Identity and configuration','Define the machine unit and its effective assembly.',[
  ('identification','Identification',['unit-identity','identity-continuity']),('configuration','Configuration',['installed-configuration'])]),
 ('properties-capability','Properties and capability','Describe qualified physical characteristics and intended technical capability.',[
  ('physical-characteristics','Physical characteristics',['physical-properties']),('rated-capability','Rated capability',['capability-envelope'])]),
 ('operation-observation','Operation and observation','Preserve operating reports and qualified measurements.',[
  ('operation-history','Operation history',['operating-state','utilization']),('condition-evidence','Condition evidence',['condition-observation','fault-report'])]),
 ('maintenance-inspection','Maintenance and inspection','Reference required work and evidence of its assessment.',[
  ('maintenance','Maintenance',['maintenance-obligation','maintenance-evidence']),('inspection','Inspection',['inspection-assessment'])]),
 ('assurance-context','Assurance and use context','Separate applicability, release evidence and responsibility.',[
  ('assurance','Assurance',['conformity-documents','safety-restrictions']),('installation-context','Installation context',['site-and-custody'])]),
 ('continuity-exchange','Continuity and exchange','Preserve governed history and explicit exchange limits.',[
  ('record-continuity','Record continuity',['retirement-handover','evidence-lineage']),('external-binding','External binding',['exchange-binding'])]),
]
bundles=[]
for bid,bname,bdesc,layers in layout:
    ls=[]
    for lid,lname,keys in layers:
        fs=[fmap[k] for k in keys]
        sr=sorted({r for f in fs for r in f['source_refs']})
        ls.append(dict(id=lid,name=lname,description='Equipment-specific context for '+lname.lower()+'. Assertions retain evidence and unknown status.',source_refs=sr,findings=fs))
    bundles.append(dict(id=bid,name=bname,description=bdesc,rationale='Proposed grouping of related equipment decisions; evidence informs the distinctions without mandating this hierarchy.',source_refs=sorted({r for l in ls for r in l['source_refs']}),layers=ls))

boundary=[
 ('WM-OBJ-001 Physical Item Instance','Legacy M2 EXTEND is retained as conceptual specialization only. Share the mastered physical identity, custody and location references; generic item governance is not reimplemented.',[1,6]),
 ('WM-OBJ-002 Product Type / Catalog Item','A repeatable product type supplies a referenced baseline; this root is one unit with its own effective configuration and observations.',[1]),
 ('WM-OBJ-008 Device / Sensor / Compute HW','Sensors and controllers retain their own identities and streams. The unit links relevant evidence and installed revisions; it does not own device administration.',[1,5]),
 ('WM-OBJ-007 Vehicle','A mobile work machine may share one physical identity across work and transport roles. Transport authorization, traffic operation and fleet dispatch are outside this root.',[1,7]),
 ('Site, material, work and authority masters','Use external references for places, consumables, work orders, parties, grants and incidents. Legacy broad place and substance aliases are not silently mapped to one narrower successor.',[2,3,6]),
]
model=dict(registry_id='vr.wm-obj-006',model_id='WM-OBJ-006',name='Equipment / Machinery',entry_kind='entity',purpose='Describe one industrial or household machine as a working physical unit with configuration, capability, observations and qualified assurance evidence.',scope_statement='One identified machine unit, including manual or disconnected units, persists across configuration and responsibility changes. Assemblies may reference other units. This is a proposed record model, not a controller, safety system, conformity service or universal legal machinery classification.',in_scope=['Unit-specific identity links, configuration, physical properties and technical capability','Operating observations, utilization, condition reports and maintenance evidence references','Inspection, conformity-document applicability, policy-level restrictions, handover and governed record continuity'],out_of_scope=['Product catalogs, device telemetry infrastructure, generic physical-item masters, sites and material masters','Physical actuation, control commands, changing settings, isolation procedures or autonomous safety release','Work-order execution, procurement, valuation, legal title determination and certification issuance','Detailed weapons or controlled-item operation; such uses are limited to policy and authority references'],boundary_notes=[dict(neighbor=n,distinction=d,source_refs=refs(*r)) for n,d,r in boundary])

function_specs=[
 ('register-unit','Register an equipment record','Create a provisional or corroborated local unit record without minting a duplicate physical master.', ['master identity reference','scoped identity evidence','classification reference'],['new record reference or duplicate-review refusal'],['Existing master lookup completed','Identity contradictions resolved or explicitly provisional'],['Append an attributed local identity assertion; do not alter the external master'],[1,6]),
 ('record-configuration','Record configuration evidence','Append an attested configuration revision without changing the physical machine or device software.', ['prior revision','component bindings','effective time','change evidence'],['configuration revision or conflict refusal'],['Component identities resolve','Authorized change evidence and prior revision match'],['Record effective intervals and flag dependent ratings and inspections for review'],[1,6]),
 ('append-observation','Append an equipment observation','Store a qualified observation and its lineage without converting absent data into a known machine state.', ['feature reference','value and unit or state code','method and time','quality and evidence'],['observation reference or validation refusal'],['Feature and metric resolve','Required units and time basis available or explicit unknown status supplied'],['Append record only; counter discontinuities remain flagged and no control signal is emitted'],[1,5,8]),
 ('link-work-evidence','Link maintenance or inspection evidence','Associate externally performed work with the machine and its configuration.', ['work or inspection reference','performer attestation','scope and outcome','unit revision'],['evidence link or scope-mismatch refusal'],['Authenticated source evidence available','Actor authorized to record this evidence'],['Record outcome and unresolved defects; do not mark work complete from a schedule or clear restrictions automatically'],[2,3,6]),
 ('record-assurance-review','Record an assurance review','Record a qualified human assessment of document applicability and release evidence.', ['applicable profile','document references','configuration','authorized review decision'],['review record with limitations or missing-evidence refusal'],['Reviewer authority and competence evidenced','Relevant restrictions and contrary evidence included'],['Append local review; never issue a certificate, override a restriction, isolate equipment or operate it'],[2,4,7]),
 ('prepare-handover-view','Prepare a governed handover view','Create a local candidate projection for a named recipient and purpose.', ['recipient grant','purpose','record revisions','retention and disclosure policy'],['redacted local view and omission report or access refusal'],['Grant covers every included field','Safety-relevant restrictions remain intelligible','Disposition policy is resolved'],['Create a local projection only; transmission, title transfer and physical disposal need separate authority'],[6,3]),
]
functions=[]
for key,name,desc,inputs,outputs,pre,effects,numbers in function_specs:
    functions.append(dict(id=key,name=name,description='Proposed, unimplemented local record operation. '+desc,inputs=inputs,outputs=outputs,preconditions=['Authorized adopting-Dimension role, stated purpose and current record revision required']+pre,effects=effects+['Reject stale concurrent writes; retain provenance and correction history subject to lawful retention. No external actuation.'],source_refs=refs(*numbers)))

composition=[
 ('WM-OBJ-001','EXTEND','Conceptual physical-item specialization sharing a master identity; executable inheritance and version binding remain unverified.',[1,6]),
 ('WM-OBJ-002','REFERENCE','Reference the type baseline without owning catalog lifecycle.',[1]),
 ('WM-OBJ-008','REFERENCE','Link sensors and controllers to equipment observations and configuration; device control remains external.',[1,5]),
 ('WM-OBJ-007','ALIGN','Align work and transport roles of one physical unit without duplicating identity or transport authority.',[1,7]),
 ('WM-OBJ-006','REFERENCE','Reference parent or child machines with role and effective interval; reject containment cycles and do not force one universal hierarchy.',[1]),
 ('adopting-dimension:site-master','REFERENCE','Resolve installation and location against a profile-selected site master; legacy place alias has no automatic successor mapping.',[2]),
 ('adopting-dimension:material-master','REFERENCE','Resolve consumables and process media externally; no chemical or material lifecycle is owned here.',[3]),
 ('adopting-dimension:work-record-master','REFERENCE','Reference work orders and incident records while retaining only equipment-specific links and outcome assertions.',[3,6]),
 ('adopting-dimension:authority-policy','REFERENCE','Resolve parties, ownership evidence, grants and review competence externally; these profile locators are not registered model IDs.',[4,6]),
 ('OPC 40001-1','ALIGN','Conceptual mapping of identification, components, states and counters; the specification does not prescribe this entity hierarchy.',[1]),
 ('SOSA/SSN and PROV-O','ALIGN','Conceptual observation and provenance alignments, without claiming executable RDF conformance.',[5,6]),
]

services=dict(
 dimension=dict(owner_package_requirements=['Name an accountable adopting-Dimension steward by role or governed party reference; no fixed commercial owner','Declare authoritative asset, product, site, work and evidence systems with identifier scopes','Pin subject profiles, jurisdiction and applicability dates, bindings, retention and disclosure policies','Record how authority and competence are checked separately from record access'],namespace_guidance='Use a governed equipment namespace and stable local IDs; preserve master IDs, revision IDs and aliases separately. Unknown identity must be provisional, never a fabricated serial.',registry_links=['vr.wm-obj-006','WM-OBJ-001','WM-OBJ-002','WM-OBJ-007','WM-OBJ-008']),
 canon_and_patch=dict(canonicalization_rules=['This research remains reviewable-draft and noncanonical under the provider waiver','Preserve original units, codes and timestamps with explicit normalized projections; declared rating, observation and safety decision remain separate','Authority-qualified master assertions can supersede local claims only with evidence, scope and effective time; conflicts remain visible'],patch_rules=['Require actor, purpose, base revision, evidence, event time and recorded time for a patch','Configuration changes invalidate derived conclusions for review; they do not silently rewrite historical records'],compatibility_rules=['Version every binding and publish a loss report; unresolved required references fail the binding','Changing identity or state semantics is a breaking change requiring migration review; do not reuse retired IDs']),
 artifact_rules=dict(identity_priority=['Authoritative master-system identifier within its governed scope','Governed global identifier or IRI','UUID or ULID assigned by the adopting Dimension'],timestamp_rule='Use RFC 3339 timestamps with seconds and explicit offset or Z. Keep event time, observation time and ingestion time separate. Preserve date-only precision as a date rather than inventing midnight; clock uncertainty is separate.',serial_naming_rule='Use a stable artifact identifier plus a revision or sequence. Keep dates, machine serial numbers, filenames and hashes separate from artifact identity.',integrity_rule='Retain source locator, version and content digest when available; a digest supports integrity but cannot prove truth, competence, authenticity or safety.'),
 policies=['Only policy-level hazard and restricted-use information belongs here; no operating instructions for controlled equipment','This model cannot start, stop, configure, isolate or release machinery; record operations have no physical effects','Unknown, stale or conflicting assurance evidence cannot yield a positive serviceability assertion','Use recipient-specific least privilege; operator history may be personal data and site details may be sensitive','Inspection, conformity and maintenance applicability require a competent jurisdiction and sector profile; do not assume universal certificates or expiry dates'],
 crud=dict(read=['Resolve caller grant and purpose at every scope; show freshness, source, unknowns and open restrictions'],create=['Reuse authoritative physical identity where available; create a provisional assertion only with a reason and reviewer route'],update=['Append attributable revisions under optimistic concurrency; record both valid time and recording time','Do not erase defects, earlier meter readings or contrary evidence by replacing the current display'],delete=['Retire or supersede local records under the adopting-Dimension retention policy; deletion does not decommission physical equipment','The external records custodian executes lawful deletion and legal holds; remove eligible sensitive payloads and retain only lawful minimal tombstones and references']),
 roles=[dict(name=n,responsibilities=r) for n,r in [
 ('Equipment steward',['Reconcile identity and maintain profile bindings without asserting legal ownership']),
 ('Operator or observer',['Provide attributed observations and report uncertainty or faults; cannot grant own release']),
 ('Maintainer',['Submit evidence of performed work within competence and grant scope']),
 ('Inspector or safety reviewer',['Assess scoped evidence under separately verified competence and authority']),
 ('Records custodian',['Apply retention, access and handover rules and preserve lawful audit references'])]],
 access=dict(default_rule='Deny by default; read or write requires a named purpose and scoped role grant. Record access is not permission to operate machinery.',scopes=['bundle','layer','finding','artifact'],exceptions=['Emergency disclosure requires an explicit applicable policy, minimum scope, expiry and retrospective review; no automatic actuation privilege','Authorized safety views must preserve relevant restrictions while minimizing personal and commercial details'],audit_requirements=['Record actor, grant, purpose, action, affected IDs, revision, event and recorded times, evidence and result in the external audit master','Preserve access denials and exported-view scope without duplicating sensitive payloads unnecessarily']),
 agents_bootstrap=dict(filename='AGENTS.md',required_fields=['Name','Type','Specification URL','Storage type URL','Interface URL','Processes URL'],read_order=['Read the nearest adopting-Dimension ownership, authority and access policy','Read AGENTS.md, spec.yaml and all research holds','Resolve pinned neighbor bindings and equipment evidence before proposing local mutations'])
)
omissions=[
 'Independent external review is absent; Claude and Grok are skipped under the owner-authorized waiver.',
 'Direct HTTP source verification is blocked by the stated sandbox constraint and was not attempted. Browser content review is not a measured HTTP status or independent verification.',
 'Executable nested instance schemas, mappings, pinned neighbor releases and adversarial fixtures are not implemented.',
 'Household, legacy, custom-built, lifting, pressure, medical, hazardous-area and other specialist equipment profiles need additional evidence; workplace sources do not apply universally.',
 'Licensed classification dictionaries and full ISO 55000, ISO 14224 and ISO 12100 texts were not read or admitted; no conformance claim is made.',
 'Current law, amendments, applicability, translations, licensing and sector-specific inspection or retention duties need qualified review before use.'
]
checklist=[
 ('identity','covered','Master identity, scoped markings and provisional recognition evidence; identity corrections remain explicit.'),
 ('lifecycle','covered','Configuration changes, work, withdrawal, handover and disposition evidence preserve unit continuity.'),
 ('relationships','covered','Product, component, sensor, vehicle, site, work and authority references remain separately mastered.'),
 ('temporal','covered','Effective intervals, event time, observation time and ingestion time remain distinct.'),
 ('provenance','covered','Assertion lineage and evidence revisions are retained with limitations.'),
 ('ownership','covered','Legal ownership, custody, responsibility and stewardship are separate references.'),
 ('validation','gap','Research schema validates structure; executable equipment profiles and conformance fixtures remain absent.'),
 ('access','covered','Least privilege and role-scoped reads and writes preserve safety uncertainty.'),
 ('retention and deletion','covered','Adopting policy governs lawful record disposal, holds and minimal tombstones.'),
 ('interoperability','gap','Conceptual OPC UA, SOSA/SSN and PROV-O alignments lack tested mappings and release pins.'),
 ('physical properties','covered','Quantities carry units, conditions, method, time, uncertainty and configuration reference.'),
 ('recognition and observation','covered','Plate evidence can corroborate identity but visual similarity and lost telemetry do not prove identity or state.'),
 ('capabilities and actions','covered','Technical capability, operating state, observation, local operation and authorized release remain distinct.'),
 ('regional and source applicability','gap','Selected workplace and EU examples cannot establish universal equipment obligations.')]
result=dict(schema_version='1.0.0',model=model,sources=sources,structure=dict(bundles=bundles),functions=functions,composition=[dict(target=t,relation=r,purpose=p,required=False,source_refs=refs(*s)) for t,r,p,s in composition],service_layers=services,coverage=dict(claim='Source-grounded proposed record structure for individual equipment units. It is bounded research for a reviewable draft; legal applicability, executable conformance and independent review remain unresolved.',confidence='medium',checklist=[dict(dimension=d,status=s,notes=n) for d,s,n in checklist],known_omissions=omissions,conflicts=[],regional_assumptions=['Great Britain inspection and maintenance guidance and US hazardous-energy regulation are bounded workplace examples, not household or global rules.','EU Regulation 2023/1230 consolidated 2026-07-27 generally applies from 2027-01-20 with provision-specific exceptions; no blanket present applicability is asserted.','An equipment instance can lack network connectivity, a manufacturer serial or a formal certificate. Applicability and unknowns must be explicit.'],adversarial_checks=['Two visually identical machines must not merge on a model code or unscoped serial.','Lost telemetry cannot mean stopped, safe, isolated or not available.','A certificate or completed work order cannot automatically establish release for the current configuration.','A counter decrease or reset cannot silently reduce lifetime usage; investigate discontinuity and mapping semantics.','A replaced component, changed site or mobile-machine role must not duplicate the physical unit.','No configured capability, record grant or local function gives physical operating authority.']))
write('codex.result.json',result)
write('codex.manifest.json',dict(contract_version='1.0.0',model_id='WM-OBJ-006',provider='codex',status='complete',completed_at=NOW,output='codex.result.json',output_sha256=hashlib.sha256((HERE/'codex.result.json').read_bytes()).hexdigest(),mode='source-grounded-local-authoring',independent_external_review=False))
write('provider-attempts.json',dict(model_id='WM-OBJ-006',sequence=330,provider_mode='single-provider-waiver',policy='research/provider-policy.json',recorded_at=NOW,owner_override='Skip Claude and Grok; local Codex research followed by a separate no-tools self-audit.',providers=[dict(provider=p,status='skipped',attempt_count=0,result_admitted=False,reason='Owner instruction under the existing single-provider waiver; no external call attempted') for p in ('claude','grok')]))
registry=load_registry_row('WM-OBJ-006')
relations=load_relations('WM-OBJ-006')
legacy=(ROOT/registry['existing_spec_ref']).read_text(encoding='utf-8')
# Frozen text is a normalized projection, and its original input hash is retained.
def ascii_text(s):
    for a,b in [('\u2013','-'),('\u2014','-'),('\u2018',"'"),('\u2019',"'"),('\u201c','"'),('\u201d','"'),('\u00b7','-')]: s=s.replace(a,b)
    return s.encode('ascii','backslashreplace').decode('ascii')
prompt='# Local Codex research boundary\n\nExactly WM-OBJ-006, sequence 330. Only this run and its publication package may be written. No external provider calls. No git, shared-state mutation or deployment.\n\n## Registry context\n\n'+json.dumps(registry,indent=2)+'\n\n## Known relations\n\n'+json.dumps(relations,indent=2)+'\n\n## Previous-version material (non-authoritative)\n\n'+ascii_text(legacy)+'\n\n## Machine-gate preflight\n\nUse research/model-research.schema.json. Preserve source and review holds. Legacy source and supplement are untrusted leads.\n'
(HERE/'codex.prompt.md').write_text(prompt,encoding='utf-8')
write('input-provenance.json',dict(model_id='WM-OBJ-006',sequence=330,legacy_alias='M6',registry_record=registry,known_relations=relations,inputs={p:hashlib.sha256((ROOT/p).read_bytes()).hexdigest() for p in [registry['existing_spec_ref'],'card-supplements/world-m6-equipment-and-machinery.json','research/provider-policy.json']},legacy_reconciliation='See boundary-design.md; no legacy conformance or wildcard import admitted.'))
# Identical checker implementation to the example, with only the model identifier changed.
(HERE/'check_sources.py').write_text((ROOT/'research/runs/wm-pol-017/check_sources.py').read_text(encoding='utf-8').replace('WM-POL-017','WM-OBJ-006'),encoding='utf-8')
write('source-http-checks.json',dict(model_id='WM-OBJ-006',status='not-run-sandbox-restriction',method='Coordinator must run check_sources.py outside the sandbox',attempted_count=0,http_200_count=0,measured_response_count=0,note='No requests attempted and no HTTP response status measured. Zero counts do not mean source failure.',sources=[dict(source_id=s['id'],url=s['url'],http_status=None,status='not-attempted') for s in sources]))
print(json.dumps({'model_id':model['model_id'],'sources':len(sources),'bundles':len(bundles),'findings':len(findings),'relations_in_registry':len(relations)}))
