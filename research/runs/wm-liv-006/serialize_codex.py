"""Serialize the bounded, source-grounded WM-LIV-006 research proposal."""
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
def refs(*ids):
    return [f'SRC-{i:03d}' for i in ids]

source_rows = [
('Convention on Biological Diversity, Article 2: Use of Terms', 'Convention on Biological Diversity Secretariat', 'https://www.cbd.int/convention/articles/default.shtml?a=cbd-02', 'Convention 1992; Article 2 web text consulted 2026-10-07', 'public-authority', 'Functional ecosystem boundary; habitat and protected area are distinct concepts.'),
('IUCN Global Ecosystem Typology: conservation tool', 'International Union for Conservation of Nature', 'https://iucn.org/resources/conservation-tool/iucn-global-ecosystem-typology', 'Web resource referring to Global Ecosystem Typology 2.0 (2020); consulted 2026-10-07', 'classifier', 'Functional and compositional classification, hierarchy and transition contexts; exact codes require a pinned release.'),
('SEEA Ecosystem Accounting: methodology overview', 'United Nations Statistics Division', 'https://seea.un.org/en/methodology/ecosystem-accounting', 'SEEA EA adopted 2021; indexed official overview consulted 2026-10-07', 'public-authority', 'Indexed official excerpts support extent by type and area, and condition at specified times. Full page and normative text retrieval incomplete.'),
('Semantic Sensor Network Ontology', 'World Wide Web Consortium', 'https://www.w3.org/TR/vocab-ssn/', 'W3C Recommendation 19 October 2017; selected sections consulted 2026-10-07', 'ontology', 'Observation feature, property, procedure, sample and distinct phenomenon/result time; alignment only.'),
('Darwin Core Quick Reference Guide', 'Biodiversity Information Standards', 'https://dwc.tdwg.org/terms/', 'Living quick reference consulted 2026-10-07; term release pin pending', 'standard', 'Taxon, occurrence, event, sampling effort and location references; occurrence records do not constitute a complete ecosystem inventory.'),
('PROV-O: The PROV Ontology', 'World Wide Web Consortium', 'https://www.w3.org/TR/prov-o/', 'W3C Recommendation 30 April 2013', 'ontology', 'Derivation, revision, agent attribution and generated entities; provenance is not verification of ecological truth.'),
('Current Best Practices for Generalizing Sensitive Species Occurrence Data', 'Global Biodiversity Information Facility Secretariat', 'https://docs.gbif.org/sensitive-species-best-practices/master/en/', 'Chapman 2020; living master rendering consulted 2026-10-07', 'first-party-doc', 'Sensitive locations, documented generalization, original versus released precision and provider-controlled authorization.'),
('Red List of Ecosystems: Categories and Criteria', 'International Union for Conservation of Nature', 'https://www.iucnrle.org/rle-categ-and-criteria', 'Undated official overview consulted 2026-10-07; detailed assessment guidelines not admitted', 'first-party-doc', 'Distribution, environmental degradation, biotic disruption and quantitative collapse risk criteria; category refers to an assessed ecosystem type and scope.'),
('SEEA Frequently Asked Questions', 'United Nations Statistics Division', 'https://seea.un.org/en/about-seea/frequently-asked-questions', 'Undated official FAQ; indexed excerpt consulted 2026-10-07', 'public-authority', 'Indexed excerpt supports selected characteristics and reference condition; detailed scaling and aggregation rules remain profile design.'),
]
sources=[dict(id=f'SRC-{i:03d}', title=t, organization=o, url=u, version_or_date=v, source_type=k, primary_source=True, authority_tier=1 if k in ('standard','ontology') else 2, accessed_at=NOW, relevance=r) for i,(t,o,u,v,k,r) in enumerate(source_rows,1)]

