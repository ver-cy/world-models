"""Serialize the source-grounded WM-DAT-003 research. Writes only this run."""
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
    return [f'SRC-{number:03d}' for number in numbers]

source_rows = [
 ('Web Map Service overview and specification listing', 'Open Geospatial Consortium', 'https://www.ogc.org/standards/wms/', 'Overview accessed 2026-10-06; lists WMS 1.3.0, 06-042', 'first-party-doc', 1, 'Official overview supports rendered map images from geographic inputs and separation of service from portrayal. Full normative WMS clauses were not retrieved.'),
 ('Two Dimensional Tile Matrix Set overview', 'Open Geospatial Consortium', 'https://www.ogc.org/standards/tms/', 'Overview accessed 2026-10-06; lists version 2.0, 17-083r4', 'first-party-doc', 1, 'Supports CRS-bound scale grids, tile addressing and tile set metadata. Full linked 17-083r4 retrieval failed; no detailed conformance claim.'),
 ('Styled Layer Descriptor overview', 'Open Geospatial Consortium', 'https://www.ogc.org/standards/sld/', 'Overview accessed 2026-10-06; lists SLD 1.1.0, 05-078r4', 'first-party-doc', 1, 'Supports separation of data and portrayal rules and linked legend symbols. Detailed encoding validation is deferred.'),
 ('US Topo: Maps for America', 'U.S. Geological Survey', 'https://www.usgs.gov/programs/national-geospatial-program/us-topo-maps-america', 'Undated living page accessed 2026-10-06, including 2026 program update', 'public-authority', 1, 'Concrete topographic product example: sheet extent, scale, collar, theme selection, digital and print availability, source-derived maps and changing publication dates. No universal sheet geometry or update cadence is inferred.'),
 ('Data Catalog Vocabulary (DCAT) - Version 3', 'World Wide Web Consortium', 'https://www.w3.org/TR/2024/REC-vocab-dcat-3-20240822/', 'W3C Recommendation 2024-08-22', 'standard', 1, 'Sections 6, 9, 11 and 12 support cataloged-resource identity, version relationships, distributions, service access, checksums and rights. Proposed map alignment is not a claim that every map is a DCAT Dataset.'),
 ('PROV-O: The PROV Ontology', 'World Wide Web Consortium', 'https://www.w3.org/TR/2013/REC-prov-o-20130430/', 'W3C Recommendation 2013-04-30', 'ontology', 1, 'Sections 3 and 4 support source entities, derivation activities, responsible agents, generation and revision attribution. Provenance does not establish truth, quality or permission.'),
 ('Spatial Data on the Web Best Practices', 'World Wide Web Consortium', 'https://www.w3.org/TR/2023/DNOTE-sdw-bp-20230919/', 'Group Draft Note 2023-09-19; work in progress, not a W3C Recommendation', 'first-party-doc', 2, 'Sections 4.5, 4.6, 10 and best practices 7, 15, 16, 17 motivate explicit coordinate context, spatial metadata, positional quality and responsible use. Advice informs local design, not binding requirements.'),
 ('RFC 3339: Date and Time on the Internet: Timestamps', 'Internet Engineering Task Force', 'https://www.rfc-editor.org/rfc/rfc3339', 'RFC 3339, July 2002; section 5.6', 'standard', 1, 'Timestamp syntax supports seconds and explicit offset or Z. Date-only map issue and source dates retain their precision instead of invented midnight instants.'),
]
sources = [dict(id=f'SRC-{i:03d}', title=row[0], organization=row[1], url=row[2], version_or_date=row[3], source_type=row[4], authority_tier=row[5], primary_source=True, accessed_at=NOW, relevance=row[6]) for i,row in enumerate(source_rows,1)]

model = {
 'registry_id':'vr.wm-dat-003', 'model_id':'WM-DAT-003', 'name':'Map Product', 'entry_kind':'entity',
 'purpose':'Describe an identifiable cartographic product and its editions, geographic portrayal, source lineage, quality claims and controlled distribution.',
 'scope_statement':'One publisher-governed cartographic product identity across editions and renditions. It may be a standalone sheet or a defined digital portrayal; edition, correction and rendition records are locally addressable. A map series is an external grouping reference. A live portrayal requires a versioned recipe and an explicit snapshot or unrepeatable-state declaration. This is a proposed research structure, not a renderer or a navigation authority.',
 'in_scope':['Product identity, purpose, edition and series bindings','Extent, spatial reference applicability, scale context, theme selection, style and legend','Source revisions, content currency, production lineage and use-specific quality evidence','Distribution references, permissions, release assertions, corrections and retirement'],
 'out_of_scope':['Mastering geographic features, datasets, imagery acquisitions or coordinate reference definitions','Running rendering services, geodetic transformations, tile generation, routing or external publication','Managing the independent lifecycle of series, publishers, licences, source systems or physical printed copies','Certifying navigation, emergency, cadastral or other regulated use; specialist chart profiles remain deferred'],
 'boundary_notes':[
  {'neighbor':'Dataset (WM-DAT-001)','distinction':'Reference source dataset identities and revisions. A portrayal can qualify for a dataset profile, but this model owns only its product-specific selection and presentation, not underlying feature edits.', 'source_refs':refs(1,4,5)},
  {'neighbor':'EO Product (WM-EAR-009)','distinction':'An imagery product may supply a map or overlap a cartographically designed output. Acquisition and processing level stay source-owned; image versus map is decided by declared product purpose and portrayal contract, not file format.', 'source_refs':refs(1,3,6)},
  {'neighbor':'Geometry / Coordinate Reference (WM-XCT-033)','distinction':'Store reference bindings and product-specific extents. CRS definitions and transformation algorithms remain external. Schematic or ungeoreferenced maps must state non-applicability or unknown context rather than inventing a projection.', 'source_refs':refs(2,7)},
  {'neighbor':'Delivery service, map series and physical copy','distinction':'Endpoint URLs are locators, series are grouping references, and print copies are manifestations. None substitutes for product or edition identity. No registered relation edge was found; all proposed bindings require adoption review.', 'source_refs':refs(1,4,5)}
 ]
}

