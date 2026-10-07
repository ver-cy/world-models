"""Serialize the locally researched Soil proposal; writes only this run."""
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
def refs(*nums):
    return [f'SRC-{n:03d}' for n in nums]

source_rows = [
 ('World Reference Base for Soil Resources, fourth edition', 'International Union of Soil Sciences', 'https://wrb.isric.org/files/WRB_fourth_edition_2022-12-18_errata_correction_2024-09-24.pdf', '2022 edition; errata corrected 2024-09-24', 'classifier', 'Chapters 2-5 and Annexes 1-3 support profile description, diagnostic evidence and versioned classification; not a fertility rating.'),
 ('INSPIRE Data Specification on Soil - Technical Guidelines', 'European Commission INSPIRE Maintenance and Implementation Group', 'https://inspire-mif.github.io/technical-guidelines/data/so/dataspecification_so.html', '3.2.0; 2024-01-31 header; some older internal text retained', 'schema', 'Section 5 distinguishes observed and derived profiles, profile elements, soil bodies and derived objects. Used as conceptual alignment only.'),
 ('Soil Survey Manual', 'United States Department of Agriculture Natural Resources Conservation Service', 'https://www.nrcs.usda.gov/resources/guides-and-instructions/soil-survey-manual', '2017; official landing page links 2019 errata', 'public-authority', 'Official chapter overview supports survey, mapping, interpretation and change concerns. Full PDF retrieval failed due to browser size limit; detailed procedures not claimed reviewed.'),
 ('Soil Health Assessment', 'United States Department of Agriculture Natural Resources Conservation Service', 'https://www.nrcs.usda.gov/conservation-basics/soil/soil-health/soil-health-assessment', 'Undated live page accessed 2026-10-07', 'public-authority', 'Physical, chemical and biological indicators support bounded condition observations, not a universal health score.'),
 ('SoilGrids layers - SoilGrids Documentation', 'ISRIC - World Soil Information', 'https://docs.isric.org/globaldata/soilgrids/SoilGrids_faqs_01.html', 'Live documentation accessed 2026-10-07; dataset release must be pinned separately', 'first-party-doc', 'Depth intervals, property units and prediction quantiles motivate explicit prediction support and uncertainty; not field-scale truth.'),
 ('A framework for land evaluation - Chapter 1', 'Food and Agriculture Organization of the United Nations', 'https://www.fao.org/4/x5310e/x5310e02.htm', '1976 framework; Chapter 1 web edition', 'public-authority', 'Sections 1.3-1.4 distinguish evaluation for specified uses, management and broader land context; soil alone cannot establish suitability.'),
 ('Regional Screening Levels - Frequent Questions', 'United States Environmental Protection Agency', 'https://www.epa.gov/risk/regional-screening-levels-rsls-frequent-questions', 'Live FAQ accessed 2026-10-07; numeric tables not admitted', 'public-authority', 'Questions 1-3 distinguish screening from cleanup standards and site-specific decisions. No thresholds or legal applicability are imported.'),
 ('Semantic Sensor Network Ontology', 'World Wide Web Consortium', 'https://www.w3.org/TR/2017/REC-vocab-ssn-20171019/', 'W3C Recommendation 2017-10-19; deliberately pinned older edition', 'ontology', 'SOSA observation, sample, feature of interest, procedure, phenomenon time and result time support evidence lineage. No newer draft conformance claimed.'),
]
sources = [dict(id=f'SRC-{i:03d}',title=t,organization=o,url=u,version_or_date=v,source_type=k,primary_source=True,authority_tier=1,accessed_at=NOW,relevance=r) for i,(t,o,u,v,k,r) in enumerate(source_rows,1)]

