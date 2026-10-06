"""Serialize the locally researched Civil Works draft; writes only this run."""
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

source_rows = [
    ('IFC 4.3.2.0 - IfcFacility', 'buildingSMART International', 'https://standards.buildingsmart.org/IFC/RELEASE/IFC4_3/HTML/lexical/IfcFacility.htm', '4.3.2.0 IFC4X3_ADD2', 'schema', 'Section 5.4.3.25: facility types, identity and decomposition. Supports conceptual alignment, not a mandatory mapping or legal ownership assertion.'),
    ('InfraGML 1.0 Part 2 - Facilities and Projects', 'Open Geospatial Consortium', 'https://docs.ogc.org/is/16-102r2/16-102r2.html', '16-102r2, 1.0, 2017-08-16', 'standard', 'Sections 1, 7.1-7.3 distinguish enduring facilities and parts from improvement projects; geometry and linear referencing dependencies require explicit exchange profiles.'),
    ('IFC 4.3.2.0 - IfcEarthworksElement', 'buildingSMART International', 'https://standards.buildingsmart.org/IFC/RELEASE/IFC4_3/HTML/lexical/IfcEarthworksElement.htm', '4.3.2.0 IFC4X3_ADD2', 'schema', 'Section 6.6.3.5 recognizes engineered ground elements, including fill and reinforced soil; civil assets need not be building envelopes.'),
    ('Green Infrastructure Installation, Operation, and Maintenance', 'United States Environmental Protection Agency', 'https://www.epa.gov/green-infrastructure/green-infrastructure-installation-operation-and-maintenance', 'Undated living guidance, browser reviewed 2026-10-06', 'public-authority', 'Installation and maintenance sections support inspection, responsibility and maintenance-record questions for engineered stormwater assets; local codes govern actual obligations.'),
    ('Semantic Sensor Network Ontology', 'World Wide Web Consortium', 'https://www.w3.org/TR/2017/REC-vocab-ssn-20171019/', 'Recommendation 2017-10-19', 'ontology', 'SOSA observation, feature of interest, procedure, result, phenomenon time and result time support qualified asset observations; no safety certification follows from these terms.'),
    ('PROV-O: The PROV Ontology', 'World Wide Web Consortium', 'https://www.w3.org/TR/2013/REC-prov-o-20130430/', 'Recommendation 2013-04-30', 'ontology', 'Starting-point and expanded terms support attribution, activity, derivation and revision links. Provenance is distinct from truth, title, access permission and engineering acceptance.'),
    ('LandInfra / InfraGML standards overview', 'Open Geospatial Consortium', 'https://www.ogc.org/standards/infragml/', 'Living catalogue, LandInfra 1.0 and InfraGML 1.0 listings, reviewed 2026-10-06', 'first-party-doc', 'Overview distinguishes facilities, land, survey, alignment and division of land. Initial LandInfra release excludes wet infrastructure coverage; water-related mappings remain a gap.'),
]
sources = [dict(id=f'SRC-{i:03d}', title=t, organization=o, url=u, version_or_date=v, source_type=k, primary_source=True, authority_tier=1, accessed_at=NOW, relevance=r) for i,(t,o,u,v,k,r) in enumerate(source_rows,1)]