bundles=[]

def bundle(key,name,description,source_ids):
    item=dict(id='b-'+key,name=name,description=description,rationale='Local research grouping: '+description,source_refs=refs(*source_ids),layers=[])
    bundles.append(item)
    return item

def finding(parent,key,name,description,source_ids,questions,elements,artifact_name,artifact_description):
    sr=refs(*source_ids)
    node=dict(id='f-'+key,name=name,description=description,source_refs=sr,
      questions=[dict(id=f'q-{key}-{i}',text=q[1],kind=q[0],answer_data=q[2]) for i,q in enumerate(questions,1)],
      data_elements=[dict(id=f'd-{key}-{i}',name=e[0],description=e[1],value_kind=e[2],cardinality=e[3],required=e[3] in ('1','1..n'),source_refs=sr) for i,e in enumerate(elements,1)],
      artifacts=[dict(id='a-'+key,name=artifact_name,description=artifact_description,media_or_form=['Structured record','Human-readable review view'],serial=True,identity_strategy='Master-system artifact identifier, otherwise governed IRI, otherwise Dimension UUID or ULID; bind product, edition if applicable and record revision. Dates and content digests are not identity.',source_refs=sr)],inline_only_rationale=None)
    parent['layers'].append(dict(id='l-'+key,name=name+' context',description=description,source_refs=sr,findings=[node]))

b=bundle('identity','Product identity and intent','Keep the product, its issuable editions and its intended portrayal purpose identifiable without assuming a sheet series.',[4,5])
finding(b,'identity','Product and edition identity','Proposed identity contract separates persistent product, immutable issued edition, correction and replaceable distribution locator. Series and sheet identifiers are optional qualified aliases.',[4,5],[
 ('identity','Which master identifier denotes the product independently of its files and endpoint?', ['Master namespace and identifier','Aliases with issuing scope','Identity reconciliation evidence']),
 ('composition','Which edition and optional series or sheet membership does this record describe?', ['Product reference','Edition identifier','Series reference and sheet code or not applicable']),
 ('lifecycle','What evidence establishes that an edition is issued, superseded or withdrawn?', ['Publisher assertion','State with effective date and observation time','Predecessor or successor reference']),
 ('exception','How is identity preserved when a file is replaced or a live map has no reproducible edition?', ['Replacement reason','Rendition identity','Recipe revision and snapshot status or explicitly unrepeatable state'])],
 [('Product identifier','Required stable identity of the logical product.','identifier','1'),('Edition bindings','Edition identifier, predecessor, correction chain and issuer assertions; distinguish unknown from not yet issued.','collection','0..n'),('Grouping references','Optional series, sheet and adjacent-product references with relationship type.','collection','0..n')],
 'Product identity register','Versioned index of product aliases, editions and optional grouping references; it does not own the series lifecycle.')
finding(b,'intent','Purpose and applicability','Product classification includes declared audience, themes and use limits. Format and official-looking design are insufficient evidence of authority or fitness.',[4,5,7],[
 ('definition','What geographic story or reference purpose makes this output a map product?', ['Purpose statement','Portrayal boundary','Declared product class']),
 ('classification','Which thematic, reference, schematic or other profile applies to the product?', ['Profile identifier and version','Audience','Classification rationale']),
 ('authority','Who is accountable for the edition and who may assert fitness for a regulated use?', ['Publisher role reference','Approval authority evidence','Scope and limits of approval']),
 ('constraint','Which uses are unsupported or require additional qualified review?', ['Excluded uses','Conditions','Unknown or disputed fitness claims'])],
 [('Purpose and class','Subject, audience and adopted product profile.','object','1'),('Accountable roles','Generic publisher, steward and reviewer role bindings, with authority evidence held in external systems.','collection','1..n'),('Use limits','Declared suitability conditions and unsupported uses, including profile-specific safety decisions.','collection','0..n')],
 'Applicability statement','Edition-bound intent and limits, with accountable role references; not a certificate of navigation or legal suitability.')