# Each row proposes one atomic finding and four distinct answer contracts.
rows = [
('identity', 'Unit identity and continuity', 'unit', 'Ecological unit', 'unit-boundary', 'Identified ecosystem unit',
 'Represent one delineated ecological system with a persistent steward-assigned identity. Record the operational boundary and map revision separately; the unit is neither a taxon nor a protected-area designation.', refs(1,3,6), [
 ('identity','Which authoritative identifier identifies this unit independently of its map epoch?',['unit_identifier','master_reference']),
 ('definition','Which interacting living and nonliving components justify treating the subject as a functional unit?',['boundary_rationale','component_scope']),
 ('ownership','Who stewards the record, and which distinct tenure or customary-rights references govern the location?',['record_steward','rights_references']),
 ('lifecycle','How are split, merge, supersession and uncertain continuity recorded without reusing a retired identifier?',['continuity_links','continuity_decision'])],
 [('unit_identifier','identifier','1'),('master_reference','reference','0..1'),('boundary_rationale','text','1'),('component_scope','object','1'),('record_steward','reference','1'),('rights_references','collection','0..n'),('continuity_links','collection','0..n'),('continuity_decision','object','0..1')]),
('identity', 'Unit identity and continuity', 'classification', 'Classification assertions', 'type-assignment', 'Versioned type and biome assignment',
 'Attach a qualified type assignment using a named classification release. Biome, realm and ecosystem type are classification concepts, not interchangeable root instances. Crosswalks may be partial, disputed or many-to-many.', refs(1,2,6), [
 ('classification','Which scheme, release, code and hierarchy level define the assigned class?',['classification_reference','hierarchy_level']),
 ('evidence','Which diagnostic observations support this assignment and what alternatives remain plausible?',['diagnostic_evidence','assignment_confidence','alternative_classes']),
 ('interoperability','What mapping relation and loss of detail apply when translating to another scheme?',['crosswalk_reference','mapping_relation','mapping_limits']),
 ('exception','How are transitional, mixed, artificial or unclassified units represented without forcing an unsupported single class?',['assignment_status','mixture_profile'])],
 [('classification_reference','reference','0..n'),('hierarchy_level','code','0..1'),('diagnostic_evidence','collection','0..n'),('assignment_confidence','object','0..1'),('alternative_classes','collection','0..n'),('crosswalk_reference','reference','0..n'),('mapping_relation','code','0..1'),('mapping_limits','text','0..1'),('assignment_status','code','1'),('mixture_profile','object','0..1')]),
('extent', 'Extent and spatial context', 'delineation', 'Delineation and geometry', 'mapped-extent', 'Qualified spatial extent',
 'Bind the unit to a delineation product and valid period, preserving mapping grain and vertical or tidal context where relevant. An accounting partition is a selected projection, not a claim that ecological boundaries never overlap.', refs(3,4,5), [
 ('spatial','What geometry, coordinate reference system and vertical or depth range describe the unit for the stated period?',['geometry_reference','crs_reference','vertical_scope','valid_period']),
 ('measurement','How was area or volume derived, in which units and with what uncertainty?',['extent_quantity','calculation_method','extent_uncertainty']),
 ('quality','Which spatial resolution, minimum mapping unit and boundary limitations constrain use?',['mapping_grain','boundary_limitations']),
 ('constraint','What overlap, gap and coverage rules apply within the selected accounting area?',['accounting_area_reference','topology_policy'])],
 [('geometry_reference','reference','1'),('crs_reference','reference','1'),('vertical_scope','object','0..1'),('valid_period','object','1'),('extent_quantity','quantity','0..n'),('calculation_method','reference','0..1'),('extent_uncertainty','object','0..1'),('mapping_grain','object','1'),('boundary_limitations','text','0..1'),('accounting_area_reference','reference','0..1'),('topology_policy','object','0..1')]),
('extent', 'Extent and spatial context', 'connections', 'Spatial and environmental relationships', 'connected-setting', 'Qualified setting and connectivity',
 'Reference water, soil, terrain and climate masters and describe the unit-specific context. Connectivity assertions require a process, organism group, scale and method; adjacency alone is not functional connectivity.', refs(1,2,4), [
 ('relationship','Which external water, soil, terrain and climate records describe the unit at compatible scales and times?',['setting_references','compatibility_notes']),
 ('measurement','What connectivity or fragmentation metric is being claimed, for which process or organism group?',['connectivity_metric','focal_process','analysis_scale']),
 ('spatial','Which neighboring units, corridors or barriers are included in the analysis boundary?',['neighbor_references','analysis_boundary']),
 ('quality','How do missing neighbors, seasonal barriers or resolution changes limit the connection claim?',['connection_uncertainty','seasonal_context'])],
 [('setting_references','collection','0..n'),('compatibility_notes','text','0..1'),('connectivity_metric','object','0..1'),('focal_process','reference','0..1'),('analysis_scale','object','0..1'),('neighbor_references','collection','0..n'),('analysis_boundary','geometry','0..1'),('connection_uncertainty','object','0..1'),('seasonal_context','text','0..1')]),
('evidence', 'Composition and observations', 'community', 'Biotic composition and structure', 'community-evidence', 'Community composition evidence',
 'Link biotic observations to the ecosystem without copying species or specimen masters. Community summaries may include microbial groups, abundance, cover and vertical structure when evidenced; missing observations are not absence.', refs(1,2,5), [
 ('composition','Which taxa or functional groups and structural strata are evidenced in this unit?',['biotic_references','strata_description']),
 ('measurement','Which abundance, cover or diversity measure is reported with units and spatial support?',['community_measurements','spatial_support']),
 ('evidence','Which survey events, sampling protocols and effort support the summary?',['survey_references','sampling_effort']),
 ('exception','How are nondetection, confirmed absence, taxonomic uncertainty and unsurveyed areas distinguished?',['observation_status','taxonomic_uncertainty','survey_gaps'])],
 [('biotic_references','collection','0..n'),('strata_description','object','0..1'),('community_measurements','collection','0..n'),('spatial_support','object','0..1'),('survey_references','collection','0..n'),('sampling_effort','object','0..1'),('observation_status','code','1'),('taxonomic_uncertainty','text','0..1'),('survey_gaps','text','0..1')]),
('evidence', 'Composition and observations', 'observation', 'Observation attribution', 'observation-basis', 'Qualified observation and estimate',
 'Distinguish direct measurement, remote sensing, model output and expert interpretation. A sample has its own identity and spatial support; a derived unit estimate must disclose extrapolation and uncertainty.', refs(4,5,6), [
 ('provenance','Which feature, property, procedure and source dataset generated this result?',['feature_reference','property_reference','procedure_reference','dataset_reference']),
 ('temporal','What phenomenon interval, result time and ingestion time apply, including seasonal coverage?',['phenomenon_period','result_time','ingestion_time','seasonal_coverage']),
 ('quality','What measurement or model uncertainty, quality flags and validation limits accompany the value?',['result_value','uncertainty','quality_flags']),
 ('validation','How is the sample-to-unit inference justified and which conditions invalidate its reuse?',['support_relationship','inference_method','reuse_limits'])],
 [('feature_reference','reference','1'),('property_reference','reference','1'),('procedure_reference','reference','1'),('dataset_reference','reference','1'),('phenomenon_period','object','1'),('result_time','timestamp','0..1'),('ingestion_time','timestamp','1'),('seasonal_coverage','text','0..1'),('result_value','object','1'),('uncertainty','object','0..1'),('quality_flags','collection','0..n'),('support_relationship','object','1'),('inference_method','reference','0..1'),('reuse_limits','text','0..1')]),
('condition', 'Condition and ecological processes', 'assessment', 'Condition assessment', 'condition-basis', 'Condition relative to an explicit reference',
 'Keep measured characteristics distinct from scored indicators and any aggregate. The proposed assessment contract requires an explicit reference basis, missingness policy and comparison limits; no universal good-condition threshold is supplied.', refs(3,4,9), [
 ('definition','Which characteristic, reference condition and eligible ecosystem types define this indicator?',['indicator_definition','reference_basis','applicable_types']),
 ('measurement','Which raw values, units, normalization and direction of interpretation produced the score?',['raw_values','normalization_rule','indicator_score']),
 ('validation','How are missing values, weights and aggregation limits reported for any composite assessment?',['missingness_policy','aggregation_method','assessment_limits']),
 ('temporal','Are compared assessments compatible in reference basis, season, method and boundary revision?',['comparison_periods','comparability_decision'])],
 [('indicator_definition','reference','1'),('reference_basis','object','1'),('applicable_types','collection','0..n'),('raw_values','collection','1..n'),('normalization_rule','object','0..1'),('indicator_score','number','0..1'),('missingness_policy','object','1'),('aggregation_method','reference','0..1'),('assessment_limits','text','1'),('comparison_periods','collection','0..n'),('comparability_decision','object','0..1')]),
('condition', 'Condition and ecological processes', 'process', 'Processes and fluxes', 'process-quantity', 'Biophysical process and flux assertion',
 'Describe ecosystem processes through qualified observations or estimates. Quantities retain system boundary, stock/rate distinction and evidence basis; ecological behaviour is not a permission for an agent to alter the physical system.', refs(1,2,4), [
 ('definition','Which ecological process and system boundary does the assertion describe?',['process_reference','system_boundary']),
 ('measurement','What quantity, unit, sign convention and integration interval distinguish the stock or flux?',['process_quantity','quantity_kind','sign_convention','integration_interval']),
 ('provenance','Is the value measured, modelled or inferred, and which method and input revisions support it?',['evidence_mode','method_reference','input_revisions']),
 ('constraint','Which uncertainty, scale and boundary conditions limit aggregation or interpretation?',['process_uncertainty','aggregation_limits','boundary_conditions'])],
 [('process_reference','reference','1'),('system_boundary','object','1'),('process_quantity','quantity','1'),('quantity_kind','code','1'),('sign_convention','text','0..1'),('integration_interval','object','1'),('evidence_mode','code','1'),('method_reference','reference','1'),('input_revisions','collection','0..n'),('process_uncertainty','object','0..1'),('aggregation_limits','text','1'),('boundary_conditions','object','0..1')]),
('change', 'Change and disturbance', 'transition', 'Extent and classification changes', 'change-attribution', 'Comparable change with continuity',
 'A new map can reflect physical conversion, better delineation or a classification revision. Preserve before/after support and a reasoned change category. The local record does not infer a physical loss merely from a changed code or polygon.', refs(3,4,6), [
 ('temporal','Which before and after epochs, unit revisions and common comparison area are used?',['before_revision','after_revision','comparison_area','change_period']),
 ('event','What evidence distinguishes ecological conversion from map correction or typology revision?',['change_category','change_evidence']),
 ('measurement','What gross gains, losses and net change can be reported without counting overlapping units twice?',['change_quantities','overlap_treatment']),
 ('lifecycle','How are split and merge lineage, reclassification and unresolved transitions preserved?',['transition_links','unresolved_changes'])],
 [('before_revision','reference','1'),('after_revision','reference','1'),('comparison_area','geometry','0..1'),('change_period','object','1'),('change_category','code','1'),('change_evidence','collection','1..n'),('change_quantities','collection','0..n'),('overlap_treatment','text','0..1'),('transition_links','collection','0..n'),('unresolved_changes','text','0..1')]),
('change', 'Change and disturbance', 'pressure', 'Pressures and assessed outcomes', 'disturbance-response', 'Disturbance, recovery and risk context',
 'Link pressures or disturbance events to observed responses with qualified attribution. Local condition, restoration progress and an external type-level collapse-risk assessment remain separate assertions. No official category is calculated by this draft.', refs(4,6,8), [
 ('event','Which event or continuing pressure affected what portion of the unit and when?',['pressure_reference','affected_extent','pressure_period']),
 ('evidence','What observations support the response and what alternative causes or uncertainty remain?',['response_evidence','attribution_basis','alternative_causes']),
 ('state','Which recovery or restoration target and follow-up observations support a reported milestone?',['target_reference','followup_evidence','milestone_status']),
 ('constraint','What ecosystem type, assessment region, date and authority bound any linked collapse-risk category?',['risk_assessment_reference','risk_scope','risk_category'])],
 [('pressure_reference','reference','1'),('affected_extent','object','0..1'),('pressure_period','object','1'),('response_evidence','collection','0..n'),('attribution_basis','text','1'),('alternative_causes','collection','0..n'),('target_reference','reference','0..1'),('followup_evidence','collection','0..n'),('milestone_status','code','0..1'),('risk_assessment_reference','reference','0..1'),('risk_scope','object','0..1'),('risk_category','code','0..1')]),
('use', 'Biophysical use and accountable exchange', 'capacity', 'Physical service context', 'capacity-estimate', 'Qualified capacity and realized flow',
 'Record proposed physical capacity estimates separately from observed service flows, use and monetary appraisal. Capacity claims require a scenario, conditions and method; positive capacity does not establish sustainable extraction or restoration success.', refs(3,4,9), [
 ('definition','Which physical output and recipient context does the capacity or flow claim concern?',['output_reference','recipient_context','claim_kind']),
 ('measurement','What physical quantity, units, period and spatial support are reported?',['service_quantity','service_period','service_support']),
 ('constraint','Which ecological conditions, scenario assumptions and sustainability limits qualify the estimate?',['scenario_reference','capacity_conditions','sustainability_limits']),
 ('interoperability','How are capacity, realized flow and downstream valuation separated to avoid duplicate claims?',['flow_reference','valuation_reference','double_counting_rule'])],
 [('output_reference','reference','1'),('recipient_context','object','0..1'),('claim_kind','code','1'),('service_quantity','quantity','1'),('service_period','object','1'),('service_support','object','1'),('scenario_reference','reference','0..1'),('capacity_conditions','object','1'),('sustainability_limits','text','1'),('flow_reference','reference','0..1'),('valuation_reference','reference','0..1'),('double_counting_rule','text','1')]),
('use', 'Biophysical use and accountable exchange', 'release', 'Governed evidence exchange', 'release-provenance', 'Reviewable release and sensitive evidence',
 'A released map or assessment has its own revision and derivation trail. Access to precise evidence is governed separately from record stewardship. Preserve a documented generalized view without implying that its coordinates are the original precision.', refs(5,6,7), [
 ('authority','Which steward authorization, evidence-use rights and review decision support this release?',['release_authority','use_rights','review_decision']),
 ('access','Which sensitive fields, locations or linked records require restricted or generalized views?',['sensitivity_assessment','release_view','generalization_record']),
 ('provenance','Which source revisions, derivation steps and integrity checks identify the released artifact?',['source_revisions','derivation_record','integrity_digest']),
 ('retention','What retention, withdrawal and permitted deletion rules govern originals, public views and minimal tombstones?',['retention_policy','withdrawal_links','deletion_authority'])],
 [('release_authority','reference','1'),('use_rights','collection','1..n'),('review_decision','object','1'),('sensitivity_assessment','object','1'),('release_view','code','1'),('generalization_record','object','0..1'),('source_revisions','collection','1..n'),('derivation_record','reference','1'),('integrity_digest','text','1'),('retention_policy','reference','1'),('withdrawal_links','collection','0..n'),('deletion_authority','reference','0..1')]),
]

