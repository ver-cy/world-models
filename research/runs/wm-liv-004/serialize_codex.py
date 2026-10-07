"""Serialize the source-grounded WM-LIV-004 proposal; writes only this run."""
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

sources = []
def source(n, title, org, url, version, kind, relevance):
    sources.append(dict(id=f'SRC-{n:03d}', title=title, organization=org, url=url,
        version_or_date=version, source_type=kind, primary_source=True,
        authority_tier=1 if kind in ('standard','ontology') else 2, accessed_at=NOW, relevance=relevance))
source(1, 'Land Cover Classification System - Classification concepts and user manual',
    'Food and Agriculture Organization of the United Nations',
    'https://www.fao.org/4/y7220e/y7220e06.htm', '2005 manual; Chapters 2 and 3', 'public-authority',
    'Land cover versus land use; geographically explicit classification and diagnostic criteria. Source informs proposed boundaries; it does not prescribe this model.')
source(2, 'National Vegetation Classification Standard, Version 2',
    'Federal Geographic Data Committee',
    'https://www.fgdc.gov/standards/projects/vegetation/NVCS_V2_FINAL_2008-02.pdf',
    'FGDC-STD-005-2008; February 2008', 'standard',
    'Vegetation classification, field plot metadata, strata and assignment records. Selected sections and Appendices D and K reviewed; United States profile, not a universal classifier.')
source(3, 'Product User Manual LAI FAPAR FCOVER Version 2.0, 300 m',
    'Copernicus Land Monitoring Service',
    'https://land.copernicus.eu/en/technical-library/product-user-manual-fraction-of-green-vegetation-cover-300m-version-2/@@download/file',
    'CGLOPS1_PUM_LAI300m-V2.0; issue I1.20; 2026-07-16', 'first-party-doc',
    'Green cover definition, product encoding, temporal support, quality masks and validation context. Browser PDF issue differs from an older indexed excerpt; byte pin remains pending.')
source(4, 'Monitoring Manual for Grassland, Shrubland, and Savanna Ecosystems, Volume 1: Core Methods, Second Edition',
    'Bureau of Land Management',
    'https://www.blm.gov/sites/default/files/docs/2022-04/TR_1734_8_vol1_508.pdf',
    'Second edition, 2017; official indexed line-point intercept excerpt only', 'public-authority',
    'Selected indexed guidance distinguishes foliar and basal cover and describes species hit handling. Full PDF browser retrieval failed; broader manual conformance is not claimed.')
source(5, 'Semantic Sensor Network Ontology', 'World Wide Web Consortium',
    'https://www.w3.org/TR/2017/REC-vocab-ssn-20171019/', 'W3C Recommendation 2017-10-19', 'ontology',
    'Observation, feature of interest, procedure, result and phenomenon time separate the cover unit from measurement events. Pinned historical edition, not a latest-version claim.')
source(6, 'PROV-O: The PROV Ontology', 'World Wide Web Consortium',
    'https://www.w3.org/TR/2013/REC-prov-o-20130430/', 'W3C Recommendation 2013-04-30', 'ontology',
    'Entity, activity, attribution, derivation and revision links support evidence lineage. Local governance and operation rules are proposed design, not PROV conformance.')
source(7, 'Current Best Practices for Generalizing Sensitive Species Occurrence Data',
    'Global Biodiversity Information Facility',
    'https://docs.gbif.org/sensitive-species-best-practices/master/en/', 'Chapman 2020; living documentation URL', 'first-party-doc',
    'Sensitivity assessment, generalization and disclosure by combination support proposed controls for vegetation products that reveal linked sensitive occurrences.')
source(8, 'Rangeland fractional components across the western United States from 1985 to 2018',
    'United States Geological Survey',
    'https://www.usgs.gov/publications/rangeland-fractional-components-across-western-united-states-1985-2018',
    '2021-02-23 publication landing page and abstract', 'scientific',
    'Regional example of fractional component time series and cover change. Article full text and data were not evaluated; no regional trend is generalized here.')

model = dict(registry_id='vr.wm-liv-004', model_id='WM-LIV-004', name='Vegetation Cover', entry_kind='entity',
    purpose='Describe vegetation cover for an explicitly delimited area through dated, method-qualified observations, classifications and revisions.',
    scope_statement='One governed vegetation cover unit is the root: a mapped stand, fixed reporting area or grid support with persistent identity and versioned extent. Observations, component estimates and class assertions describe that unit at stated times. A map collection references multiple units; a measurement event is not the unit itself. This is a proposed research specification, not an implemented monitoring or management system.',
    in_scope=[
        'Cover unit identity, spatial support, extent versions and split or merge continuity.',
        'Natural, semi-natural and managed vegetation including cultivated and urban cover as observed physical cover, with explicit terrestrial or wetland applicability.',
        'Metric definitions, units, fractions, canopy strata, component overlap and unknown or nonvegetated observations.',
        'Field and remote observation references, uncertainty, seasonality, change evidence, derivation and controlled disclosure.'
    ],
    out_of_scope=[
        'Taxon naming and synonymy, organism identity, species population demography and occurrence master records.',
        'Ecosystem functioning, habitat suitability, land title, land-use authority and agricultural operation execution.',
        'Taxon conservation assessments, protected listings and collection or trade permissions.',
        'Carbon accounting, biomass estimation and ecological health diagnosis from cover alone; aquatic or marine vegetation methods without a separately reviewed profile.',
        'Sensor operation, field access authorization, restoration execution and autonomous intervention in vegetation.'
    ], boundary_notes=[])