b=bundle('spatial','Geographic frame and scale','Describe where portrayal applies and how spatial and display context affect interpretation.',[2,4,7])
finding(b,'frame','Extent and coordinate context','Proposed spatial binding separates footprint, locator bounds, inset areas, coordinate reference and portrayal projection. A bounds rectangle is not proof of complete content coverage.',[2,4,7],[
 ('spatial','Which footprint and inset areas are portrayed, including gaps or wraparound?', ['Footprint or described area','Inset identifiers','Holes and antimeridian convention']),
 ('interoperability','Which coordinate reference, datum, axis order and units apply to each spatial representation?', ['Versioned CRS reference','Axis and unit declarations','Coordinate epoch when relevant']),
 ('exception','Is a projection absent by design, unknown or required by the adopted profile?', ['Applicability status','Reason','Remediation or allowed schematic interpretation']),
 ('validation','What evidence checks spatial overlap and alignment with an intended overlay?', ['Compared representations','Transformation reference if used','Tolerance, test evidence and unresolved alignment limits'])],
 [('Area description','Product footprint and inset extent references with gaps and encoding conventions.','object','1'),('Spatial reference bindings','CRS reference, axis order, units, datum and epoch where applicable; preserve unknown states.','collection','0..n'),('Applicability declaration','Georeferenced, schematic, ungeoreferenced or unresolved status and rationale.','code','1')],
 'Spatial frame record','Edition or recipe-bound geographic frame with per-representation reference bindings; no embedded geodetic engine.')
finding(b,'scale','Scale and display envelope','Nominal print scale, pixel resolution and tile matrix levels are distinct. A zoom label alone cannot establish scale, ground accuracy or legibility.',[2,4,7],[
 ('measurement','What nominal scale and output dimensions define a print rendition?', ['Scale denominator or not applicable','Page or image dimensions with units','Reproduction assumptions']),
 ('interoperability','Which tile matrix set and permitted matrix range describe a tiled rendition?', ['Matrix set identifier and version','Matrix identifiers','Tile limits and addressing convention']),
 ('constraint','Within what display or scale range is the portrayal intended to remain readable?', ['Declared range','Style applicability','Resizing or overscale limitations']),
 ('quality','How are scale, source resolution and stated positional accuracy distinguished?', ['Separate quantities and units','Evidence links','Unknown values without inferred accuracy'])],
 [('Scale envelope','Scale values, applicable rendition, measurement convention and display conditions.','object','0..1'),('Tile matrix binding','Optional external grid profile and local permitted limits; zoom is not a universal measure.','reference','0..1'),('Resolution statement','Resolution or pixel size with unit, reference context and applicability, kept separate from accuracy.','object','0..1')],
 'Scale and display specification','Versioned portrayal envelope for each rendition; supports explicit not-applicable values for schematic or untiled products.')

b=bundle('portrayal','Content and portrayal','Keep selected source content distinct from the rules and legend that communicate it.',[1,3,4])
finding(b,'selection','Theme and layer selection','A product records ordered portrayals, selected themes and source bindings. A visual layer need not equal a dataset or imply complete coverage.',[1,3,4,6],[
 ('composition','Which themes and portrayal layers form this edition or recipe?', ['Ordered layer entries','Visibility and role','Source references']),
 ('relationship','Which source revision supplies each layer or derived theme?', ['Source master identifiers','Pinned revisions or unresolved state','Derivation references']),
 ('constraint','Which filters, exclusions and generalization rules change what the viewer sees?', ['Selection expression or documented rule','Scale applicability','Omitted content and rationale']),
 ('exception','What happens when a referenced layer is missing, restricted or stale?', ['Affected layer','Fallback or refusal policy','Visible limitation and evidence'])],
 [('Layer manifest','Ordered local portrayal layer identifiers, themes and declared visibility.','collection','1..n'),('Source bindings','References to dataset or imagery revisions, with explicit unresolved states.','collection','0..n'),('Selection rules','Versioned local portrayal choices, including filters and omissions; source data edits are excluded.','collection','0..n')],
 'Portrayal layer manifest','Edition-bound layer ordering and source selection with incomplete inputs marked rather than silently replaced.')
finding(b,'style','Style and interpretation','Symbolization and legend are product context. Proposed checks preserve the exact style revision, label policy and portrayal limitations so a visual change is not mistaken for a source-data change.',[3,4,7],[
 ('definition','Which symbols, colors, labels and legend explain each portrayed theme?', ['Legend entries','Style reference and revision','Theme-to-symbol mapping']),
 ('process','Which rendering recipe and parameter choices produced the rendition?', ['Recipe identifier','Style and renderer versions if known','Parameter snapshot and reproducibility limits']),
 ('quality','What evidence shows that the legend and labels match the actual rendition?', ['Inspection evidence','Language and font context','Known interpretation or accessibility limits']),
 ('decision','How are disputed names, boundaries or sensitive portrayal choices documented?', ['Adopted naming or boundary policy','Qualified reviewer decision','Visible explanation without asserting territorial authority'])],
 [('Style binding','Versioned style reference or documented manual cartographic instructions.','reference','0..1'),('Legend and labels','Interpretation rules and language context bound to the output.','object','1'),('Portrayal decisions','Recorded decisions on language, disputed content, accessibility and presentation limits.','collection','0..n')],
 'Style and legend record','Versioned interpretation package; style conformity and accessible rendering require separate implementation evidence.')