bundles=[]
for b,bname,l,lname,f,fname,description,sr,questions,elements in rows:
    bid='ecosystem-'+b
    bundle=next((x for x in bundles if x['id']==bid),None)
    if bundle is None:
        bundle=dict(id=bid,name=bname,description='Proposed ecosystem context for '+bname.lower()+'.', rationale='Keep this subject concern explicit while referencing independently mastered evidence and vocabularies.',source_refs=[],layers=[])
        bundles.append(bundle)
    bundle['source_refs']=sorted(set(bundle['source_refs']+sr))
    fid='ecosystem-'+f
    finding=dict(id=fid,name=fname,description=description,source_refs=sr,
        questions=[dict(id=fid+'-q'+str(i),text=q,kind=k,answer_data=a) for i,(k,q,a) in enumerate(questions,1)],
        data_elements=[dict(id=fid+'-'+n.replace('_','-'),name=n,description='Proposed '+n.replace('_',' ')+' answer field for '+fname.lower()+'. Nested validation and vocabulary bindings require an adopting profile.',value_kind=k,cardinality=c,required=c in ('1','1..n'),source_refs=sr) for n,k,c in elements],
        artifacts=[dict(id=fid+'-record',name=fname+' evidence record',description='Versioned evidence-bearing record for this finding; references may point to controlled external payloads.',media_or_form=['Structured record','Human-readable evidence summary'],serial=True,identity_strategy='Authoritative master-system record ID first; governed persistent IRI second; Dimension UUID or ULID otherwise. Revision and sequence are separate fields, never a date-only identifier.',source_refs=sr)],inline_only_rationale=None)
    bundle['layers'].append(dict(id='ecosystem-'+l+'-layer',name=lname,description=description,source_refs=sr,findings=[finding]))