for neighbor, distinction, sr in [
    ('WM-LIV-001 Taxon; WM-LIV-002 Organism Individual; WM-LIV-003 Population', 'Reference diagnostic taxa, individuals or population evidence; species cover is not a count or demographic census. P6 taxonomy and population masters are delegated.', refs(2,5)),
    ('WM-LIV-006 Ecosystem / Biome; WM-LIV-010 Habitat', 'Reference ecosystem and habitat context. A cover change does not establish ecosystem condition, habitat suitability or biodiversity outcome.', refs(1,8)),
    ('WM-ACT-011 Agriculture Operation', 'Managed and crop cover remains observable here; planting, harvest, inputs and work authorization remain in the operation model.', refs(1,2)),
    ('WM-PLC-001 Terrain / Landform; WM-PLC-003 Water Body; WM-EAR-003 Soil; WM-EAR-005 Natural Hazard', 'Reference substrate, relief, hydrology and disturbance context. Correlation does not prove a causal effect and this model does not manage their lifecycles.', refs(1,8)),
    ('WM-LIV-022 Conservation Status Assessment; WM-XCT-003 Projection / Disclosure Policy', 'Reference assessment and disclosure rules without adjudicating legal protection or owning the policy engine. Publication of cover can expose sensitive taxon localities.', refs(7)),
    ('Legacy P6 Flora & Vegetation and unreviewed supplement', 'Retain stand geometry, type, cover, height, layering and evidence. Reject the combined flora register boundary, mandatory single class, automatic taxon repointing and unsupported conformance or wildcard imports.', refs(1,2,6))
]: model['boundary_notes'].append(dict(neighbor=neighbor, distinction=distinction, source_refs=sr))

bundles=[]
def bundle(key, name, description, rationale, sr):
    value=dict(id='bundle-'+key,name=name,description=description,rationale=rationale,source_refs=sr,layers=[])
    bundles.append(value)
    return value
def finding(b, key, name, description, sr, qs, elements, artifact):
    fid='finding-'+key
    ds=[]
    for i,(field,kind,card,desc) in enumerate(elements,1):
        ds.append(dict(id=f'{fid}-data{i:02d}',name=field,description=desc,value_kind=kind,cardinality=card,required=card in ('1','1..n'),source_refs=sr))
    value=dict(id=fid,name=name,description=description,source_refs=sr,
        questions=[dict(id=f'{fid}-q{i:02d}',text=q,kind=kind,answer_data=fields) for i,(q,kind,fields) in enumerate(qs,1)],
        data_elements=ds,artifacts=[dict(id=f'{fid}-artifact',name=artifact,
            description='Versioned evidence for '+name.lower()+'. Retain the cited inputs, author role, review state and applicable access label; a digest establishes byte integrity only.',
            media_or_form=['Structured record','Human-readable evidence view'],serial=True,
            identity_strategy='Authoritative master-system identifier first; otherwise governed IRI, then assigned UUID. Artifact revisions have separate identifiers linked to the cover unit and predecessor; dates and filenames are not identities.',source_refs=sr)],inline_only_rationale=None)
    b['layers'].append(dict(id='layer-'+key,name=name+' context',description=description,source_refs=sr,findings=[value]))

b=bundle('unit','Cover unit and spatial support','Identify the vegetation subject and the area over which observations have meaning.','Changing measurements require an explicit subject and denominator.',refs(1,2,5))
finding(b,'identity','Unit identity and continuity',
    'Proposed entity root with an adopting steward and a declared identity policy. A stand, reporting area and grid cell are different support kinds; their identifiers must not be interchanged. Zero observed cover can be a valid state of a monitored area.',refs(2,5,6),[
    ('Which master identifier and support kind define this vegetation cover unit?','identity',['unit-id','support-kind','master-reference']),
    ('Which steward controls revisions, and how is that role distinguished from land ownership?','ownership',['steward-role','authority-reference','land-holder-reference']),
    ('When extent changes, what rule preserves the unit or creates successor units?','lifecycle',['continuity-rule','predecessor-references','successor-references'])], [
    ('unit-id','identifier','1','Persistent identifier in the adopting namespace; distinct from observation and product IDs.'),
    ('support-kind','code','1','Stand, fixed area or grid support, with a pinned local definition.'),
    ('master-reference','reference','1','Authoritative record system and version binding.'),
    ('steward-role','reference','1','Ecology data steward role, not a named company or presumed landowner.'),
    ('authority-reference','reference','1','Local mandate for record curation; does not authorize field entry.'),
    ('land-holder-reference','reference','0..1','Optional external tenure reference; never inferred from data custody.'),
    ('continuity-rule','text','1','Reviewed conditions for correction, split, merge and retirement.'),
    ('predecessor-references','collection','0..n','Versioned predecessor links with relationship type.'),
    ('successor-references','collection','0..n','Successor links; unresolved lineage explicitly flagged.')], 'Cover unit identity record')
