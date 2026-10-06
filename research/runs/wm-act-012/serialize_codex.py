"""Serialize the authored WM-ACT-012 research; write only this run directory."""
import csv
import hashlib
import json
from datetime import datetime, timezone
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
NOW = datetime.now(timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ')
MODEL = 'WM-ACT-012'

def write(name, value):
    (HERE / name).write_text(json.dumps(value, ensure_ascii=True, indent=2) + '\n', encoding='utf-8')

def refs(*numbers):
    return [f'SRC-{number:03d}' for number in numbers]

source_rows = [
    ('Code of Conduct for Responsible Fisheries', 'Food and Agriculture Organization of the United Nations', 'https://www.fao.org/4/v9878e/v9878e00.htm', '1995; selected Articles 7 and 8', 'public-authority', 'Fishing authorization, effort, catch categories, monitoring and reporting; voluntary guidance, not a universal licence law.'),
    ('Forest management planning', 'Food and Agriculture Organization of the United Nations', 'https://www.fao.org/sustainable-forest-management-toolbox/modules/forest-management-planning/2/en?tabInx=1', 'Living SFM Toolbox module; credits report revision in 2017; reviewed 2026-10-06', 'public-authority', 'Harvest planning, tenure, areas, yield limits and monitoring; selected module sections, no mandatory worldwide rotation or limit.'),
    ('Mining and Minerals - Bonding', 'Bureau of Land Management', 'https://www.blm.gov/programs/energy-and-minerals/mining-and-minerals/bonding', 'Undated public guidance; reviewed 2026-10-06; legal currency not established', 'public-authority', 'US public-land surface-management example separating operation, reclamation duty and financial assurance.'),
    ('Nevada - Mining and Minerals', 'Bureau of Land Management', 'https://www.blm.gov/programs/energy-and-minerals/mining-and-minerals/about/nevada', 'Undated Nevada guidance; reviewed 2026-10-06; legal currency not established', 'public-authority', 'Operator responsibility, notice or plan, reclamation and change-of-operator evidence as regional examples.'),
    ('Production Information', 'Bureau of Safety and Environmental Enforcement', 'https://www.data.bsee.gov/Main/Production.aspx', 'Living data catalogue; reviewed 2026-10-06; underlying datasets not downloaded', 'registry', 'Separate well, lease, operator, measurement point, production and sales/inventory records; catalogue structure only.'),
    ('Safety and Environmental Management Systems - SEMS', 'Bureau of Safety and Environmental Enforcement', 'https://www.bsee.gov/sems', 'Living overview with regulatory history through 2019 and later data links; reviewed 2026-10-06', 'public-authority', 'Offshore safety governance, management of change, stop-work authority and corrective-action evidence; not operational instructions or current-law certification.'),
    ('On-line resource kit: mining', 'International Labour Organization', 'https://www.ilo.org/resource/line-resource-kit-mining', '3 April 2019 resource kit; linked convention text not fully retrieved', 'public-authority', 'Mining safety and risk-assessment profile leads for large and small operations; kit summaries only, not full convention conformance.'),
    ('PROV-O: The PROV Ontology', 'World Wide Web Consortium', 'https://www.w3.org/TR/prov-o/', 'W3C Recommendation 30 April 2013', 'ontology', 'Conceptual distinction between activity, entity and agent; attribution and derivation support evidence linkage, not truth certification.'),
]
sources = [dict(id=f'SRC-{i:03d}', title=r[0], organization=r[1], url=r[2], version_or_date=r[3], source_type=r[4], primary_source=True, authority_tier=1, accessed_at=NOW, relevance=r[5]) for i,r in enumerate(source_rows,1)]

# These are proposed modelling choices informed by the cited sources, not
# assertions that any source prescribes this hierarchy or these field names.
rows = [
 ('identity', 'Identity and boundary', 'campaign', 'Campaign identity', [5,8],
  'One bounded extraction campaign or operating episode has its own identity. A mine, well, vessel, permit or reporting period cannot alone distinguish repeated operations.',
  [('identity','Which master identifier distinguishes this campaign from other episodes at the same asset?','operation_id; master_namespace; aliases; duplicate_resolution'),
   ('classification','Which extraction profile and resource class describe the episode?','profile_ref; profile_revision; mining_drilling_logging_fishing; resource_code'),
   ('definition','What rule fixes the campaign boundary and separates extraction from exploration or processing?','boundary_rule; inclusion_basis; excluded_activity_refs'),
   ('ownership','Who maintains this record and who actually operated during each responsibility interval?','record_steward_ref; operator_refs; effective_intervals; evidence_refs')],
  'Campaign identity statement'),
 ('identity', 'Identity and boundary', 'footprint', 'Resource and footprint', [2,5],
  'Link the resource and place masters; retain the operation-specific footprint or track and its evidence. Planned areas, actual disturbance and resource estimates are distinct.',
  [('spatial','Which site, well, harvest compartment or fishing area did the episode use?','place_refs; geometry_ref; coordinate_system; positional_uncertainty'),
   ('relationship','Which independently maintained stock or deposit assessment is relevant without being treated as extracted output?','resource_master_ref; assessment_revision; validity_interval'),
   ('measurement','How does the observed footprint differ from the approved or planned area?','planned_geometry_ref; observed_geometry_ref; observation_time; comparison_basis'),
   ('exception','How are uncertain positions and crossings between management areas represented?','uncertain_segments; jurisdiction_refs; unresolved_allocation; evidence_refs')],
  'Footprint evidence index'),
 ('authority', 'Authority and operating limits', 'basis', 'Applicable authority evidence', [1,2,4],
  'Record the claimed legal or customary basis, competent authority and applicable conditions by reference. Evidence may describe unauthorized or disputed extraction without authorizing it.',
  [('authority','Which instruments or customary tenure evidence are claimed to permit this extraction?','authority_refs; holder_ref; jurisdiction; basis_type; status_as_of'),
   ('temporal','Which authority revision and validity interval applied when extraction occurred?','instrument_revision; effective_start; effective_end; observation_time'),
   ('constraint','Which community, tenure or access claims remain unresolved for the affected area?','rights_claim_refs; consultation_evidence_refs; dispute_state; reviewer_ref'),
   ('exception','What evidence records an absent, suspended or contested authority basis?','authority_evidence_state; allegation_status; source_ref; escalation_ref')],
  'Authority applicability snapshot'),
 ('authority', 'Authority and operating limits', 'limits', 'Limit and accounting basis', [1,2],
  'A cap is optional and profile-specific: quantity, area, effort or other conditions may apply. Store local operands and external rule references; shared allocation and legal compliance decisions remain external.',
  [('requirement','Which limits apply to this campaign and which are explicitly not applicable?','rule_refs; applicability_state; reason; scope_key'),
   ('measurement','What resource, unit, period and allocation basis make output comparable to each limit?','resource_code; quantity_basis; unit; period; allocation_ref; conversion_ref'),
   ('composition','Which other campaigns share the same allowance and authoritative accounting ledger?','shared_limit_ref; ledger_ref; participating_operation_refs; snapshot_time'),
   ('validation','What prevents provisional, duplicate or late output records from being treated as final utilization?','accepted_revision_set; completeness_state; exclusions; qualified_balance_ref')],
  'Limit binding record'),
 ('execution', 'Plan and observed execution', 'plan', 'Plan and capability references', [2,6,7],
  'Pin the approved plan and selected method category at policy level. Equipment capability, worker competency and readiness reviews are external evidence, not permission inferred from possession of equipment.',
  [('process','Which approved plan revision and method category were intended for this episode?','plan_ref; revision; method_category; intended_outputs'),
   ('relationship','Which assets, teams and competency records are associated with the plan?','asset_refs; team_refs; competency_evidence_refs; readiness_review_ref'),
   ('constraint','Which prerequisites and stop conditions are required by the applicable safety and environmental profile?','profile_refs; prerequisite_evidence; stop_condition_refs; unresolved_items'),
   ('decision','Who approved a material change of plan and what evidence records its scope?','change_ref; approver_role; approval_evidence_ref; effective_time')],
  'Plan binding snapshot'),
 ('execution', 'Plan and observed execution', 'timeline', 'Execution intervals and exceptions', [2,6,8],
  'Record proposed, underway, interrupted, ceased and cancelled states as local profile terms with supporting evidence. Cancellation before work, interruption and completed extraction have different meanings.',
  [('lifecycle','Which evidenced state describes the campaign and which transitions are still disputed?','state_code; state_profile_ref; supporting_event_refs; disputed_transitions'),
   ('temporal','When did work start, pause, resume and cease relative to the planned interval?','planned_interval; actual_intervals; event_time; recorded_time; precision'),
   ('event','Which observed interruption or deviation changed the execution record?','event_ref; affected_interval; deviation_class; reporting_actor'),
   ('authority','What external decision supports resumption after a stop condition?','stop_notice_ref; resumption_decision_ref; decision_scope; unresolved_state')],
  'Campaign chronology'),
 ('outputs', 'Outputs and measurement', 'observations', 'Measured and estimated removals', [1,5,8],
  'Preserve observation provenance and the resource-specific measurement basis. Estimates, corrected observations and actual measurements remain distinguishable; a report is not automatically verified.',
  [('measurement','What quantity or effort was observed and on which unit and reference basis?','value; unit; resource_or_species_code; gross_net_basis; period'),
   ('quality','Which method, conditions, uncertainty and calibration or sampling evidence qualify the value?','method_ref; conditions; uncertainty; calibration_ref; sampling_ref'),
   ('provenance','Who produced the observation and which source revision supports it?','observer_ref; instrument_ref; source_revision; observed_at; ingested_at'),
   ('exception','How are estimates, missing observations, zero output and corrections distinguished?','measurement_state; missing_reason; supersedes_ref; correction_reason')],
  'Output observation record'),
 ('outputs', 'Outputs and measurement', 'disposition', 'Output attribution and handoff', [1,5,8],
  'Connect output categories to separately mastered lots, landings and downstream records. Removal, retained product, discards, losses and sales are not interchangeable totals; sector profiles define categories.',
  [('classification','Which outputs are retained product, incidental catch, discards, waste or loss under this profile?','output_category; category_profile_ref; quantity_refs; applicability'),
   ('composition','Which lot or stream allocations connect this episode to commingled or split outputs?','lot_refs; allocation_edges; fractions_or_quantities; allocation_method_ref'),
   ('relationship','Which receipt or transfer evidence links extraction to landing, custody or downstream processing?','handoff_ref; recipient_role; receipt_evidence; downstream_run_ref'),
   ('validation','Which discrepancies or overlapping categories prevent a reconciled output total?','reconciliation_ref; category_overlap; unmatched_quantities; unresolved_delta')],
  'Output linkage statement'),
 ('conditions', 'Conditions and adverse outcomes', 'environment', 'Environmental and community condition evidence', [1,2,4],
  'Bind condition references to evidence of effects on the affected area or community. Baseline and impact assertions need dates and evaluation context; no causal or sustainable-use conclusion follows from a single reading.',
  [('requirement','Which environmental and community obligations apply to the campaign footprint?','obligation_refs; affected_party_refs; scope; applicability_basis'),
   ('evidence','Which baseline and monitoring observations support the reported condition status?','baseline_refs; monitoring_refs; evaluation_ref; observation_interval'),
   ('exception','Which exceedance, complaint or unexpected effect remains unresolved?','issue_refs; allegation_or_confirmed; affected_area; escalation_ref'),
   ('quality','What limitations prevent the available observations from proving compliance or causation?','coverage_gaps; temporal_mismatch; competing_explanations; reviewer_ref')],
  'Condition evidence matrix'),
 ('conditions', 'Conditions and adverse outcomes', 'safety', 'Safety and incident linkage', [6,7],
  'Keep hazards, controls, stop-work evidence and incident links at policy level. Incident investigation, emergency response and equipment control remain owned by qualified external systems.',
  [('security','Which hazard review and control-verification records cover the current plan revision?','hazard_review_ref; control_evidence_refs; plan_revision; review_time'),
   ('authority','Which role can stop work and which authority evaluates readiness to resume?','stop_role; resume_authority_ref; applicable_policy_ref; notification_route'),
   ('event','Which incident or near-miss records are linked to this campaign?','incident_refs; occurrence_time; report_time; affected_scope'),
   ('privacy','Which worker or reporter details require restricted handling while preserving necessary safety evidence?','sensitive_field_classes; authorized_recipient_roles; redaction_policy; retention_basis')],
  'Safety evidence linkage'),
 ('closure', 'Cessation and residual duties', 'duties', 'Restoration and financial assurance references', [3,4],
  'Where applicable, link restoration, rehabilitation, monitoring or decommissioning obligations and supporting assurance instruments. These are not universal or necessarily owed only after cessation.',
  [('requirement','Which restoration or aftercare obligations are triggered and which have an explicit non-applicability basis?','duty_refs; trigger; applicability; reason; affected_area'),
   ('temporal','What milestones and monitoring periods survive the end of extraction?','milestone_refs; due_dates; monitoring_period; time_basis'),
   ('ownership','Who remains responsible after an operator change or abandonment?','responsibility_intervals; transfer_evidence_ref; unresolved_liability; successor_ref'),
   ('relationship','Which financial assurance reference covers the applicable duty and what coverage is uncertain?','assurance_ref; duty_scope; validity_evidence; adequacy_review_ref')],
  'Residual duty register'),
 ('closure', 'Cessation and residual duties', 'acceptance', 'Closure evidence and acceptance', [3,4,8],
  'Cessation, completion of remedial work, acceptance of a duty and release of assurance are separate assertions. The local record links decisions without issuing them or extinguishing liability.',
  [('state','Which extraction work has ceased and which residual duties remain open?','ceased_scope; open_duty_refs; status_evidence; as_of_time'),
   ('evidence','What work and observation records support a claimed restoration outcome?','work_refs; monitoring_refs; criterion_ref; evidence_limitations'),
   ('decision','Which competent reviewer accepted a specific duty and what qualifications remain?','acceptance_decision_ref; reviewer_role; accepted_scope; conditions'),
   ('exception','What evidence distinguishes partial acceptance, later failure and reopening from final release?','partial_scope; reopening_event_ref; release_decision_ref; outstanding_items')],
  'Closure and acceptance index'),
 ('assurance', 'Reporting and record assurance', 'returns', 'Reporting and disclosure evidence', [1,5,6],
  'Keep the reporting obligation, submitted revision, acknowledgement and acceptance distinct. Recipient-specific disclosure is governed; neither all data nor all regulator views have a universal exclusion list.',
  [('requirement','Which returns are required for which recipient, period and applicable reporting profile?','obligation_ref; recipient_role; reporting_period; deadline; profile_revision'),
   ('state','Which revision was prepared, submitted, acknowledged or rejected?','return_id; revision; submission_evidence; receipt_ref; rejection_reason'),
   ('access','What purpose and authority govern the fields visible to each recipient?','recipient_policy_ref; purpose; allowed_fields; restriction_basis'),
   ('interoperability','Which mapping preserves local units, categories and identifiers in a required reporting format?','mapping_ref; mapping_revision; code_lists; unit_conversion; loss_report')],
  'Reporting receipt index'),
 ('assurance', 'Reporting and record assurance', 'lineage', 'Lineage, correction and disposal', [8],
  'Maintain source-linked assertions with explicit uncertainty, controlled correction and retention dependencies. These record-governance choices are proposed locally; provenance vocabulary does not mandate retention durations.',
  [('provenance','Which source, actor and derivation chain support each material assertion?','assertion_id; source_ref; attributed_actor; derivation_refs'),
   ('validation','How are conflicting observations and superseded assertions preserved without double counting?','conflict_set; preferred_revision; review_reason; historical_link'),
   ('retention','Which retention rule or hold controls disposal of this campaign record and its sensitive payloads?','retention_policy_ref; hold_ref; disposition_authority; payload_scope'),
   ('interoperability','What identifiers and loss annotations allow a recipient to trace an exported assertion back to its source?','master_id; assertion_revision; export_mapping_ref; loss_annotations')],
  'Assertion lineage index'),
]

bundles = {}
for bkey,bname,key,name,numbers,description,questions,artifact_name in rows:
    rr = refs(*numbers)
    bundle = bundles.setdefault(bkey,dict(id='bundle-'+bkey,name=bname,description='Operation-specific context for '+bname.lower()+'.',rationale='Proposed grouping of related evidence questions; external masters retain their own authority and lifecycle.',source_refs=[],layers=[]))
    bundle['source_refs'] = sorted(set(bundle['source_refs']+rr))
    elements = []
    qq = []
    for i,(kind,question,fields) in enumerate(questions,1):
        eid = f'data-{key}-{i}'
        elements.append(dict(id=eid,name=name+' - '+kind,description='Candidate answer group: '+fields+'. Preserve unknown, not applicable and disputed states; nested schemas require a pinned implementation profile.',value_kind='object',cardinality='0..n',required=False,source_refs=rr))
        qq.append(dict(id=f'question-{key}-{i}',text=question,kind=kind,answer_data=[eid]+fields.split('; ')))
    finding = dict(id='finding-'+key,name=name,description=description,source_refs=rr,questions=qq,data_elements=elements,artifacts=[dict(id='artifact-'+key,name=artifact_name,description='Versioned evidence view answering this finding; payload may be referenced rather than copied.',media_or_form=['Structured record','Evidence index'],serial=True,identity_strategy='Authoritative master-system identifier and revision; otherwise governed IRI, then adopting-Dimension UUID. Campaign linkage is explicit; a date or permit number alone is not artifact identity.',source_refs=rr)],inline_only_rationale=None)
    bundle['layers'].append(dict(id='layer-'+key,name=name,description=description,source_refs=rr,findings=[finding]))

functions = []
for key,name,description,inputs,outputs,preconditions,effects,rr in [
 ('register','Register campaign evidence','Create a local evidence record for an asserted campaign, including incomplete or unauthorized cases.', ['Master namespace','Boundary profile','Actor and source references'],['Campaign record or duplicate/authority refusal'],['Authorized record writer','Duplicate check','Explicit evidence status'],['Creates local record only; does not authorize or initiate extraction'],[5,8]),
 ('bind','Bind external authority and plan','Pin applicable authority, plan and limit revisions without altering their masters.', ['Campaign revision','External references','Applicability evidence'],['Binding snapshot or unresolved-reference result'],['Authorized writer','Resolvable reference or explicit unresolved state','Expected campaign revision'],['Adds source-qualified local bindings; no grant issuance or plan approval'],[1,2,6]),
 ('observe','Record output observation','Append a measured, estimated or corrected observation with sector-specific units and evidence.', ['Campaign revision','Observation group','Evidence and correction link'],['Observation revision or rejected incomplete input'],['Record authority','Measurement basis supplied or marked unknown','No silent overwrite of prior values'],['Updates local evidence; does not change a quota ledger or certify output'],[1,5,8]),
 ('reconcile','Prepare output reconciliation','Prepare a local arithmetic comparison from pinned compatible observations and allocation evidence.', ['Accepted observation revisions','Category and unit profile','Allocation evidence'],['Reconciliation candidate or indeterminate result with gaps'],['Authorized analyst','Disjoint categories','Compatible units and bases','Known input completeness'],['Records candidate delta and exclusions only; no regulatory compliance decision or shared allowance reservation'],[1,5]),
 ('link-condition','Link condition or incident evidence','Associate an external assessment, stop notice, complaint or incident with the affected interval.', ['Campaign revision','External evidence reference','Scope and event interval'],['Qualified linkage or scope-conflict result'],['Need-to-know access','Source and reporter protection','Expected revision'],['Records linkage and unresolved status; no emergency execution or incident closure'],[6,7,8]),
 ('record-closure','Record cessation and acceptance evidence','Attach cessation, remedial work and acceptance decisions as separately qualified assertions.', ['Campaign revision','Duty references','Cessation and acceptance evidence'],['Closure view with outstanding duties or indeterminate state'],['Authorized recorder','Competent decision evidence for accepted scope','Release evidence separate from work completion'],['Updates local closure view; does not discharge a duty or release security'],[3,4,8]),
 ('prepare-return','Prepare controlled return','Construct a local reporting projection with traceable source revisions and loss annotations.', ['Recipient policy','Reporting profile','Campaign snapshot'],['Draft return and mapping report or access refusal'],['Authorized purpose','Field-level disclosure evaluation by governing system','Pinned schema and input revision'],['Creates local draft only; no transmission, publication or claim of recipient acceptance'],[1,5,8]),
]:
    functions.append(dict(id='function-'+key,name=name,description='Proposed, unimplemented local operation. '+description,inputs=inputs,outputs=outputs,preconditions=preconditions,effects=effects,source_refs=refs(*rr)))

composition_rows = [
 ('WM-ACT-002','ALIGN','Candidate reconciliation of legacy K2 EXTEND: a campaign can contain several acts and is not necessarily one atomic act. Pin act references; do not inherit an unverified schema.',[8]),
 ('WM-ACT-010','REFERENCE','Downstream production runs master processing and transformation; only output handoff references live here.',[5]),
 ('WM-EAR-004','REFERENCE','Mineral deposits and assessments are resource-owned; legacy P5 is not a site model. Only applicable mining or drilling resource references live here.',[4,5]),
 ('WM-BLT-008','REFERENCE','Candidate managed site reference where applicable; mobile fishing operations may instead reference geographic areas. Site lifecycle is external.',[2,5]),
 ('WM-POL-014','REFERENCE','Candidate legal rights and entitlement reference; physical extraction authority is separate from permission to read data.',[1,2,4]),
 ('WM-XCT-001','REFERENCE','Candidate stewardship binding for the record, distinct from title to land or natural resources; no generic ownership machinery duplicated.',[8]),
 ('WM-XCT-002','REFERENCE','Candidate data-access policy binding only. A legacy S2 data permission is not an extraction licence.',[8]),
 ('https://www.w3.org/TR/prov-o/','ALIGN','Conceptual activity, entity, agent and derivation mapping only; executable mappings and conformance fixtures are deferred.',[8]),
]
composition = [dict(target=t,relation=r,purpose=p,required=False,source_refs=refs(*s)) for t,r,p,s in composition_rows]

service = {
 'dimension': {'owner_package_requirements':['Owner designated by the adopting Dimension; no fixed commercial owner','Declare campaign boundary, master namespace, jurisdiction and extraction profile','Pin authority, measurement, safety, disclosure and retention profiles with review roles','Separate record stewardship from resource title and physical operating authority'], 'namespace_guidance':'Stable namespace plus operation ID and separately versioned assertions; no dates as primary identity and no licence-plus-site uniqueness assumption.', 'registry_links':['vr.wm-act-012','Pinned candidate neighbors from composition; no required runtime inheritance claimed']},
 'canon_and_patch': {'canonicalization_rules':['Maintain campaign identity while preserving the source and status of each assertion','Normalize units only with a documented basis; preserve original observations and unknown precision'], 'patch_rules':['Require expected revision, reason, actor and evidence for local correction','Append a superseding assertion; never lower recorded output to hide a breach','Record revoked external references without rewriting historical applicability'], 'compatibility_rules':['Version code lists, measurement bases and boundary rules; flag lossy conversions','Splitting or merging campaign boundaries requires explicit lineage and no automatic identifier reuse']},
 'artifact_rules': {'identity_priority':['Authoritative master-system identifier with namespace','Governed global identifier or IRI','UUID or ULID assigned by the adopting Dimension'], 'timestamp_rule':'Use RFC 3339 with seconds and an explicit offset or Z for precise timestamps. Separate event time from observation and ingestion time. Preserve unknown precision; date-only reporting periods remain dates and are not fabricated timestamps.', 'serial_naming_rule':'Stable artifact ID plus revision and campaign reference; human dates are labels only.', 'integrity_rule':'Keep source locator, version, attribution and digest where available. A hash proves byte continuity, not truth, legal validity or sustainability.'},
 'policies':['Record unauthorized or contested extraction as evidence without granting physical operating permission','Safety, hazardous materials and controlled resources remain at policy and oversight level; this model issues no machine-control or extraction instructions','Legal applicability, community rights, trade sensitivity and worker privacy require qualified profile review','No automatic public disclosure or universal regulator-view exclusion; disclose by lawful recipient scope','External grants, limits, incident investigations, restoration decisions and enforcement retain their master systems'],
 'crud': {'read':['Resolve tenant, recipient purpose and field policy before returning campaign or artifact data'], 'create':['Require authorized evidence recorder, stable identity and explicit missing or disputed authority state'], 'update':['Use revision concurrency, reason and provenance; preserve corrections and contrary evidence under retention policy'], 'delete':['Apply adopting-Dimension retention and disposal policy and active legal or investigation holds before deleting local payloads','Authorized records system executes disposal; preserve only lawful minimal tombstones and dependency links, not perpetual personal data','Deleting a local record never cancels a permit, incident, liability or restoration duty']},
 'roles':[{'name':n,'responsibilities':v} for n,v in [('Record steward',['Maintain identity, boundary and revisions']),('Evidence recorder',['Attribute observations and disclose gaps']),('Qualified profile reviewer',['Review sector, jurisdiction, safety and measurement applicability']),('Authority liaison',['Link external decisions without issuing them locally']),('Disclosure and records custodian',['Apply access, retention and lawful disposition rules'])]],
 'access': {'default_rule':'Deny by default; grant least-privilege access by campaign, purpose and recipient, with separate sensitive evidence controls.', 'scopes':['bundle','layer','finding','artifact'], 'exceptions':['Legally required disclosure or emergency access needs a recorded authority basis and minimum necessary scope','Protect precise locations, commercial allocation and worker or reporter details according to the applicable policy'], 'audit_requirements':['Record actor, purpose, scope, policy revision, time and result in the designated external audit system','Log exports, corrections and disposal approvals without exposing restricted payloads in broadly visible logs']},
 'agents_bootstrap': {'filename':'AGENTS.md','required_fields':['Name','Type','Specification URL','Storage type URL','Interface URL','Processes URL'],'read_order':['AGENTS.md','spec.yaml and visible research holds','Adopting Dimension authority, safety, measurement, access and retention policies','Pinned external masters and source evidence']},
}

coverage_notes = {
 'identity':'Campaign identity distinct from asset, permit, place and report interval.',
 'lifecycle':'Planned, observed, interrupted and ceased work distinguished from residual duty acceptance.',
 'relationships':'Candidate bindings preserve external rights, resource, site, processing and data-access masters.',
 'temporal':'Effective authority, actual intervals, observation times and reporting periods remain separate.',
 'provenance':'Sources, actors, derivation, supersession and uncertainty attached to assertions.',
 'ownership':'Record steward, operator, rights holder and duty bearer need not be the same party.',
 'validation':'Research schema validated; nested instance schemas and executable profiles remain gaps.',
 'access':'Purpose and field-scoped recipient views with safety and sensitive-location restrictions.',
 'retention and deletion':'Policy-bound disposal with holds and minimal lawful tombstones.',
 'interoperability':'Conceptual alignments and loss-aware export candidates only; no format conformance claimed.',
 'physical properties':'Quantities, units, basis, uncertainty, location and time belong to observations of the operation; asset dimensions remain external.',
 'recognition and observation':'Distinguish alleged, measured, estimated, missing, corrected and independently assessed evidence.',
 'capabilities and actions':'Plan and readiness evidence separated from permission; proposed functions mutate local records only.',
 'sector breadth':'Mining, drilling, logging and fishing share a proposed kernel; detailed sector and legal profiles remain incomplete.',
}
omissions = ['Executable nested schemas, acceptance fixtures and unit/category mappings are not implemented.', 'Detailed onshore drilling, artisanal and subsistence practices, indigenous rights processes, protected species and resource-specific controls require specialist profiles.', 'UNFC full text retrieval failed; CRIRSCO was not reviewed. Neither wildcard legacy import is admitted as a conformance claim.', 'No independent external provider review; source currency and direct HTTP status remain unverified.', 'Global resource or reserve estimates, ecosystem regeneration models, royalty accounting, commodity custody, enforcement, incident response and financial assurance execution are delegated.']
result = {
 'schema_version':'1.0.0',
 'model': {'registry_id':'vr.wm-act-012','model_id':MODEL,'name':'Extraction Operation','entry_kind':'entity','purpose':'Describe and inspect one bounded natural-resource extraction campaign through authority evidence, observed work, outputs, conditions and residual duties.','scope_statement':'A persistent campaign record for mining, drilling, logging or fishing, including planned, incomplete, disputed and unauthorized episodes. The model represents evidence and local status; it neither controls physical extraction nor certifies legality or sustainability.','in_scope':['Campaign identity, classification, boundary, footprint and actor references','Applicable authority, plan, limit and condition bindings','Execution intervals, output observations and downstream linkage','Safety and environmental evidence links, reporting, cessation and residual-duty acceptance references'], 'out_of_scope':['Master rights, licences, resource or reserve estimation, site and equipment lifecycle','Issuing permissions, operating machinery, emergency response, enforcement or legal determinations','Aquaculture and cultivation cycles, downstream processing, sales or royalty accounting','Executing restoration, releasing financial assurance or publishing private records'], 'boundary_notes':[dict(neighbor=t,distinction=p,source_refs=refs(*s)) for t,r,p,s in composition_rows]+[dict(neighbor='Legacy K10 and unreviewed supplement',distinction='Reconcile as non-authoritative inputs. Reject universal commons tenure, mandatory quota or restoration, permit-plus-site identity, prevention of recording unauthorized activity and wildcard conformance. Campaign is a persistent entity, not necessarily one atomic act.',source_refs=refs(1,2,4,5,8))]},
 'sources':sources,'structure':{'bundles':list(bundles.values())},'functions':functions,'composition':composition,'service_layers':service,
 'coverage':{'claim':'Source-grounded proposed kernel for extraction campaign evidence across four sector families, supported by selected primary guidance and catalogue structures. Single-provider reviewable draft; no global legal, safety or executable conformance claim.','confidence':'medium','checklist':[dict(dimension=k,status='gap' if k in ('validation','interoperability','sector breadth') else 'covered',notes=v) for k,v in coverage_notes.items()],'known_omissions':omissions,'conflicts':[],'regional_assumptions':['FAO materials inform a voluntary international pattern; fisheries and forest rules require local profiles.','Mining guidance covers selected US public-land and Nevada examples; offshore guidance is US-specific. No worldwide legal applicability is inferred.','Safety kit summaries and catalogue pages are not full normative implementations.'], 'adversarial_checks':['A revoked permit must not erase evidence of activity that still occurred.','Two trips or campaigns sharing one permit and site must retain distinct identities.','A shared quota cannot be evaluated from one campaign without ledger completeness.','Estimated gross output, retained output and sales cannot silently share one total.','Cessation does not prove restoration acceptance or release of assurance.','Source provenance and schema validity cannot establish truth, independent review or legal compliance.']},
}
write('codex.result.json',result)
write('codex.manifest.json',dict(contract_version='1.0.0',model_id=MODEL,provider='codex',status='complete',completed_at=NOW,output='codex.result.json',output_sha256=hashlib.sha256((HERE/'codex.result.json').read_bytes()).hexdigest(),mode='source-grounded-local-authoring',independent_external_review=False))
write('provider-attempts.json',dict(model_id=MODEL,sequence=234,date='2026-10-06',policy='single-provider-waiver',owner_instruction='Skip Claude and Grok; local Codex research followed by separate no-tools self-audit.',providers=[dict(provider=p,status='skipped',attempt_count=0,result_admitted=False,reason='Owner override under research/provider-policy.json') for p in ('claude','grok')]))
write('provider-policy.json',json.loads((ROOT/'research/provider-policy.json').read_text(encoding='utf-8')))
write('source-http-checks.json',dict(model_id=MODEL,method='Not attempted under owner-reported direct HTTP sandbox restriction; coordinator checker prepared.',source_count=len(sources),attempt_count=0,http_200_count=0,sources=[dict(source_id=s['id'],url=s['url'],http_status=None,status='not-attempted-sandbox-restriction') for s in sources]))
checker=(ROOT/'research/runs/wm-pol-017/check_sources.py').read_text(encoding='utf-8').replace('WM-POL-017',MODEL)
(HERE/'check_sources.py').write_text(checker,encoding='utf-8')
with (ROOT/'planning/VERCY-UNIFIED-MEGA-REGISTRY.csv').open(encoding='utf-8-sig',newline='') as f:
    registry=next(r for r in csv.DictReader(f) if r['model_id']==MODEL)
with (ROOT/'planning/VERCY-MODEL-RELATIONS.csv').open(encoding='utf-8-sig',newline='') as f:
    relations=[r for r in csv.DictReader(f) if MODEL in (r['source_model_id'],r['target_model_id'])]
write('registry-context.json',dict(registry=registry,relations=relations,sequence=234,legacy_path=registry['existing_spec_ref'],legacy_sha256=hashlib.sha256((ROOT/registry['existing_spec_ref']).read_bytes()).hexdigest(),supplement_path='card-supplements/world-k10-resource-extraction-operations.json',supplement_sha256=hashlib.sha256((ROOT/'card-supplements/world-k10-resource-extraction-operations.json').read_bytes()).hexdigest()))
prompt='# Local Codex research boundary\n\nExactly WM-ACT-012, sequence 234. Owner overrides forbid shared edits and external provider attempts.\n\n## Registry context\n\n'+json.dumps(registry,ensure_ascii=True,indent=2)+'\n\n## Known relations\n\n'+json.dumps(relations,ensure_ascii=True,indent=2)+'\n\n## Previous-version material (non-authoritative)\n\nK10 version 0.2.0 and its unreviewed supplement were read. See legacy-reconciliation.md and registry-context.json for identified inputs and explicit dispositions.\n\n## Machine-gate preflight\n\nUse research/model-research.schema.json; preserve single-provider and source-verification holds.\n'
(HERE/'codex.prompt.md').write_text(prompt,encoding='utf-8')
print(json.dumps(dict(model_id=MODEL,sources=len(sources),bundles=len(bundles),findings=len(rows),questions=sum(len(r[6]) for r in rows))))