model = {
 'registry_id':'vr.wm-blt-005','model_id':'WM-BLT-005','name':'Civil Works','entry_kind':'entity',
 'purpose':'Describe one enduring civil infrastructure work as an identifiable physical asset, with its extent, engineered fabric, intended function, observed condition and evidence-backed history.',
 'scope_statement':'One civil infrastructure asset or explicitly bounded work, including engineered ground and site works. A proposed asset can be recorded before it exists; existence, completion, acceptance and service state are separate assertions. The root persists across record revisions and interventions. Multiple parts do not turn the root into a project portfolio. This proposed Vercy boundary is narrower than the legacy U1 building-and-structure umbrella.',
 'in_scope':[
  'Stable work identity, classification, responsibility references and correspondence to external asset records.',
  'Asset extent, referenced survey or alignment, constituent parts and qualified physical properties.',
  'Intended service capability and constraints, inspection evidence, maintenance needs and referenced interventions.',
  'Evidence-backed lifecycle assertions, source lineage, exchange profiles and governed disclosure of this asset record.'
 ],
 'out_of_scope':[
  'Construction project scheduling, procurement, payment, contractor management or execution of works.',
  'Generic building envelopes and structural calculations, operational facility management, site administration, network topology and route linear-referencing masters.',
  'Land title, cadastral boundary adjudication, permit issuance, engineering certification, emergency command or physical actuation.',
  'Detailed geotechnical, hydraulic, pavement, bridge, dam or tunnel design rules and autonomous safety decisions.'
 ],
 'boundary_notes':[
  {'neighbor':'WM-BLT-001 Building / Structure','distinction':'Generic structural fabric stays in the structural asset master. A bridge or retaining structure may have one master identity with two governed views, or a referenced component identity within a larger civil asset. Do not create duplicate real-world assets merely to populate both cards.', 'source_refs':refs(1,2)},
  {'neighbor':'WM-BLT-007 Construction Work','distinction':'Projects create, modify or remove an asset. This record carries intervention and acceptance references but never owns work-package execution, contractual completion or certification.', 'source_refs':refs(2)},
  {'neighbor':'WM-BLT-006 Facility and WM-BLT-008 Site / Campus','distinction':'Functional operations and site aggregation remain external. An IFC facility class is an exchange concept and is not proof that these Vercy boundaries are identical.', 'source_refs':refs(1,2)},
  {'neighbor':'WM-BLT-003 Infrastructure Network, WM-BLT-009 Linear Infrastructure Asset and WM-BLT-010 Utility Network Topology','distinction':'Keep network membership, carried services and alignment references. Connectivity, routing, chainage calibration and topology state have external masters; a culvert or embankment is not automatically a network edge.', 'source_refs':refs(2,7)},
  {'neighbor':'Land, ownership, survey and environmental records','distinction':'Record spatial association and responsible-party authority references, not title or an inferred right to alter land. Natural terrain is context unless an engineered intervention is evidenced; adjacent receptors and permit restrictions remain external evidence.', 'source_refs':refs(3,4,7)}
 ]
}