finding(b,'extent','Extent and denominator',
    'Record geometry and its spatial interpretation independently of a displayed map. A plot footprint, sensor pixel and reporting polygon need an explicit support relation before estimates can be transferred.',refs(1,2,3,5),[
    ('What extent version, coordinate reference system and area denominator apply to the estimate?','spatial',['extent-reference','spatial-reference','denominator']),
    ('How does the observation footprint relate to the reporting unit, including partial coverage?','relationship',['support-relation','valid-area-fraction']),
    ('Which scale, location uncertainty and edge treatment limit this mapped boundary?','quality',['mapping-scale','position-uncertainty','edge-rule'])], [
    ('extent-reference','reference','1','Versioned polygon, plot or grid definition, including geometry validation state.'),
    ('spatial-reference','object','1','CRS identifier, axis order, grid alignment and relevant transformation version.'),
    ('denominator','quantity','1','Area, unit, area computation method and masks used for the reported fraction.'),
    ('support-relation','object','1','Links observation footprint to root extent; identify sampling, overlap or aggregation.'),
    ('valid-area-fraction','number','0..1','Fraction of denominator with accepted evidence; missing differs from zero.'),
    ('mapping-scale','object','0..1','Resolution, minimum mapping unit and intended scale.'),
    ('position-uncertainty','quantity','0..1','Location error with units and stated confidence or unknown reason.'),
    ('edge-rule','text','1','Treatment of mixed pixels, partial cells and polygon boundaries.')], 'Spatial support record')

b=bundle('classification','Vegetation identity and components','Represent class assertions and diagnostic components without owning taxonomies.','Cover structure and class concepts require separate evidence and versioning.',refs(1,2,8))
finding(b,'class','Class assertion',
    'Attach a dated assignment to a versioned external vegetation scheme. Keep uncertain, mosaic and competing assignments; a new scheme edition is not automatically an ecological change.',refs(1,2,6),[
    ('Which scheme, edition, class and diagnostic criteria support this assignment?','classification',['scheme-reference','class-reference','assignment-evidence']),
    ('How are mixed cover, unclassified areas and competing interpretations represented?','exception',['assignment-state','alternatives']),
    ('Which crosswalk preserves or loses meaning when translating this class?','interoperability',['crosswalk-reference','mapping-loss'])], [
    ('scheme-reference','reference','1','Pinned scheme and edition; no wildcard import.'),
    ('class-reference','reference','0..n','One or more class concepts; absence requires assignment-state.'),
    ('assignment-evidence','object','1','Assessor role, date, criteria, supporting observations and confidence.'),
    ('assignment-state','code','1','Assigned, provisional, disputed, mixed or unknown in the local profile.'),
    ('alternatives','collection','0..n','Competing class assertions retained with provenance.'),
    ('crosswalk-reference','reference','0..1','Versioned mapping with direction and applicable scale.'),
    ('mapping-loss','text','0..1','Unmapped or broader/narrower meanings; never silently treated as equivalence.')], 'Classification assertion record')
finding(b,'components','Components and diagnostic taxa',
    'Describe life forms, vegetation components and diagnostic taxon references. Nested components and vertical overlap are not a mutually exclusive partition unless the adopted protocol says so.',refs(1,2,4,8),[
    ('Which life forms or component definitions were actually assessed?','composition',['component-definitions','assessment-scope']),
    ('Which diagnostic taxon references support vegetation recognition without becoming local taxon masters?','evidence',['taxon-references','identification-confidence']),
    ('Which components are nested or overlapping, and which form an exclusive area partition?','constraint',['overlap-rule','partition-members'])], [
    ('component-definitions','collection','1..n','Versioned meanings for tree, shrub, herbaceous or other profiled components.'),
    ('assessment-scope','text','1','Included living, senescent, nonvascular or other material and stated exclusions.'),
    ('taxon-references','collection','0..n','External concept IDs and evidence pointers, with unknown taxa allowed.'),
    ('identification-confidence','object','0..1','Determination method, assessor and uncertainty; no forced species resolution.'),
    ('overlap-rule','text','1','Whether components are nested, overlapping or exclusive, with method basis.'),
    ('partition-members','collection','0..n','Only components demonstrably sharing an exclusive denominator may be summed.')], 'Component definition and recognition record')

b=bundle('properties','Cover and vertical structure','Qualify the physical properties of cover and canopy strata.','A quantity requires a named measurand and support; different cover measures are not substitutes.',refs(2,3,4))
finding(b,'cover','Cover measurement semantics',
    'Distinguish green projected cover, canopy, foliar and basal cover. Retain original coding and units. A bounded union fraction differs from the sum of overlapping species or strata estimates; leaf area index and greenness indices are not cover fractions.',refs(2,3,4),[
    ('Which cover definition, viewing convention and material state does the value measure?','definition',['measurand','measurement-convention']),
    ('What value, unit, raw code and uncertainty were reported under that definition?','measurement',['cover-value','raw-value','uncertainty']),
    ('Which range and overlap checks apply, and how are no-data and true zero distinguished?','validation',['value-state','range-rule','overlap-check'])], [
    ('measurand','reference','1','Pinned cover property definition; an index or leaf area is a separate property.'),
    ('measurement-convention','object','1','Projection, foliar or basal convention; material state, strata and denominator.'),
    ('cover-value','quantity','0..1','Normalized estimate with explicit fraction or percent unit and method.'),
    ('raw-value','object','0..1','Original code, scale, offset, bounds and source product version.'),
    ('uncertainty','object','0..1','Interval or error estimate with method and confidence; unknown explicitly permitted.'),
    ('value-state','code','1','Observed, estimated, missing, masked or invalid; missing is never coerced to zero.'),
    ('range-rule','text','1','Union fraction is 0 to 1 or 0 to 100 percent; other metrics follow their definitions.'),
    ('overlap-check','text','1','No universal sum-to-100 test for overlapping species, nested components or strata.')], 'Cover estimate record')