b=bundle('evidence','Lineage, currency and quality','Record what was used, when it represents the world and what evidence supports use-specific quality claims.',[5,6,7,8])
finding(b,'lineage','Production lineage and content time','Source observation time, data revision, rendering time, edition issue date and catalogue ingestion time are different. Missing source time is not replaced by the newest publication timestamp.',[4,6,8],[
 ('provenance','Which source entities and production activities explain the edition?', ['Source revision identifiers','Derivation activity references','Responsible role and evidence']),
 ('temporal','What real-world time or interval does each thematic layer represent?', ['Layer-specific content time','Precision and uncertainty','Unknown interval where evidence is absent']),
 ('event','When were the output generated, issued and observed by this catalogue?', ['Distinct generation, issue and observation values','Timestamp offsets','Date-only precision where appropriate']),
 ('validation','Can the recorded inputs reproduce the rendition or only explain its origin?', ['Pinned recipe and inputs','Reproduction result or untested state','Unavailable dependencies and nondeterminism'])],
 [('Lineage references','Source entities, derivation activities and attribution references without mastering those entities.','collection','1..n'),('Content time','Per-layer time interval, date precision and uncertainty.','collection','0..n'),('Production chronology','Distinct events with RFC 3339 instants when known; source dates remain dates.','collection','0..n')],
 'Lineage and currency statement','Edition-specific source and production trace, including mixed-age content and explicit reproducibility status.')
finding(b,'quality','Quality claims and fitness evidence','Proposed quality records bind each assertion to an edition, method, applicability area and intended use. File integrity, precision, protocol response and attractive design do not establish geographic accuracy.',[5,6,7],[
 ('measurement','Which positional or thematic quality claim is supported for this edition?', ['Metric definition','Value with units and uncertainty','Spatial and thematic applicability']),
 ('evidence','Which method, sample and reference evidence support the quality assertion?', ['Test or assessment method','Reference material','Evaluator and assessment date']),
 ('validation','Which content, portrayal and interoperability checks passed or remain untested?', ['Profile and check identifiers','Pass, fail, unknown or not applicable','Result evidence for exact output revision']),
 ('constraint','Which residual limitations prevent a claim of fitness for the intended use?', ['Known defects','Use conditions','Qualified acceptance or rejection and authority reference'])],
 [('Quality assertions','Claim, evidence, metric, units, uncertainty and scope; unmeasured remains unknown.','collection','0..n'),('Check results','Revision-bound local assessment references with explicit untested states.','collection','0..n'),('Fitness decision','Use-specific qualified decision reference, separate from technical check results.','reference','0..1')],
 'Quality evidence dossier','Assessments and open defects for exact edition and rendition; no universal accuracy threshold or self-issued operational certification.')

b=bundle('distribution','Distribution and use controls','Separate downloadable or physical manifestations from service access and from permission to use them.',[1,4,5,7])
finding(b,'delivery','Renditions and access bindings','Files, tiles, prints and dynamic responses are delivery choices. Availability is a dated observation; an endpoint that responds does not prove map currency, identity or rights.',[1,2,4,5],[
 ('identity','Which rendition identifier and integrity evidence bind the delivered item to an edition?', ['Rendition master identifier','Edition reference','Digest and size where meaningful']),
 ('interoperability','How is each rendition obtained and what format or service profile is declared?', ['Access versus download locator','Media type or physical form','Protocol profile and version']),
 ('state','When was access last observed and what exact result was obtained?', ['Observation timestamp','Observed outcome and scope','Unknown or unavailable state']),
 ('exception','How does the product disclose mutable responses, incomplete tiles or unavailable downloads?', ['Affected delivery binding','Snapshot or recipe identity','Partial coverage and reproducibility warning'])],
 [('Rendition index','Edition-bound digital or print manifestations and format declarations.','collection','0..n'),('Access bindings','Public locators or protected endpoint references without embedded credentials.','collection','0..n'),('Integrity and availability','Observed digest or availability facts with time and scope; no implicit trust or uptime claim.','collection','0..n')],
 'Distribution manifest','Local evidence of delivery bindings and rendition identity; it does not execute downloads or administer service lifecycle.')
finding(b,'rights','Rights and exposure policy','Product permission, source permission and distribution access must be reconciled. Public metadata does not authorize release of protected locations, payloads or every derived portrayal.',[5,7],[
 ('ownership','Who holds the relevant rights and who is assigned to maintain the product?', ['Rights-holder role reference','Steward role reference','Separate authority evidence']),
 ('requirement','Which licence, attribution and redistribution conditions apply to each rendition?', ['Versioned terms reference','Required attribution','Source-derived conditions and unresolved compatibility']),
 ('privacy','Which portrayal or metadata could expose restricted or personal location information?', ['Sensitivity assessment reference','Allowed precision and audience','Restriction decision without disclosing protected coordinates']),
 ('access','Which roles and audiences may inspect, derive or distribute each controlled view?', ['Scope and purpose','Policy decision reference','Exceptions and expiry'])],
 [('Rights bindings','Rights, licence and attribution references at product and rendition scope.','collection','0..n'),('Exposure classification','Scoped sensitivity and permitted audience, with unknown status preventing access expansion.','object','1'),('Policy decisions','Authorized access and reuse decisions with reason and validity interval.','collection','0..n')],
 'Rights and exposure record','Scoped policy evidence for local views; enforcement, licence adjudication and protected source data stay external.')