functions=[]
function_rows=[
 ('register-unit','Register a local unit proposal','unit identity, boundary rationale, steward and map reference','Draft unit revision or identity-conflict report','An authorized steward has resolved the authoritative master and continuity rules.','Create a proposed local record; do not establish tenure or designate protected land.',refs(1,3,6)),
 ('attach-classification','Attach a qualified classification assertion','unit revision, scheme release, code, diagnostic evidence and assignment confidence','Versioned assignment or unresolved-code report','The class exists in a pinned scheme or is explicitly recorded as unresolved; mixed units follow a declared profile.','Link the assignment without altering the external classifier or converting the ecosystem physically.',refs(2,6)),
 ('link-observation','Link evidence to a unit revision','observation reference, property, procedure, support, time and rights','Qualified evidence link or incompatibility report','The caller may use the source; feature identity and spatial/temporal support are known.','Append provenance and uncertainty; do not infer absence from missing survey data.',refs(4,5,6)),
 ('record-assessment','Record a reviewed condition assessment','raw observations, indicator definition, reference basis, scoring method and reviewer','Versioned assessment or missing-basis report','The reviewer confirms type applicability, uncertainty and missingness policy; incomparable inputs are rejected.','Record supplied results and review status; do not execute a universal condition or collapse classifier.',refs(3,4,9)),
 ('record-transition','Record an evidenced unit transition','before/after revisions, comparison support, reason category and evidence','Transition record or unresolved-attribution report','Continuity and overlap treatment are reviewed; the reason distinguishes correction, reclassification and ecological change.','Add lineage and qualified quantities; preserve superseded records according to retention policy.',refs(3,6)),
 ('prepare-release','Prepare an authorized evidence projection','accepted revisions, audience, policy, sensitivity review and source-use rights','Local release candidate with lineage or refusal report','An authorized data custodian has specified permissible fields and generalization; restrictions on linked evidence are inherited.','Generate a local candidate only; do not publish externally or grant new access.',refs(6,7)),
]
for key,name,inputs,outputs,pre,effects,sr in function_rows:
    functions.append(dict(id='ecosystem-'+key,name=name,description='Proposed, unimplemented local record operation. '+effects,inputs=inputs.split(', '),outputs=[outputs],preconditions=[pre,'Require an authorized role, current expected revision and recorded purpose; refuse stale concurrent writes.'],effects=[effects,'Record actor, input and output revisions, evidence links and explicit refusal reason on failure.'],source_refs=sr))