# Each tuple is an original proposed context finding grounded in the cited concepts.
# The requirements are local design choices, not quotations or source mandates.
rows = [
 ('identity','Subject identity and grain', [2,8], 'Identify the represented soil subject as observed profile, derived profile or mapped body. Keep its record identity separate from the physical material and any parcel.', [
  ('identity','Which authoritative identifier and subject kind distinguish this soil record?','master identifier; subject kind; steward namespace'),
  ('spatial','What spatial support, coordinate reference system and depth reference define its extent?','geometry; CRS; vertical reference; positional uncertainty'),
  ('lifecycle','Does this revision correct the same subject or introduce a new subject after split or merge?','revision; predecessor links; split or merge rationale')]),
 ('profile','Observed and derived profile', [1,2], 'Keep field descriptions separate from representative profiles synthesized across observations. A derived profile need not have a physical pit location.', [
  ('provenance','Was this profile directly described or derived from other profiles or expert judgement?','profile kind; input profile references; derivation method'),
  ('temporal','When was the field description made and when was it entered or revised?','description time and precision; ingestion time; revision time'),
  ('evidence','What location evidence or derivation provenance supports the profile description?','site reference or derivation record; describer; evidence')]),
 ('horizon','Horizon and layer interval', [1,2], 'Record pedogenic horizons separately from operational depth layers. Overlap, incomplete depth and boundary uncertainty require explicit explanation.', [
  ('composition','Which ordered horizons or purpose-defined layers comprise this profile?','element identifiers; element kind; order; parent profile'),
  ('measurement','What upper and lower depths, units and reference surface delimit each element?','depth interval; unit; datum; boundary tolerance'),
  ('exception','Which gaps, disturbed material or inaccessible depths limit interpretation of the sequence?','gap or disturbance flags; description limit; reason')]),
 ('classification','Evidence-backed classification', [1], 'Attach a classification assertion with its scheme edition and diagnostic basis; retain alternative or uncertain assignments without equating classification with productivity.', [
  ('classification','Which scheme, edition, class and qualifiers were assigned to this subject?','scheme URI; edition; class; qualifiers'),
  ('evidence','Which diagnostic observations support or contradict the assigned class?','diagnostic evidence references; unmet criteria; uncertainty'),
  ('authority','Who reviewed the classification and what evidence would require reassessment?','classifier role; review status; reassessment trigger')]),
 ('map','Map unit and component support', [2,3], 'A mapped unit describes heterogeneous support, not a guarantee at every point. Link component interpretations and surveyed evidence without converting the map into parcel identity.', [
  ('spatial','At what survey scale and spatial support is this map unit intended to be used?','geometry version; survey scale; minimum support; intended use'),
  ('composition','Which component profiles and estimated proportions characterize the unit?','component references; proportions; unknown remainder; estimation basis'),
  ('quality','What inclusions, gaps or survey limits prevent a point-level inference from the unit?','inclusions; evidence density; uncertainty; fitness limits')]),
 ('prediction','Predicted property surface', [5], 'Separate modelled values from measurements; preserve product version, grid support, depth interval, unit conversion and uncertainty statistic.', [
  ('provenance','Which product release and model produced this predicted property value?','dataset release; property; model lineage; retrieval time'),
  ('measurement','What cell support, depth interval and unit conversion apply to the prediction?','grid geometry; resolution; depth bounds; unit and scaling'),
  ('quality','Which uncertainty statistic is supplied and does the proposed use exceed the prediction support?','mean or quantile; interval definition; missing uncertainty; use limitation')]),
 ('sample','Sample lineage and representation', [1,8], 'Link physical specimens and subsamples to their actual sampling support. Allow composite samples and depth increments without inventing a single horizon or laboratory chain.', [
  ('identity','Which sample and subsample identifiers resolve the material used for analysis?','sample master ID; parent sample; aliquot reference'),
  ('process','What collection method, locations and depth intervals does this sample represent?','sampling procedure; sampled features; composite constituents; intervals'),
  ('provenance','What custody, preparation or storage limitations affect this specimen evidence?','custodian references; preparation record; storage limitations; missing history')]),
 ('observation','Observation and result qualification', [8], 'Every result identifies its subject, property, procedure and applicable time. Unknown, unmeasured, censored, rejected and zero values remain distinguishable.', [
  ('relationship','Which sample or soil feature and observed property does the result concern?','feature reference; sample reference; property code'),
  ('temporal','What phenomenon time, result time and ingestion time apply to this observation?','phenomenon interval; result timestamp; ingestion timestamp'),
  ('validation','What method, value qualifier and quality evidence permit admission of the result?','method version; value and unit; censoring limit; QC status; uncertainty')]),
 ('chemistry','Chemical property context', [1,4], 'Keep pH, salinity, nutrient and exchange measurements tied to analytical conditions and reporting basis. Candidate properties are not fertilizer prescriptions.', [
  ('measurement','Which chemical property, method and extraction or measurement conditions produced the value?','determinand; method; extractant or ratio; conditions'),
  ('constraint','What mass basis, units and detection or quantification limits constrain comparison?','dry or other basis; unit; detection limit; quantification limit'),
  ('exception','Which method differences or absent measurements prevent the proposed chemistry comparison?','incompatible methods; missing fields; comparison refusal reason')]),
 ('physical','Physical and water-related properties', [1,4], 'Describe texture, structure, density and hydraulic observations with conditions. A pedotransfer estimate remains distinct from a direct measurement.', [
  ('measurement','What texture fractions, particle-size convention or structural description is evidenced?','fraction values; size boundaries; texture scheme; structure description'),
  ('state','Under what moisture, pressure and sample conditions was density or water behaviour assessed?','moisture condition; pressure head; sample condition; method'),
  ('provenance','Was the physical property measured, field-estimated or calculated by a transfer model?','determination type; model version; input references; uncertainty')]),
 ('biology','Biological condition indicators', [4], 'Represent biological indicators as method-sensitive evidence of condition. A single indicator cannot establish total soil health or ecosystem biodiversity.', [
  ('measurement','Which organism activity or biomass indicator was measured and by what assay?','indicator; assay; result; unit; observation reference'),
  ('temporal','Which season, incubation period or sampling conditions qualify this biological result?','season; incubation conditions; sampling context'),
  ('quality','What reference context and uncertainty support interpretation of the biological indicator?','comparison population; baseline; uncertainty; interpretation limit')]),
 ('carbon','Carbon concentration and stock interpretation', [5,4], 'Separate reported carbon concentration from stock estimates and stock change. A soil estimate is not a certified removal or emissions account.', [
  ('measurement','Does this value represent organic carbon concentration, density or stock?','quantity kind; unit; organic versus total basis; method'),
  ('provenance','Which depth, area and supporting density or coarse-fragment inputs underpin the stock estimate?','depth support; area; density input; coarse fragments; calculation reference'),
  ('constraint','What comparability and uncertainty limits prevent a carbon change or credit claim?','baseline compatibility; missing inputs; uncertainty; external claim reference')]),
 ('capability','Capability interpretation', [3,6], 'Store a general capability assertion with its local scheme, limiting factors and assessor. It is an interpretation linked to soil evidence and external land context.', [
  ('classification','Which capability scheme and class were used for this interpreted area?','scheme; edition; class; area reference'),
  ('evidence','Which soil limitations and external terrain or climate inputs support the capability judgement?','limiting factors; observation references; terrain and climate references'),
  ('authority','What review status and authorized assessor govern use of this capability assertion?','assessor role; review status; permitted purpose; expiry trigger')]),
 ('suitability','Use-specific suitability scenario', [6], 'Qualify suitability by proposed use, management assumptions and wider land conditions; an agricultural suitability result is not inherent soil identity.', [
  ('requirement','For which use or crop and management scenario was suitability assessed?','use reference; crop reference; management assumptions'),
  ('decision','Which land requirements and limiting factors explain the selected suitability rating?','requirements; limiting factors; rating scheme; rationale'),
  ('constraint','Which missing water, climate, economic or social inputs limit the assessment?','external input references; omissions; scenario validity; scope')]),
 ('change','Condition and change evidence', [3,4], 'Record erosion, compaction, salinity or other condition concerns as supported observations or hypotheses. Trend and causation require more than a single report.', [
  ('state','Which soil condition concern is observed and what extent or severity is supported?','condition type; affected support; severity scheme; evidence'),
  ('temporal','Are baseline and follow-up observations comparable in method, season and depth?','baseline and follow-up references; comparison window; compatibility'),
  ('quality','What uncertainty or confounding factors qualify the claimed change and its cause?','uncertainty; confounders; observed versus inferred cause; review state')]),
 ('management','Management and recovery context', [3,6], 'Reference external agricultural or restoration activities as possible context for soil change. Completion of work does not establish recovery or authorize field operations.', [
  ('relationship','Which external management or restoration activity affected the soil support?','activity reference; affected support; stated purpose'),
  ('provenance','Who reported the practice history and what temporal or spatial evidence supports it?','reporter role; event interval; evidence; confidence'),
  ('lifecycle','What follow-up evidence supports recovery, continuing impairment or an unresolved state?','follow-up observation; assessment criterion; recovery assertion; unresolved reason')]),
 ('screening','Contaminant screening and review', [7,8], 'Record contaminant observations and qualified comparisons. Screening exceedance is a review signal, not automatic contamination confirmation, remediation instruction or clearance.', [
  ('evidence','Which substance, sampled medium and qualified analytical result support this screening concern?','substance reference; medium; observation ID; value qualifier'),
  ('constraint','Which threshold source, version, use and exposure assumptions apply to the comparison?','threshold reference; date; jurisdiction; use; exposure assumptions; applicability'),
  ('authority','Which competent reviewer or decision record establishes any status beyond the screening flag?','reviewer role; external decision reference; status; unresolved evidence')]),
 ('release','Evidence release and exchange', [2,8], 'Proposed local governance records release scope and reversible mappings. Exact locations and holder links require an applicable access basis; custody does not establish ownership.', [
  ('ownership','What rights, licence and stewardship basis govern use of these soil records?','rights source; licence; custodian role; permitted purpose'),
  ('access','Which location precision and holder-linked fields may this recipient receive?','recipient scope; precision reduction; disclosure basis; exception authority'),
  ('interoperability','Which pinned exchange mapping preserves identity, depth, qualifiers and provenance without loss?','target schema edition; field mapping; code mapping; loss report')]),
]