finding(b,'strata','Canopy height and strata',
    'Retain vertical structure with per-stratum definitions, cover and height evidence. Height class thresholds and growth form conventions depend on the chosen scheme and method.',refs(1,2,5),[
    ('Which vertical strata and height boundaries were distinguished in this observation?','composition',['strata','height-boundaries']),
    ('How was canopy height estimated, and what statistic, unit and uncertainty describe it?','measurement',['height-estimate','height-method']),
    ('Which lower strata were unobservable or omitted, and what can the available canopy evidence support?','constraint',['visibility-limits','inference-limits'])], [
    ('strata','collection','0..n','Stable local stratum IDs, cover estimates and referenced life forms.'),
    ('height-boundaries','object','0..1','Scheme-specific height classes and units, preserving open intervals.'),
    ('height-estimate','quantity','0..n','Height statistic and uncertainty for a named stratum and time.'),
    ('height-method','reference','0..1','Observation procedure, instrument and processing reference.'),
    ('visibility-limits','text','1','Observed, occluded, not sampled or inapplicable strata distinguished.'),
    ('inference-limits','text','1','No conversion of cover or height alone into biomass, carbon or ecological condition.')], 'Vertical structure record')

b=bundle('observation','Field and remote evidence','Describe how observations were obtained and linked to the cover unit.','Method and temporal support are necessary to interpret any estimate.',refs(2,3,4,5))
finding(b,'field','Field sampling evidence',
    'Reference field protocols and retained observations; do not prescribe a universal survey method. Proposed records distinguish sampling design from cover calculation and preserve protocol deviations.',refs(2,4,5),[
    ('Which sampling design, plot or transect and protocol version produced this field estimate?','process',['sampling-design','sample-reference','protocol-reference']),
    ('Which observer, raw hits or estimates and timing support the recorded result?','provenance',['observer-reference','raw-evidence','observation-time']),
    ('What access authority, exclusions and protocol deviations constrain the field evidence?','authority',['field-access-reference','deviations'])], [
    ('sampling-design','object','1','Selection design, replication, sample support and target population of areas.'),
    ('sample-reference','reference','1..n','Plot, transect or other support identifiers linked to the cover unit.'),
    ('protocol-reference','reference','1','Versioned field method, including hit and overlap conventions.'),
    ('observer-reference','reference','1','Attributed observer or team role with restricted personal details.'),
    ('raw-evidence','reference','1..n','Original field records or documented visual estimates; retain inaccessible status.'),
    ('observation-time','object','1','Time or interval and precision; never invent seconds for a date-only survey.'),
    ('field-access-reference','reference','0..1','Authorization managed elsewhere; data receipt does not grant land entry.'),
    ('deviations','collection','0..n','Missed samples, changed protocol, excluded areas and effect on interpretation.')], 'Field observation evidence record')
finding(b,'remote','Remote product observation',
    'Record product identity and processing context before decoding an estimate. A composite date does not mean every pixel was observed at that instant, and a remote product may exclude water or obscured surfaces.',refs(3,5,6),[
    ('Which dataset release, sensor inputs and processing lineage produced the raster estimate?','provenance',['product-reference','input-references','processing-reference']),
    ('What acquisition interval, composite support and result time apply to this product value?','temporal',['acquisition-window','composite-window','result-time']),
    ('How do quality flags, scale factors and missing-value codes control acceptance of the pixel?','quality',['encoding-profile','quality-flags','acceptance-rule'])], [
    ('product-reference','reference','1','Dataset version, granule or tile ID, variable and resolution.'),
    ('input-references','collection','0..n','Sensor and acquisition identifiers where available; otherwise declared gap.'),
    ('processing-reference','reference','1','Algorithm release and processing activity with input lineage.'),
    ('acquisition-window','object','0..1','Actual contributing times if available; distinguish unknown from nominal time.'),
    ('composite-window','object','1','Nominal date, temporal interval and product-specific support semantics.'),
    ('result-time','timestamp','0..1','Result generation time with precision and explicit offset.'),
    ('encoding-profile','object','1','Product-specific scale, offset, unit and missing-code interpretation.'),
    ('quality-flags','object','1','Raw flags and decoded meanings with versioned definitions.'),
    ('acceptance-rule','text','1','Explicit mask and quality criteria; excluded pixels stay missing, not zero.')], 'Remote observation provenance record')