# These are proposed research questions and record designs, not requirements
# asserted by the cited standards. Each answer group has explicit candidate fields.
rows = [
 ('identity','Work identity and class', 'A proposed identity crosswalk distinguishes the physical work, its record revisions and any project that changes it.', refs(1,2), [
  ('identity','Which master identifier denotes this civil work and which aliases refer to the same asset?', 'Master system, master identifier, local stable identifier, alias issuer, match evidence and unresolved duplicates'),
  ('classification','Which civil asset class and inclusion boundary apply to this occurrence?', 'Class code, scheme and version, physical scope statement, inclusion and exclusion criteria'),
  ('exception','How is a proposed, abandoned or partly built work distinguished from an existing accepted asset?', 'Existence assertion, lifecycle state, affected extent, evidence reference and uncertainty')], 'Asset identity crosswalk'),
 ('responsibility','Responsibility and authority', 'A proposed responsibility record separates title, maintenance duty, operation and data stewardship; holding a record grants no power to change the asset.', refs(4,6), [
  ('ownership','Which parties hold title, operation, maintenance and record stewardship responsibilities for this work?', 'Role, party reference, governed extent, effective interval and unknown or disputed responsibility'),
  ('authority','What evidence authorizes a party to approve a civil asset record change?', 'Authority reference, delegated scope, expiry, approving role and approval evidence'),
  ('temporal','When do responsibility transfers take effect and what obligations remain unresolved?', 'Transfer reference, effective time, recorded time, predecessor and successor roles, unresolved obligations')], 'Responsibility assignment record'),
 ('extent','Spatial extent and recognition', 'A proposed spatial envelope records what a survey or model represents, retaining coordinate and accuracy context. Geometry helps recognize the work but is not its identity.', refs(2,5,7), [
  ('spatial','What horizontal and vertical extent identifies the surveyed civil asset?', 'Geometry reference, coordinate reference system, vertical datum, axis order, units and covered extent'),
  ('measurement','Which survey method and accuracy qualify the location or dimensions?', 'Survey reference, method, observation time, tolerance or uncertainty, occlusion and coverage limits'),
  ('quality','How are design geometry, surveyed as-built geometry and later observations distinguished?', 'Representation purpose, revision, valid time, surveyed extent, discrepancy and reconciliation state')], 'Spatial representation manifest'),
 ('interfaces','Context and external interfaces', 'A proposed interface register locates the work among surrounding land, structures, services and receptors without copying their master records.', refs(2,4,7), [
  ('relationship','Which parcels, structures, networks or adjacent assets intersect, support or are served by this work?', 'Target identity, relation type, interface location, effective interval and evidence'),
  ('constraint','Which recorded land, environmental or public-access restrictions constrain use or maintenance?', 'Restriction or permit reference, jurisdiction, affected extent, applicability, expiry and responsible reviewer'),
  ('interoperability','Which external alignment or topology version locates a shared civil interface?', 'External model identity and version, alignment or node reference, station convention, transform and unresolved match')], 'Asset interface register'),
 ('parts','Engineered fabric and parts', 'A proposed composition map includes engineered ground as well as constructed components. Spatial containment, load-bearing association and shared service are different relations.', refs(1,2,3), [
  ('composition','Which maintainable components and engineered ground elements belong to this work?', 'Component master reference, role, extent, inclusion rule, parent relationship and validity interval'),
  ('definition','What evidence distinguishes engineered fill or stabilization from pre-existing ground?', 'Element type, intervention evidence, survey reference, inferred boundary and confidence'),
  ('exception','How are shared components assigned without duplicating asset identity or ownership?', 'Shared master reference, participating assets, responsibility scope, allocation rule and unresolved dispute')], 'Fabric composition manifest'),
 ('properties','Physical properties and materials', 'A proposed property register separates specified, measured and inferred values. Missing test results are unknown; material labels do not certify capacity.', refs(3,5), [
  ('measurement','Which dimensions or material properties were measured for each relevant component?', 'Subject reference, property code, result, unit, method, conditions, tolerance, uncertainty and time'),
  ('provenance','Which design, sample or test record supports a physical property assertion?', 'Evidence reference, sampling location, laboratory or author reference, revision and representativeness limits'),
  ('security','Which material or location records require restricted handling under an adopted policy?', 'Classification, policy reference, authorized roles, redaction rule and review date; controlled materials remain policy-level references')], 'Qualified property register'),
 ('capability','Intended function and service constraints', 'A proposed capability record distinguishes intended service, qualified assessment and authorized operation. It neither calculates structural capacity nor authorizes access.', refs(1,4,5), [
  ('requirement','Which intended service and acceptance criteria are assigned to the civil asset?', 'Service purpose, requirement reference and revision, applicable extent, acceptance authority and exclusions'),
  ('constraint','Which operating limits and hazard controls are supported by a qualified assessment?', 'Assessment reference, limit and units, conditions, expiry, responsible authority and escalation policy'),
  ('state','What evidence distinguishes available, restricted, closed and unknown service states?', 'State assertion, affected part, valid interval, issuer, decision reference and uncertainty')], 'Service capability statement'),
 ('condition','Observation and condition', 'A proposed condition record binds every result to its inspected extent, procedure and time. An uninspected part cannot inherit a favorable grade from its neighbor.', refs(4,5,6), [
  ('evidence','What inspection observations support the current condition assertion?', 'Feature of interest, observed property, method, result, assessor or sensor, evidence and inspection coverage'),
  ('temporal','When was the condition observed and when was its result recorded or superseded?', 'Phenomenon time, result time, ingestion time, assessment revision and freshness policy'),
  ('quality','Which defects, missing coverage or conflicting assessments require review?', 'Defect location, classification scheme, uncertainty, competing evidence, review status and responsible assessor')], 'Condition assessment record'),
 ('acceptance','Origin and entry into service', 'A proposed origin record keeps work completion, handover, acceptance and service entry as separately evidenced assertions; historic assets may lack some records.', refs(2,4,6), [
  ('lifecycle','Which evidence establishes the origin and current lifecycle stage of this work?', 'Creation or historic provenance reference, stage, applicable extent, date precision and confidence'),
  ('authority','Who accepted which completed extent and under what conditions or reservations?', 'Acceptance record, competent role, scope, date, exceptions, outstanding defects and evidence revision'),
  ('event','Which recorded event permits an asserted entry into service?', 'Service-entry decision reference, event time, issuer, extent, conditions and distinction from physical completion')], 'Origin and acceptance dossier'),
 ('intervention','Maintenance and asset continuity', 'A proposed intervention history links work records to resulting asset assertions. Physical replacement, logical identity continuity and record retirement require explicit decisions.', refs(2,4,6), [
  ('process','Which inspection finding or policy triggers the next proposed maintenance intervention?', 'Finding reference, maintenance-plan revision, trigger, due basis, assigned responsibility and unresolved need'),
  ('lifecycle','Which asset parts changed after an intervention and what evidence supports the new state?', 'External work reference, before and after revisions, affected components, completion evidence and review state'),
  ('retention','How are replacement, abandonment or removal recorded while applying retention and disposal rules?', 'Identity-continuity decision, successor reference, retired extent, evidence, retention schedule, legal hold and disposition authority')], 'Intervention and continuity ledger'),
 ('lineage','Evidence and revision lineage', 'A proposed evidence index retains the source of each assertion and records corrections without treating a digest or signature as proof of engineering truth.', refs(5,6), [
  ('provenance','Which source entity, activity and accountable party produced this asset assertion?', 'Evidence identifier, revision, derivation, producing activity, attribution, time and applicability'),
  ('validation','What checks support acceptance of an imported report or survey into the evidence index?', 'Origin check, integrity digest, schema profile, subject match, completeness, reviewer and validation outcome'),
  ('exception','How are contradictory evidence, retracted reports and corrected observations preserved?', 'Competing assertions, supersession or retraction reason, reviewer, effective time and unresolved conflict flag')], 'Evidence lineage index'),
 ('exchange','Exchange and permitted views', 'A proposed exchange manifest identifies scope, authorization and mapping loss. Reference to an external vocabulary is not a conformance result.', refs(1,2,6,7), [
  ('interoperability','Which pinned exchange profile maps the civil asset and what information cannot be represented?', 'Schema and version, mapping revision, target identity, units and coordinate mapping, unsupported fields and loss report'),
  ('access','Which recipient may receive each asset view and at what level of spatial detail?', 'Recipient role, purpose, policy grant, bundle or artifact scope, location generalization, redaction and expiry'),
  ('validation','Which round-trip and identity checks must pass before an exchange is accepted?', 'Fixture set, expected correspondences, geometry tolerance, revision preservation, permissions check and rejection reason')], 'Exchange and disclosure manifest')
]