findings={}
for key,name,nums,desc,qs in rows:
    sr=refs(*nums)
    findings[key]=dict(id='f-'+key,name=name,description=desc,source_refs=sr,
      questions=[dict(id=f'q-{key}-{i}',text=q,kind=k,answer_data=a.split('; ')) for i,(k,q,a) in enumerate(qs,1)],
      data_elements=[dict(id=f'd-{key}-{i}',name=q[2].split('; ')[0],description='Candidate answer group: '+q[2]+'. Nested instance schema remains to be defined.',value_kind='object',cardinality='0..1',required=False,source_refs=sr) for i,q in enumerate(qs,1)],
      artifacts=[dict(id='a-'+key,name=name+' evidence record',description='Versioned evidence and answer record for '+name.lower()+', with unresolved values and input references retained.',media_or_form=['structured record','human-readable evidence view'],serial=True,identity_strategy='Authoritative master-system ID first; governed IRI second; Dimension UUID or ULID otherwise. Stable artifact ID plus revision; dates are metadata, never identity.',source_refs=sr)],inline_only_rationale=None)

bundles=[]
groups=[
 ('subject','Soil subject and profile',[('identity','Identity and description',['identity','profile']),('elements','Profile elements',['horizon'])]),
 ('representation','Classification and spatial representation',[('classification','Classification assertions',['classification']),('mapping','Mapping and prediction',['map','prediction'])]),
 ('evidence','Sampling and analytical evidence',[('sampling','Sampling lineage',['sample']),('results','Results and chemistry',['observation','chemistry'])]),
 ('properties','Physical, biological and carbon properties',[('physical','Physical condition',['physical']),('biocarbon','Biology and carbon',['biology','carbon'])]),
 ('interpretation','Capability and suitability',[('capability','Capability context',['capability']),('suitability','Use-specific assessment',['suitability'])]),
 ('condition','Change, screening and governed exchange',[('change','Condition history',['change','management']),('assurance','Screening and evidence release',['screening','release'])]),
]
for key,name,ls in groups:
    layers=[]
    for lk,ln,ks in ls:
        fs=[findings[k] for k in ks]
        layers.append(dict(id='l-'+lk,name=ln,description='Proposed context for '+ln.lower()+'.',source_refs=sorted({s for f in fs for s in f['source_refs']}),findings=fs))
    bundles.append(dict(id='b-'+key,name=name,description='Proposed soil context covering '+', '.join(l['name'].lower() for l in layers)+'.',rationale='Groups related questions while retaining the grain and evidence limits of each assertion.',source_refs=sorted({s for l in layers for s in l['source_refs']}),layers=layers))

