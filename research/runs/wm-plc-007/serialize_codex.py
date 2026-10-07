"""Serialize the source-grounded, model-local WM-PLC-007 research draft."""
import csv
import hashlib
import json
from datetime import datetime, timezone
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
NOW = datetime.now(timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ')

def write(name, data):
    (HERE / name).write_text(json.dumps(data, ensure_ascii=True, indent=2) + '\n', encoding='utf-8')

def refs(*numbers):
    return [f'SRC-{n:03d}' for n in numbers]

source_rows = [
    ('United Nations Convention on the Law of the Sea', 'United Nations', 'https://treaties.un.org/doc/Publication/UNTS/Volume%201833/volume-1833-A-31363-English.pdf', '1982-12-10; UN Treaty Series volume 1833, 1994 publication', 'legislation', 'Selected articles 1-17, 33, 46-58, 60, 74-84, 86 and 121 support qualified zone categories, baselines, rights, delimitation and publicity. Treaty text available through browser PDF extraction; OCR errors and current application require review.'),
    ('Maritime claims - collection and disclaimer', 'United Nations', 'https://www.un.org/depts/los/LEGISLATIONANDTREATIES/claims.htm', 'Undated web collection; indexed evidence reviewed 2026-10-07; current completeness unverified', 'public-authority', 'Indexed official disclaimer supports treating publication and registration as evidence, not recognition or a validity judgment. Full page retrieval failed.'),
    ('S-121 Maritime Limits and Boundaries product register', 'International Hydrographic Organization', 'https://registry.iho.int/productspec/view.do?category=product_ID&domainS=ALL&idx=177&product_ID=S-121&searchValue=&statusS=5', 'Edition 1.0.0; register version date 2019-10-29; implementation and testing only', 'registry', 'Official register identifies exchange scope, edition, S-100 dependency and absence of portrayal. Product archive and feature catalogue were not downloaded; no conformance claim.'),
    ('U.S. Maritime Limits and Boundaries', 'National Oceanic and Atmospheric Administration', 'https://www.nauticalcharts.noaa.gov/data/us-maritime-limits-and-boundaries.html', 'Undated live guidance; browser reviewed 2026-10-07; dataset edition not pinned', 'public-authority', 'National example of chart-derived baselines, updates, differing statutory uses of EEZ terminology and boundary metadata. These practices are not universal legal rules.'),
    ('OGC GeoSPARQL - A Geographic Query Language for RDF Data', 'Open Geospatial Consortium', 'https://docs.ogc.org/is/22-047r1/22-047r1.html', 'Version 1.1; document 22-047r1; publication date 2024-01-29', 'standard', 'Feature/geometry separation, coordinate reference systems, geometry serialization and topological relations support a conceptual spatial exchange alignment, not maritime legal determination.'),
    ('PROV-O: The PROV Ontology', 'World Wide Web Consortium', 'https://www.w3.org/TR/prov-o/', 'Recommendation 2013-04-30', 'ontology', 'Entity, attribution, derivation, generation and revision terms support evidence lineage. Provenance does not establish legal validity or truth.'),
    ('Maritime space: maritime zones and maritime delimitation - legislation and treaties collection', 'United Nations', 'https://www.un.org/depts/los/LEGISLATIONANDTREATIES/', 'Undated collection introduction; indexed evidence reviewed 2026-10-07', 'public-authority', 'Official indexed scope describes deposits of charts or coordinate lists with geodetic datum and due-publicity materials. Full page retrieval failed; individual deposits unverified.'),
]
sources = [dict(id=f'SRC-{i:03d}', title=t, organization=o, url=u, version_or_date=v, source_type=k, primary_source=True, authority_tier=1, accessed_at=NOW, relevance=r) for i,(t,o,u,v,k,r) in enumerate(source_rows,1)]

bundles = []
def bundle(key, name, description, rationale, source_numbers):
    b = dict(id='bundle-'+key, name=name, description=description, rationale=rationale, source_refs=refs(*source_numbers), layers=[])
    bundles.append(b)
    return b

def finding(b, key, layer_name, name, description, source_numbers, questions, fields, artifact):
    sr = refs(*source_numbers)
    f = dict(id='finding-'+key, name=name, description=description, source_refs=sr,
        questions=[dict(id=f'{key}-q{i}', text=q, kind=k, answer_data=a) for i,(q,k,a) in enumerate(questions,1)],
        data_elements=[dict(id=f'{key}-data-{i}', name=n, description=d, value_kind=v, cardinality=c, required=c in ('1','1..n'), source_refs=sr) for i,(n,d,v,c) in enumerate(fields,1)],
        artifacts=[dict(id='artifact-'+key, name=artifact, description='Versioned evidence for '+name.lower()+'. Preserve source locator, issuer and qualifications; a local record is not an official legal act.', media_or_form=['Structured record','Document or dataset reference'], serial=True, identity_strategy='Authoritative master-system identifier with issuer namespace first; governed global IRI second; adopting Dimension UUID or ULID third. Revision and digest are separate from identity; dates never identify the artifact.', source_refs=sr)], inline_only_rationale=None)
    b['layers'].append(dict(id='layer-'+key, name=layer_name, description='Context and evidence for '+name.lower()+'. These fields are proposed research design, not a normative external schema.', source_refs=sr, findings=[f]))

b = bundle('identity', 'Zone identity and legal basis', 'Identify a persistent legal spatial subject and its attributed basis.', 'Zone identity must survive revisions without merging rival assertions or equating a map feature with legal authority.', [1,2,5,6])
finding(b, 'identity', 'Identity and classification', 'Qualified zone identity',
    'Proposed stable zone identity with names, classification scheme, assertion context and linked representations. A category and state name alone are not a unique identifier.', [1,4,5,6], [
    ('Which master identifier and issuer namespace identify this zone independently of its current geometry?', 'identity', ['zone identifier','issuer namespace','aliases']),
    ('Which zone class and vocabulary revision describe the record, and is it a national maritime zone or a separately designated overlay?', 'classification', ['class code','scheme revision','overlay flag']),
    ('Which water, seabed, subsoil and associated airspace regimes does this record address or reference?', 'composition', ['vertical domain','linked regime identifiers','excluded domains']),
    ('Which claimant or descriptive perspective qualifies this identity when several assertions concern the same area?', 'provenance', ['asserting party reference','perspective','assertion identifier'])], [
    ('Zone identifier','Stable identifier qualified by its assigning namespace.','identifier','1'),
    ('Classification','Versioned class and legal domain; unknown or disputed values must remain explicit.','object','1'),
    ('Assertion context','Attribution, aliases and related competing assertions; a neutral descriptive record need not have a national claimant.','object','1')], 'Zone identity record')
finding(b, 'basis', 'Legal basis and authority', 'Attributed basis for the zone',
    'Keep an instrument, customary-law assertion, judgment or other claimed basis with its scope and review state. Neither a dataset custodian nor an ingestion event establishes competence.', [1,2,6], [
    ('What provision or other legal basis is asserted for this zone, and who made that assertion?', 'authority', ['basis reference','provision locator','asserting authority','review state']),
    ('Which authority administers the zone data, and how is that role distinguished from the claimant and the adopting Dimension owner?', 'ownership', ['data steward','claimant','Dimension owner','delegation evidence']),
    ('Which jurisdiction and treaty-application assumptions must a reviewer confirm before relying on the basis?', 'requirement', ['applicability profile','party status check','national instrument','reviewer']),
    ('How is an inherent entitlement or an incompletely documented basis represented without inventing a constitutive proclamation?', 'exception', ['basis type','unknown evidence','qualification'])], [
    ('Basis assertions','One or more attributed basis assertions, including unresolved status; a proclamation is not universally required.','collection','1..n'),
    ('Authority bindings','Separate legal authority, claimant, data custodian and local owner references with validity intervals.','collection','1..n'),
    ('Applicability profile','Selected legal regime, assumptions and qualified reviewer status.','reference','0..1')], 'Legal basis dossier')

b = bundle('extent', 'Baselines and spatial extent', 'Bind legal limit descriptions to their spatial representations.', 'A closed polygon alone cannot preserve the origin, domain and interpretation of a maritime limit.', [1,4,5,7])
finding(b, 'baselines', 'Baseline dependencies', 'Baseline and coastal feature references',
    'Record the baseline system and source revision used by an extent assertion. Natural features, low-tide elevations and artificial structures require different legal treatment; eligibility is reviewed externally.', [1,4,7], [
    ('Which normal, straight, archipelagic or other legally specified baseline method supports each limit segment?', 'definition', ['baseline method','legal provision','segment reference']),
    ('Which chart, coordinate list and coastal feature revisions support the selected baseline?', 'evidence', ['chart edition','coordinate-list reference','feature identifiers','source dates']),
    ('Which datum, tidal reference and eligible coastal feature classification are stated, missing or contested?', 'quality', ['geodetic datum','tidal reference','feature classification','uncertainty']),
    ('What reviewed change rule applies if the observed coast changes while the deposited or legally described baseline remains the same?', 'constraint', ['change rule','legal review','observation reference','affected limits'])], [
    ('Baseline bindings','Segment-level references to source baselines; use an explicit not-applicable basis for overlays unrelated to distance baselines.','collection','1..n'),
    ('Feature evidence','Referenced feature classification and chart or survey evidence; does not own the survey lifecycle.','collection','0..n'),
    ('Change policy','Profile-specific treatment of baseline change, pending review and downstream dependencies.','object','0..1')], 'Baseline dependency schedule')
finding(b, 'limits', 'Limits and geometry', 'Versioned limit representation',
    'Retain legal segment descriptions and source coordinates alongside derived geometry. Qualify breadth, area and accuracy with method, units and provenance; missing geometry does not prove that no zone exists.', [1,4,5,7], [
    ('Which segments are outer limits, agreed boundaries, provisional lines or merely cartographic closures?', 'spatial', ['segment roles','line definitions','closure rationale']),
    ('Which coordinate reference system, axis order, epoch where relevant and coordinate units accompany the representation?', 'interoperability', ['CRS identifier','axis order','epoch','units']),
    ('What breadth or area is stated or computed, using which baseline, ellipsoid, interpolation method and uncertainty?', 'measurement', ['quantity','units','baseline revision','method','uncertainty']),
    ('How are disconnected areas, holes, antimeridian crossings and incomplete limits preserved without fabricating a legally closed polygon?', 'validation', ['geometry components','topology checks','incomplete extent flag','rejection reason'])], [
    ('Limit segments','Ordered or graph-linked segment definitions, roles and source coordinate sequences.','collection','0..n'),
    ('Geometry versions','Source or derived geometry with CRS, algorithm, datum transformation lineage and quality state.','collection','0..n'),
    ('Extent measurements','Quantity, units, precision, method, revision and stated versus computed origin.','collection','0..n')], 'Limit geometry package')

b = bundle('regime', 'Rights and activity context', 'Express zone-specific regime assertions and linked activity rules.', 'The model must not equate different kinds of jurisdiction or derive permission from location.', [1,2,4])
finding(b, 'rights', 'Regime assertions', 'Rights, duties and vertical domains',
    'Distinguish sovereignty, sovereign rights and subject-specific jurisdiction. A shelf entitlement does not determine the regime of the waters or air above it. Keep domain and activity qualifications attached.', [1,4], [
    ('Which rights or duties are asserted for each spatial domain and subject matter?', 'authority', ['rights assertion','domain','subject matter','basis']),
    ('Which rights of other states or users and due-regard obligations qualify the local regime description?', 'constraint', ['countervailing rights','obligations','provision references']),
    ('What evidence distinguishes shelf rights from water-column rights when their mapped horizontal extents overlap?', 'relationship', ['shelf reference','water regime reference','domain-specific basis']),
    ('Which missing qualification makes an activity-level legal conclusion unavailable?', 'decision', ['missing profile input','unresolved provision','review status'])], [
    ('Regime assertions','Attributed rights and duties by subject, beneficiary, spatial domain and effective interval.','collection','1..n'),
    ('Qualification references','Exceptions, countervailing rights and authoritative interpretation references.','collection','0..n'),
    ('Legal conclusion status','Unknown, disputed or reviewed for a stated purpose; no universal authorization boolean.','code','1')], 'Regime assertion matrix')
finding(b, 'overlays', 'Passage and designated overlays', 'Linked special regimes and restrictions',
    'Link passage regimes and separately designated areas without replacing the underlying zone. Fishing, conservation and installation safety rules need their own effective instruments and spatial scope.', [1,4,7], [
    ('Which passage regime or special area designation is linked to this zone and what instrument supports the link?', 'relationship', ['regime reference','designation reference','instrument']),
    ('What activity, affected class and effective interval qualify a linked restriction or exception?', 'constraint', ['activity scope','affected class','effective interval','exceptions']),
    ('Which publication or notice evidence accompanies an asserted temporary change to a passage regime?', 'event', ['notice reference','publication evidence','effective condition']),
    ('Which competent review is needed when overlapping regimes appear inconsistent, before any operational action?', 'process', ['conflict description','responsible review role','external case reference'])], [
    ('Overlay links','Separate designation and passage-rule references with local applicability parameters; detailed fisheries and protection profiles remain external.','collection','0..n'),
    ('Restriction assertions','Evidence-qualified policy descriptions only; no enforcement instructions or route-clearance decisions.','collection','0..n'),
    ('Review referral','Reference to a separately mastered legal or administrative review.','reference','0..1')], 'Special regime reference register')

b = bundle('relations', 'Delimitation and competing claims', 'Preserve attributed boundaries and unresolved alternatives.', 'A mapped intersection, official publication and final interstate settlement are distinct kinds of evidence.', [1,2,5,6])
finding(b, 'delimitation', 'Boundary arrangements', 'Segment-specific delimitation status',
    'Describe each boundary segment through its cited agreement, decision or provisional arrangement, including matters left unresolved. Delimitation and the determination of an outer limit are separate questions.', [1,2], [
    ('Which parties and instrument establish or assert the status of each boundary segment?', 'authority', ['parties','instrument reference','segment identifier']),
    ('Is the segment agreed, adjudicated, provisional, claimed, undelimited or unknown according to the cited evidence?', 'state', ['status vocabulary','evidence','scope of status']),
    ('Which effective-date, entry-into-force or implementation conditions qualify reliance on the boundary instrument?', 'temporal', ['conditions','effective interval','verification status']),
    ('Which adjacent areas or legal domains are expressly excluded from this delimitation?', 'exception', ['excluded segments','excluded domains','without-prejudice clause reference'])], [
    ('Delimitation assertions','Status by segment and domain; there is no mandatory single settled/disputed flag for the whole zone.','collection','0..n'),
    ('Arrangement references','Separate treaty, judgment or provisional arrangement masters and applicability qualifications.','collection','0..n'),
    ('Unresolved coverage','Uncovered segments, legal domains and outstanding review questions.','collection','0..n')], 'Boundary arrangement schedule')
finding(b, 'claims', 'Overlap and recognition', 'Competing spatial assertions',
    'Maintain incompatible claims side by side with provenance. Geometric overlap is a candidate relationship; publication, registration or silence does not settle validity or recognition.', [2,5,6], [
    ('Which separately attributed claims overlap, and which geometry revisions produced the overlap result?', 'relationship', ['claim references','revision identifiers','intersection evidence']),
    ('What objection, recognition or reservation is actually documented, by whom and for which part of the claim?', 'evidence', ['statement reference','speaker','scope','date']),
    ('How are conflicting official depictions retained without silently selecting one as the authoritative world boundary?', 'provenance', ['parallel representations','selection policy','display qualification']),
    ('What limitations must accompany a public depiction of an unresolved claim or an incomplete recognition record?', 'access', ['display notice','attribution requirements','completeness caveat'])], [
    ('Competing assertion links','References to rival or overlapping assertions, retaining separate identities and review states.','collection','0..n'),
    ('Recognition evidence','Explicitly attributed statements with scope; absent evidence means unknown, not acquiescence.','collection','0..n'),
    ('Depiction policy','Neutral attribution and limitations for selected representations.','object','1')], 'Competing claims evidence register')

b = bundle('continuity', 'Time, publicity and evidence', 'Track how records change and what was actually published or deposited.', 'Legal time, knowledge time and data revision must remain distinguishable.', [1,4,6,7])
finding(b, 'time', 'Validity and revision', 'Temporal continuity of assertions',
    'Use separately qualified legal-effect, publication, observation and ingestion times. A revised dataset can correct a depiction without changing a legal zone, and a legal change can precede a dataset update.', [4,6], [
    ('What legal effective interval is asserted for this zone representation and how precise is the source time?', 'temporal', ['effective interval','source precision','basis']),
    ('When was the underlying change observed, published and ingested into this record?', 'event', ['observation time','publication time','ingestion timestamp']),
    ('Does a new revision correct data, replace geometry, change a legal assertion or supersede the represented subject?', 'lifecycle', ['change kind','predecessor','successor','review decision']),
    ('Which former version answers an as-of query when later knowledge corrects an earlier depiction?', 'validation', ['valid time','recorded time','revision selection','uncertainty'])], [
    ('Temporal assertions','Effective intervals with evidence and precision; date-only legal sources stay date-only rather than invented midnight instants.','collection','1..n'),
    ('Revision lineage','Predecessor and successor references, change rationale, recorded time and review status.','collection','0..n'),
    ('Retirement state','Locally superseded or retired record state is distinct from termination of a legal regime.','code','1')], 'Temporal revision ledger')
finding(b, 'publicity', 'Evidence and publicity', 'Publication and deposit evidence',
    'Keep a source chart or coordinate list, its cited legal context and evidence of publicity or deposit as distinct records. A deposit may document an assertion without endorsing its validity.', [1,2,6,7], [
    ('Which official chart, coordinate list or notice is cited and which exact edition or locator was inspected?', 'evidence', ['source identifier','edition','locator','inspection record']),
    ('What deposit or due-publicity requirement is asserted as applicable, and what evidence supports its completion or unknown state?', 'requirement', ['applicable provision','deposit receipt','notice','verification status']),
    ('What transformation or transcription connects the original source to the local representation?', 'provenance', ['source digest','derivation steps','responsible role','quality review']),
    ('Which license, disclosure or retention rule limits redistribution of the source and its derived artifacts?', 'retention', ['license reference','access class','retention policy','disposal hold'])], [
    ('Source references','Original issuer, stable identifier, edition, language and claim locator.','collection','1..n'),
    ('Publicity evidence','Deposit or publication references, receipt and applicability status, with unknown and not-applicable distinct.','collection','0..n'),
    ('Evidence handling','Digest, lawful access, retention and transformation lineage; a digest proves byte continuity only.','object','1')], 'Source and publicity dossier')

b = bundle('use', 'Qualified spatial use and exchange', 'Define the limits of local checking and interoperable representations.', 'Research structure can support cautious local operations without being an implemented geographic or legal engine.', [3,5,6])
finding(b, 'spatial-check', 'Position and quality checks', 'Qualified position-to-zone relation',
    'A proposed diagnostic relates a supplied position to selected geometries. Return boundary or indeterminate states when precision, time, domain or data completeness prevents a reliable relation; no permission follows.', [4,5,6], [
    ('Which position, spatial domain, time and candidate zone revisions define the requested relation?', 'spatial', ['position','position CRS','domain','as-of time','zone revisions']),
    ('Which algorithm and positional uncertainties govern a result near a boundary or a discontinuity?', 'quality', ['algorithm version','tolerance policy','position uncertainty','boundary uncertainty']),
    ('Which conditions require refusal or an indeterminate result instead of a yes-or-no jurisdiction claim?', 'exception', ['missing datum','stale geometry','incomplete boundary','unresolved claim']),
    ('How is the diagnostic labeled so users do not treat it as navigation clearance or an activity authorization?', 'security', ['use limitation','responsible reviewer','downstream purpose'])], [
    ('Query context','Inputs and chosen evidence perspective; no vessel tracking collection is implied.','object','0..1'),
    ('Relation diagnostic','Inside, outside, boundary, multiple candidates, indeterminate or refused, with method and qualifications.','object','0..1'),
    ('Quality evidence','Input and algorithm versions, uncertainty, failure conditions and provenance.','object','0..1')], 'Spatial relation diagnostic')
finding(b, 'exchange', 'Exchange and review gates', 'Versioned external mappings',
    'S-121 is a candidate exchange alignment with an implementation/testing qualification for Edition 1.0.0. Geometry and provenance mappings require explicit versions, retained qualifiers and loss reporting.', [3,5,6], [
    ('Which exact S-121, geometry or provenance profile is selected for the exchange and what has actually been reviewed?', 'interoperability', ['profile identifier','edition','review scope','mapping reference']),
    ('Which legal qualifiers, competing claims, temporal fields or segment roles would the proposed projection lose?', 'quality', ['loss report','unmapped fields','refusal policy']),
    ('What executable fixtures must pass before claiming implementation conformance or safe operational use?', 'validation', ['fixture suite reference','conformance scope','results','unimplemented checks']),
    ('Who may release a local revision after technical review, and which unresolved holds must remain visible?', 'process', ['release role','review decision','holds','revision identifier'])], [
    ('Mapping profile','Pinned external vocabulary and proposed field bindings; absent binding is unresolved.','object','0..1'),
    ('Loss and conformance report','Explicit mapping losses and tested or untested status by feature.','object','0..1'),
    ('Release review','Local reviewer, version, hold list and decision; it grants no legal authority.','object','1')], 'Exchange review report')

model = dict(registry_id='vr.wm-plc-007', model_id='WM-PLC-007', name='Maritime Zone', entry_kind='entity',
    purpose='Describe a legally defined maritime area through attributed limits, regime assertions and evidence, preserving uncertainty and competing claims.',
    scope_statement='One persistent maritime zone subject, represented through attributed legal assertions and versioned spatial depictions. Core coverage concerns national maritime zones and their limits; specially designated overlays and areas beyond national jurisdiction can be referenced but require additional profiles. This research design is not a boundary adjudicator, official chart, permission engine or implementation.',
    in_scope=['Stable zone identity, classifications, legal-basis assertions and role-qualified authority references','Baseline dependencies, domain-qualified limits, geometry revisions, uncertainty and derived measurements','Rights and duties references, passage and overlay links, delimitation status and competing claims','Temporal continuity, source publicity and deposit evidence, proposed diagnostic and exchange operations'],
    out_of_scope=['State, authority, legal instrument and jurisdiction master lifecycles; determining sovereignty, legal competence or validity','Airspace operations, vessel navigation, ocean observations and surveys, fisheries licensing and conservation management','Creating or depositing official claims, treaty negotiation, court adjudication, enforcement, detention and controlled-item operations','Universal rules for coastline change, automatic continental shelf entitlement computation, exhaustive high-seas or Area regimes and current national claims catalogue'],
    boundary_notes=[
        dict(neighbor='WM-POL-015 Jurisdiction', distinction='Candidate reference for separately mastered authority scope. This model binds a zone, domain and cited regime assertion; it does not evaluate competence or enforce rules.', source_refs=refs(1,2)),
        dict(neighbor='WM-PLC-008 Airspace', distinction='Airspace volume and operations remain separate. Maritime assertions may reference associated airspace effects; excluding its master does not deny those legal relationships.', source_refs=refs(1)),
        dict(neighbor='WM-EAR-010 Ocean / Marine State', distinction='Measurements may support baseline or shelf evidence, but physical ocean state and observation lifecycle are externally mastered.', source_refs=refs(1,4)),
        dict(neighbor='Legal instrument and geographic feature masters', distinction='Store versioned references and local applicability rather than copying legal enactment, survey, island or installation lifecycles.', source_refs=refs(1,5,6)),
    ])

functions = []
def function(key, name, description, inputs, outputs, preconditions, effects, numbers):
    functions.append(dict(id='function-'+key, name=name, description='Proposed local operation; unimplemented. '+description, inputs=inputs, outputs=outputs+['Refusal with missing inputs, authority or consistency reason'], preconditions=['Role and purpose authorized by the adopting Dimension','Expected current revision and evidence access verified']+preconditions, effects=effects, source_refs=refs(*numbers)))
function('register', 'Register an attributed zone record', 'Create local identity and basis assertions without proclaiming a maritime entitlement.', ['Issuer-qualified identity','Class and domain','Basis and assertion context'], ['Versioned local zone record'], ['Resolve duplicate identities and distinguish rival assertions'], ['Creates only a local record and provenance entry; no external claim or notice'], [1,2,6])
function('bind-extent', 'Bind a limit representation', 'Attach a source or derived extent without overwriting original coordinates.', ['Source chart or coordinate list revision','Segment roles','CRS and transformation description'], ['Bound geometry revision with quality status'], ['Unknown or inconsistent datum prevents usable geometry status','Review source rights and preservation of legal qualifications'], ['Appends depiction and derivation references; does not alter official limits'], [4,5,6,7])
function('record-regime', 'Record a qualified regime link', 'Associate rights, passage or special-area evidence with local scope.', ['Instrument reference','Domain and activity','Effective interval','Qualifications'], ['Regime assertion revision'], ['Keep claimant, custodian and legal authority roles distinct'], ['Records a policy-level assertion only; does not license, permit, enforce or direct action'], [1,2,6])
function('relate-claims', 'Link competing claims and arrangements', 'Record a candidate overlap or referenced settlement with attribution.', ['Separate claim identities','Segment references','Evidence of arrangement or objection'], ['Qualified relation record'], ['No preference may be inferred from source order or publication venue'], ['Preserves alternatives and review status without resolving a dispute'], [1,2,5,6])
function('diagnose-position', 'Diagnose a spatial relation', 'Evaluate selected depictions only under a separately implemented and tested spatial binding.', ['Position and CRS','Domain and time','Candidate geometry revisions','Algorithm and uncertainty policy'], ['Relation diagnostic with all candidate matches and limitations'], ['Refuse operational use until binding and adversarial fixtures are validated','Missing CRS, incomplete limits or uncertain boundary requires refusal or indeterminate result'], ['Read-only computation; no permission, legal validity, navigation or enforcement decision'], [4,5,6])
function('prepare-exchange', 'Prepare a reviewed exchange revision', 'Assemble a proposed projection with explicit mapping losses.', ['Local revision','Pinned mapping profile','Release role','Hold list'], ['Exchange candidate and loss report'], ['Refuse silent loss of claim attribution, legal qualifications or time semantics'], ['Writes only a local candidate artifact and review record; no remote publication or conformance certification'], [3,5,6])

composition = [
    dict(target=n['neighbor'], relation='REFERENCE', purpose=n['distinction']+' Proposed binding only; target version must be resolved before use.', required=False, source_refs=n['source_refs']) for n in model['boundary_notes']
] + [
    dict(target='IHO S-121 Edition 1.0.0', relation='ALIGN', purpose='Candidate maritime exchange mapping; official register marks this edition for implementation/testing only. Product catalogue mapping and fixtures are deferred.', required=False, source_refs=refs(3)),
    dict(target='OGC GeoSPARQL 1.1', relation='ALIGN', purpose='Candidate feature, geometry, CRS and topology representation. It supplies no legal recognition, maritime entitlement or operational permission.', required=False, source_refs=refs(5)),
    dict(target='W3C PROV-O 2013-04-30', relation='ALIGN', purpose='Candidate attribution and revision lineage; no truth or legal-validity inference.', required=False, source_refs=refs(6)),
]

service = dict(
    dimension=dict(owner_package_requirements=['Owner designated by the adopting Dimension, with namespace and accountable stewardship role','Legal and spatial review roles, applicable profile, authority evidence and permitted purposes','Storage, interface, processes and retention/access bindings with pinned versions and unresolved holds'], namespace_guidance='Use an adopting-Dimension namespace with issuer-qualified master identifiers. Keep local ownership distinct from state claims, legal jurisdiction and source publishing organizations.', registry_links=['vr.wm-plc-007','Candidate WM-POL-015, WM-PLC-008 and WM-EAR-010 bindings require reviewed target revisions']),
    canon_and_patch=dict(canonicalization_rules=['Preserve source coordinates and legal wording references; store transformed geometry as a derived revision','Never collapse claims by geometric equality or use a deposit as proof of recognition','Keep vertical domain, legal time, record time and source time distinct'], patch_rules=['Require expected revision, author role, evidence and change reason; geometry and legal-effect changes require separate reviews','Retain competing versions and expose corrected assertions; no silent overwrite of official sources'], compatibility_rules=['Class, domain, CRS, interpolation, legal qualification or time-semantics changes require mapping review','No lossy exchange may be represented as semantically equivalent; published research remains noncanonical while holds are open']),
    artifact_rules=dict(identity_priority=['Authoritative master-system identifier qualified by issuer namespace','Governed global identifier or IRI','UUID or ULID assigned by the adopting Dimension'], timestamp_rule='Instant timestamps use RFC 3339 with seconds and an explicit offset or Z. Separate event time from observation and ingestion time. Preserve date-only legal sources and uncertain intervals without fabricating seconds precision.', serial_naming_rule='Stable artifact identity plus a separate revision token. Date strings may be metadata but never the sole identity. Keep chart edition and original source names as metadata.', integrity_rule='Hash retained bytes, record media type, source locator and derivation. A digest verifies byte continuity, not authenticity, legal correctness or current applicability.'),
    policies=['Source organizations are evidence publishers, not default model owners. Only role-based ownership applies.','Unresolved claims require visible attribution and neutral depiction; missing recognition evidence remains unknown.','Keep enforcement, detention and controlled subjects at policy level; no operational instructions or automatic action.','This package is not for navigation clearance, legal authorization or automated national-boundary alteration.','Apply jurisdiction-specific rights, licensing, privacy and retention review to source documents and local records; source citation does not grant reuse rights.'],
    crud=dict(read=['Read a purpose-filtered view with as-of revision, provenance and hold indicators; never hide dispute qualifiers'], create=['Create a local record only after identity, role and source-basis checks; unknown evidence is explicit'], update=['Use optimistic revision checks and append reasoned patches; legal and spatial approvals are separate'], delete=['Retire obsolete local representations under the adopting Dimension retention policy, retaining lawful minimum tombstones and successor links','Erase restricted payloads when policy requires and no hold applies; the external records system executes disposition. Local deletion cannot terminate a legal zone or erase referenced official records.']),
    roles=[dict(name=n, responsibilities=r) for n,r in [
        ('Dimension owner',['Approve local scope, namespace, access and retention bindings without asserting state sovereignty']),
        ('Maritime legal reviewer',['Review regime applicability, instruments and claim qualifications; refer unresolved interpretation']),
        ('Geospatial reviewer',['Review CRS, segment roles, geometry derivations and uncertainty without adjudicating rights']),
        ('Evidence steward',['Maintain source locators, version history, licenses and verification holds']),
        ('Consumer agent',['Respect purpose, attribution and unknown states; refuse unsupported legal or operational conclusions'])]],
    access=dict(default_rule='Least-privilege editing and purpose-scoped reading. Public source status does not make every local annotation or attachment public.', scopes=['bundle','layer','finding','artifact'], exceptions=['Reviewed public depictions may be released with claim attribution and limitations','Restrict sensitive legal correspondence and source payloads by policy while preserving safe explanatory metadata'], audit_requirements=['Record actor role, purpose, revision, before/after digests and evidence references through the external audit service','Log exceptional access, loss acceptance and review decisions without reproducing unnecessary personal data']),
    agents_bootstrap=dict(filename='AGENTS.md', required_fields=['Name','Type','Specification URL','Storage type URL','Interface URL','Processes URL'], read_order=['AGENTS.md and current holds','Specification and model boundary','Owner and Dimension policies','Evidence, relevant findings, pinned external masters and proposed operation preconditions']))

checklist = [
    ('identity','covered','Persistent identity and separately attributed depictions; namespace and version are distinct.'),
    ('lifecycle','covered','Local revision, correction and retirement do not enact or abolish a legal zone.'),
    ('relationships','covered','Neighbor boundaries, domain links, competing claims and provisional arrangements remain references.'),
    ('temporal','covered','Legal effective time, observation, publication and ingestion are distinguished.'),
    ('provenance','covered','Source locator, issuer, attribution and derivation; neither digest nor deposit proves validity.'),
    ('ownership','covered','Local owner, claimant, competent authority and data custodian are separate roles.'),
    ('validation','gap','Research structure validated separately; runtime instance schemas, geometry implementation and adversarial fixtures remain unimplemented.'),
    ('access','covered','Purpose, role and artifact controls with qualified public views.'),
    ('retention and deletion','covered','Policy-controlled local retirement and lawful payload erasure; external official masters remain separate.'),
    ('interoperability','gap','Conceptual S-121, GeoSPARQL and PROV-O alignments; product archive mapping and conformance tests deferred.'),
    ('direct properties','covered','Domain, limits, stated or derived breadth/area, units, method, accuracy and unknown geometry.'),
    ('recognition and observation','covered','Evidence of recognition is attributed; coastal observations do not automatically change legal extent.'),
    ('capabilities and hazards','covered','Proposed diagnostic and exchange functions refuse unsupported inputs; no operational authorization.'),
    ('beyond national jurisdiction','gap','High seas and Area are neighboring regimes, not a residual polygon created by subtracting an incomplete national dataset.'),
    ('regional applicability','gap','UNCLOS conceptual basis and selected national example do not establish current law, universality or treaty-party status.'),
]
coverage = dict(claim='Source-grounded proposed Maritime Zone structure with explicit claim attribution and geometry/legal separation. Codex-only reviewable draft; source currency, legal profiles, executable bindings and independent review remain open.', confidence='medium', checklist=[dict(dimension=d,status=s,notes=n) for d,s,n in checklist], known_omissions=['Current national claims, objections, instruments, treaty-party positions and licenses have not been exhaustively verified','Coastline-change and sea-level-rise legal treatment, historic rights, straits exceptions and detailed shelf science require specialist profiles','Detailed high-seas, Area, fisheries, conservation, protected-area and safety-zone regimes are reference-only extensions','S-121 product archive, nested instance schemas, pinned neighbor versions and executable spatial/mapping fixtures remain unreviewed','Direct HTTP checks were not attempted under the owner-reported sandbox restriction; two official collection pages were only available as indexed excerpts'], conflicts=[], regional_assumptions=['UNCLOS is the conceptual legal source, not a determination of applicability to every state or dispute','National charting examples illustrate data practice only; no coastline movement rule or statutory EEZ definition is generalized'], adversarial_checks=['Do not infer sovereignty from an EEZ or water-column jurisdiction from shelf geometry','Do not infer recognition from deposit, map publication, ingestion or absent objection evidence','Do not turn a maximum distance or a simple buffer into an established interstate boundary','Do not force overlapping rival claims into one polygon or assign a single status to every segment','Do not create operational permissions from inside/outside results, especially near uncertain boundaries','Do not invent exact timestamps for date-only law or confuse revision with legal change','Do not treat an artificial installation as a naturally entitled island or infer feature eligibility from visual appearance','Do not auto-update legal limits from coastal erosion or infer high seas/Area from missing national data'])

result=dict(schema_version='1.0.0', model=model, sources=sources, structure=dict(bundles=bundles), functions=functions, composition=composition, service_layers=service, coverage=coverage)
write('codex.result.json', result)
write('codex.manifest.json', dict(model_id='WM-PLC-007', provider='codex', status='complete', completed_at=NOW, method='Local source-grounded research; no external provider pass', result='codex.result.json', result_sha256=hashlib.sha256((HERE/'codex.result.json').read_bytes()).hexdigest(), provider_mode='single-provider-waiver'))
write('provider-attempts.json', dict(model_id='WM-PLC-007', sequence=350, policy='research/provider-policy.json', recorded_at=NOW, owner_override='Skip Claude and Grok; complete Codex research and a separate local no-tools audit', providers=[dict(provider=p,status='skipped',attempt_count=0,result_admitted=False,reason='Owner override under the existing single-provider waiver') for p in ('claude','grok')]))
write('source-http-checks.json', dict(model_id='WM-PLC-007', status='not-attempted', reason='Owner states direct HTTP checks are blocked in this sandbox; coordinator must run check_sources.py outside it', source_count=len(sources), attempt_count=0, http_200_count=0, measured_status_count=0, sources=[dict(source_id=s['id'], url=s['url'], http_status=None, status='not-attempted') for s in sources]))
# Exact reference checker implementation, with only the model identifier changed.
checker=(ROOT/'research/runs/wm-pol-017/check_sources.py').read_bytes().replace(b'WM-POL-017',b'WM-PLC-007')
(HERE/'check_sources.py').write_bytes(checker)
with (ROOT/'planning/VERCY-UNIFIED-MEGA-REGISTRY.csv').open(encoding='utf-8-sig',newline='') as f:
    row=next(r for r in csv.DictReader(f) if r['model_id']=='WM-PLC-007')
with (ROOT/'planning/VERCY-MODEL-RELATIONS.csv').open(encoding='utf-8-sig',newline='') as f:
    relations=[r for r in csv.DictReader(f) if 'WM-PLC-007' in (r['source_model_id'],r['target_model_id'])]
assert not row['legacy_alias'] and not row['existing_spec_ref']
assert not relations
(HERE/'codex.prompt.md').write_text('# Local research contract\n\nExactly WM-PLC-007, sequence 350. Only this run and its publication package may be written. External providers skipped. Supplement is an untrusted lead. No repository operations or shared bookkeeping.\n\n## Registry context\n\n'+json.dumps(row,ensure_ascii=True,indent=2)+'\n\n## Known relations\n\n'+json.dumps(relations)+'\n\nNo matching relation-ledger rows or registry parent/contains/alignment edges. Proposed neighbor links are qualified candidates, not existing binding contracts.\n\n## Previous-version material (non-authoritative)\n\nNo legacy alias or registered previous specification. Supplement reviewed only as untrusted preparation.\n\n## Machine-gate preflight\n\nUse research/model-research.schema.json, repository semantic validation, frozen no-tools audit and visible source/review holds.\n',encoding='utf-8')
print('Serialized WM-PLC-007 only:',len(sources),'sources;',len(bundles),'bundles; 12 layers; 12 findings; 48 questions; 6 proposed functions.')