bundles = []
groups = [
 ('identity-stewardship','Identity and stewardship','Identify the asset and accountable roles without deriving ownership from a data export.',0),
 ('location-context','Location and context','Bound the work spatially and declare externally mastered interfaces.',2),
 ('physical-fabric','Physical fabric','Describe component references and qualified physical properties.',4),
 ('service-condition','Service and condition','Separate intended capability, permission and observed performance.',6),
 ('asset-lifecycle','Asset lifecycle','Connect origin, service entry and interventions while preserving identity decisions.',8),
 ('evidence-exchange','Evidence and exchange','Make record provenance and exchange limitations reviewable.',10)
]
for bid,bname,bdesc,start in groups:
    layers=[]
    for key,name,desc,srefs,questions,artifact in rows[start:start+2]:
        data=[]; qs=[]
        for n,(kind,question,answer) in enumerate(questions,1):
            eid=f'{key}-data-{n}'
            data.append(dict(id=eid,name=f'{name} answer group {n}',description=answer+'. Candidate field group; nested schema and required-field profile remain to be implemented.',value_kind='object',cardinality='0..n',required=False,source_refs=srefs))
            qs.append(dict(id=f'{key}-question-{n}',text=question,kind=kind,answer_data=[eid,answer,'Explicit unknown, not-applicable with reason, disputed or supported status; absent is not false.']))
        finding=dict(id=f'{key}-finding',name=name,description=desc,source_refs=srefs,questions=qs,data_elements=data,artifacts=[dict(id=f'{key}-artifact',name=artifact,description='Proposed independently identifiable, revisioned evidence artifact for '+name.lower()+'. Preserve source links and issuer; an upload is not an approval.',media_or_form=['Structured record','Human-readable report with linked data'],serial=True,identity_strategy='Authoritative master-system identifier first, governed IRI second, adopting Dimension UUID or ULID otherwise. Stable artifact identity plus immutable revision and content digest; dates are metadata, never sole identity.',source_refs=srefs)],inline_only_rationale=None)
        layers.append(dict(id=f'{key}-layer',name=name,description=desc,source_refs=srefs,findings=[finding]))
    bundles.append(dict(id=bid,name=bname,description=bdesc,rationale='Proposed coherent asset concern; the cited evidence informs the questions, while the adopting profile must specify enforceable fields and rules.',source_refs=sorted(set(s for layer in layers for s in layer['source_refs'])),layers=layers))