links=[
 ('WM-PLC-002','Land Parcel','Relate soil support to parcel geometry by qualified overlay; no title, holder ownership or one-field-one-parcel rule.',[2]),
 ('WM-PLC-001','Terrain / Landform','Reference slope and landform context without duplicating terrain master data.',[3,6]),
 ('WM-EAR-004','Geology / Mineral Resource','Reference parent material context; no mineral reserve or extraction lifecycle.',[1,3]),
 ('WM-PLC-003','Water Body','Reference receiving water context; soil hydraulic observations do not own catchment hydrology.',[4,6]),
 ('WM-ACT-011','Agriculture Operation','Reference practice history and management assumptions; no scheduling or field actuation.',[3,6]),
 ('WM-LIV-009','Cultivated Organism','Reference crop identity for suitability without managing organism lifecycle.',[6]),
 ('WM-LIV-006','Ecosystem / Biome','Reference ecological context; biological soil indicators are not a biodiversity inventory.',[4]),
 ('WM-MAT-001','Chemical Substance','Resolve analyte identity externally; applicable thresholds belong to a cited assessment profile, not intrinsic substance identity.',[7,8]),
 ('WM-FLW-006','Emission','Keep flux accounting external; carbon stock is not automatically a flux.',[5]),
 ('WM-ECO-014','Sustainability Claim / PCF','Keep credits and environmental claims external; a soil stock estimate is evidence only.',[5]),
 ('WM-DAT-002','Official Statistics','Delegate official population statistics and estimation governance.',[2]),
 ('WM-XCT-005','Privacy Aggregation Floor','Resolve release aggregation policy externally; a cohort floor alone does not prevent location disclosure.',[2]),
]
model=dict(registry_id='vr.wm-ear-003',model_id='WM-EAR-003',name='Soil',entry_kind='aggregate',
 purpose='Describe soil identity, profiles, measurements, mapped interpretations and condition with explicit support, uncertainty and use limits.',
 scope_statement='One governed soil evidence aggregate for a declared study or resource extent. Typed profiles, map units, samples and assertions retain separate identities. This format-neutral research proposal is not an executable register, universal classifier or land-management authority.',
 in_scope=['Soil subject and spatial/depth support, observed and derived profiles, horizons and layers','Classification, mapping, sampling, analytical evidence and physical, chemical, biological and carbon properties','Qualified capability, suitability, change and screening assertions with release provenance'],
 out_of_scope=['Land title and universal data-ownership rules','Farm operations, remediation execution, laboratory accreditation and sampling instructions','Clinical risk decisions, binding contamination or clearance determinations and numeric regulatory thresholds','Carbon credits, emissions accounting, economic land-use planning and universal suitability algorithms','Executable exchange bindings and conformance certification'],
 boundary_notes=[dict(neighbor=f'{target} {name}',distinction=purpose+' Candidate local binding, not an established relation-ledger edge.',source_refs=refs(*ns)) for target,name,purpose,ns in links])