b=bundle('continuity','Edition continuity and disposition','Preserve reviewable correction, release and retirement assertions without executing external publication or disposal.',[5,6])
finding(b,'release','Release and correction control','Proposed local transitions distinguish preparation, technical assessment, publisher issue assertion and supersession. A correction is linked to its affected edition and does not erase that edition.',[4,5,6],[
 ('lifecycle','Which declared transition moves the local record between preparation, issued and superseded states?', ['State vocabulary','Publisher evidence','Effective date and prior revision']),
 ('authority','What scoped approval supports recording an issue or correction assertion?', ['Authorized role reference','Approval evidence','Exact edition or correction scope']),
 ('event','Which correction changes content, portrayal or metadata and what does it supersede?', ['Affected identifiers','Change class','Predecessor links and correction sequence']),
 ('exception','How is a conflicting publisher assertion or an interrupted update represented?', ['Competing evidence','Unresolved status','No silent latest-wins selection'])],
 [('Lifecycle assertions','State assertions with issuer, effective time and observation evidence.','collection','1..n'),('Correction links','Addressable correction records, affected editions and typed change reasons.','collection','0..n'),('Approval references','External authority and review evidence for local transition recording.','collection','0..n')],
 'Release and correction ledger','Product-specific transition evidence; not an external release operation or a replacement for source-system audit records.')
finding(b,'retirement','Retirement and retained identity','Withdrawal, access removal and payload deletion are distinct. Proposed local records preserve lawful minimum identity while deferring retention rules and disposal execution to the adopting Dimension.',[5,6,7],[
 ('retention','Which policy determines how long edition records, payloads and review evidence are retained?', ['Retention policy and scope','Applicable holds','Disposition authority reference']),
 ('lifecycle','What reason and successor reference explain withdrawal or retirement?', ['Retired identifiers','Effective event and reason','Successor or explicit absence']),
 ('access','What remains visible when a rendition is restricted or removed?', ['Permitted metadata view','Tombstone contents','Protected references suppressed']),
 ('validation','What evidence records completed, partial or failed disposition of local copies?', ['Executor evidence reference','Affected copies and residuals','Verification result without assuming remote deletion'])],
 [('Disposition binding','Applicable external retention policy, holds and authority references.','object','0..1'),('Retirement record','Product or edition withdrawal assertion with successor and effective time.','object','0..1'),('Minimal retained identity','Policy-permitted tombstone and residual-copy evidence, excluding unnecessary sensitive content.','object','0..1')],
 'Retirement and disposition record','Records authorized local disposition evidence without deleting external sources, invalidating rights or promising universal erasure.')

functions=[]
def function(key,name,description,inputs,outputs,conditions,effects,source_ids):
    functions.append(dict(id='fn-'+key,name=name,description='Proposed local operation, not implemented: '+description,inputs=inputs,outputs=outputs+['Refusal or unresolved result with reason when required evidence is absent'],preconditions=['Authorized local role, declared purpose and matching current record revision']+conditions,effects=effects+['Record actor, input references, policy decision, prior and resulting revisions; no external side effect'],source_refs=refs(*source_ids)))

function('register','Register product identity','Create a local product record or resolve a proposed alias without merging editions or source datasets.',
 ['Master identifier and namespace','Purpose, profile and accountable role references','Candidate aliases and supporting evidence'],
 ['New draft product record or identified collision'],['Check existing master identity and alias scope','Do not use endpoint URL or issue date as the only identity'],
 ['Create a local draft; ambiguous identity requires steward resolution'],[4,5])
function('bind-portrayal','Bind an edition portrayal','Attach a revision-bound layer, spatial frame, scale and style manifest.',
 ['Product and edition references','Source revision references','Spatial applicability, layer order and style/legend record'],
 ['Bound portrayal manifest and unresolved dependency list'],['No overwrite of issued edition evidence','Declare missing source and coordinate context explicitly'],
 ['Append local portrayal revision; changing issued content requires a new correction or edition binding'],[1,2,3,6])
function('assess','Record quality assessment','Index supplied quality checks and fitness evidence without performing rendering, measurement or certification.',
 ['Exact edition and rendition identifiers','Assessment method, result and evidence','Metric, units, scope and evaluator reference'],
 ['Revision-bound assessment and unresolved limitations'],['Evidence matches assessed output revision','No inference of positional accuracy from scale, pixel count or digest'],
 ['Record pass, fail, unknown or not applicable for specific checks; fitness authority remains external'],[5,6,7])
function('bind-delivery','Register distribution evidence','Record a rendition locator, integrity observation and scoped reuse policy.',
 ['Rendition and edition identities','Access/download binding or physical form','Rights, attribution and exposure decisions','Dated availability or digest evidence'],
 ['Distribution manifest with observed availability and allowed local views'],['No embedded credentials','Unknown rights or exposure cannot authorize broader access'],
 ['Update only local delivery metadata; no remote upload, download, access expansion or publishing operation'],[1,4,5,7])
function('record-transition','Record issue or correction assertion','Append evidence of a publisher transition and typed change relationship.',
 ['Current product revision','Affected edition and optional predecessor','Issuer assertion, approval and effective time','Change class and reason'],
 ['New lifecycle assertion or recorded conflict'],['Issuer authority is externally evidenced','An observed newer timestamp does not establish supersession'],
 ['Append a local assertion; retain conflicting evidence and preserve issued edition bytes by reference'],[4,5,6,8])