model=dict(registry_id='vr.wm-liv-006',model_id='WM-LIV-006',name='Ecosystem / Biome',entry_kind='entity',
 purpose='Describe a delineated ecosystem as a changing biophysical system with qualified class assignments, evidence and assessments.',
 scope_statement='The root is one steward-identified ecological unit with versioned delineations and assertions. Biomes and ecosystem types are externally governed classifier references. Physical processes, extent, condition and capacity context are local; economic valuation, species masters, land rights and physical intervention are external.',
 in_scope=['Persistent unit identity and versioned spatial extent','Qualified biome/type assignments, crosswalks and uncertainty','Biotic and abiotic evidence, ecological processes, condition and change','Physical capacity context and controlled evidence projections'],
 out_of_scope=['Global classifier authoring and universal ecosystem inventory','Species, specimen, water, soil, weather and climate master lifecycles','Land ownership, protected-area designation and access-right adjudication','Monetary valuation, credits, offsets and certified sustainability claims','Physical restoration, extraction, hazard response and autonomous environmental intervention','Official collapse-risk assessment algorithms and executable conformance certification'],
 boundary_notes=[
 dict(neighbor='Biome and ecosystem-type classifiers',distinction='A type is a concept and the unit is a referent. Preserve scheme, release and assertion status; do not confuse biome with realm or create a second classifier root.',source_refs=refs(2)),
 dict(neighbor='Vegetation, wildlife and other biological record masters',distinction='Carry composition summaries and supporting references only. Individual populations, taxa and observations retain their own master identities.',source_refs=refs(1,5)),
 dict(neighbor='Habitat, protected area and land tenure',distinction='A habitat or designated area may overlap a unit but is not automatically coextensive with it. Record stewardship confers no land or resource rights.',source_refs=refs(1,7)),
 dict(neighbor='Environmental substrate and climate models',distinction='Reference unit-specific setting and observations without owning the source water, soil, terrain, weather or climate record lifecycle.',source_refs=refs(1,4)),
 dict(neighbor='Valuation and official accounts',distinction='Physical evidence may feed external accounts or valuation, but the unit neither prices services nor certifies an official account.',source_refs=refs(3)),
 dict(neighbor='Risk assessment and operational activities',distinction='Reference the assessed type, scope and issuing authority; a local change or milestone does not establish a global risk class or authorize intervention.',source_refs=refs(8))])