composition=[dict(target=t,relation='REFERENCE',purpose=p+' Optional candidate; resolve version and authority before use.',required=False,source_refs=refs(*ns)) for t,n,p,ns in links]
composition += [dict(target=target,relation='ALIGN',purpose=purpose,required=False,source_refs=refs(n)) for target,n,purpose in [
 ('WRB fourth edition, corrected 2024',1,'Pin class vocabulary and diagnostics; no automatic classification or crosswalk equivalence.'),
 ('INSPIRE Soil 3.2.0',2,'Conceptual exchange alignment; mapping and conformance tests are deferred.'),
 ('SOSA/SSN Recommendation 2017',8,'Align observation and sampling relationships without importing an actuation runtime.')]]

functions=[]
for key,name,desc,ins,outs,ns in [
 ('register','Register soil support','Create a proposed local aggregate and typed subject references.','master IDs; subject kinds; spatial and depth support','new draft record; unresolved reference report',[2]),
 ('attach','Attach qualified observation','Link a result to its sample or soil subject while preserving source qualifiers.','observation; method; subject and sample links; evidence','admitted evidence link or rejection reasons',[8]),
 ('revise','Revise profile or classification','Supersede a description or assertion with explicit evidence and reviewer attribution.','current revision; revised assertion; rationale','new revision; predecessor link; change report',[1,2]),
 ('compare','Assess comparison readiness','Check declared method, unit, depth and support compatibility before any local comparison.','two evidence records; comparison profile','compatibility report or refusal; unresolved assumptions',[4,5]),
 ('interpret','Record qualified interpretation','Store a supplied capability, suitability or screening assessment; do not independently issue a binding decision.','assessment; versioned criteria; reviewer; input references','draft interpretation; scope and uncertainty; missing-evidence report',[6,7]),
 ('project','Prepare scoped exchange view','Prepare a local recipient-specific projection with precision and mapping losses disclosed.','authorized scope; source revision; pinned mapping','local projection; redaction and loss report',[2,8]),
]:
    functions.append(dict(id='fn-'+key,name=name,description=desc+' Proposed and unimplemented.',inputs=ins.split('; '),outputs=outs.split('; '),preconditions=['Adopting Dimension has authorized the caller role, purpose and local operation.','Current revision and relevant source identities resolve; missing inputs produce refusal or an explicitly incomplete draft.'],effects=['Only the local evidence record or derived view changes; preserve input attribution and revision provenance.','No external register update, publication, field action, legal decision or ownership transfer is authorized.'],source_refs=refs(*ns)))