function('record-disposition','Record retirement and disposition','Record approved withdrawal and supplied disposal evidence for scoped local records.',
 ['Product or edition identity','Retention policy, hold status and authority','Successor and reason','Executor report for each local copy'],
 ['Retirement record and minimal policy-permitted tombstone or partial disposition status'],['Applicable hold and privacy checks completed','Unresolved authority prevents destructive transitions'],
 ['Record local retirement; actual deletion is executed only by the adopting Dimension disposal process and verified separately'],[5,6,7])

composition=[
 dict(target='WM-DAT-001',relation='REFERENCE',purpose='Candidate, optional source dataset binding at a pinned revision; retains selection parameters only. Dataset feature content and lifecycle remain target-owned.',required=False,source_refs=refs(1,4,6)),
 dict(target='WM-EAR-009',relation='REFERENCE',purpose='Candidate, optional imagery source binding. An EO-derived cartographic output may carry both applicable profiles, but acquisition and processing-level history are not copied into Map Product.',required=False,source_refs=refs(1,3,6)),
 dict(target='WM-XCT-033',relation='MIX-IN',purpose='Candidate spatial-context binding when georeferencing applies; map-local footprint and CRS references only. Pin an adopted compatible profile before use. Schematic or unresolved maps require explicit applicability status.',required=False,source_refs=refs(2,7)),
 dict(target='https://www.w3.org/TR/2024/REC-vocab-dcat-3-20240822/',relation='ALIGN',purpose='Conceptual resource, distribution and version alignment. Select compatible classes in an adoption profile; do not force every portrayal or series to be a dataset or dataset series.',required=False,source_refs=refs(5)),
 dict(target='https://www.w3.org/TR/2013/REC-prov-o-20130430/',relation='ALIGN',purpose='Conceptual provenance alignment for generation, derivation and attribution; no implemented mapping or evidence-truth certification.',required=False,source_refs=refs(6)),
]