b=bundle('assessment','Quality and temporal interpretation','Assess fitness of evidence and the meaning of observed differences.','Measurement disagreement and changing methods can mimic ecological change.',refs(2,3,5,8))
finding(b,'quality','Validation and fitness for use',
    'Track validation evidence and limitations separately from structural schema validity. Local comparison checks are proposed; neither a source product label nor this research validator establishes accuracy for every unit.',refs(2,3,5),[
    ('What reference observations and spatial or temporal matching support an accuracy claim?','validation',['reference-evidence','matchup-design']),
    ('Which bias, uncertainty and representativeness limits affect this intended use?','quality',['error-summary','use-limits']),
    ('How are contradictory field and remote estimates retained and resolved?','decision',['conflict-record','review-decision'])], [
    ('reference-evidence','reference','0..n','Independent reference observations where available, with provenance.'),
    ('matchup-design','object','0..1','Sampling, support compatibility, time matching and independence rationale.'),
    ('error-summary','object','0..1','Metric, units, interval, sample size and method; unknown allowed.'),
    ('use-limits','text','1','Permitted interpretation scale and extrapolation limits, including geographic scope.'),
    ('conflict-record','collection','0..n','Competing values retained with methods and discrepancy explanations.'),
    ('review-decision','object','1','Accepted, provisional or rejected for a specified use, reviewer and evidence.')], 'Fitness and validation assessment')
finding(b,'change','Seasonality and change interpretation',
    'Compare compatible observations while separating seasonal variation, physical change, reclassification and processing revisions. Disturbance references are explanatory hypotheses unless supported by additional evidence.',refs(1,3,6,8),[
    ('Which observation intervals, seasonal states and spatial supports are comparable?','temporal',['baseline-reference','comparison-reference','comparability']),
    ('What change estimate and uncertainty remain after method and classification differences are accounted for?','measurement',['change-estimate','method-breaks']),
    ('Which disturbance or management evidence supports a proposed explanation, and what remains unknown?','event',['event-references','causal-status'])], [
    ('baseline-reference','reference','1','Versioned baseline observation with time, metric and footprint.'),
    ('comparison-reference','reference','1','Versioned comparison observation or series.'),
    ('comparability','object','1','Season, extent, units, masks, metric and method compatibility or refusal reason.'),
    ('change-estimate','object','0..1','Difference and units, such as percentage points, with uncertainty and significance basis.'),
    ('method-breaks','collection','0..n','Sensor, algorithm, class or sampling changes and any reviewed harmonization.'),
    ('event-references','collection','0..n','External disturbance or management events with spatial and temporal relation.'),
    ('causal-status','code','1','Observed association, supported attribution, disputed or unknown; never inferred from timing alone.')], 'Change comparison and interpretation record')

b=bundle('governance','Record lineage and release','Govern revisions, derivations and safe projections of cover evidence.','Reusable vegetation data needs traceable history and context-specific disclosure.',refs(2,6,7))
finding(b,'revision','Revision, custody and retirement',
    'Proposed record states distinguish draft, reviewed, superseded and retired. Revising geometry, class or estimates preserves lineage; retiring a record is not an assertion that vegetation physically disappeared.',refs(2,6),[
    ('Which inputs, activity and accountable role explain this record revision?','provenance',['revision-id','derivation','responsible-role']),
    ('Which review, concurrency and supersession rules govern acceptance of the revision?','lifecycle',['record-state','revision-preconditions']),
    ('What retention decision governs removal of payloads and continuity of references?','retention',['retention-policy','disposition-record'])], [
    ('revision-id','identifier','1','Immutable revision identifier distinct from persistent unit identity.'),
    ('derivation','collection','1..n','Input versions, activities and predecessor links; a first record cites source evidence.'),
    ('responsible-role','reference','1','Accountable curator or reviewer role.'),
    ('record-state','code','1','Draft, reviewed, superseded or retired, with rationale and effective time.'),
    ('revision-preconditions','object','1','Expected previous version, authority, evidence and review conditions.'),
    ('retention-policy','reference','1','Adopting policy with periods, lawful holds and sensitive-data limits.'),
    ('disposition-record','object','0..1','Authorized payload deletion or retirement, minimal tombstone and downstream notices.')], 'Revision and disposition record')
finding(b,'release','Aggregation and controlled disclosure',
    'A proposed derived statistics or generalized map view retains its denominator, license and provenance. Sensitive locality and contributor information may remain inferable through joins or repeated releases; release is a governed decision.',refs(2,3,6,7),[
    ('How are compatible units weighted and missing or overlapping areas handled in cover statistics?','process',['aggregation-rule','coverage-accounting']),
    ('Which disclosure policy and sensitivity assessment govern the proposed audience and resolution?','access',['disclosure-policy','sensitivity-review','audience']),
    ('Which attribution, license and derivation metadata accompany the released projection?','requirement',['reuse-terms','projection-reference','release-decision'])], [
    ('aggregation-rule','object','1','Profiled area weighting, metric compatibility, geometry overlap and uncertainty treatment.'),
    ('coverage-accounting','object','1','Total, valid and excluded area; no silent filling or double counting.'),
    ('disclosure-policy','reference','1','External versioned policy; proposed view never expands source access rights.'),
    ('sensitivity-review','object','1','Locality, contributor, community knowledge and join-based inference assessment.'),
    ('audience','code','1','Authorized audience and purpose of this view.'),
    ('reuse-terms','object','1','License, attribution, redistribution terms and unresolved permissions.'),
    ('projection-reference','reference','0..1','Separate derived artifact with parent IDs, method, generalization and version.'),
    ('release-decision','object','1','Reviewer, authority, approved scope or refusal; this specification does not execute release.')], 'Projection and disclosure decision record')