functions=[]
for key,name,desc,inputs,outputs,effect,srefs in [
 ('register-work','Register an asset draft','Resolve identity before introducing a proposed local asset record.',['Master identifier or governed provisional identifier','Scope and class evidence','External duplicate candidates'],['Draft record and identity crosswalk','Refusal with unresolved identity conflicts'],'Creates only a local draft and unresolved-reference flags.',refs(1,2)),
 ('link-observation','Link a qualified observation','Bind a report to the inspected asset extent and time.',['Asset revision','Observation evidence','Method, unit and time context'],['Observation reference and coverage flags','Refusal for ambiguous subject or missing qualification'],'Adds an evidence-backed local observation assertion; does not certify safety.',refs(5,6)),
 ('record-asset-change','Record an evidenced asset change','Propose a revision from a referenced intervention or acceptance record.',['Prior asset revision','External work and approval evidence','Affected extent and continuity decision'],['Candidate revision and change trace','Refusal for stale revision or unsupported transition'],'Records a proposed local state change; does not execute works or grant service permission.',refs(2,4,6)),
 ('review-maintenance-gap','Review maintenance evidence gaps','Compare record completeness against an explicitly supplied maintenance profile.',['Current asset and inspection references','Approved maintenance-profile revision','Evaluation time'],['Missing or stale evidence report','Unknown result for absent applicability or time basis'],'Adds review flags only; does not calculate engineering risk or schedule field actions.',refs(4,5)),
 ('prepare-asset-view','Prepare an authorized asset view','Apply an adopted disclosure and mapping policy to a local projection.',['Asset revision','Recipient grant','Pinned exchange and redaction profiles'],['Local view and loss manifest','Refusal for missing authority or unresolved protected fields'],'Creates a local projection with provenance; external delivery is a separate authorized process.',refs(1,2,6)),
 ('propose-retirement','Propose record retirement','Prepare a record continuity decision using physical-state evidence and retention policy.',['Removal or replacement evidence','Successor identity if any','Retention policy and holds'],['Retirement proposal and minimal continuity references','Refusal for absent disposition authority'],'Marks a proposal only; no asset demolition, payload destruction or title transfer occurs.',refs(2,6))
]:
    functions.append(dict(id=key,name=name,description='Proposed and unimplemented local function. '+desc,inputs=inputs,outputs=outputs,preconditions=['Authorized record role, purpose and applicable Dimension policy are resolved.','Asset identity, evidence access and expected record revision are checked; missing or conflicting authority returns refusal.'],effects=[effect,'Record accountable actor, input revisions, decision basis, operation time and outcome in the external audit service.'],source_refs=srefs))

composition=[]
for target,purpose,srefs in [
 ('WM-BLT-001','Optional structural asset reference or same-master correspondence. Detailed structural fabric, calculations and its lifecycle remain at that master.',refs(1,2)),
 ('WM-BLT-007','Optional construction or maintenance work reference. Only the asset effect and supporting acceptance reference are local; project execution is external.',refs(2,4)),
 ('WM-BLT-006','Optional operating facility reference; the facility operation and service-management lifecycle are external.',refs(1,2)),
 ('WM-BLT-008','Optional site or campus membership; site administration is external.',refs(2,7)),
 ('WM-BLT-003','Optional infrastructure network membership or carried-service reference; no local topology or route computation.',refs(2,7)),
 ('WM-BLT-009','Optional linear asset and alignment reference with version and station convention; no local recalibration of chainage.',refs(2,7)),
 ('WM-BLT-010','Optional utility topology interface reference; network connectivity and operation are external.',refs(7)),
 ('Adopting Dimension land and authority masters','Profile must pin actual land, party, title, access, retention and audit bindings before operation; conceptual external target, not an invented registry ID.',refs(4,6,7))
]:
    composition.append(dict(target=target,relation='REFERENCE',purpose='Proposed binding, not an approved registry relation. '+purpose,required=False,source_refs=srefs))