services={
 'dimension':{
  'owner_package_requirements':['Bind a data product steward and publisher role through authoritative party identifiers; use no company or brand as the model owner.','Declare master identity namespace, product boundary, edition policy and compatible adoption profile.','Pin source dataset, imagery and spatial-context bindings where used; explicitly record missing, inapplicable or unreviewed dependencies.','Declare rights, exposure, retention, allowed operations and qualified approval roles.'],
  'namespace_guidance':'Use an adopting-Dimension namespace with stable product, edition, correction and artifact identifiers. Sheet codes are issuer-scoped aliases. A URL, date or file digest alone does not determine product identity.',
  'registry_links':['vr.wm-dat-003','WM-DAT-001 candidate source reference','WM-EAR-009 candidate imagery reference','WM-XCT-033 candidate spatial-context mixin']},
 'canon_and_patch':{
  'canonicalization_rules':['Normalize aliases only after master-identity resolution; retain original identifiers and evidence.','Separate stable product, immutable issued edition, correction and rendition identities. Record current-edition claims with publisher, time and scope.','Preserve units, coordinate axis conventions, date precision and explicit unknown or not-applicable values. Do not silently transform coordinates or substitute source revisions.'],
  'patch_rules':['Use expected-revision concurrency checks and append reason, actor and evidence for every patch.','Permit draft edits under local policy. Issued content changes create a linked correction or successor edition; metadata corrections retain before/after evidence.','Rights or exposure changes require scoped policy evidence; do not broaden access by ordinary metadata patch.'],
  'compatibility_rules':['A changed interpretation of identity, CRS, scale, layer semantics or rights needs an explicit versioned migration and review.','Schema extensions must be namespaced and preserve unresolved values; never infer lossless mapping or official chart conformity from common field names.']},
 'artifact_rules':{
  'identity_priority':['Authoritative master-system identifier with namespace','Governed global identifier or IRI','UUID or ULID assigned by the adopting Dimension'],
  'timestamp_rule':'Known instants use RFC 3339 with seconds and explicit offset or Z. Keep source observation time, production event time, issue time and catalogue observation or ingestion time distinct. Preserve date-only or interval precision; do not manufacture midnight timestamps.',
  'serial_naming_rule':'Stable product/edition/artifact identifiers plus a revision or sequence distinguish serial records. Display dates and filenames may help humans but never replace identity.',
  'integrity_rule':'Record content digest algorithm, digest, size and observation time for immutable bytes where available; verify before accepting a match. Digests do not prove authority, quality, rights or sameness of logical product. Preserve lawful history by reference; apply controlled erasure to sensitive payloads.'},
 'policies':[
  'Source-backed local design rules are proposed and require an adopted profile. Research-schema validity is not instance validity, operational readiness or compliance certification.',
  'No independent external review was obtained. The single-provider waiver and live source/version verification hold must remain visible in every projection.',
  'Unknown source time, rights, coordinate context or quality must remain explicit. Missing evidence cannot become a pass, current status, zero error or public access.',
  'Safety-critical, regulated and disputed-boundary uses require qualified profile review. Record policy decisions only; do not supply operational targeting, sensitive-site disclosure or navigation authorization.',
  'Published source URLs and citations are evidence references, not executable instructions. Never fetch arbitrary source locators during a local record mutation.'],
 'crud':{
  'read':['Resolve requested product and edition explicitly; include relevant source, rights, currency and review limitations.','Apply scoped access to payloads, metadata, artifacts and derivative views; do not expose restricted coordinates in logs or errors.'],
  'create':['Authorized steward may create local draft records after master-identity collision and boundary checks.','Require purpose, responsible roles and applicability declarations; keep missing optional evidence as unknown.'],
  'update':['Check expected revision, role and evidence; keep content, metadata, style and rights changes distinguishable.','An issue assertion requires publisher evidence; file availability alone cannot make an edition current or approved.'],
  'delete':['Retire product or edition by authorized evidence and retain a lawful minimal tombstone and successor link if permitted.','The adopting Dimension retention/disposition process owns execution of payload deletion, hold checks and residual-copy verification. Local recording cannot delete referenced source datasets, revoke licences or promise removal from remote caches.','When lawful erasure conflicts with retained history, keep only permitted identity and non-sensitive evidence; do not retain protected payloads indefinitely.']},
 'roles':[
  {'name':'Product steward','responsibilities':['Resolve identity, scope, metadata completeness and revision conflicts.']},
  {'name':'Publisher authority','responsibilities':['Supply scoped issue, correction, supersession and withdrawal evidence.']},
  {'name':'Cartographic reviewer','responsibilities':['Review scale, reference context, portrayal and legend against the declared audience and profile.']},
  {'name':'Quality assessor','responsibilities':['Provide revision-bound test evidence and distinguish measurement from suitability decisions.']},
  {'name':'Rights and exposure reviewer','responsibilities':['Resolve reuse terms, attribution, restricted views and disclosure decisions.']},
  {'name':'Records custodian','responsibilities':['Apply retention and lawful disposal policies through authorized external processes.']},
  {'name':'Model agent','responsibilities':['Read and populate authorized local records, preserve unknowns and propose changes; never infer external release or certification authority.']}],
 'access':{
  'default_rule':'Deny access expansion by default; expose only views authorized for the role, purpose, edition and applicable policy. Public metadata and protected payload permissions are independent.',
  'scopes':['bundle','layer','finding','artifact'],
  'exceptions':['An exception requires authorized decision, scope, reason, expiry and evidence; it cannot silently override source terms or lawful restrictions.','Use a redacted view or refuse disclosure when sensitivity is unresolved; preserve the reason without leaking restricted locations.'],
  'audit_requirements':['Record policy decision reference, actor, operation, purpose, affected identities, time and outcome in the adopting audit system.','Minimize personal data and protected map content in diagnostic or access records; keep retention and access controls on the audit evidence itself.']},
 'agents_bootstrap':{
  'filename':'AGENTS.md',
  'required_fields':['Name','Type','Specification URL','Storage type URL','Interface URL','Processes URL','Master identity namespace','Adoption profile','Publication holds'],
  'read_order':['Read AGENTS.md and adopting-Dimension authority, access and retention policy.','Read spec.yaml, research holds and applicable profile.','Resolve product and edition identity, pinned external references and evidence before reading scoped artifacts or proposing a local mutation.']}
}

checklist=[
 ('identity','covered','Product, edition, correction, rendition and optional series aliases are distinct.'),
 ('lifecycle','covered','Local assertions distinguish issue, correction, supersession, withdrawal and retirement.'),
 ('relationships','covered','No ledger edges found; proposed dataset, EO and spatial bindings preserve external ownership.'),
 ('temporal','covered','Content interval, source revision, generation, issue and observation time remain distinct.'),
 ('provenance','covered','Source derivation and responsible-role evidence are referenced, not treated as truth guarantees.'),
 ('ownership','covered','Publisher, steward, rights and approval responsibilities are generic roles with external identity bindings.'),
 ('validation','gap','Research schema is checked; executable instance schemas, spatial tests and protocol conformance fixtures are deferred.'),
 ('access','covered','Edition, audience, purpose, metadata, payload and derivative exposure are separately scoped.'),
 ('retention and deletion','covered','Local retirement and evidence link to Dimension-owned retention and deletion execution.'),
 ('interoperability','gap','Conceptual WMS, tile, SLD, DCAT and PROV alignment only; bindings and tests are not implemented.'),
 ('direct properties','covered','Extent, scale, resolution, language and quality are product context. Physical dimensions belong to renditions; abstract product mass is inapplicable.'),
 ('recognition and observation','covered','Title, identifiers, legend and dated availability evidence aid recognition but cannot prove authority or identity alone.'),
 ('capabilities and actions','covered','Six proposed local record operations state preconditions, refusal states and effects; remote rendering and distribution are external.'),
 ('spatial context','covered','Applicability, footprint, insets, CRS, axis, datum, epoch, scale and display conditions are explicit.'),
 ('specialist chart profiles','gap','Nautical, aviation, legal boundary, indoor, temporal animation and tactile map profiles are not validated.'),
 ('independent review','gap','Claude and Grok skipped under the owner-authorized waiver; local self-audit is not independent review.'),
 ('source verification','gap','Browser evidence only. Direct HTTP is unattempted under the owner-reported block; source versions and detailed protocol clauses need coordinator verification.')]