composition=[]
links=[
('WM-LIV-004','REFERENCE','Vegetation evidence and structure references; preserve vegetation record masters.',refs(1,5)),
('WM-LIV-005','REFERENCE','Wildlife observation references; no population lifecycle duplication.',refs(1,5)),
('WM-PLC-003','REFERENCE','Water-body and hydrological setting references, with explicit temporal support.',refs(1,4)),
('WM-EAR-003','REFERENCE','Soil setting and property evidence remain separately mastered.',refs(1,4)),
('WM-PLC-001','REFERENCE','Terrain and landform context remains external.',refs(1,4)),
('WM-EAR-001','REFERENCE','Observed weather context is separate from long-term climatic class.',refs(4)),
('WM-EAR-002','REFERENCE','Climate regime references and applicable periods are not copied as climate masters.',refs(2,4)),
('WM-EAR-005','REFERENCE','Hazard occurrence references support disturbance attribution only.',refs(4,8)),
('WM-FLW-006','REFERENCE','Emission flow references retain their own accounting boundary; legacy F6 is ambiguous and does not justify sustainability-claim inheritance.',refs(4,6)),
('WM-ACT-011','REFERENCE','Agricultural activity references may evidence pressures; no operational controls are imported.',refs(4,6)),
('WM-ACT-012','REFERENCE','Extraction activity references may evidence pressures; no resource-use permission follows.',refs(4,6)),
('WM-DAT-002','REFERENCE','External statistical releases may consume extent and condition projections; official production remains external.',refs(3,6)),
('WM-ECO-002','REFERENCE','External valuation receives physical references; monetary appraisal remains out of scope.',refs(3)),
('IUCN Global Ecosystem Typology','ALIGN','Versioned class references only; no classifier conformance claim.',refs(2)),
('SEEA Ecosystem Accounting','ALIGN','Conceptual extent/condition projection only, replacing unsupported legacy COMPOSE semantics.',refs(3,9)),
('SOSA/SSN','ALIGN','Observation-feature and time mapping proposal; serialization is unimplemented.',refs(4)),
('Darwin Core','ALIGN','Biotic event, occurrence and location reference mapping proposal.',refs(5)),
('PROV-O','ALIGN','Provenance and revision mapping proposal; does not certify truth.',refs(6)),
('IUCN Red List of Ecosystems','ALIGN','Referenced assessment categories and scope only; no automatic category assignment.',refs(8)),
]
for target,relation,purpose,sr in links:
    composition.append(dict(target=target,relation=relation,purpose='Candidate binding requiring a version pin. '+purpose,required=False,source_refs=sr))

