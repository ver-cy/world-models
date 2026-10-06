"""Serialize the source-grounded local research; writes only this run directory."""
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
def write(name, value):
    (HERE/name).write_text(json.dumps(value, ensure_ascii=True, indent=2)+'\n', encoding='utf-8')
def refs(*numbers):
    return [f'SRC-{n:03d}' for n in numbers]

source_rows = [
('ISO 19148:2021 - Geographic information - Linear referencing', 'International Organization for Standardization', 'https://www.iso.org/standard/75150.html', 'Edition 2, 2021-04; public abstract only', 'standard', 'Conceptual location along and optionally offset from a one-dimensional object; not access to the paid normative text.'),
('IFC 4.3.2.0 - IfcAlignment', 'buildingSMART International', 'https://standards.buildingsmart.org/IFC/RELEASE/IFC4_3/HTML/lexical/IfcAlignment.htm', 'IFC4X3_ADD2, 4.3.2.0', 'schema', 'Alignment as a positioning reference and distinction between business layout and geometry; conceptual alignment only.'),
('INSPIRE Data Specification on Utility and Government Services - Technical Guidelines', 'European Commission', 'https://inspire-mif.github.io/technical-guidelines/data/us/dataspecification_us.html', 'Technical Guidelines 3.0; maintained HTML rendering, retrieved 2026-10-06', 'schema', 'Core pipe and cable spatial objects, validity and utility network references; linked application records stay separate. Guidance is not itself a universal legal mandate.'),
('Best Practices in Geographic Information Systems-based Transportation Asset Management', 'Federal Highway Administration', 'https://www.gis.fhwa.dot.gov/documents/GIS_AssetMgmt.htm', 'Historical report; retrieved 2026-10-06, exact issue date not pinned', 'public-authority', 'Inventory, condition, authoritative source systems and location integration; historical case studies, not a current operational rulebook.'),
('Semantic Sensor Network Ontology', 'World Wide Web Consortium', 'https://www.w3.org/TR/vocab-ssn-2017/', '2017 edition, selected observation terms; not a latest-edition claim', 'ontology', 'Observation, feature of interest, procedure, result and phenomenon time distinguish measured condition from the asset itself.'),
('PROV-O: The PROV Ontology', 'World Wide Web Consortium', 'https://www.w3.org/TR/prov-o/', 'W3C Recommendation 30 April 2013', 'ontology', 'Attribution, derivation, revision and invalidation support evidence links; provenance does not certify truth.'),
('ISO 55000:2024 - Asset management - Vocabulary, overview and principles', 'International Organization for Standardization', 'https://www.iso.org/standard/83053.html', 'Edition 2, 2024-07; public overview only', 'standard', 'Lifecycle, value, risk and accountability principles; not clause-level requirements or certification evidence.')
]
sources = [dict(id=f'SRC-{i:03d}', title=t, organization=o, url=u, version_or_date=v, source_type=k, primary_source=True, authority_tier=1, accessed_at=NOW, relevance=r) for i,(t,o,u,v,k,r) in enumerate(source_rows,1)]