for target,purpose,srefs in [
 ('IFC 4.3.2.0','Map supported asset and element concepts through a pinned profile; no universal one-to-one mapping or certified exchange.',refs(1,3)),
 ('InfraGML 1.0 Part 2','Map facility versus project concepts and explicitly declare core dependencies and unsupported domains.',refs(2,7)),
 ('SOSA/SSN 2017 and PROV-O 2013','Align observation qualification and provenance, without inheriting operational safety, ownership or access powers.',refs(5,6))
]:
    composition.append(dict(target=target,relation='ALIGN',purpose=purpose,required=False,source_refs=srefs))

service={
 'dimension':{'owner_package_requirements':['Name the adopting public asset custodian, private asset owner or delegated record steward by role; no named company is the model owner.','Pin the instance namespace, master identifier policy, authorized record roles and separation from title or maintenance authority.','Supply jurisdiction, asset-class profile, evidence policy, units and coordinate conventions, retention schedule and disclosure policy.','Supply resolvable specification, storage, interface and process bindings; this draft does not supply live endpoints.'],'namespace_guidance':'Use an adopting Dimension namespace with stable asset and artifact identifiers; revision and representation identities are separate. A name, coordinate, address or date alone cannot identify a work.','registry_links':['vr.wm-blt-005','Candidate neighbor references require profile-level identity and version bindings before use.']},
 'canon_and_patch':{'canonicalization_rules':['Maintain a selected asset revision with evidence status, scope and effective time; draft selection is not canonical research promotion.','Never merge two assets solely because names or geometries match. Preserve external master identity and unresolved correspondence.'],'patch_rules':['Require expected revision, authorized editor, reason and evidence for each patch; append revision lineage and refuse stale updates.','Correct an assessment by supersession or retraction, not silent overwriting; preserve contrary evidence subject to lawful retention.'],'compatibility_rules':['Boundary, identity, units, datum, property meaning or state-machine changes require a reviewed migration profile.','Keep unknown distinct from false, zero, not applicable, uninspected and inaccessible. A schema version alone does not establish semantic compatibility.']},
 'artifact_rules':{'identity_priority':['Authoritative master-system identifier with issuer and scope','Governed global identifier or IRI','UUID or ULID assigned by the adopting Dimension'],'timestamp_rule':'Use RFC 3339 with seconds and explicit offset or Z for known instants. Separate event or phenomenon time, result time and ingestion time; retain date precision or unknown status rather than inventing midnight instants.','serial_naming_rule':'Stable asset or artifact key plus explicit revision identifier; descriptive filenames are labels, dates alone never establish uniqueness.','integrity_rule':'Record digest, source revision, issuer, lineage and acquisition metadata. A matching digest proves byte consistency only; qualification, authority and truth require separate evidence.'},
 'policies':['This is a noncanonical reviewable draft under the single-provider waiver; independent external review, source/version checking and executable profiles remain holds.','Detailed design, hazardous-material treatment, protected infrastructure layouts and physical interventions remain under competent external authorities; record policy and evidence references only.','Do not infer safe operation, regulatory compliance, approval, ownership or public access from record completeness or an exchange file.','Use purpose-limited access and redaction for protected locations and personal information. Public availability of a map does not authorize publication of detailed asset records.'],
 'crud':{'read':['Resolve identity, revision, authorization, freshness and scope; present disputed or incomplete observations explicitly.'],'create':['Create a provisional draft only after identity and duplicate checks; require a scope and accountable steward; unsupported values remain unknown.'],'update':['Use authorized revision patches with evidence; retain a correction trace and reject silent geometry, datum or identity changes.'],'delete':['Retire an asset record through a continuity reference when removal is evidenced; retirement does not demolish the asset.','Adopting Dimension retention and legal-hold policy controls deletion of local payloads through its records service. Preserve only lawful minimal tombstones and references; do not impose perpetual retention of personal or restricted payloads.','Referenced source records, permits, title and audit records have their own masters and disposition rules; local deletion cannot delete them.']},
 'roles':[{'name':name,'responsibilities':duties} for name,duties in [
  ('Asset record steward',['Maintains identity and scope; resolves correspondence and authorizes supported record revisions.']),
  ('Qualified assessor',['Supplies scope-limited observations and assessments with method, uncertainty and time; competence is verified externally.']),
  ('Maintenance custodian',['Provides responsibility and maintenance evidence; cannot turn task completion into safety certification.']),
  ('Evidence reviewer',['Checks attribution, applicability, contradictions and revision lineage without silently discarding contrary evidence.']),
  ('Access and records custodian',['Applies recipient-specific disclosure, retention, legal holds and lawful disposal.'])]],
 'access':{'default_rule':'Deny access until the adopting Dimension policy grants a purpose-specific view; enforce restrictions at bundle, layer, finding and artifact, including linked payloads.','scopes':['bundle','layer','finding','artifact'],'exceptions':['A public generalized view requires an explicit release policy and license; suppress protected detail and personal information.','An emergency grant must cite authority, scope, purpose and expiry and receive subsequent review; urgency alone is not a grant.'],'audit_requirements':['Reference an external audit service for actor, purpose, object revision, grant, outcome and time of reads, exports and mutations.','Keep redaction and mapping-loss manifests with every derived view; do not expose restricted source locations in metadata.']},
 'agents_bootstrap':{'filename':'AGENTS.md','required_fields':['Name','Type','Specification URL','Storage type URL','Interface URL','Processes URL'],'read_order':['Read AGENTS.md, research holds and spec.yaml.','Read adopting Dimension authority, profile and retention policy, then resolve asset masters and evidence.','Traverse Bundle, Layer, Finding, Question and Artifact; collect missing facts before proposing local changes.']}
}