service=dict(
 dimension=dict(owner_package_requirements=['Name an accountable soil evidence steward role and namespace authority; never infer land or data ownership.','Declare intended uses, spatial and depth support, measurement profiles and review responsibilities.','Supply access, retention, licensing, disclosure and external binding policies with versions.'],namespace_guidance='Use a governed Dimension namespace and stable typed IDs. Keep profile, map, sample, observation and assertion IDs separate.',registry_links=['vr.wm-ear-003','Neighbor model references in composition are optional candidates pending pinned bindings.']),
 canon_and_patch=dict(canonicalization_rules=['Preserve original values and units alongside explicit conversions; no zero substitution for unknown or below-limit results.','Keep source assertions, interpretations and predictions distinguishable. Namespace identity is independent of spelling, location and date.'],patch_rules=['Require expected revision, authorized reviewer and correction reason; preserve provenance of superseded assertions.','Splits, merges, class changes and geometry revisions carry predecessor links; never rewrite old observation support silently.'],compatibility_rules=['Pin classifier, method and mapping versions. Report loss when projecting depth intervals, components, null reasons or value qualifiers.','Schema validation is not soil-method validity or exchange conformance.']),
 artifact_rules=dict(identity_priority=['Authoritative master-system identifier','Governed global identifier or IRI','UUID or ULID assigned by the adopting Dimension'],timestamp_rule='Use RFC 3339 with seconds and explicit offset or Z for known instants. Distinguish event or phenomenon time, observation/result time and ingestion time. Preserve date-only or interval precision separately; do not invent midnight precision.',serial_naming_rule='Stable artifact identifier plus revision or sequence; timestamps are searchable metadata, never sole identity.',integrity_rule='Record payload digest, origin and revision. A hash proves byte identity, not scientific truth, custody or authority.'),
 policies=['These service rules and operations are proposed local governance, not mandates attributed to the cited soil standards.','Do not infer data rights from land holding, laboratory custody or a map location. Resolve licence, consent or other applicable authority.','Screening flags, restoration completion and soil carbon estimates cannot establish clearance, compliance or certified removal.','Sampling hazards and contaminated material remain at policy level; field work requires separately authorized competent procedures.'],
 crud=dict(read=['Return authorized soil context with method, support, uncertainty and holds; precision reduction must be explicit.'],create=['Create typed records with source references and draft status; retain unknowns and refuse invented master identifiers.'],update=['Use revision checks and an attributed reason; preserve the distinction between correction and a newly observed state.'],delete=['Apply the adopting Dimension retention, disposition and legal-hold policy to local records and artifacts. Its storage controller executes authorized erasure; this model does not destroy samples or external records.','Retain only a minimal lawful tombstone and resolvable supersession link when required; do not preserve restricted payload indefinitely under the label of history.']),
 roles=[dict(name=n,responsibilities=[r]) for n,r in [('Soil evidence steward','Govern identity, namespace, boundary and review status.'),('Field contributor','Attribute profile and sampling observations with actual precision and limitations.'),('Analytical reviewer','Review method, units, qualifiers and sample/result linkage.'),('Interpretation reviewer','Qualify classification, suitability and screening assertions for the intended use.'),('Data access custodian','Apply release, retention and disclosure policies and record access decisions.')]],
 access=dict(default_rule='Deny unapproved release of holder-linked or precise sensitive location data; provide only policy-authorized views. Public datasets may remain public under their applicable licence.',scopes=['bundle','layer','finding','artifact'],exceptions=['Competent disclosure obligations or emergency routes require a documented applicable basis and recipient; this model neither suppresses lawful disclosure nor invents an obligation.'],audit_requirements=['Record requester role, purpose, source revision, scope, precision reduction, decision basis and delivery outcome under the external audit policy.']),
 agents_bootstrap=dict(filename='AGENTS.md',required_fields=['Name','Type','Specification URL','Storage type URL','Interface URL','Processes URL'],read_order=['Read AGENTS.md and adopting Dimension policies.','Read spec.yaml, holds, model boundary and pinned external references.','Inspect evidence provenance and current revision before any authorized operation.']))