# Questions and candidate fields below are proposed research design, not quotations
# or mandatory provisions attributed to the cited standards.
rows = [
('identity', 'Asset identity', 'identity', 'Persistent physical asset', refs(3,4,7),
 'An owner-governed physical extent retains identity across record updates. Route names, alignment IDs, inventory rows and network links are separate identifiers; replacement can create a successor.',
 [('identity','Which master asset identifier and namespace distinguish this physical asset from route aliases and duplicate records?','master_asset_id; namespace; aliases; duplicate_resolution'),
  ('classification','Which road, rail, pipe, cable or other governed asset class and profile apply?','class_code; vocabulary_version; profile_reference'),
  ('definition','What physical extent and management boundary make this one asset rather than a network or land corridor?','extent_statement; boundary_basis; included_components'),
  ('lifecycle','Under what continuity rule does renewal retain identity or create a successor asset?','continuity_rule; successor_references; decision_evidence')],
 [('asset-key','Asset key','identifier','1',True,'Authoritative namespace-qualified identifier, immutable within the declared continuity policy.'),('class-profile','Class profile','reference','1',True,'Pinned classification vocabulary and adopting profile with boundary statement.')],
 'Asset identity register'),
('identity','Asset identity','accountability','Responsibility and rights references',refs(4,7),
 'Owner, operator, maintainer and data steward are distinct role bindings that may vary by span and effective period. Land rights and permissions are referenced claims, never inferred from an asset map.',
 [('ownership','Which accountable roles apply to each span and during which effective interval?','role; party_reference; span; valid_interval; evidence'),
  ('authority','Which authoritative right or agreement supports the asset presence and access across each affected parcel?','parcel_reference; rights_record; authority; applicability; unknown_reason'),
  ('exception','Where are responsibility boundaries disputed, shared or not yet established?','disputed_span; competing_assertions; escalation_owner'),
  ('access','Which recipient may view precise location, rights evidence and contact details for this asset?','recipient_role; purpose; field_scope; disclosure_policy')],
 [('responsibility-spans','Responsibility spans','collection','0..n',False,'Role and party references qualified by extent, time and supporting evidence.'),('rights-links','Rights links','collection','0..n',False,'External parcel and rights masters plus applicability and unresolved claims; no local grant of rights.')],
 'Responsibility and rights index'),
('location','Location and segmentation','referencing','Versioned linear location',refs(1,2,4),
 'A linear position is interpreted only against its route or alignment version, method, origin, direction and units. Repeated measures, discontinuities and branching require explicit disambiguation; geometry is not an identifier.',
 [('spatial','Which versioned reference object, origin, direction and measurement method locate this asset?','reference_id; reference_version; origin; direction; method; units'),
  ('measurement','What start, end and offset values delimit the span under that referencing method?','start_measure; end_measure; offset; offset_convention; tolerance'),
  ('exception','How are repeated measures, station equations, reversals and branches distinguished?','referent; branch_id; equation_set; ambiguity_state'),
  ('validation','What evidence makes a coordinate conversion reproducible or requires it to be refused?','calibration_version; CRS; transform; validity; residual; refusal_reason')],
 [('linear-location','Linear location','object','0..n',False,'Route and version, method, referent, measures and units, direction and offsets; unknown values are explicit.'),('conversion-evidence','Conversion evidence','reference','0..n',False,'Pinned transformation and calibration evidence; no unconditional automatic conversion.')],
 'Linear location and calibration record'),
('location','Location and segmentation','segmentation','Segmentation and change lineage',refs(1,3,4,6),
 'Physical components, management sections and observation spans may use different segmentations. Overlap checks are scoped to a declared partition and time, not applied indiscriminately to all records.',
 [('composition','Which versioned segmentation partitions the asset for the declared management purpose?','segmentation_id; version; purpose; segment_ids; parent_asset'),
  ('constraint','Where are gaps or overlaps permitted, unknown or prohibited by that partition rule?','partition_rule; interval_convention; tolerance; exception_spans'),
  ('temporal','When did a split, merge or re-referencing take effect and when was it recorded?','effective_time; recorded_time; predecessors; successors; mapping'),
  ('provenance','Which lineage preserves historical observations when segment boundaries or measures change?','old_span; new_span; mapping_method; ambiguous_remainder; evidence')],
 [('segment-membership','Segment membership','collection','0..n',False,'Versioned segment IDs and extents with purpose and valid period.'),('segment-lineage','Segment lineage','collection','0..n',False,'Many-to-many predecessor and successor span mappings; unresolved mappings are not silently reassigned.')],
 'Segmentation revision ledger'),
('physical','Physical form and context','geometry','Surveyed geometry and recognition',refs(2,3,5),
 'Design, as-built and observed geometry are separate representations. Survey uncertainty and field recognition cues do not prove identity or the absence of buried assets.',
 [('spatial','Which geometry represents design, as-built or surveyed location in which coordinate and vertical reference systems?','geometry_role; geometry_reference; horizontal_CRS; vertical_datum; epoch'),
  ('measurement','What uncertainty, survey method and observation conditions qualify the position and burial or clearance measurement?','uncertainty; units; procedure; observation_time; conditions'),
  ('evidence','Which markers, records or observations corroborate recognition of the asset in the field?','marker_reference; observation_reference; confidence; conflicting_evidence'),
  ('quality','Where do representations disagree or leave the physical location unknown?','discrepancy_extent; competing_geometries; quality_state; review_action')],
 [('geometry-claims','Geometry claims','collection','0..n',False,'Versioned geometry references with representation role, CRS, datum and observation provenance.'),('recognition-evidence','Recognition evidence','collection','0..n',False,'Field cue and survey references with uncertainty; absence of a marker is not absence of an asset.')],
 'Geometry and recognition dossier'),
('physical','Physical form and context','properties','Material and dimensional properties',refs(2,3,5),
 'Direct properties vary by span and class. Material, width, diameter, gauge, cover, gradient or section composition are qualified measurements or design assertions; irrelevant properties are not forced onto every class.',
 [('classification','Which physical property set is applicable to the selected asset class and which fields are inapplicable?','property_profile; applicable_fields; inapplicable_reason'),
  ('measurement','What values and units describe the material and dimensions at the stated spans?','property_code; value; unit; span; tolerance; method'),
  ('provenance','Which values are designed, installed, measured or inferred and what supports them?','assertion_type; source_revision; observer; observation_time; confidence'),
  ('validation','Which incompatible units, missing tolerances or conflicting property claims prevent using a value?','unit_check; tolerance_status; conflict_set; use_restriction')],
 [('physical-properties','Physical properties','collection','0..n',False,'Typed property assertions with span, units, tolerance, method, conditions, time and provenance.'),('material-component-links','Material and component links','collection','0..n',False,'Class-specific material or component references; detailed component masters stay external.')],
 'Span property schedule'),
('interfaces','Interfaces and operating envelope','network','Network and neighboring assets',refs(2,3,4),
 'Asset membership and interface references connect to externally mastered topology. A geometric crossing is not evidence of physical connection; a graph link is not automatically the same thing as an asset segment.',
 [('relationship','Which versioned infrastructure network and topology elements reference this asset?','network_reference; topology_version; link_mapping; mapping_cardinality'),
  ('composition','Which point facilities, joints, structures or parallel assets have separate identities at its interfaces?','related_asset_id; interface_id; role; span'),
  ('constraint','Which connection, separation or crossing assertion is evidenced at each interface?','interface_type; evidence; directionality; uncertainty'),
  ('interoperability','How are one-to-many mappings between network links and management segments represented without copying graph authority?','mapping_table; version_pins; loss_report; graph_master')],
 [('network-bindings','Network bindings','collection','0..n',False,'Network and graph element references with versioned many-to-many asset mappings.'),('interface-claims','Interface claims','collection','0..n',False,'Evidence-qualified connections, crossings and adjacent assets; no network traversal implementation.')],
 'Interface and network binding map'),
('interfaces','Interfaces and operating envelope','capability','Capability, restrictions and hazards',refs(3,4,7),
 'Intended service and declared design capability differ from observed behavior, present availability and authorized operating limits. Hazard and failure information stays at policy and evidence level; this model does not control equipment.',
 [('definition','What transport, conveyance or communication service is the asset intended to support?','service_role; class_profile; service_master_reference'),
  ('constraint','Which evidenced design limits and authorized operating restrictions apply to which spans and periods?','limit_type; value; unit; design_or_operational; authority; valid_interval'),
  ('state','What observed behavior or availability report differs from the declared capability?','observation_reference; availability_state; discrepancy; assessed_at'),
  ('requirement','Which hazard categories, failure modes and escalation policies govern use of incomplete or adverse evidence?','hazard_category; failure_mode; policy_reference; escalation_role; uncertainty')],
 [('capability-claims','Capability claims','collection','0..n',False,'Profile-scoped declared capacity and limits; no universal engineering threshold.'),('restriction-evidence','Restriction evidence','collection','0..n',False,'External operational decision and hazard-policy references with extent and expiry.')],
 'Capability and restriction register'),
('condition','Condition and intervention evidence','observations','Inspection and condition evidence',refs(4,5,6),
 'Condition is an assessment under a named scheme over a sampled extent and time. Missing or stale inspection evidence is unknown, not a healthy rating; an aggregate must disclose uninspected portions.',
 [('evidence','Which inspection or observation assessed which property and exact asset span?','inspection_reference; feature_of_interest; observed_property; sampled_span'),
  ('measurement','What result, rating scheme, procedure and uncertainty qualify the assessment?','result; unit_or_code; scheme_version; procedure; uncertainty'),
  ('temporal','When did the observed condition apply, when was its result issued and when was it ingested?','phenomenon_time; result_time; ingestion_time; freshness_policy'),
  ('quality','Which inaccessible or uninspected portions and conflicting ratings limit a condition summary?','coverage_mask; unknown_spans; conflict_set; aggregation_rule; denominator')],
 [('condition-claims','Condition claims','collection','0..n',False,'Observation references, rating scheme and sampled extent, with separate phenomenon and result times.'),('coverage-quality','Coverage quality','object','0..1',False,'Coverage masks, unknowns, freshness and aggregation caveats.')],
 'Condition evidence index'),
('condition','Condition and intervention evidence','interventions','Defects and work references',refs(4,5,6),
 'Defect assertions preserve their observed location and severity scheme. Work orders, permits and engineering acceptance remain external records; a completed work order alone cannot close a defect or establish safety.',
 [('state','Which defect assertions remain open, disputed, superseded or supported as resolved?','defect_reference; span; severity_scheme; assertion_status; evidence'),
  ('process','Which inspection, repair or renewal work record addresses the affected extent?','work_record_reference; affected_span; proposed_action; responsible_role'),
  ('authority','Which qualified acceptance evidence supports a resolution or release from restriction?','acceptance_reference; authority; assessed_scope; effective_time'),
  ('exception','What happens when reported work completion conflicts with subsequent observations?','contrary_observation; conflict_owner; retained_restriction; next_review')],
 [('defect-links','Defect links','collection','0..n',False,'Defect master references with located assertions and scheme-scoped severity.'),('work-acceptance-links','Work and acceptance links','collection','0..n',False,'External work, permit and acceptance references; local linking has no physical or operational effect.')],
 'Defect and intervention evidence register'),
('continuity','Lifecycle and information continuity','lifecycle','Status and retirement history',refs(3,6,7),
 'Proposed, installed, in-service, restricted, out-of-service, abandoned and removed are profile states, not interchangeable facts. Local record status is distinct from physical existence and operational authority.',
 [('lifecycle','Which evidenced lifecycle state applies to each span under the chosen state vocabulary?','state_code; vocabulary_version; span; evidence'),
  ('event','Which commissioning, renewal, transfer or retirement event supports the state transition?','event_reference; prior_state; new_state; authority; valid_time'),
  ('constraint','How is a planned or recorded change kept distinct from confirmed physical change and operating permission?','claim_stage; confirmation_evidence; external_authorization; unresolved_condition'),
  ('retention','Which residual location evidence and references must remain after retirement under the adopted retention policy?','retention_basis; disposition_due; residual_hazard_reference; tombstone; access_scope')],
 [('lifecycle-claims','Lifecycle claims','collection','0..n',False,'Versioned state assertions over spans with event evidence and effective periods.'),('retirement-links','Retirement links','collection','0..n',False,'Retirement, removal and successor references with retention and residual uncertainty.')],
 'Lifecycle evidence timeline'),
('continuity','Lifecycle and information continuity','exchange','Exchange and evidence lineage',refs(2,3,5,6),
 'Exchange projections retain subject and record identity separately. Conceptual mappings to external schemas do not constitute conformance; precision loss, withheld fields and unresolved links must remain visible.',
 [('interoperability','Which versioned target schema and mapping profile project the asset without equating it to an alignment or graph edge?','target_schema; version; profile; mapping; semantic_loss'),
  ('provenance','Which source revisions, transformations and responsible roles generated this record?','source_ids; source_revisions; derivation_activity; attribution; digest'),
  ('security','Which sensitive geometry or operational details are suppressed for the intended recipient and purpose?','recipient_scope; withheld_fields; generalization_method; policy'),
  ('validation','What unresolved references, stale pins or failed acceptance fixtures block an exchange?','reference_report; pin_status; fixture_result; refusal_reason')],
 [('exchange-bindings','Exchange bindings','collection','0..n',False,'Explicit schema versions, mappings and information loss; implementation remains a hold.'),('evidence-lineage','Evidence lineage','collection','0..n',False,'Derivation and attribution references with revision pins and integrity digests; not a truth guarantee.')],
 'Exchange and provenance manifest')
]