checklist=[
 ('identity','covered','Stable master identity and alias resolution; geometry is recognition evidence.'),
 ('lifecycle','covered','Proposed, existing, accepted, in-service and retired assertions stay distinct.'),
 ('relationships','covered','Parts and external references have explicit ownership boundaries and candidate status.'),
 ('temporal','covered','Effective, observed, result and ingestion times remain distinct with uncertain dates retained.'),
 ('provenance','covered','Evidence attribution and revision chains do not certify truth.'),
 ('ownership','covered','Owner, operator, maintenance duty and data steward are distinct externally evidenced roles.'),
 ('validation','gap','Research structure passes the repository gate; nested instance schemas and engineering acceptance fixtures remain unimplemented.'),
 ('access','covered','Recipient-specific scope, generalization, redaction and audit policies proposed.'),
 ('retention and deletion','covered','Retirement and governed payload disposition separated from removal of the physical asset.'),
 ('interoperability','gap','Conceptual IFC, InfraGML, SOSA and PROV alignments only; wet infrastructure and round-trip mappings unproven.'),
 ('physical properties','covered','Component properties carry units, conditions, method, uncertainty and source.'),
 ('recognition and observation','covered','Survey and inspection coverage prevent inference from appearance to identity or safety.'),
 ('capabilities and actions','covered','Service constraints are evidence references; local functions do not authorize or actuate physical changes.'),
 ('regional and asset-class coverage','gap','No universal design code, inspection interval or legal duty. US stormwater guidance is an example, not a global rule.')
]
coverage={'claim':'Proposed source-grounded research structure for an enduring civil infrastructure work. The legacy umbrella is reconciled as a partial input. Coverage is conceptual and reviewable, not canonical, universally complete, executable or engineering certification.','confidence':'medium','checklist':[dict(dimension=d,status=s,notes=n) for d,s,n in checklist],
 'known_omissions':['No independent second-provider review; the required separate local self-audit cannot restore independent review.','Direct HTTP checks are not attempted under the owner-reported sandbox block; source versions, availability and licensing require coordinator verification.','Nested object schemas, quantity types, controlled vocabularies, coordinate transformations and executable conformance fixtures remain to be developed.','Detailed bridge, tunnel, dam, road, railway, coastal and geotechnical profiles, climate exposure and environmental assessment methods are outside this cross-asset draft.','Wet infrastructure has no claimed complete LandInfra 1.0 mapping; an adopting profile must supply suitable verified semantics.','Neighbor bindings and real instance migration from legacy U1 remain untested. Historic evidence gaps and contested identity need profile review.'],
 'conflicts':[],
 'regional_assumptions':['English descriptions; source terminology does not determine local legal meaning.','The US green-infrastructure guidance informs maintenance questions only; local statutory responsibilities, permits and engineering criteria require qualified review.','No globally mandatory inspection frequency, capacity threshold, energy certificate or single owner is assumed.'],
 'adversarial_checks':['Challenge whether Civil Works is a project rather than a persistent asset: projects are external and proposed assets carry explicit existence status.','Challenge a bridge represented in two cards: preserve one master identity or a scoped part reference; never count two physical assets from two views.','Challenge a dated favorable inspection on one part: preserve extent, time, method and unknown uninspected areas.','Challenge title inferred from IFC metadata: reject it; evidence attribution does not grant ownership or operational authority.','Challenge routine maintenance as automatic safety approval: preserve a separate qualified decision reference.','Challenge permanent history versus lawful deletion: retain lineage only under the applicable retention and legal-hold policy.']}