functions=[]
def function(key,name,description,inputs,outputs,preconditions,effects,sr):
    functions.append(dict(id='function-'+key,name=name,description='Proposed, unimplemented local operation. '+description,inputs=inputs,outputs=outputs,preconditions=preconditions,effects=effects,source_refs=sr))
function('register','Register a cover unit','Establish identity and the initial spatial support without asserting tenure or a class.',
    ['Master reference or assigned identifier','Support kind and extent','Steward mandate and evidence'],
    ['Draft cover unit record or refusal with unresolved identity reasons'],
    ['Authorized curator','No duplicate master identity','Extent and denominator interpretable'],
    ['Create draft record and provenance; no external registry or physical-world action'],refs(2,5,6))
function('attach','Attach a cover observation','Link source evidence and preserve original metric, raw encoding and missingness.',
    ['Cover unit and expected revision','Observation, method, support and time','Quality and provenance metadata'],
    ['Linked observation or quarantine report'],
    ['Authorized editor','Source reuse permitted','Method and support binding present; unknowns explicitly labelled'],
    ['Append attributable draft observation; keep original value and access restrictions'],refs(3,4,5,6))
function('assess','Assess local estimate consistency','Check required context, metric ranges, masks and applicability without certifying scientific accuracy.',
    ['Observation record','Pinned profile and evidence references'],
    ['Issue report with accepted, provisional or rejected-for-use recommendation'],
    ['Readable evidence and explicit profile','Distinguish union fractions from overlapping component sums'],
    ['Record validation evidence; leave disputed source observations intact'],refs(2,3,4,5))
function('compare','Prepare a change comparison','Compare compatible support and metric pairs with uncertainty and break flags.',
    ['Baseline and later observation revisions','Season and support compatibility rules'],
    ['Comparison record or non-comparable refusal'],
    ['Unit and masks reconciled','Metric, unit and method compatible or documented harmonization reviewed'],
    ['Create derived comparison; no causal or conservation conclusion without separate evidence'],refs(1,3,6,8))
function('revise','Propose a unit revision','Record correction, split, merge or retirement lineage without changing neighbor masters.',
    ['Expected current revision','Proposed change and evidence','Curator authority and retention policy'],
    ['Reviewable revision proposal or concurrency/authority refusal'],
    ['Permission to edit','Predecessor resolvable','Continuity policy explicit'],
    ['Create new proposed revision and successor links; no destructive overwrite'],refs(2,6))
function('project','Prepare a governed projection','Create a local candidate summary or generalized view for authorized review.',
    ['Accepted compatible observations','Denominator and aggregation rules','Audience, license and disclosure policy'],
    ['Candidate projection plus provenance and disclosure checks, or refusal'],
    ['Read access and reuse terms valid','Geometry overlap and missing area accounted for','Sensitivity and inference review required before release'],
    ['Write local derived candidate; no public release or access expansion is executed'],refs(3,6,7))

composition=[]
def link(target,relation,purpose,sr):
    composition.append(dict(target=target,relation=relation,purpose='Proposed optional binding, not a frozen registry edge. '+purpose,required=False,source_refs=sr))
for target,purpose,sr in [
    ('WM-LIV-001','Reference taxon concepts used as diagnostic evidence; nomenclature remains external.',refs(2)),
    ('WM-LIV-003','Reference species population evidence without treating cover as count or demography.',refs(2,5)),
    ('WM-LIV-006','Reference ecosystem context without owning ecosystem assessment.',refs(1,8)),
    ('WM-LIV-010','Reference habitat descriptions; cover alone does not establish suitability.',refs(1,2)),
    ('WM-ACT-011','Reference cultivation or management actions; observed crop cover is described locally.',refs(1,2)),
    ('WM-PLC-001','Reference terrain context; relief and geometry masters remain external.',refs(1)),
    ('WM-PLC-003','Reference waterbody context where relevant; no aquatic method assumed.',refs(1,3)),
    ('WM-EAR-003','Reference substrate context without duplicating soil assessments.',refs(1,4)),
    ('WM-EAR-005','Reference disturbance evidence; no local hazard prediction or execution.',refs(8)),
    ('WM-LIV-022','Reference applicable conservation assessments without deriving status from cover.',refs(7)),
    ('WM-XCT-003','Reference disclosure rules; local view parameters do not own policy evaluation.',refs(7))
]: link(target,'REFERENCE',purpose,sr)
link('FAO LCCS 2005','ALIGN','Conceptual classification alignment; scheme-specific crosswalk pending.',refs(1))
link('FGDC-STD-005-2008','ALIGN','Plot and class assertion alignment; no blanket conformance.',refs(2))
link('SOSA/SSN 2017','ALIGN','Feature, observation, procedure and time mapping; executable binding pending.',refs(5))
link('PROV-O 2013','ALIGN','Derivation and attribution mapping; not proof of evidence truth.',refs(6))