bundles = []
for bundle_key,bundle_name,key,name,srefs,description,qs,fields,artifact_name in rows:
    if not bundles or bundles[-1]['id'] != 'bundle-'+bundle_key:
        bundles.append(dict(id='bundle-'+bundle_key,name=bundle_name,description='Asset-specific '+bundle_name.lower()+' with explicit evidence and external master boundaries.',rationale='Groups independently answerable concerns needed to interpret a managed physical extent; proposed structure grounded in the cited conceptual evidence.',source_refs=[],layers=[]))
    bundle = bundles[-1]
    bundle['source_refs'] = sorted(set(bundle['source_refs']+srefs))
    questions = [dict(id=f'q-{key}-{i}',kind=kind,text=text,answer_data=answer.split('; ')) for i,(kind,text,answer) in enumerate(qs,1)]
    elements = [dict(id='data-'+fid,name=fn,description=desc,value_kind=kind,cardinality=card,required=required,source_refs=srefs) for fid,fn,kind,card,required,desc in fields]
    artifact = dict(id='artifact-'+key,name=artifact_name,description='Versioned evidence projection for '+name.lower()+'. Preserve source and master references, unknowns, recipient scope and revision history.',media_or_form=['Logical record set','Human-readable evidence view'],serial=True,identity_strategy='Authoritative master-system artifact ID first; governed IRI second; Dimension UUID third. Asset ID and artifact ID remain distinct; immutable revision and content digest identify a rendition, never the physical asset. Dates are attributes only.',source_refs=srefs)
    finding = dict(id='finding-'+key,name=name,description=description,source_refs=srefs,questions=questions,data_elements=elements,artifacts=[artifact],inline_only_rationale=None)
    bundle['layers'].append(dict(id='layer-'+key,name=name,description=description,source_refs=srefs,findings=[finding]))