write('codex.result.json',dict(schema_version='1.0.0',model=model,sources=sources,structure={'bundles':bundles},functions=functions,composition=composition,service_layers=service,coverage=coverage))
write('codex.manifest.json',dict(model_id='WM-BLT-005',provider='codex',status='complete',completed_at=NOW,method='Local source-grounded research; no external provider result admitted',result='codex.result.json',independent_external_review=False))
write('provider-attempts.json',dict(model_id='WM-BLT-005',sequence=290,date='2026-10-06',provider_mode='single-provider-waiver',policy_path='research/provider-policy.json',providers=[dict(provider=p,status='skipped',attempt_count=0,result_admitted=False,reason='Owner override: skip external passes under the existing single-provider waiver.') for p in ['claude','grok']]))
write('source-http-checks.json',dict(model_id='WM-BLT-005',status='not-attempted',reason='Owner reports direct HTTP is blocked in this sandbox. Coordinator must run check_sources.py outside the sandbox.',source_count=len(sources),http_200_count=0,measured_response_count=0,sources=[dict(source_id=s['id'],url=s['url'],http_status=None,status='not-attempted') for s in sources]))
checker=(ROOT/'research/runs/wm-pol-017/check_sources.py').read_text(encoding='utf-8')
(HERE/'check_sources.py').write_text(checker.replace('WM-POL-017','WM-BLT-005'),encoding='utf-8')
with (ROOT/'planning/VERCY-UNIFIED-MEGA-REGISTRY.csv').open(encoding='utf-8-sig',newline='') as f:
    registry=next(r for r in csv.DictReader(f) if r['model_id']=='WM-BLT-005')
with (ROOT/'planning/VERCY-MODEL-RELATIONS.csv').open(encoding='utf-8-sig',newline='') as f:
    relations=[r for r in csv.DictReader(f) if 'WM-BLT-005' in (r['source_model_id'],r['target_model_id'])]
write('registry-context.json',dict(registry=registry,relations=relations))
legacy=(ROOT/registry['existing_spec_ref']).read_text(encoding='utf-8')
# Store exact legacy bytes by hash; normalized English reconciliation is below.
supp=ROOT/'card-supplements/world-u1-building-and-structure.json'
write('legacy-inputs.json',dict(legacy_path=registry['existing_spec_ref'],legacy_sha256=hashlib.sha256((ROOT/registry['existing_spec_ref']).read_bytes()).hexdigest(),supplement_path=str(supp.relative_to(ROOT)).replace('\\','/'),supplement_sha256=hashlib.sha256(supp.read_bytes()).hexdigest(),supplement_trust='Unreviewed lead only; no provider result admitted from it.'))
prompt='# Local Codex research boundary\n\nExactly WM-BLT-005, queue sequence 290. Only this run and publications/wm-blt-005-civil-works may be written. No Git, deployment or shared bookkeeping.\n\n## Registry context\n\n'+json.dumps(registry,ensure_ascii=True,indent=2)+'\n\n## Known relations\n\n'+json.dumps(relations,indent=2)+'\n\n## Previous-version material (non-authoritative)\n\nLegacy U1 and its unreviewed supplement cover buildings and structures. They suggest fabric, condition and lifecycle concerns, but their building geometry, universal acceptance, owner-only access and perpetual history assumptions are not adopted. See legacy-inputs.json for exact input hashes and boundary-design.md for reconciliation.\n\n## Machine-gate preflight\n\nUse the repository schema and semantic validator. Preserve all source, provider, adoption-profile and conformance holds.\n'
(HERE/'codex.prompt.md').write_text(prompt,encoding='utf-8')
print('Wrote proposed source-grounded result, frozen input context, provider skips and coordinator source checker.')