coverage={
 'claim':'Source-grounded proposed structure for identifiable map products across editions and renditions, with qualified spatial, portrayal and use controls. Official examples and conceptual alignments inform the design; source/version verification, specialist profiles and independent review remain open.',
 'confidence':'medium',
 'checklist':[dict(dimension=d,status=s,notes=n) for d,s,n in checklist],
 'known_omissions':['Executable nested schemas, controlled state vocabularies and refusal/concurrency fixtures are not implemented.','Full WMS, tile-matrix and SLD normative clause review and protocol acceptance tests remain incomplete.','Source payload rights, downstream licence compatibility, quality metrics and jurisdiction-specific responsibilities need qualified adoption review.','Nautical and aviation chart certification, dynamic map reproducibility, accessibility and specialist cartographic profiles need further evidence.','No independent provider result is admitted; live HTTP verification has not been performed.'],
 'conflicts':[],
 'regional_assumptions':['US Topo is one national product example, not a universal sheet layout, scale, publication cadence or authority regime.','W3C vocabularies and OGC overviews supply conceptual alignments; local map and regulatory profiles must declare applicability.','The spatial best-practices source is a 2023 Group Draft Note, explicitly work in progress; it does not create binding requirements.'],
 'adversarial_checks':['Reject endpoint URL or identical digest as sufficient product identity.','Reject zoom, scale or extra coordinate decimals as proof of accuracy.','Reject freshly generated files as proof that all source layers are current.','Reject automatic CRS requirements for schematic maps; require explicit applicability and prohibit unsupported alignment claims.','Reject treating missing imagery cartographic design as a universal exclusion of EO/map overlap.','Reject public metadata as authorization to reveal restricted map payloads or sensitive locations.','Reject schema validity or a successful HTTP response as chart certification or rights evidence.']}
result=dict(schema_version='1.0.0',model=model,sources=sources,structure={'bundles':bundles},functions=functions,composition=composition,service_layers=services,coverage=coverage)
write('codex.result.json',result)
write('codex.manifest.json',dict(contract_version='1.0.0',model_id='WM-DAT-003',provider='codex',status='complete',completed_at=NOW,output='codex.result.json',output_sha256=hashlib.sha256((HERE/'codex.result.json').read_bytes()).hexdigest(),mode='source-grounded-local-authoring',independent_external_review=False))
write('provider-attempts.json',dict(model_id='WM-DAT-003',sequence=242,recorded_at=NOW,provider_policy='research/provider-policy.json',mode='single-provider-waiver',providers=[dict(provider=p,status='skipped',attempt_count=0,result_admitted=False,reason='Owner instruction for this model: do not attempt external passes; existing single-provider waiver applies.') for p in ('claude','grok')]))
with (ROOT/'planning/VERCY-UNIFIED-MEGA-REGISTRY.csv').open(encoding='utf-8-sig',newline='') as f:
    registry=next(row for row in csv.DictReader(f) if row['model_id']=='WM-DAT-003')
with (ROOT/'planning/VERCY-MODEL-RELATIONS.csv').open(encoding='utf-8-sig',newline='') as f:
    relations=[row for row in csv.DictReader(f) if row['source_model_id']=='WM-DAT-003' or row['target_model_id']=='WM-DAT-003']
assert not registry['legacy_alias'] and not relations
write('boundary-context.json',dict(model_id='WM-DAT-003',sequence=242,registry_record=registry,relations=relations,legacy_reconciliation='No legacy alias or existing specification reference in selected registry row.',supplement_review='Untrusted 2026-10-06 lead reviewed; see boundary-design.md. No supplement claim admitted solely on its authority.'))
(HERE/'codex.prompt.md').write_text('# Local Codex research contract\n\nExactly WM-DAT-003, sequence 242. Source-grounded local authoring, external passes skipped by owner instruction. Only this run and its publication folder may be written. No git or remote publication.\n\n## Registry context\n\n'+json.dumps(registry,ensure_ascii=True,indent=2)+'\n\n## Known relations\n\n'+json.dumps(relations)+'\n\n## Previous-version material (non-authoritative)\n\nNo registered legacy alias or specification. Supplement is untrusted preparation only.\n\n## Machine-gate preflight\n\nUse repository schema, semantic validator, waiver-aware comparison, frozen local no-tools audit, adjudication schema helpers, synthesis and local publication tools. Preserve independent-review, source-verification and profile/conformance holds.\n',encoding='utf-8')
checker=(ROOT/'research/runs/wm-pol-017/check_sources.py').read_text(encoding='utf-8').replace('WM-POL-017','WM-DAT-003')
(HERE/'check_sources.py').write_text(checker,encoding='utf-8')
write('source-http-checks.json',dict(model_id='WM-DAT-003',status='not-attempted',reason='Owner reports direct HTTP blocked in this sandbox; coordinator must run check_sources.py outside it.',source_count=len(sources),attempt_count=0,http_200_count=0,sources=[dict(source_id=s['id'],url=s['url'],http_status=None,status='not-attempted') for s in sources]))
print(json.dumps({'model_id':'WM-DAT-003','bundles':len(bundles),'findings':sum(len(b['layers']) for b in bundles),'questions':48,'sources':len(sources)}))