function_rows = [
('resolve-identity','Resolve asset identity','Resolve an asset key and class against declared masters without merging ambiguous records.',['asset key','namespace','candidate aliases'],['resolved master reference or ambiguity report'],['Read permission and declared master binding'],['Read-only identity resolution; no asset creation'],refs(3,4,6)),
('check-locations','Check location and segmentation','Assess a proposed reference or partition revision using a supplied rule and calibration.',['reference revision','segment intervals','partition rules','calibration evidence'],['location and interval diagnostics or refused conversion'],['Pinned method, units, direction, branch and time; coordinate transformations require a validated binding'],['Local diagnostics only; no geometry correction or network edit'],refs(1,2,4)),
('propose-resegmentation','Propose segment lineage','Prepare a versioned local mapping for splits, merges or re-referencing.',['current segment revision','proposed spans','lineage evidence'],['reviewable change set and unmapped observation spans'],['Authorized steward; expected revision matches; mapping ambiguity retained'],['Creates proposed local revision only; no automatic reassignment or external write'],refs(3,4,6)),
('link-condition','Link condition evidence','Attach an existing observation reference to the correct asset and historical extent.',['observation reference','span revision','scheme and time metadata'],['local evidence link or mismatch report'],['Evidence permission; resolvable identity; compatible units and observation extent'],['Adds a local evidence assertion; does not certify condition or clear a restriction'],refs(4,5,6)),
('record-status-evidence','Record status evidence','Record an externally authorized lifecycle or restriction decision as a local assertion.',['decision reference','affected span','effective interval','expected revision'],['new assertion revision or authority conflict'],['Authorized role; validated decision scope; concurrency check; conflicting claims preserved'],['Updates local claims only; does not commission, close, isolate, excavate or operate physical infrastructure'],refs(3,6,7)),
('prepare-exchange','Prepare scoped exchange','Project a recipient-authorized view under a supplied mapping profile.',['record revision','mapping version','recipient purpose and scope'],['scoped export and loss report or refusal'],['Read/export authority; target schema and reference pins known; sensitivity policy applied'],['Creates a local artifact only; no external transmission, compliance certification or automated field work'],refs(2,3,6))
]
functions = [dict(id='function-'+key,name=name,description='Proposed, unimplemented local function. '+desc,inputs=inputs,outputs=outputs,preconditions=pre,effects=effects,source_refs=sr) for key,name,desc,inputs,outputs,pre,effects,sr in function_rows]