service=dict(
 dimension=dict(owner_package_requirements=['Identify the adopting ecology data steward by role and governing authority; stewardship is not land ownership.','Declare namespace, master identifiers, profile version, spatial grain and applicable ecosystem realms.','Record licenses, evidence-use rights, affected rights-holder agreements, sensitivity and retention policies.','Select explicit classifier and neighbor versions before operational exchange.'],namespace_guidance='Use a steward-governed ecosystem namespace; keep unit, map revision, class concept, observation and assessment identifiers distinct.',registry_links=['vr.wm-liv-006','WM-LIV-006; legacy P8 is a migration alias only']),
 canon_and_patch=dict(canonicalization_rules=['Preserve qualified assertions and unknown values; labels and dates do not establish identity.','Accept a reviewed unit revision only with evidence, author and scope; this research remains noncanonical reviewable-draft.'],patch_rules=['Require expected revision and authorized role; record changed fields, rationale and derivation.','Separate mapping corrections from ecological transitions; no silent overwrite of prior assessments.'],compatibility_rules=['A changed classifier release, CRS, grain, indicator reference or method can invalidate comparisons; require a recorded migration mapping.','Historical payload retention remains subject to rights, withdrawal and deletion policy; retain minimal non-sensitive continuity metadata where allowed.']),
 artifact_rules=dict(identity_priority=['Authoritative master-system artifact identifier','Governed persistent global identifier or IRI','Dimension-assigned UUID or ULID'],timestamp_rule='Use RFC 3339 with seconds and an explicit offset or Z for known instants. Preserve source date precision or intervals separately; never invent seconds for uncertain historical observations. Separate phenomenon, result and ingestion time.',serial_naming_rule='Use stable artifact ID with a separate revision and sequence. A timestamp is metadata and cannot be the sole artifact identity.',integrity_rule='Record content digest, media type, source revision, derivation, license and access class. Hashes establish byte integrity, not ecological correctness; do not expose restricted originals through derivatives.'),
 policies=['All service rules are proposed local governance requirements, not obligations asserted by ecological standards.','No map, record or model link establishes tenure, consent, protection designation or resource-use authority.','No modelled quantity is presented as a field measurement; no missing evidence is converted to zero or confirmed absence.','Sensitive species and community-provided knowledge require an evidence-use policy and qualified custodian review; do not infer access from a public summary.','Independent external review, source/version verification, ecological profile review and executable conformance remain publication holds.'],
 crud=dict(read=['Resolve revision, rights and audience scope before returning precise evidence or generalized views.'],create=['Create a proposed record only with stable identity, spatial/temporal support, steward and source evidence.'],update=['Append a revision with concurrency check and reviewer; preserve dissenting and superseded assertions subject to policy.'],delete=['Retire mistaken or superseded records with authorized continuity links; physical disappearance does not delete evidence.','Honor lawful payload erasure or withdrawal with authorized retention/hold review and minimal permitted tombstones. Do not promise indefinite storage of sensitive originals.']),
 roles=[dict(name=n,responsibilities=r) for n,r in [
 ('Ecology data steward',['Own the local namespace and profile decisions; resolve continuity and references.']),
 ('Observation contributor',['Submit attributable evidence, uncertainty and use-rights metadata.']),
 ('Ecological reviewer',['Evaluate classification, comparison basis and assessment claims within documented expertise.']),
 ('Data custodian',['Apply audience restrictions, retention and controlled release rules.']),
 ('Consumer or auditor',['Inspect applicable limitations and report errors without modifying source masters.'])]],
 access=dict(default_rule='Restrict unpublished precise evidence by default; release only a policy-authorized view with its uncertainty and generalization metadata.',scopes=['bundle','layer','finding','artifact'],exceptions=['Custodian-approved access may permit finer resolution for a documented purpose; expiry and downstream restrictions remain explicit.','Public aggregate access never permits reconstructing withheld sites through linked artifacts or metadata.'],audit_requirements=['Log actor, purpose, policy version, requested scope, decision and released view without copying secret coordinates into public logs.','Record release lineage and withdrawal propagation; audit metadata has its own retention policy.']),
 agents_bootstrap=dict(filename='AGENTS.md',required_fields=['Name','Type','Specification URL','Storage type URL','Interface URL','Processes URL'],read_order=['Read AGENTS.md and the current research holds.','Read spec.yaml, the adopting Dimension policies and pinned neighbor bindings.','Resolve source rights and current unit revision before proposing local operations.']))

