"""Serialize the Habitat research authored from the recorded primary evidence."""
import csv
import hashlib
import json
import sys
from datetime import datetime, timezone
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
NOW = datetime.now(timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ')
MODEL = 'WM-LIV-010'

def write(name, data):
    (HERE / name).write_text(json.dumps(data, ensure_ascii=True, indent=2) + '\n', encoding='utf-8')

def refs(*numbers):
    return [f'SRC-{number:03d}' for number in numbers]

sources = [
    ('Convention on Biological Diversity - Article 2', 'Secretariat of the Convention on Biological Diversity', 'https://www.cbd.int/convention/articles?a=cbd-02', 'Convention 1992; Article 2 web text; current applicability not certified', 'legislation', 'Conceptual distinction between habitat and ecosystem; not a universal habitat inventory schema.'),
    ('An introduction to habitats', 'European Environment Agency', 'https://www.eea.europa.eu/en/topics/in-depth/biodiversity/an-introduction-to-habitats', 'Undated maintained overview; selected content accessed 2026-10-07', 'public-authority', 'Two habitat meanings, physical and biotic characterization, variable scale, classification crosswalks and regional assessment context.'),
    ('INSPIRE Data Specification on Habitats and Biotopes - Technical Guidelines', 'INSPIRE Maintenance and Implementation Group', 'https://inspire-mif.github.io/technical-guidelines/data/hb/dataspecification_hb.pdf', 'Cover: D2.8.III.18_v4.0.0, 2024-01-31; retained foreword and feature catalogue say 3.0', 'schema', 'Selected sections 5.2-5.4 inform spatial identity, representation, habitat classes, species and qualified local mappings; version discrepancy retained.'),
    ('Darwin Core Quick Reference Guide', 'Biodiversity Information Standards (TDWG)', 'https://dwc.tdwg.org/terms/', 'Living term reference accessed 2026-10-07; release snapshot not pinned', 'standard', 'Event, habitat, occurrence, sampling, measurement, uncertainty and disclosure terms; conceptual links only, not an implemented mapping.'),
    ('Council Directive 92/43/EEC - consolidated text', 'Council of the European Union', 'https://eur-lex.europa.eu/legal-content/EN/TXT/?uri=CELEX%3A01992L0043-20250714', '1992 Directive; indexed consolidation labelled 2025-07-14; full retrieval and current-law check incomplete', 'legislation', 'Selected official indexed Article 1 and surveillance text distinguish natural habitat, species habitat, site and conservation status; EU example only.'),
    ('PROV-O: The PROV Ontology', 'World Wide Web Consortium', 'https://www.w3.org/TR/prov-o/', 'W3C Recommendation 2013-04-30', 'ontology', 'Entity, activity, attribution, derivation, revision and invalidation vocabulary supports proposed evidence traceability, not truth certification.'),
]
source_rows = [dict(id=f'SRC-{i:03d}', title=t, organization=o, url=u, version_or_date=v, source_type=k, primary_source=True, authority_tier=1, accessed_at=NOW, relevance=r) for i,(t,o,u,v,k,r) in enumerate(sources,1)]

model = dict(
    registry_id='vr.wm-liv-010', model_id=MODEL, name='Habitat', entry_kind='entity',
    purpose='Describe a habitat occurrence through its ecological interpretation, spatial extent, environmental conditions and evidence-qualified change.',
    scope_statement='One steward-identified habitat occurrence or mapped habitat complex with explicit interpretation, spatial representation and time-qualified assertions. The root persists under a declared continuity policy; geometry, classification and assessment versions are separate records. A habitat-type concept, a species occurrence, an ecosystem account and a protected site are separately mastered. This is a proposed research specification, not an operational ecological assessment or legal decision system.',
    in_scope=[
        'Species-specific and assemblage-based interpretations, declared survey grain and natural, semi-natural or artificial context where the chosen profile permits it',
        'Habitat occurrence identity, classification assertions, extent versions, mixed-cover qualifiers and continuity decisions',
        'Conditional abiotic and biotic observations, suitability assertions, local condition, pressures, connectivity and change evidence',
        'Stewardship, qualified protection and management references, provenance and controlled disclosure'],
    out_of_scope=[
        'Authoring habitat classification systems, taxon or population masters, ecosystem or biome models and biodiversity occurrence records',
        'Land ownership adjudication, protected-site designation, legal permissions, financial ecosystem valuation and offset-credit issuance',
        'Autonomous field access, disturbance, restoration or other physical intervention; automated certification of habitat presence, legal compliance or conservation success'],
    boundary_notes=[
        dict(neighbor='Habitat type classifier', distinction='The type is an external concept identified by scheme, version and code. Its assignment to this occurrence is an evidence-qualified assertion, not the occurrence identity.', source_refs=refs(2,3)),
        dict(neighbor='WM-LIV-006 Ecosystem / Biome', distinction='Functional-system modeling is separately mastered. A habitat may overlap or coincide with an ecosystem; no universal smaller-than or mandatory containment rule is asserted.', source_refs=refs(1,2)),
        dict(neighbor='WM-LIV-003 Population and WM-EAR-008 Biodiversity Occurrence', distinction='A population is not the habitat and an observation is not proof of enduring suitability. Taxon, life stage, observation time and inference method qualify association links.', source_refs=refs(1,4,5)),
        dict(neighbor='Land cover, cadastral parcel and protected site', distinction='Surface classification, ownership boundaries and legal site designation do not establish habitat identity or exact extent. Links record overlap and applicability without replacing those masters.', source_refs=refs(2,3,5)),
        dict(neighbor='WM-MAT-008 Observation / Measurement Record', distinction='Measurement records retain their own feature, procedure, value, unit and uncertainty; Habitat indexes evidence relevant to its versioned extent.', source_refs=refs(4,6)),
    ])

# These are proposed local information requirements, not verbatim standard clauses.
# Each row supplies distinct questions and named candidate answer fields.
rows = [
 ('identity','Identity and interpretation', 'subject','Subject identity', 'occurrence','Occurrence identity and meaning', refs(1,2,3),
  'Declare what this occurrence denotes before attaching maps or assessments. Record authority-scoped identity separately from imported spatial-object identifiers.',
  [
   ('identity','Which master identifier, namespace and steward identify this habitat occurrence?', 'master-identity','identifier','Authoritative occurrence identifier and namespace; steward role reference.','1'),
   ('definition','Does this record describe habitat for a focal taxon or an assemblage-based habitat, and at what grain?', 'interpretation','object','Interpretation, focal taxon or community reference, life-stage scope when relevant and survey grain.','1'),
   ('relationship','Which imported spatial objects represent this subject without being assumed identical to it?', 'representations','collection','Dataset, spatial-object ID, version, matching basis and unresolved correspondence.','0..n'),
   ('ownership','Who maintains the habitat record and who holds separately evidenced land or resource rights?', 'stewardship','object','Data steward, custodian, rights-holder references, role basis and effective interval.','0..1'),
  ], 'Subject identity declaration'),
 ('identity','Identity and interpretation', 'continuity','Continuity and record lifecycle', 'continuity','Continuity under change', refs(3,6),
  'Proposed continuity rules distinguish an updated representation, ecological change and a split or merge. Retirement of a dataset record is not evidence of physical habitat loss.',
  [
   ('lifecycle','Which continuity rule determines whether a remap, split or merge creates a new occurrence identifier?', 'continuity-rule','text','Adopted identity rule, steward decision and reason for continuity or new identity.','0..1'),
   ('temporal','What observation, ecological effective and record revision times apply to this change?', 'change-times','object','Separate observed interval, effective interval, recorded timestamp and uncertainty.','0..1'),
   ('relationship','Which predecessor and successor records are linked without erasing earlier habitat assertions?', 'lineage','collection','Typed predecessor or successor IDs, relation basis and revision references.','0..n'),
   ('exception','Is retirement caused by duplicate correction, remapping, access withdrawal or evidenced habitat loss?', 'retirement-basis','object','Record state, distinct ecological state, reason, evidence and unresolved alternatives.','0..1'),
  ], 'Continuity decision record'),
 ('classification','Classification and recognition', 'assignment','Habitat classification assertions', 'classification','Scheme-qualified class assignment', refs(2,3),
  'Preserve class assignments as dated assertions tied to a named scheme release and a mapping method. Multiple classes can express a complex or competing interpretations.',
  [
   ('classification','Which scheme URI, release and habitat code were assigned to the mapped occurrence?', 'class-binding','collection','Scheme URI, release, code, label, assertion ID and applicable occurrence revision.','0..n'),
   ('evidence','What field, imagery or expert evidence supports the assignment and what confidence was reported?', 'assignment-evidence','object','Evidence references, method, assessor, assertion time and stated confidence.','0..1'),
   ('constraint','Do multiple codes denote a habitat mosaic, alternative classifications or an unresolved disagreement?', 'assignment-meaning','code','Mosaic, parallel-scheme, alternative or disputed semantics; no implicit exclusivity.','0..1'),
   ('validation','Which diagnostic criteria remain unobserved or inconsistent with the proposed habitat class?', 'diagnostic-gaps','collection','Profile criterion, observed support, contrary evidence and unknown criteria.','0..n'),
  ], 'Classification assertion dossier'),
 ('classification','Classification and recognition', 'crosswalk','Classification interoperability', 'crosswalk','Qualified crosswalks and recognition limits', refs(2,3,4),
  'An external class mapping may be congruent, broader, narrower or overlapping. Remote classification and event habitat text are leads, not independent confirmation of a mapped habitat.',
  [
   ('interoperability','What relation and release pair qualify a local-to-reference habitat class mapping?', 'mapping','collection','Source and target scheme releases and codes, relation qualifier and mapping authority.','0..n'),
   ('quality','What information is lost when a detailed local class is mapped to a broader reference class?', 'mapping-loss','text','Lost distinctions, unmapped values, uncertainty and reversibility limits.','0..1'),
   ('evidence','How is predicted habitat distinguished from field-confirmed evidence in recognition outputs?', 'recognition-basis','object','Prediction or survey label, data lineage, validation coverage and disagreement.','0..1'),
   ('exception','What prevents a land-cover match or free-text habitat label from silently becoming a verified class?', 'admission-rule','text','Required ecological evidence and reviewer disposition before class admission.','0..1'),
  ], 'Crosswalk and recognition review'),
 ('extent','Extent and spatial context', 'geometry','Spatial representation', 'extent','Qualified extent and representation', refs(3,4),
  'Store the extent assertion independently of its display geometry. Mapping scale may require a point or line; such depictions cannot supply a measured area without further evidence.',
  [
   ('spatial','Which geometry, coordinate reference system and vertical reference describe this extent version?', 'geometry-binding','object','Geometry reference, CRS, axis order, vertical datum when relevant and version.','0..1'),
   ('measurement','How were area, length or volume derived, with which units, method and positional uncertainty?', 'extent-measures','collection','Value, unit, derivation method, geometry version, uncertainty and sampling support.','0..n'),
   ('quality','What mapping scale, minimum unit, survey coverage and boundary uncertainty limit use of this extent?', 'mapping-quality','object','Scale, minimum mapping unit, coverage, uncertainty and unknown boundary segments.','0..1'),
   ('temporal','Which season or environmental regime and validity interval qualify the mapped habitat boundary?', 'extent-context','object','Observation interval, season, water or tidal regime when relevant and validity limits.','0..1'),
  ], 'Versioned habitat extent'),
 ('extent','Extent and spatial context', 'mosaic','Mosaic and connectivity context', 'mosaic','Mixed extent and contextual links', refs(2,3,5),
  'Mosaic contributions and connectivity assertions require their own support and denominator. Spatial proximity or geometric overlap alone does not prove functional connectivity.',
  [
   ('composition','Which habitat components share this mapped complex and which denominator qualifies their cover?', 'mosaic-components','collection','Component class or occurrence references, proportion or extent, denominator and method.','0..n'),
   ('validation','Are component estimates overlapping, exhaustive or incomplete for the stated spatial support?', 'cover-accounting','object','Overlap and exhaustiveness rules, unclassified share and double-counting checks.','0..1'),
   ('relationship','For which taxon, life stage and period is a connection or barrier to another habitat asserted?', 'connectivity','collection','Endpoint references, focal scope, period, method and supporting or contrary evidence.','0..n'),
   ('spatial','Which ecosystem, land-cover, parcel or protected-site overlaps are contextual references only?', 'context-overlays','collection','External master ID and version, overlap method, interval and confidence.','0..n'),
  ], 'Spatial context and mosaic report'),
 ('observations','Environmental and biological evidence', 'physical','Abiotic properties', 'physical','Conditional environmental measurements', refs(2,4),
  'Record habitat-relevant physical measurements with method and spatial support. Substrate, water regime and other properties are conditional on habitat and assessment profile.',
  [
   ('measurement','Which substrate, water, terrain or microclimate properties were measured for this habitat?', 'physical-observations','collection','Property, observation reference, value, unit and applicability rationale.','0..n'),
   ('provenance','Which procedure, instrument or source produced each physical measurement and its uncertainty?', 'measurement-lineage','collection','Procedure and source revision, responsible role, calibration reference if applicable and uncertainty.','0..n'),
   ('temporal','What time, depth, height, season and sampling footprint constrain a physical value?', 'sampling-context','object','Sampling interval, spatial support, vertical context and environmental conditions.','0..1'),
   ('exception','Which physical properties are unknown or not applicable rather than assigned a zero value?', 'property-gaps','collection','Property, missingness or applicability state and justification.','0..n'),
  ], 'Environmental observation index'),
 ('observations','Environmental and biological evidence', 'biotic','Biotic association and support', 'biotic','Occurrence, structure and suitability evidence', refs(1,2,4,5),
  'Link vegetation and organism observations without taking over their masters. Proposed support or suitability assertions remain distinct from observed presence, absence or non-detection.',
  [
   ('relationship','Which taxon, community or population records are linked and with what association to the habitat?', 'biotic-links','collection','External master IDs, taxonomic determination version and observed or inferred relation.','0..n'),
   ('evidence','What sampling effort and detection limitations qualify presence, absence or non-detection evidence?', 'detection-context','object','Occurrence and event references, method, effort, coverage and detection limitations.','0..1'),
   ('measurement','Which structural or abundance measures describe the biota with units and sampling support?', 'biotic-measures','collection','Measurement references, cover or abundance basis, unit, sampling area and uncertainty.','0..n'),
   ('constraint','For which life stage, season and ecological function is suitability asserted, and on what evidence?', 'suitability','collection','Focal taxon and life stage, function, time window, model or assessment method and confidence.','0..n'),
  ], 'Biotic evidence and suitability record'),
 ('condition','Condition and change', 'assessment','Local condition assessment', 'condition','Reference-qualified condition', refs(2,4,5),
  'Keep raw indicator evidence and assessed local condition separate. A patch rating cannot automatically become a regional conservation-status or ecosystem-collapse-risk assessment.',
  [
   ('requirement','Which assessment protocol, indicator set and reference condition apply to this occurrence?', 'assessment-profile','object','Protocol release, assessment unit, baseline, indicator definitions and applicability.','0..1'),
   ('measurement','Which indicator values, units and uncertainty support the local condition rating?', 'indicator-results','collection','Observation references, indicator value, unit, threshold reference and uncertainty.','0..n'),
   ('decision','Who assigned the condition category and how were missing or conflicting indicators handled?', 'condition-decision','object','Reviewer role, category, aggregation rule, missing-data treatment and reasons.','0..1'),
   ('constraint','What prevents a patch condition result from being substituted for a regional conservation assessment?', 'assessment-scope','object','Spatial population, reporting period, methodology and restrictions on extrapolation.','0..1'),
  ], 'Local condition assessment'),
 ('condition','Condition and change', 'change','Pressures and trajectory', 'change','Pressure and change attribution', refs(2,3,5,6),
  'Distinguish observed degradation, forecast threats and proposed causal explanations. Apparent map changes may arise from methods or classification releases rather than ecological change.',
  [
   ('state','Which pressures are observed and which future threats remain scenario-based hypotheses?', 'pressure-assertions','collection','Pressure or threat, observed or forecast status, period, extent, severity and evidence.','0..n'),
   ('temporal','Are baseline and follow-up extent or condition observations comparable in method, season and scale?', 'comparison-basis','object','Paired revisions, interval, method changes, coverage and comparability disposition.','0..1'),
   ('provenance','What evidence separates ecological change from improved mapping, correction or class migration?', 'change-attribution','object','Observed difference, attribution alternatives, method lineage and reviewer reasoning.','0..1'),
   ('quality','What uncertainty and contrary evidence limit an asserted trend or management outcome?', 'trend-limits','object','Trend measure, uncertainty, confounders, contrary evidence and unresolved causes.','0..1'),
  ], 'Pressure and trajectory review'),
 ('governance','Governance and evidence continuity', 'protection','Protection and management context', 'governance','Qualified authority and management references', refs(3,5,6),
  'Record claimed designations, applicable measures and intervention evidence as references. Habitat class, overlap and stewardship do not themselves grant authority for field access or works.',
  [
   ('authority','Which legal instrument, competent authority and effective interval support a protection assertion?', 'protection-basis','collection','Instrument and site master references, authority role, jurisdiction, interval and verification state.','0..n'),
   ('requirement','Which management objectives and measures apply to this occurrence under the adopting profile?', 'management-links','collection','Plan revision, objective, responsible role, spatial applicability and evidence.','0..n'),
   ('process','What authorizations and constraints must be checked before any survey or intervention is proposed?', 'action-constraints','collection','Permission references, access and seasonal restrictions, hazard review and unresolved authority.','0..n'),
   ('evidence','Which independent observations evaluate a completed measure without assuming restoration success?', 'outcome-evidence','collection','External action record, outcome observation, baseline, monitoring period and attribution limits.','0..n'),
  ], 'Protection and management reference file'),
 ('governance','Governance and evidence continuity', 'disclosure','Provenance and disclosure', 'disclosure','Evidence access and accountable release', refs(4,6),
  'Maintain traceability and lawful evidence continuity while controlling sensitive locations and personal information. Generalized views remain linked to protected originals without exposing them.',
  [
   ('provenance','Which source revisions, processing activities and responsible roles produced this habitat assertion?', 'assertion-lineage','collection','Source IDs and digests, processing activity, responsible roles, revision and review state.','0..n'),
   ('access','Which recipient and purpose may access precise geometry, species links and supporting artifacts?', 'access-policy','object','Recipient scope, purpose, applicable policy, sensitivity and approval basis.','0..1'),
   ('privacy','What information was withheld or generalized, and can another released layer reveal it indirectly?', 'release-transform','object','Withholding or generalization method, safe notice, inference risk review and output lineage.','0..1'),
   ('retention','Which retention, correction and erasure rules preserve valid references without retaining restricted payloads indefinitely?', 'retention-policy','object','Retention basis, period, holds, deletion authorization and minimal tombstone rule.','0..1'),
  ], 'Evidence provenance and release record'),
]

bundles = []
for bid,bname,lid,lname,fid,fname,srefs,description,questions,artifact_name in rows:
    bundle = next((b for b in bundles if b['id'] == 'b-'+bid), None)
    if bundle is None:
        bundle = dict(id='b-'+bid, name=bname, description='Proposed Habitat information requirements for '+bname.lower()+'.', rationale='Keep '+bname.lower()+' explicit so evidence and unresolved applicability can be reviewed at the occurrence boundary.', source_refs=[], layers=[])
        bundles.append(bundle)
    bundle['source_refs'] = sorted(set(bundle['source_refs']+srefs))
    elements=[]
    qlist=[]
    for n,(kind,text,key,value_kind,detail,cardinality) in enumerate(questions,1):
        element_id=f'd-{fid}-{key}'
        elements.append(dict(id=element_id, name=key.replace('-',' ').capitalize(), description=detail+' Candidate field; nested executable constraints require an adopting profile.', value_kind=value_kind, cardinality=cardinality, required=cardinality=='1', source_refs=srefs))
        qlist.append(dict(id=f'q-{fid}-{n}', text=text, kind=kind, answer_data=[element_id]))
    finding=dict(id='f-'+fid, name=fname, description=description, source_refs=srefs, questions=qlist, data_elements=elements,
       artifacts=[dict(id='a-'+fid,name=artifact_name,description='Versioned evidence supporting '+fname.lower()+', including unresolved observations and reviewer qualifications.',media_or_form=['Structured JSON record','Referenced evidence document or geospatial dataset as applicable'],serial=True,identity_strategy='Prefer the authoritative master-system artifact ID and namespace; preserve source revision separately. If absent, mint a stable local UUID. Use a digest for integrity or duplicate candidates only, never as proof of ecological identity.',source_refs=srefs)],inline_only_rationale=None)
    bundle['layers'].append(dict(id='l-'+lid,name=lname,description=description,source_refs=srefs,findings=[finding]))

operations = [
 ('register','Register habitat subject','Create a local occurrence record after checking namespace identity and ecological interpretation.',['Master identity and interpretation','Steward role and candidate external representations'],['Local subject ID and revision or ambiguity refusal'],['No conflicting master identity; interpretation and survey grain declared'],['Create local subject and evidence links; do not create a land right or protected-site designation'],refs(1,3,6)),
 ('classify','Record classification assertion','Attach a reviewed scheme-qualified classification and preserve competing assertions.',['Subject revision','Scheme release and code','Evidence, assessor and confidence'],['Classification assertion ID or unsupported-code refusal'],['Scheme binding resolvable; evidence accessible to reviewer'],['Append classification assertion; do not rewrite classifier definitions or certify presence'],refs(2,3,6)),
 ('extent','Revise extent representation','Record a new spatial representation and an explicit continuity disposition.',['Prior revision','Geometry, CRS and method','Continuity decision and evidence'],['Extent revision and predecessor links or invalid-geometry refusal'],['CRS and units declared; applicable geometry and continuity checks pass'],['Append extent revision; split or merge requires steward decision and preserved links'],refs(3,4,6)),
 ('evidence','Link habitat observations','Index externally mastered physical and biotic evidence with spatial and temporal support.',['Observation or occurrence references','Habitat extent revision','Sampling and uncertainty context'],['Evidence linkage revision or scope-mismatch refusal'],['Evidence identity and read authorization resolved; observation support recorded'],['Link evidence without inferring suitability or absence from a missing record'],refs(4,6)),
 ('assess','Record condition and trajectory review','Record a profile-qualified assessment with uncertain and conflicting evidence visible.',['Protocol release and reference condition','Indicator and baseline evidence','Reviewer and comparability decision'],['Assessment record or insufficient-evidence result'],['Profile scope established; missing-data and extrapolation rules explicit'],['Append assessed condition and qualified trend; no automatic legal conservation-status or restoration-success claim'],refs(2,4,5,6)),
 ('release','Prepare recipient-scoped evidence view','Prepare a local projection with sensitivity checks and evidence traceability.',['Requested fields and artifacts','Recipient and purpose','Disclosure and retention policies'],['Local restricted or generalized view and audit record, or access refusal'],['Authorization and inference-risk checks pass; originals remain protected'],['Prepare local output only; external release requires separate authority; no physical access or intervention'],refs(4,6)),
]
functions=[]
for fid,name,description,inputs,outputs,preconditions,effects,srefs in operations:
    functions.append(dict(id='fn-'+fid,name=name,description='Proposed local operation, not implemented. '+description,inputs=inputs,outputs=outputs,preconditions=['Authorized role, purpose and expected current revision; refuse stale writes']+preconditions,effects=effects+['Record actor, evidence, timestamp and revision; return a reason on refusal'],source_refs=srefs))

service = {
 'dimension':dict(owner_package_requirements=['Designate an environmental data steward, namespace authority and accountable reviewer by role, not by brand or company name.','Declare habitat interpretation, geographic remit, assessment profile, master registries and stewardship versus land-right boundaries.','Bind schema version, storage and interface references, processes, access and retention policies before instance use.'],namespace_guidance='Use a steward-controlled namespace plus stable local ID; separate subject IDs, representation IDs, classifier codes and assertion revision IDs. No geometry digest or date is a subject identifier.',registry_links=['vr.wm-liv-010','Candidate neighbors are external references until a compatible specification revision is pinned.']),
 'canon_and_patch':dict(canonicalization_rules=['Research package remains noncanonical reviewable-draft under the provider waiver.','Within an adopting dataset, preserve source units, CRS, raw values and provenance alongside normalized values; unknown, absent and not applicable are distinct.','Canonicalization of a record is a local representation choice, not certification that a habitat assertion is true.'],patch_rules=['Use expected-revision checks and append a reasoned revision for geometry, classification and condition changes.','Do not silently merge ecological subjects; record adjudicated continuity and keep contrary evidence.'],compatibility_rules=['Version scheme mappings, geometry bindings and assessment profiles; declare lossy transformations.','An access expansion or a changed interpretation requires review; never silently reinterpret a species-specific record as an assemblage.']),
 'artifact_rules':dict(identity_priority=['Authoritative master-system artifact identifier and namespace','Stable local UUID with source provenance when no master identifier exists','Content digest for integrity and duplicate candidates only'],timestamp_rule='Record processing timestamps in RFC 3339 with seconds and an explicit offset. Preserve ecological observation intervals, original precision and unknown time zones separately; do not fabricate seconds for imprecise field dates.',serial_naming_rule='Use stable subject and artifact identifiers with separate revision metadata; filenames are labels, not primary identity.',integrity_rule='Record SHA-256 and media type for retained artifacts, validate references and protect original sensitive payloads. Digests do not prove ecological identity or correctness.'),
 'policies':['These service rules and operations are proposed local design, informed by source concepts; they are not mandated by the cited standards.','Apply jurisdiction, license, community data rights and sensitivity review before operational adoption or disclosure.','No automatic field entry, disturbance, habitat designation, permit issuance, land-right change or intervention is authorized.','Classifications, observations, predictions, assessments, legal assertions and unknowns must remain distinguishable.'],
 'crud':dict(read=['Resolve subject and evidence versions; enforce recipient-specific access including derived maps and indirect location disclosure.'],create=['Require authoritative or minted identity, explicit interpretation, steward authority and provenance; missing observations remain unknown.'],update=['Apply expected-revision checks, preserve lineage and distinguish representation corrections from ecological change; all revisions follow access and retention policy.'],delete=['Retire obsolete references with minimal lawful tombstones; deletion of a habitat record is not destruction of habitat or cancellation of protection.','Apply retention schedules and legitimate holds; erase restricted payloads when authorized, including derived copies, without claiming perpetual immutable personal-data retention.']),
 'roles':[dict(name=n,responsibilities=r) for n,r in [
  ('Environmental data steward',['Own namespace and continuity rules; maintain accountable record custody.']),('Habitat assessor',['Review classification and condition against evidence and profile scope.']),('Evidence custodian',['Maintain source provenance, artifact integrity and retention obligations.']),('Access reviewer',['Authorize recipient views and assess sensitive-location inference risks.']),('Integration maintainer',['Pin external schemas and mappings; report loss and unresolved references.'])]],
 'access':dict(default_rule='Deny access to precise sensitive locations, personal details and restricted artifacts unless a recipient and purpose are authorized; public access is a reviewed projection.',scopes=['bundle','layer','finding','artifact'],exceptions=['A justified emergency or statutory disclosure follows documented authority and minimum necessary scope; no blanket access bypass.','Generalized maps must be checked against other released layers to avoid recovering restricted locations.'],audit_requirements=['Log requesting role, purpose, fields, policy, revision, transformations and outcome; protect the log itself.','Preserve safe notices of withheld or generalized content without exposing secrets in notice metadata.']),
 'agents_bootstrap':dict(filename='AGENTS.md',required_fields=['Name','Type','Specification URL','Storage type URL','Interface URL','Processes URL'],read_order=['Read the nearest owner and Dimension policies and AGENTS.md.','Read spec.yaml, review state and all publication holds.','Resolve pinned classifier, observation and spatial bindings; check authority before data mutation.'])
}
checks=[
 ('identity','covered','Subject identity is distinct from classifier code and spatial representation.'),
 ('classification','covered','Scheme release, recognition basis, crosswalk relation and disagreement are explicit.'),
 ('lifecycle','covered','Continuity, split, merge and retirement require a recorded decision.'),
 ('relationships','covered','External population, occurrence, ecosystem and spatial masters remain separate.'),
 ('temporal','covered','Observation, ecological validity, record revision and seasonal scope remain distinct.'),
 ('provenance','covered','Source versions, attribution and derivation are indexed without certifying truth.'),
 ('ownership','covered','Data stewardship is not land ownership, resource entitlement or permitting authority.'),
 ('physical properties','covered','Conditional measures require units, method, uncertainty, time and spatial support.'),
 ('recognition','covered','Field, remote prediction and inferred class assignments have distinct evidence states.'),
 ('capabilities and behaviour','covered','Suitability and support functions are taxon, life-stage and time qualified; change assertions retain uncertainty.'),
 ('possible actions','covered','Local record operations have preconditions and refusal outcomes; physical actions require external authority.'),
 ('validation','gap','Research schema validation does not supply executable instance schemas, geometry checks or ecological acceptance fixtures.'),
 ('access','covered','Precise geometry, species links, artifacts and indirect disclosure require recipient controls.'),
 ('interoperability','gap','Conceptual INSPIRE, Darwin Core and PROV alignments need release-pinned implementation and conformance tests.'),
 ('regional coverage','gap','EU mapping and legal examples need qualified adaptation elsewhere; no universal protected-habitat regime is asserted.')]
coverage=dict(claim='Source-grounded proposed structure for a habitat occurrence with qualified classification, extent, ecological evidence and condition. Reviewable research only; independent review, source verification, adoption profiles and executable conformance remain incomplete.',confidence='medium',checklist=[dict(dimension=d,status=s,notes=n) for d,s,n in checks],known_omissions=['Independent external provider review is absent; Claude and Grok were skipped under the owner-authorized waiver.','Direct HTTP checks were not attempted under the owner-reported sandbox block; response statuses and body hashes remain unmeasured.','INSPIRE document cover and retained internal version labels differ; detailed release provenance must be resolved before conformance claims.','Current legal applicability, regional classifications, Indigenous and community knowledge protocols, licenses and access duties need profile-specific review.','Nested candidate schemas, marine and subterranean profiles, classification keys, numeric condition thresholds, trend estimators and executable adversarial fixtures are not provided.'],conflicts=[],regional_assumptions=['CBD supplies a conceptual starting point; Europe-focused mapping and legal examples are not universal requirements.','Artificial and semi-natural habitats require an explicit adopting profile; a natural-habitat legal definition does not cover every ecological usage.','No universal size ordering or mandatory habitat-to-ecosystem containment is assumed.'],adversarial_checks=['A point depiction must not manufacture an area measurement.','A classification code must not overwrite a stable occurrence identifier.','A non-detection must not become true absence or proof of unsuitable habitat.','Map or scheme revision must not become ecological loss without supporting evidence.','A local condition category must not become regional conservation status.','A protected-site overlap must not confer ownership or intervention permission.','A generalized map must not leak precise sensitive locations through other accessible layers.'])
result=dict(schema_version='1.0.0',model=model,sources=source_rows,structure={'bundles':bundles},functions=functions,composition=[
 dict(target=t,relation='REFERENCE',purpose=p,required=False,source_refs=r) for t,p,r in [
 ('WM-LIV-006','Candidate ecosystem context link; overlap or coincidence allowed, no automatic containment.',refs(1,2)),
 ('WM-LIV-003','Candidate focal population reference; retain taxon, life-stage and time qualification.',refs(1,4)),
 ('WM-EAR-008','Candidate occurrence evidence link; preserve event, effort and detection status.',refs(4)),
 ('WM-MAT-008','Candidate observation reference for measured abiotic and biotic properties.',refs(4,6)),
 ('External habitat classifier','Pin scheme release and code without importing the classifier master.',refs(2,3)),
 ('External protected-site and management records','Pin designation or plan reference and jurisdiction-specific applicability; no legal authority inferred.',refs(5,6)),
]],service_layers=service,coverage=coverage)
write('codex.result.json',result)
write('codex.manifest.json',dict(contract_version='1.0.0',model_id=MODEL,provider='codex',status='complete',completed_at=NOW,output='codex.result.json',output_sha256=hashlib.sha256((HERE/'codex.result.json').read_bytes()).hexdigest(),mode='source-grounded-local-authoring',independent_external_review=False))
write('provider-attempts.json',dict(model_id=MODEL,sequence=391,policy='single-provider-waiver',policy_path='research/provider-policy.json',owner_override_date='2026-10-07',providers=[dict(provider=p,status='skipped',attempt_count=0,result_admitted=False,reason='Owner explicitly instructed no external passes under the existing single-provider waiver.') for p in ['claude','grok']],codex=dict(status='complete',external_review=False,output='codex.result.json')))
with (ROOT/'planning/VERCY-UNIFIED-MEGA-REGISTRY.csv').open(encoding='utf-8-sig',newline='') as f:
    registry=next(r for r in csv.DictReader(f) if r['model_id']==MODEL)
with (ROOT/'planning/VERCY-MODEL-RELATIONS.csv').open(encoding='utf-8-sig',newline='') as f:
    relations=[r for r in csv.DictReader(f) if MODEL in (r['source_model_id'],r['target_model_id'])]
assert not registry['legacy_alias'] and not registry['existing_spec_ref']
write('registry-context.json',dict(registry=registry,relations=relations,legacy_reconciliation='No legacy_alias or existing_spec_ref. The supplement neighbor alias is not a predecessor of this model.'))
(HERE/'codex.prompt.md').write_text('# Local Codex research boundary\n\nExactly WM-LIV-010, queue sequence 391. Only this run and its publication folder may be written. No external provider attempts, shared updates or deployment.\n\n## Registry context\n\n'+json.dumps(registry,indent=2)+'\n\n## Known relations\n\n'+json.dumps(relations,indent=2)+'\n\nNo registry relationship rows matched this model. Proposed links require pinned adoption review.\n\n## Previous-version material (non-authoritative)\n\nNo legacy alias or existing specification. The 2026-10-06 card supplement was read as an untrusted lead; its rigid habitat size hierarchy, polygon-only identity and protected-site identity substitution were not admitted.\n\n## Machine-gate preflight\n\nUse research/model-research.schema.json and repository semantic validation. Remain noncanonical and preserve every source and provider hold.\n',encoding='utf-8')
write('source-http-checks.json',dict(model_id=MODEL,method='Not attempted: owner reports direct HTTP blocked in sandbox. Coordinator checker prepared.',source_count=len(source_rows),attempt_count=0,http_200_count=0,status='not-attempted',sources=[dict(source_id=s['id'],url=s['url'],http_status=None,checked_at=None,status='not-attempted',reason='Owner-reported sandbox restriction; no measured response or body hash.') for s in source_rows]))
# Same checker as the completed reference run, with only its model label adapted.
checker=(ROOT/'research/runs/wm-pol-017/check_sources.py').read_text(encoding='utf-8').replace('WM-POL-017',MODEL)
(HERE/'check_sources.py').write_text(checker,encoding='utf-8')
review='''# Source review - WM-LIV-010

Codex reviewed selected primary-source content through the web tool on 2026-10-07. This is source-grounded authoring, not independent review. Direct HTTP requests were not attempted under the owner-reported sandbox block. No response codes or body hashes were measured. The coordinator can run check_sources.py outside the sandbox; HTTP success alone will not close version, applicability or claim-support review.

| Source | Content actually inspected | Support and limits |
| --- | --- | --- |
| SRC-001 | [CBD Article 2](https://www.cbd.int/convention/articles?a=cbd-02), readable article text | Habitat and ecosystem definitions support the conceptual boundary. No operational inventory schema or local legal determination follows. |
| SRC-002 | [EEA introduction](https://www.eea.europa.eu/en/topics/in-depth/biodiversity/an-introduction-to-habitats), readable overview, definition, scale, crosswalk and condition sections | Habitat has species and assemblage interpretations and widely variable scales; habitat and ecosystem can coincide. EUNIS and conservation assessments provide European context. No classification release or global size hierarchy is established. |
| SRC-003 | [INSPIRE guidelines](https://inspire-mif.github.io/technical-guidelines/data/hb/dataspecification_hb.pdf), extracted cover and selected sections 5.2-5.4, especially printed pages 38, 44-49 and 56-59 | Mapped features, optional spatial IDs, geometry, mixed habitat types, species at mapping time and qualified local class mappings inform the design. Spatial-object identity differs from real-world subject identity. Cover says v4.0.0 dated 2024-01-31; foreword and feature catalogue retain 3.0. Full release provenance and all conformance clauses were not audited. Abiotic attributes in this draft are an explicit local extension, not a claim that the base INSPIRE schema supplies them. |
| SRC-004 | [Darwin Core reference](https://dwc.tdwg.org/terms/), selected habitat, occurrence/event, measurement and record-level disclosure terms | Event habitat descriptions and measurement value/unit/error concepts inform links. Withheld information and generalized data support release metadata. Living release not pinned; no full schema mapping implemented. |
| SRC-005 | [Directive 92/43/EEC consolidation](https://eur-lex.europa.eu/legal-content/EN/TXT/?uri=CELEX%3A01992L0043-20250714), official indexed Article 1 and selected surveillance excerpt | Natural habitat, species habitat, site and conservation status are distinct. Direct web open returned a three-line interstitial, so full consolidated content and current legal applicability remain unverified. No universal legal duties or exact operational thresholds are imported. |
| SRC-006 | [PROV-O](https://www.w3.org/TR/prov-o/), readable Recommendation header and selected ontology section 3.1 and revision/derivation concepts | Attribution and processing lineage support proposed evidence records. Provenance does not certify truth, permission or ecological causation. |

Five admitted URLs supplied readable documents or extracted text for selected review. One was admitted only for official indexed excerpts. These are not six measured HTTP successes. The IUCN habitat scheme and ecosystem-accounting portal were explored but not admitted because browser opens failed and neither was needed to support this bounded draft.

The supplement is not a source. Its scheme-qualified classification, condition and species leads were independently checked against the sources above. Its universal smaller-than-ecosystem claim was rejected. A polygon ID can identify a representation but cannot universally define the ecological subject, and a protected-site ID is not a habitat ID. The generic claim that habitat loss is the main driver of species decline was not imported. All service rules, candidate fields, functions and governance choices are proposed local design informed by these concepts, not quoted standard requirements.
'''
(HERE/'source-review.md').write_text(review,encoding='utf-8')
(HERE/'boundary-design.md').write_text('# Habitat boundary\n\nEntity: one interpreted habitat occurrence or mapped complex, with stable steward identity and versioned extent assertions. Scheme concepts, ecosystems, species occurrences, populations, protected sites and observation masters remain external. Standalone-mm is the registry plane, not the subject-kind enum. No legacy alias exists. No mandatory registry relations were found.\n\nThe five facets are explicit: identity and class; physical/biotic properties; observation and recognition; suitability and ecological change; contextual evidence and qualified action constraints. Functions are proposed local record operations only. Dangerous activities, if encountered, remain policy-level references.\n',encoding='utf-8')
(HERE/'acceptance-design.md').write_text('# Acceptance design\n\nRequired checks: repository schema and semantic validation; all answer_data IDs resolve; every structural source reference resolves; frozen audit hashes match; plan conforms to PLAN_SCHEMA; synthesis retains zero critical conflicts; publication digest, counts, structure and holds match synthesis; all authored and published text uses plain punctuation and English.\n\nOperational fixtures remain deferred: point-without-area, disputed class, mixed cover denominator, map split, method-induced apparent loss, non-detection, patch versus regional assessment, and location inference across public layers. No ecological runtime or conformance suite is claimed.\n',encoding='utf-8')
print(json.dumps({'model_id':MODEL,'sources':len(source_rows),'bundles':len(bundles),'findings':len(rows),'questions':sum(len(r[10]) for r in rows)}))