model = dict(registry_id='vr.wm-blt-009',model_id='WM-BLT-009',name='Linear Infrastructure Asset',entry_kind='entity',
 purpose='Describe one persistent linear physical asset and its managed spans, location, properties, condition and lifecycle evidence while preserving external master authority.',
 scope_statement='A road, railway, pipeline, cable or comparable owner-governed physical asset represented by versioned spans. The asset is neither its reference alignment nor the whole network. Segments may be records or referenced child assets according to an explicit continuity policy.',
 in_scope=['Stable asset identity and classification','Versioned segmentation, referencing and evidence-qualified geometry','Span-specific physical properties, responsibility, capability and condition claims','External work, rights, topology and lifecycle decision references'],
 out_of_scope=['Network-wide graph ownership, routing and flow simulation','Engineering design verification, safety certification and live equipment control','Land-title adjudication, granting rights or permits and work execution','Standalone point facilities and construction project lifecycle','Universal road, rail, pipeline or cable technical profiles'],
 boundary_notes=[dict(neighbor=n,distinction=d,source_refs=sr) for n,d,sr in [
 ('WM-BLT-003 Infrastructure Network','Registry parent is a broader network context, not evidence that an individual asset owns the network. Use references, not inheritance or mandatory containment.',refs(3,4)),
 ('WM-BLT-010 Utility Network Topology','Graph nodes, edges and connectivity are mastered separately. This asset carries versioned mappings and interface claims only.',refs(3)),
 ('WM-BLT-004 Utility Service Point','A point service interface may reference this asset but has its own identity and lifecycle.',refs(3)),
 ('WM-BLT-001 Building / Structure and WM-BLT-006 Facility','Bridges, tunnels and point facilities can intersect or support the asset without losing separate master identity.',refs(2,3)),
 ('WM-BLT-007 Construction Work','Work plans and execution stay external; the asset carries affected-extent and acceptance evidence links.',refs(4,6)),
 ('Alignment, land parcel and observation records','Positioning geometry, rights and observations are related information objects, not interchangeable physical asset identities.',refs(1,2,5))]])