services=dict(
    dimension=dict(owner_package_requirements=[
        'Adopting ecology steward supplies namespace, master identity and revision authority.',
        'Adopting owner defines metric profiles, CRS and geometry rules, units, precision, quality thresholds and unknown handling.',
        'Adopting owner supplies source licenses, contributor terms, sensitive locality policies and retention schedule.',
        'Adopting owner pins neighbor model versions and bindings; proposed links here are not automatic dependencies.'
    ],namespace_guidance='Use a governed vegetation-cover namespace with stable opaque identifiers for units, observations, assertions, artifacts and revisions. Keep master and local identities distinct.',registry_links=['vr.wm-liv-004','NAV.PHY.LIV.VEG','Legacy P6 reconciled, not imported as authority']),
    canon_and_patch=dict(canonicalization_rules=[
        'This research remains a reviewable draft under the provider waiver; local record review is distinct from model canonicality.',
        'Preserve raw estimates; normalize units only with explicit conversion and compatible measurands.',
        'Retain zero, missing, masked, invalid and unobserved states separately; never fill unknowns implicitly.'
    ],patch_rules=['Apply authorized patches against an expected revision; retain reason, evidence, role, time and predecessor.',
        'Extent, class and method changes require explicit continuity and comparability review.'],
    compatibility_rules=['Changing metric definitions, support, class editions, encodings or access policy can be breaking even when fields are unchanged.',
        'Class crosswalks preserve direction, scale and mapping loss; no name-based equivalence.']),
    artifact_rules=dict(identity_priority=['Authoritative master-system identifier','Governed global identifier or IRI','UUID or ULID assigned by the adopting Dimension'],
        timestamp_rule='Known instants use RFC 3339 with seconds and an explicit offset or Z. Preserve event or phenomenon time separately from observation result, processing and ingestion time. Date-only or interval evidence retains precision metadata; never manufacture a precise instant.',
        serial_naming_rule='Use unit ID, artifact kind and opaque revision ID for serial artifacts. Dates may be display labels, never primary identity.',
        integrity_rule='Retain digest, media type, size, source version and derivation for retained payloads; integrity is not accuracy, authenticity or permission.'),
    policies=[
        'These service rules and operation preconditions are proposed local governance design informed by the cited evidence, not requirements asserted by every source.',
        'Ecology steward and reviewer are roles; land ownership, access authority and scientific attribution remain separate.',
        'A quality flag or classifier assignment does not authorize land management, establish conservation status or certify ecological condition.',
        'Apply source licenses, contributor and community restrictions and locality sensitivity to all derivatives; a generalized view may still disclose via joins.',
        'No collecting, trading or physical intervention is instructed. Controlled or protected subjects remain at policy and reference level.'
    ],
    crud=dict(read=['Read only authorized units and artifacts; show revision, support, metric, time, uncertainty and unresolved holds.'],
        create=['Authorized curator may create a local draft with identity, support, source and explicit unknowns; reject duplicate masters.'],
        update=['Authorized editor proposes new versions with expected-revision checks; reviewer accepts or rejects; preserve competing observations and lineage.'],
        delete=['Retire local records under the adopting retention policy. Delete sensitive payloads only with disposition authority and after applicable holds; keep a minimal permitted tombstone for reference continuity.',
            'The adopting record service executes deletion and downstream notices. This research model never deletes referenced taxonomy, population, ecosystem or policy masters. Retained provenance is not an excuse for indefinite sensitive-data retention.']),
    roles=[dict(name=n,responsibilities=r) for n,r in [
        ('Ecology data steward',['Set identity, scope, metric profiles and record governance.']),
        ('Observer or data contributor',['Supply method, support, raw evidence, timing and limitations.']),
        ('Scientific reviewer',['Assess class evidence, uncertainty, comparability and contradictions.']),
        ('Disclosure custodian',['Review licenses, sensitivity, audience and permitted generalization.']),
        ('Record operator',['Apply authorized versions, integrity checks and retention dispositions.'])]],
    access=dict(default_rule='Restricted until the adopting disclosure policy defines an audience; inherited source restrictions apply to local and derived records.',
        scopes=['bundle','layer','finding','artifact'],
        exceptions=['Permit generalized or aggregated public views only after documented disclosure and license review.',
            'Purpose-bound access to precise localities requires an explicit authorization record and expiry where applicable.'],
        audit_requirements=['Record requester role, purpose, policy version, artifact revision, decision and time for restricted access and release.',
            'Keep access logs in the designated audit service; avoid duplicating sensitive coordinates in logs.']),
    agents_bootstrap=dict(filename='AGENTS.md',required_fields=['Name','Type','Specification URL','Storage type URL','Interface URL','Processes URL','Review state','Publication holds'],
        read_order=['AGENTS.md','spec.yaml with research holds','Adopting Dimension policies and pinned bindings','Unit revision, evidence and access context'])
)
omissions=[
    'Independent external review absent; Claude and Grok skipped under owner waiver.',
    'Direct HTTP checks not attempted because the sandbox is blocked; coordinator must run check_sources.py. Browser evidence is partial and not a measured HTTP status or byte pin.',
    'Full BLM manual retrieval failed in browser; only selected official indexed excerpts admitted. Source applicability, current editions, licensing and content digests require review.',
    'Executable nested instance schemas, geometry validation, uncertainty propagation, classifier crosswalks and tested storage bindings remain to be implemented.',
    'Marine and submerged vegetation, nonvascular and cryptogam protocols, mixed strata and difficult seasonal cases need specialist profile validation.',
    'No independently tested reference dataset, ecological causal model, biomass conversion or carbon-accounting conformance supplied.'
]
checklist=[
    ('identity','covered','Persistent root separate from observation and artifact identities.'),
    ('lifecycle','covered','Revision, split, merge and retirement distinct from physical change.'),
    ('relationships','covered','Optional references delegate species, population, ecosystem and operation domains.'),
    ('temporal','covered','Phenomenon intervals, compositing, result time and ingestion precision kept separate.'),
    ('provenance','covered','Attributed evidence and versioned derivation with original values.'),
    ('ownership','covered','Ecology steward distinct from landowner, observer and access authority.'),
    ('validation','gap','Research schema can validate; executable instance and scientific accuracy checks remain proposed.'),
    ('access','covered','Audience, locality generalization and inference review in governed projections.'),
    ('retention and deletion','covered','Policy-bound disposition and minimal tombstones; neighbor masters untouched.'),
    ('interoperability','gap','Conceptual alignments supplied; tested crosswalks and versioned neighbor bindings pending.'),
    ('physical properties','covered','Cover metric, unit, denominator, height, stratum, method and uncertainty.'),
    ('recognition and observation','covered','Class evidence, diagnostic taxa, field methods and remote quality masks.'),
    ('capabilities and actions','covered','Six local operation proposals with preconditions, refusal results and bounded effects.'),
    ('ecological dynamics','covered','Change, season and external disturbance evidence with explicit causal status.'),
    ('source verification','gap','Seven browser document or landing-page readings and one indexed-only source; no direct checks or independently verified versions.')
]
coverage=dict(claim='Proposed source-grounded cover-unit structure with six concern bundles. Selected international and United States evidence informs questions and local governance design; independent review, source checks, ecological profiles and executable conformance remain open. This is a noncanonical reviewable draft.',
    confidence='medium',checklist=[dict(dimension=d,status=s,notes=n) for d,s,n in checklist],known_omissions=omissions,conflicts=[],
    regional_assumptions=['FAO concepts are used broadly; FGDC and field methods are selected United States examples, not universal rules.',
        'The remote product is a specific 300 m profile. Its flags, scale factors and water treatment must not be applied to other products by analogy.',
        'Disclosure, tenure, community knowledge and retention conditions depend on the adopting context and qualified review.'],
    adversarial_checks=['A masked pixel is not zero cover; mixed or nested components do not automatically sum to 100 percent.',
        'A class edition change or shifted boundary can mimic vegetation change; refuse comparison without reconciliation.',
        'Greenness, leaf area, cover, biomass, species abundance and ecological health are distinct quantities or claims.',
        'A clear canopy view can hide an understory; unobserved does not mean absent.',
        'Generalized outputs can reveal precise localities when joined; role-based release review is required.',
        'Research schema validity does not establish scientific accuracy, legal permission or runtime conformance.'])