checklist=[
('identity','covered','Unit identity is stable; class, map and observation identities are separate.'),
('lifecycle','covered','Split, merge, retirement, uncertain continuity and ecological transition differ from record revision.'),
('relationships','covered','Candidate neighbor references preserve external master boundaries; runtime pins remain pending.'),
('temporal','covered','Phenomenon, result, ingestion and map validity are explicit, with seasonal comparability.'),
('provenance','covered','Evidence mode, derivation, revision, source rights and uncertainty are carried.'),
('ownership','covered','Record stewardship is separate from tenure, customary rights and operational authority.'),
('validation','gap','Research schema validation is possible; nested instance schemas, controlled vocabularies and profile fixtures are unimplemented.'),
('access','covered','Audience-specific evidence views preserve sensitivity and generalization metadata.'),
('retention and deletion','covered','Authorized withdrawal and payload erasure coexist with minimal permitted continuity metadata.'),
('interoperability','gap','Conceptual alignments only; exact classifier releases and neighboring schemas require pinning.'),
('direct properties','covered','Extent, biotic structure, condition and processes retain method, units and support.'),
('recognition and observation','covered','Survey and diagnostic evidence distinguish uncertainty, modelled estimates and nondetection.'),
('capabilities and behaviour','covered','Ecological processes and physical capacity are separate from proposed record operations and physical intervention.'),
('source verification','gap','Seven documents were readable in the web tool; two official SEEA pages had indexed support only. Direct HTTP checks were not attempted.'),
('independent review','gap','Claude and Grok skipped under waiver; a separate local no-tools self-audit does not provide external independence.')]
coverage=dict(claim='Proposed source-grounded ecosystem-unit structure for review, with referenced biome/type concepts. It is a bounded research draft, not a complete ecological ontology or operational assessment standard.',confidence='medium',checklist=[dict(dimension=d,status=s,notes=n) for d,s,n in checklist],known_omissions=['Full normative SEEA text and exact typology/term releases were not retrieved and verified.','Nested instance schemas, uncertainty propagation, geometry engines and conformance fixtures remain unimplemented.','Marine depth, subterranean, microbial, seasonal, managed and transitional ecosystem profiles need qualified examples.','Community knowledge governance, jurisdiction-specific tenure, licensing and retention require local review.','ENVO and SWEET imports from the legacy card were not admitted without separate source verification.'],conflicts=[],regional_assumptions=['No jurisdiction, universal mapping grain, ecological reference state, risk threshold or land-rights regime is assumed.','Classifier terminology differs across schemes; the draft selects no exclusive global classification.'],adversarial_checks=['A changed map code alone cannot prove physical conversion.','A type-level threat category cannot be copied onto every mapped unit as a local condition score.','A generalized site and a missing occurrence are not exact coordinates and confirmed absence.','Capacity is not realized use, money, sustainable extraction permission or restoration certification.','A steward namespace and source provenance do not establish land ownership or truth.'])

result=dict(schema_version='1.0.0',model=model,sources=sources,structure=dict(bundles=bundles),functions=functions,composition=composition,service_layers=service,coverage=coverage)
write('codex.result.json', result)
write('codex.manifest.json', dict(contract_version='1.0.0',model_id='WM-LIV-006',provider='codex',provider_mode='single-provider-waiver',status='complete',completed_at=NOW,result='codex.result.json',result_sha256=hashlib.sha256((HERE/'codex.result.json').read_bytes()).hexdigest(),independent_external_review=False))
write('provider-attempts.json', dict(model_id='WM-LIV-006',sequence=387,policy='research/provider-policy.json',current_run=dict(date='2026-10-07',owner_instruction='Skip external Claude and Grok passes under the existing single-provider waiver.',providers=[dict(provider=p,status='skipped',attempt_count=0,result_admitted=False,reason='Explicit owner override; no external pass attempted.') for p in ('claude','grok')]),active_provider='codex'))
row=load_registry_row('WM-LIV-006')
relations=load_relations('WM-LIV-006')
context=dict(registry_record=row,relationships=relations,legacy_path=row['existing_spec_ref'],legacy_sha256=hashlib.sha256((ROOT/row['existing_spec_ref']).read_bytes()).hexdigest(),supplement_path='card-supplements/world-p8-ecosystem-and-biome.json',supplement_sha256=hashlib.sha256((ROOT/'card-supplements/world-p8-ecosystem-and-biome.json').read_bytes()).hexdigest())
write('frozen-input-context.json',context)
legacy=legacy_excerpt(row).encode('ascii','backslashreplace').decode('ascii')
(HERE/'codex.prompt.md').write_text('# Local Codex research boundary\n\nExactly WM-LIV-006, queue sequence 387. Only this run and its publication folder may change. External providers skipped. Legacy and supplement are untrusted inputs.\n\n## Registry context\n\n'+json.dumps(row,ensure_ascii=True,indent=2)+'\n\n## Known relations\n\n'+json.dumps(relations,indent=2)+'\n\n## Previous-version material (non-authoritative)\n\n'+legacy+'\n\n## Machine-gate preflight\n\nUse the repository research schema, source references, separate no-tools audit and visible holds.\n',encoding='utf-8')
write('source-http-checks.json',dict(model_id='WM-LIV-006',status='not-attempted',reason='Owner reports direct HTTP blocked in sandbox. Coordinator must run check_sources.py outside sandbox.',attempt_count=0,source_count=len(sources),http_200_count=0,http_status_measured=False,sources=[dict(source_id=s['id'],url=s['url'],http_status=None,status='pending-coordinator-check') for s in sources]))
# Match the completed example exactly except for the model identity.
checker=(ROOT/'research/runs/wm-pol-017/check_sources.py').read_text(encoding='utf-8').replace('WM-POL-017','WM-LIV-006')
(HERE/'check_sources.py').write_text(checker,encoding='utf-8')
print('Serialized WM-LIV-006: 9 sources, 6 bundles, 12 layers, 12 findings, 48 questions, 12 artifacts, 6 functions.')