composition=[dict(target=t,relation=rel,purpose=p,required=False,source_refs=sr) for t,rel,p,sr in [
 ('WM-BLT-003','REFERENCE','Candidate network context corresponding to the registry parent; versioned membership only, no network lifecycle.',refs(3,4)),
 ('WM-BLT-010','REFERENCE','Candidate utility graph binding where applicable; preserve separate topology authority and cardinality.',refs(3)),
 ('WM-BLT-004','REFERENCE','Optional service-point interface references; separate point master.',refs(3)),
 ('WM-BLT-001','REFERENCE','Optional supporting or intersected structure references; no copied structure specification.',refs(2)),
 ('WM-BLT-007','REFERENCE','Optional construction and renewal work evidence; execution stays with work master.',refs(4,6)),
 ('ISO 19148:2021','ALIGN','Conceptual linear location alignment; complete normative mapping and conformance unverified.',refs(1)),
 ('IFC 4.3.2.0 IfcAlignment','ALIGN','Positioning representation alignment only; the physical asset is not equated to IfcAlignment.',refs(2)),
 ('INSPIRE Utility Networks Technical Guidelines 3.0','ALIGN','Utility spatial-object projection where applicable; no universal legal or telecom applicability claim.',refs(3)),
 ('SSN/SOSA 2017 and PROV-O 2013','ALIGN','Conceptual observation and evidence lineage links, not implemented RDF conformance.',refs(5,6))]]