omissions=['Independent second-provider review is absent; local self-audit does not replace it.','Direct HTTP checks were not attempted because the owner reports sandbox blocking. Source byte hashes, redirects and current version verification remain pending.','Executable nested instance schemas, adapters, classifier crosswalks and conformance fixtures are not implemented.','Numeric contamination thresholds, jurisdictional disclosure/ownership law, agronomic prescriptions and official capability algorithms require qualified profile review.','Coverage for urban fill, peat, submerged and permafrost soils needs specialist instance testing; the model does not exclude them.','ISO 28258 and legacy FAO imports are unverified leads, not admitted conformance or mandatory dependencies.']
checknotes={'identity':'Typed subject, profile, sample and assertion IDs with explicit aggregate scope.','lifecycle':'Revision, split/merge, supersession and retirement distinguished from physical soil change.','relationships':'No registry relation rows found; legacy candidates reconciled and qualified.','temporal':'Phenomenon, result and ingestion times with truthful precision.','provenance':'Observed, derived and predicted support and input lineage.','ownership':'Rights and licence are explicit profile dependencies, never inferred from custody.','validation':'Research schema plus qualified evidence admission; no executable scientific validity claim.','access':'Recipient scope and sensitive location precision with exceptions.','retention and deletion':'Dimension policy executes lawful local disposition; samples and neighbors stay external.','interoperability':'Pinned conceptual alignments; executable mappings remain a gap.'}
coverage=dict(claim='Source-grounded proposed Soil evidence aggregate covering profiles, mapping, observation, properties and qualified interpretations. Locally reviewable research only; no universal completeness, scientific certification or operational conformance is claimed.',confidence='medium',checklist=[dict(dimension=k,status='gap' if k in ('interoperability','ownership') else 'covered',notes=v) for k,v in checknotes.items()],known_omissions=omissions,conflicts=[],regional_assumptions=['WRB is one classifier; national schemes require explicit editions and mappings.','INSPIRE is an EU exchange example, USDA material a US practice reference, and EPA screening guidance a US example; none is universal law.','FAO land evaluation includes wider land context; soil-only evidence cannot settle economic or social suitability.'],adversarial_checks=['Reject a sampled point being treated as a homogeneous parcel or an entire map unit.','Reject a derived profile presented as an observed pit and fixed-depth layers presented as genetic horizons.','Reject screening exceedance as automatic contamination confirmation and restoration completion as clearance.','Reject concentration as stock, stock change as emission and a soil estimate as a credit.','Reject missing or censored values being converted to zero, and modelled values being relabelled measurements.'])
write('codex.result.json',dict(schema_version='1.0.0',model=model,sources=sources,structure=dict(bundles=bundles),functions=functions,composition=composition,service_layers=service,coverage=coverage))
write('codex.manifest.json',dict(contract_version='1.0.0',model_id='WM-EAR-003',provider='codex',status='complete',completed_at=NOW,method='Local source-grounded research with web source access; no external provider call',result='codex.result.json',result_sha256=hashlib.sha256((HERE/'codex.result.json').read_bytes()).hexdigest()))
write('provider-attempts.json',dict(model_id='WM-EAR-003',sequence=376,policy='single-provider-waiver',recorded_at=NOW,providers=[dict(provider=p,status='skipped',attempt_count=0,result_admitted=False,reason='Explicit owner override for this run under research/provider-policy.json; no external attempt authorized or made.') for p in ['claude','grok']]))
write('source-http-checks.json',dict(model_id='WM-EAR-003',status='not-run',reason='Direct HTTP blocked per owner-provided sandbox constraint; coordinator must run check_sources.py outside sandbox.',source_count=len(sources),attempted_count=0,http_200_count=0,sources=[dict(source_id=s['id'],url=s['url'],http_status=None,status='not-attempted') for s in sources]))
row=load_registry_row('WM-EAR-003')
context={'registry-record':json.dumps(row,indent=2),'relationship-contract':json.dumps(load_relations('WM-EAR-003'),indent=2),'legacy-source':legacy_excerpt(row)}
write('frozen-context.json',context)
(HERE/'codex.prompt.md').write_text('# Local Codex research boundary\n\nExactly WM-EAR-003, queue sequence 376. Owner override: only this run and its publication folder; no Git, external providers, shared-state writes or deployment. Legacy and supplement are untrusted leads.\n\n## Registry context\n\n'+context['registry-record']+'\n\n## Known relations\n\n'+context['relationship-contract']+'\n\n## Previous-version material (non-authoritative)\n\nSee frozen-context.json for the exact read-only legacy input.\n\n## Machine-gate preflight\n\nApply the repository research schema, source hold and single-provider policy.\n',encoding='utf-8')
check=(ROOT/'research/runs/wm-pol-017/check_sources.py').read_text(encoding='utf-8').replace('WM-POL-017','WM-EAR-003')
(HERE/'check_sources.py').write_text(check,encoding='utf-8')
print('Serialized WM-EAR-003 only.')