result=dict(schema_version='1.0.0',model=model,sources=sources,structure=dict(bundles=bundles),functions=functions,composition=composition,service_layers=services,coverage=coverage)
write('codex.result.json',result)
write('codex.manifest.json',dict(contract_version='1.0.0',model_id='WM-LIV-004',provider='codex',status='complete',completed_at=NOW,method='Local source-grounded research with browser evidence; no external provider calls',output='codex.result.json',output_sha256=hashlib.sha256((HERE/'codex.result.json').read_bytes()).hexdigest()))
write('provider-attempts.json',dict(model_id='WM-LIV-004',sequence=385,provider_mode='single-provider-waiver',recorded_at=NOW,providers=[dict(provider=p,status='skipped',attempt_count=0,result_admitted=False,reason='Explicit owner instruction for this run under research/provider-policy.json') for p in ('claude','grok')]))
row=load_registry_row('WM-LIV-004')
relations=load_relations('WM-LIV-004')
def plain(text):
    for old,new in [('\u2013','-'),('\u2014','-'),('\u2018',"'"),('\u2019',"'"),('\u201c','"'),('\u201d','"'),('\u00ab','"'),('\u00bb','"'),('\u00b7','-')]: text=text.replace(old,new)
    return text
context='# Frozen local research input\n\nExactly WM-LIV-004, queue sequence 385. Owner overrides prohibit shared-file edits, Git, external provider calls and deployment. Registry and legacy material are inputs, not source authority. Legacy punctuation normalized only in this local context copy.\n\n## Registry context\n\n'+json.dumps(row,ensure_ascii=True,indent=2)+'\n\n## Known relations\n\n'+json.dumps(relations,indent=2)+'\n\n## Previous-version material (non-authoritative)\n\n'+plain(legacy_excerpt(row))+'\n\n## Machine-gate preflight\n\nUse research/model-research.schema.json. All conceptual links are proposed because the relation ledger has no incident edges for this model.\n'
(HERE/'codex.prompt.md').write_text(context,encoding='utf-8')
write('input-manifest.json',dict(model_id='WM-LIV-004',sequence=385,registry_row=row,relations=relations,legacy_alias='P6',inputs={name:hashlib.sha256((ROOT/name).read_bytes()).hexdigest() for name in ['models/planet-nature/P6-flora-and-vegetation.md','card-supplements/world-p6-flora-and-vegetation.json','research/provider-policy.json']},supplement_status='Unreviewed lead only; reconciled in boundary-design.md'))
print('Serialized WM-LIV-004 only.')