service=dict(
 dimension=dict(owner_package_requirements=['Role-based asset steward and authoritative asset register binding','Sector and jurisdiction profile, segmentation continuity policy and reference-system stewardship','Permission, sensitivity, retention and evidence-review policy with accountable roles'],namespace_guidance='Use an adopting Dimension namespace for local IDs. Asset, route, graph, observation and artifact namespaces stay distinct. Master IDs take priority over labels or dates.',registry_links=['vr.wm-blt-009','WM-BLT-003 candidate network context','WM-BLT-010 candidate topology binding']),
 canon_and_patch=dict(canonicalization_rules=['Retain the master identifier and immutable revision pins; preserve asserted, measured, inferred and unknown states.','Normalize units only through explicit, loss-reported conversions; never silently rebase historical measures.'],patch_rules=['Require authorized role, expected revision, reason, affected span and source evidence.','Keep prior claims and contradictory evidence; propose schema extensions rather than expanding the subject boundary.'],compatibility_rules=['Changing referencing origin, segmentation semantics, class vocabulary or state meaning requires a versioned migration and loss report.','Optional candidate fields are research design, not an executable instance schema.']),
 artifact_rules=dict(identity_priority=['Authoritative master-system identifier','Governed global identifier or IRI','Dimension-assigned UUID or ULID'],timestamp_rule='Use RFC 3339 timestamps with seconds and explicit offset or Z. Keep event/effective time, phenomenon time, result time and ingestion time distinct. Preserve date-only source precision without fabricating a timestamp.',serial_naming_rule='Use asset key, artifact kind, stable artifact ID and revision in serial names; timestamps are descriptive attributes, never identity.',integrity_rule='Retain source revision and content digest for each rendition; a digest establishes byte integrity, not location accuracy, legal rights or safety.'),
 policies=['These service rules are proposed local governance, not normative requirements asserted from external sources.','Exact critical-asset geometry and operational restrictions require need-to-know access; public views may generalize location with disclosure of precision loss.','No automated operation, closure, isolation, excavation authorization or safety clearance is in scope. Escalate missing or conflicting evidence to qualified roles.','Rights, jurisdiction, technical limits, inspection intervals and retention schedules require adopting-profile authority.'],
 crud=dict(read=['Resolve subject identity, reference versions, recipient scope and observation freshness; disclose unknown or withheld values.'],create=['Create local records only with an authoritative key or explicitly provisional namespace, stated class, evidence and authorized steward.'],update=['Check expected revision and authority; append a scoped claim and lineage rather than overwriting historical spans.'],delete=['Retire local records with policy-authorized retention, legal holds and minimal tombstones; do not infer physical removal or safe ground from deletion.','The adopting Dimension owns disposal execution; referenced evidence, rights and work masters retain their own retention policy. Restrict history and erase payloads when lawfully required rather than retaining personal data indefinitely.']),
 roles=[dict(name=n,responsibilities=r) for n,r in [
 ('Asset steward',['Resolve identity and continuity decisions; maintain scoped role bindings.']),('Reference-system custodian',['Approve calibration and segmentation versions; review ambiguous mappings.']),('Qualified condition reviewer',['Assess inspection coverage and conflicting evidence; route safety decisions externally.']),('Evidence and access custodian',['Apply sensitivity and retention policy; preserve lineage and authorized disclosure.']),('Local model agent',['Perform only authorized local read, validation and proposed changes; refuse unresolved authority or stale pins.'])]],
 access=dict(default_rule='Deny disclosure until recipient purpose and least-privilege scope are established; precise geometry and contact details are restricted by default.',scopes=['bundle','layer','finding','artifact'],exceptions=['Emergency access requires the applicable external policy and recorded authority; it does not arise from agent inference.','Approved public views may omit or generalize restricted values and must label that limitation.'],audit_requirements=['Record actor role, purpose, asset/revision, scope, evidence and time for local changes and exports.','Keep access decisions and external audit-record references without owning a separate audit engine.']),
 agents_bootstrap=dict(filename='AGENTS.md',required_fields=['Name','Type','Specification URL','Storage type URL','Interface URL','Processes URL'],read_order=['Nearest adopting Dimension policy and AGENTS.md','This package AGENTS.md and spec.yaml','Pinned master references and artifact permissions','Finding questions, evidence and applicable holds']))

checklist = [
 ('identity','covered','Asset, route, topology and record identities are distinct.'),('lifecycle','covered','Span-level states and externally evidenced transitions; continuity policy explicit.'),('relationships','covered','Optional network, topology, service-point, structure and work references preserve masters.'),('temporal','covered','Effective, observation, result and ingestion times remain distinct.'),('provenance','covered','Revision, derivation and attribution do not certify truth.'),('ownership','covered','Owner, operator, maintainer and steward roles are scoped by span and period.'),('validation','gap','Research schema is validated; instance schemas, acceptance fixtures and technical conformance are not implemented.'),('access','covered','Recipient purpose, precise-location restrictions and generalized views are explicit.'),('retention and deletion','covered','Policy-qualified retirement, holds, tombstones and lawful payload disposal.'),('interoperability','gap','Conceptual standards links only; executable mappings and pinned neighbor packages remain unverified.'),('direct properties','covered','Class-specific values include units, tolerances, methods, conditions, time and provenance.'),('recognition','covered','Survey and marker evidence preserve uncertainty and contradictions.'),('capabilities and actions','covered','Capability, behavior, current state, external permission and proposed local operations are separated.'),('sector coverage','gap','Detailed engineering and safety profiles for roads, rails, pipelines and cables require qualified review.')]
coverage=dict(claim='Source-grounded proposed research structure for one linear physical asset. Public primary evidence supports selected concepts; this local Codex-only result is a reviewable draft with source, profile and executable-conformance holds, not a certified engineering model.',confidence='medium',checklist=[dict(dimension=d,status=s,notes=n) for d,s,n in checklist],known_omissions=['Independent external provider review is absent.','Direct source HTTP checks are unattempted under the owner-reported sandbox restriction; statuses and body hashes are unmeasured.','ISO normative full texts, current versions of all sources and historical report issue date remain unverified.','Nested instance schemas, coordinate transformations, topology mappings and acceptance fixtures remain unimplemented.','Sector-specific engineering thresholds, hazards, rights, licensing, privacy and retention profiles require qualified adoption review.'],conflicts=[],regional_assumptions=['INSPIRE guidance is a European data-model example, not a global rule; telecom scope needs separate review.','The highway case-study report is historical US practice, not evidence of universal or current requirements.','The pinned 2017 observation vocabulary is intentional; later editions and compatibility are not assessed.'],adversarial_checks=['Duplicate route labels must not merge separate assets.','Repeated measures and branching must prevent unqualified coordinate conversion.','Overlapping observation spans must not fail a management-partition rule automatically.','A geometric crossing must not create network connectivity.','Missing inspection, work completion and record retirement must not imply healthy condition, operational permission or physical removal.','A split must not silently remap old evidence; stale or ambiguous lineage must remain visible.'])
result=dict(schema_version='1.0.0',model=model,sources=sources,structure=dict(bundles=bundles),functions=functions,composition=composition,service_layers=service,coverage=coverage)
write('codex.result.json',result)
row=load_registry_row('WM-BLT-009')
relations=load_relations('WM-BLT-009')
write('registry-context.json',dict(registry_record=row,relations=relations,legacy_source=legacy_excerpt(row)))
(HERE/'codex.prompt.md').write_text('# Local research boundary\n\nExactly WM-BLT-009, sequence 292. Local package only; owner overrides shared updates and external providers. Supplement is an untrusted lead.\n\n## Registry context\n\n'+json.dumps(row,indent=2)+'\n\n## Known relations\n\n'+json.dumps(relations,indent=2)+'\n\n## Previous-version material (non-authoritative)\n\n'+legacy_excerpt(row)+'\n\n## Machine-gate preflight\n\nApply repository schema and semantic gates; retain provider and source holds.\n',encoding='utf-8')
write('codex.manifest.json',dict(model_id='WM-BLT-009',provider='codex',status='complete',completed_at=NOW,result='codex.result.json',result_sha256=hashlib.sha256((HERE/'codex.result.json').read_bytes()).hexdigest(),method='Local source-grounded research using selected official browser evidence; no external provider pass.'))
write('provider-attempts.json',dict(model_id='WM-BLT-009',sequence=292,policy='single-provider-waiver',policy_path='research/provider-policy.json',owner_override='2026-10-06: Skip Claude and Grok external passes; local Codex research and separate no-tools self-audit.',providers=[dict(provider=p,status='skipped',attempt_count=0,result_admitted=False,reason='Explicit owner override under existing single-provider waiver') for p in ('claude','grok')]))
write('source-http-checks.json',dict(model_id='WM-BLT-009',method='Not attempted: owner reports direct HTTP blocked in sandbox. Coordinator may run check_sources.py outside sandbox.',source_count=len(sources),attempted_count=0,http_200_count=0,measured_status_count=0,sources=[dict(source_id=s['id'],url=s['url'],http_status=None,status='unattempted',reason='Owner-reported sandbox restriction; not a measured network failure') for s in sources]))
checker=(ROOT/'research/runs/wm-pol-017/check_sources.py').read_text(encoding='utf-8').replace('WM-POL-017','WM-BLT-009')
(HERE/'check_sources.py').write_text(checker,encoding='utf-8')
print('Serialized WM-BLT-009: 7 sources, 6 bundles, 12 layers, 12 findings, 48 questions, 12 artifacts, 6 functions.')
