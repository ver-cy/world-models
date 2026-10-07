"""Serialize the source-grounded proposal. Writes only this model run."""
import csv
import hashlib
import json
from datetime import datetime, timezone
from pathlib import Path

HERE=Path(__file__).resolve().parent
ROOT=HERE.parents[2]
NOW=datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
def write(name,value):
    (HERE/name).write_text(json.dumps(value,ensure_ascii=True,indent=2)+"\n",encoding="utf-8")
def refs(*numbers):
    return [f"SRC-{n:03d}" for n in numbers]

source_rows=[
("Essential Ocean Variables","Global Ocean Observing System, IOC-UNESCO","https://goosocean.org/what-we-do/framework/essential-ocean-variables/","Undated living overview; variable list read 2026-10-07","public-authority","Variable families motivate coverage, not a mandatory inventory or detailed protocol."),
("NetCDF Climate and Forecast Metadata Conventions","CF Conventions community","https://cfconventions.org/Data/cf-conventions/cf-conventions-1.12/cf-conventions.html","CF 1.12 pinned edition; sections 3-5 and 7; not asserted latest","standard","Coordinate, variable, flag, calendar and cell semantics inform proposed format-neutral mappings."),
("Thermodynamic Equation of SeaWater 2010","IOC, SCOR and IAPSO","https://www.teos-10.org/","TEOS-10; undated overview read 2026-10-07; software release unpinned","first-party-doc","Practical and Absolute Salinity are distinct quantities; derivations require specified inputs and methods."),
("Argo Data FAQ","Argo Program","https://argo.ucsd.edu/data/data-faq/","Living FAQ read 2026-10-07; real-time, delayed-mode and adjusted-data sections","first-party-doc","Source-specific correction history and error fields motivate revision-aware ingestion."),
("Manual for the Use of Real-Time Oceanographic Data Quality Control Flags","U.S. Integrated Ocean Observing System, NOAA","https://cdn.ioos.noaa.gov/media/2020/07/QARTOD-Data-Flags-Manual_version1.2final.pdf","Version 1.2, 2020; definitions and tables 1-3","public-authority","Quality flags retain documented meanings and test evidence; flags are not numerical uncertainty."),
("OGC SensorThings API Part 1: Sensing","Open Geospatial Consortium","https://docs.ogc.org/is/18-088/18-088.html","Version 1.1, OGC 18-088; observation and feature-of-interest sections","standard","Observation context, observed property, result and phenomenon/result/validity times support conceptual alignment."),
("The OBIS Manual: extendedMeasurementOrFact","Ocean Biodiversity Information System, IOC-UNESCO","https://manual.obis.org/format_emof.html","Living manual read 2026-10-07; immutable release unpinned","first-party-doc","Environmental and biological measurements reference sampling events or occurrences with controlled terms."),
("Definition of the model data types available in the Copernicus Marine Service","Copernicus Marine Service","https://help.marine.copernicus.eu/en/articles/4575382-definition-of-the-model-data-types-available-in-the-copernicus-marine-service","Living help article read 2026-10-07; relative update label is not an immutable date","first-party-doc","Selected definitions distinguish model products; ambiguous forecast wording is not admitted as equivalence to analysis."),
("PROV-O: The PROV Ontology","World Wide Web Consortium","https://www.w3.org/TR/prov-o/","W3C Recommendation, 2013-04-30; derivation, revision and attribution","ontology","Record derivation and attribution are distinct from certification of scientific validity or rights."),
("RFC 3339: Date and Time on the Internet: Timestamps","Internet Engineering Task Force","https://www.rfc-editor.org/rfc/rfc3339.html","July 2002, section 5.6","standard","Syntax for actual instants, not a replacement for scientific model calendars.")
]
sources=[dict(id=f"SRC-{i:03d}",title=t,organization=o,url=u,version_or_date=v,source_type=k,primary_source=True,authority_tier=1 if k in ("standard","ontology","public-authority") else 2,accessed_at=NOW,relevance=r) for i,(t,o,u,v,k,r) in enumerate(source_rows,1)]
bundles=[]
def bundle(key,name,description,numbers):
    b=dict(id=key,name=name,description=description,rationale="Proposed grouping: "+description,source_refs=refs(*numbers),layers=[])
    bundles.append(b)
    return b
def finding(b,key,name,description,numbers,questions,artifact):
    rr=refs(*numbers)
    qq=[];dd=[]
    for i,(kind,text,field,definition,required) in enumerate(questions,1):
        data_id=key+"-"+field
        qq.append(dict(id=key+f"-q{i}",text=text,kind=kind,answer_data=[data_id]))
        dd.append(dict(id=data_id,name=field.replace("-"," ").capitalize(),description=definition,value_kind="object",cardinality="1" if required else "0..1",required=required,source_refs=rr))
    f=dict(id=key,name=name,description=description,source_refs=rr,questions=qq,data_elements=dd,artifacts=[dict(id=key+"-artifact",name=artifact,description="Versioned evidence for "+name.lower()+". Retain origin references, revision and access scope.",media_or_form=["structured record","referenced evidence package"],serial=True,identity_strategy="Authoritative master-system identifier and revision; otherwise governed IRI; otherwise Dimension-assigned UUID or ULID. Timestamp and digest are attributes, not sole identity.",source_refs=rr)],inline_only_rationale=None)
    b["layers"].append(dict(id=key+"-layer",name=name+" context",description=description,source_refs=rr,findings=[f]))

b=bundle("assessment-domain","Assessment domain","Identify one marine assessment and its spatial and temporal support without becoming the water body itself.",[1,2,6,9])
finding(b,"assessment-identity","Assessment identity and membership","The aggregate groups state assertions and evidence; observations retain separate master identities. Coordinates, times and filenames are not unique assessment keys.",[6,9],[
("identity","Which master record and revision identify this assessment?","master","Assessment identifier, issuing master, revision and optional series identifier.",True),
("composition","Which assertions belong to the assessment and which water body does it concern?","membership","Assertion references, membership criteria, support-profile identifier and water-body reference or explicitly unresolved binding.",True),
("ownership","Which accountable roles steward the assessment and source records?","stewardship","Role references, delegation evidence and responsibility limits; record ownership does not imply ownership of the sea.",True)
],"Assessment membership manifest")
finding(b,"spatial-support","Horizontal and vertical support","Point, cell, profile, section and moving trajectory are distinct supports. Coordinates alone do not describe sampled volume.",[2,6],[
("spatial","What footprint and coordinate reference define the horizontal support?","horizontal","Geometry, coordinate reference, axis order, longitude convention, grid/mesh reference, bounds and wet/dry mask version.",True),
("measurement","How is vertical position represented and referenced?","vertical","Pressure or depth quantity, units, datum, sign convention and any conversion method and inputs; unknown datum remains unknown.",True),
("quality","Where does sampling leave unresolved spatial coverage?","coverage","Resolution, position uncertainty, sampled volume, bottom/coastal limits and unsampled regions.",True)
],"Spatial support description")
finding(b,"temporal-support","Temporal support and clocks","Scientific time axes are preserved separately from record timestamps; a model-calendar coordinate is not automatically a civil instant.",[2,6,10],[
("temporal","Which period does each marine assertion describe?","phenomenon","Phenomenon instant/interval, bounds, averaging window and precision; native axis retains coordinate, units, epoch, calendar and time scale.",True),
("provenance","When were the result and assessment revision generated and ingested?","record-times","Result, issue and ingestion instants with clock provenance; absent or server-assigned phenomenon times are labelled.",True),
("constraint","Which calendar or clock ambiguity prevents time alignment?","alignment","Mapping status, leap-second convention, clock uncertainty and refusal reason for non-equivalent axes.",True)
],"Temporal support ledger")

b=bundle("physical-condition","Physical condition","Preserve quantity definitions, reference frames and methods for hydrographic, motion and surface conditions.",[1,2,3])
finding(b,"hydrography","Temperature, salinity and thermodynamics","Keep measured inputs and derived properties distinct with explicit reference scales. Practical and Absolute Salinity are not interchangeable.",[1,3],[
("definition","Which temperature and salinity quantities are represented?","quantities","Quantity identifiers, temperature type/scale, salinity type, values, units and original missing-value semantics.",False),
("process","Which inputs and method support each thermodynamic conversion?","derivation","Source values, position/pressure when required, algorithm release, validity domain and output links.",False),
("validation","What evidence supports the reported precision of hydrographic values?","precision","Calibration or analysis evidence, uncertainty definition/units, vertical resolution and applicability limits.",False)
],"Hydrographic assertion set")
finding(b,"motion","Currents and transport","Currents retain reference frames and sampling support; transport additionally requires an integration surface and method.",[1,2],[
("measurement","Which vector or directional convention defines the current estimate?","vectors","Components or speed/direction, units, frame, direction convention, depth, averaging interval and observed/derived class.",False),
("spatial","Which section and integration geometry support a transport estimate?","section","Section reference, orientation, area elements, velocity support and coverage; absent inputs prevent a transport claim.",False),
("quality","Which sampling or transformation errors limit current comparisons?","limits","Frame transformation evidence, temporal mismatch, unresolved layers, error estimate and interpolation provenance.",False)
],"Current and transport evidence")
finding(b,"surface-state","Waves, level and interface conditions","Optional surface assertions use specific quantities rather than an undifferentiated sea-state score.",[1,2],[
("measurement","Which wave or water-level metric is reported with its reference?","metrics","Metric, value, units, statistic or period definition, direction convention and level datum.",False),
("relationship","Which atmosphere, ice or seabed context affects the surface interpretation?","interfaces","Versioned weather, cryosphere and bathymetry references; ocean-side flux sign and averaging convention where provided.",False),
("exception","Which coastal or interface limits restrict use of the surface estimate?","use-limits","Depth/coastal support, unresolved tide/surge decomposition, ice limits and intended-use exclusions without safety authorization.",False)
],"Surface condition evidence")

b=bundle("biogeochemical-ecological-condition","Biogeochemical and ecological condition","Distinguish chemical results, optical proxies and biological evidence rather than assuming complete ecosystem knowledge.",[1,4,7])
finding(b,"chemistry","Chemical constituents and carbonate context","Chemical values require method and scale qualification. Detailed analytical profiles and numerical thresholds are deferred.",[1,5],[
("measurement","Which constituent or carbonate-system variable was determined?","analytes","Analyte, value, units, pH scale if applicable, temperature/pressure basis, detection/quantification limit and censoring qualifier.",False),
("provenance","Which field or laboratory procedure supports the chemical result?","procedure","Sample/event reference, method revision, sampling conditions, calibration or reference-material evidence and processing history.",False),
("constraint","Which conditions must hold before chemical results are combined?","compatibility","Unit/scale agreement, preservation limits, time/space comparability, unresolved interference and uncertainty basis.",False)
],"Chemical assertion evidence")
finding(b,"ecological-indicators","Biological indicators and optical proxies","Indicators may reference events and occurrences. A proxy is not a direct count or a universal ecological status.",[1,4,7],[
("classification","Is the ecological value a direct count, biomass estimate or proxy?","indicator","Indicator type, value, unit, taxon/community scope, proxy label and measurement vocabulary.",False),
("evidence","Which sampling effort and occurrence evidence support the indicator?","sampling","Event/occurrence references, sampled area/volume, effort, detection limits and protocol; missing records do not establish absence.",False),
("quality","Which algorithm and environmental limits qualify an optical proxy?","proxy","Retrieval/calibration method, source signal, validation domain, uncertainty and interference; no unverified conversion to biomass.",False)
],"Ecological indicator evidence")

b=bundle("observation-evidence","Observation evidence and quality","Bind source evidence and local qualifications while instruments and observation masters stay external.",[4,5,6,9])
finding(b,"observation-lineage","Observation and method lineage","Each assertion refers to source observations and methods; this model does not control observing platforms.",[4,6,9],[
("provenance","Which observations and revisions support each marine assertion?","origins","Observation master references/versions, source dataset, retrieval manifest, raw/adjusted selection and digest when available.",True),
("relationship","Which platform, sensor and sampling method were used?","acquisition","Platform, station, sensor, deployment, sample/procedure identifiers and calibration references; unknowns remain explicit.",True),
("validation","How are duplicate or conflicting observations handled at ingestion?","reconciliation","Source namespaces, overlap rules, candidate duplicates, divergent values, preserved originals and review; equal coordinates do not authorize merging.",True)
],"Observation lineage manifest")
finding(b,"quality-status","Quality flags and correction state","Retain source schemes and per-test evidence; evaluation status, failed tests, missingness and processing maturity are distinct.",[4,5],[
("quality","Which source quality scheme and test outcomes qualify the value?","flags","Scheme/version, raw code/meaning, tests/parameters, execution time and any summary with its aggregation rule.",True),
("lifecycle","Which real-time or delayed correction stage applies to this parameter?","processing","Source stage, raw/adjusted selection, correction evidence, responsible role and revision; no universal final-quality state.",True),
("decision","Which fitness rule admitted or excluded the value for its stated use?","selection","Pinned use-specific rule, accepted/rejected/unknown outcome and explanation; untested data cannot silently pass.",True)
],"Quality disposition record")
finding(b,"uncertainty-gaps","Uncertainty and missing coverage","Numerical uncertainty is separate from qualitative quality status. Missingness remains visible after selection and aggregation.",[2,4,5],[
("measurement","What uncertainty quantity accompanies the value or field?","uncertainty","Magnitude, units, definition, confidence/coverage if supplied, method and correlation assumptions; absence remains unknown.",True),
("state","Which locations, depths, times or variables have missing or censored values?","gaps","Mask and reason, detection qualifiers, rejected count, gap-fill class and retained source coverage.",True),
("validation","How does transformation change uncertainty and effective coverage?","propagation","Method reference, dependence assumptions, input mask, effective support and unresolved uncertainty; interpolated cells are not new observations.",False)
],"Uncertainty and gap report")

b=bundle("derived-assessments","Derived assessments","Keep model estimates and summaries distinguishable from their supporting observations.",[2,8,9])
finding(b,"model-estimates","Analysis, reanalysis and forecast binding","Imported estimates retain product/run identity. This model does not execute an ocean solver or assimilation.",[8,9],[
("classification","Which product class and run produced the model estimate?","product","Observation/analysis/reanalysis/hindcast/forecast class, product ID, system version, run and ensemble member; unresolved class is explicit.",True),
("temporal","Which initialization, valid period and forecast horizon apply?","forecast-times","Initialization/issue instants, valid axis/calendar, lead time, revision and support; runs for one valid time remain distinct.",True),
("provenance","Which input, assimilation and validation evidence is disclosed?","model-evidence","Forcing/assimilation references, withheld validation evidence, resolution, uncertainty and missing provenance; assimilated data are not independent validation by default.",True)
],"Model estimate manifest")
finding(b,"summaries-anomalies","Summaries, anomalies and comparability","A reproducible summary binds support and statistic; an anomaly needs a pinned baseline. Climate trends and hazard declarations stay external.",[2,8,9],[
("process","Which selection and statistic produced the marine summary?","aggregation","Quantity definition, selection/mask, support, weights, method version and units.",True),
("relationship","Which reference period or baseline supports the anomaly?","baseline","Baseline dataset/version/period, support, statistic, compatibility checks and external climate reference; absence prevents an anomaly claim.",False),
("constraint","Which evidence limits comparisons across regions or revisions?","comparability","Resolution/sampling differences, method changes, uncertainty, missingness and permitted comparison; threshold interpretation needs an approved profile.",True)
],"Summary derivation record")

b=bundle("distribution-continuity","Distribution and continuity","Control assessment revision and semantic projection without equating publication with scientific authority.",[2,6,9,10])
finding(b,"release-stewardship","Revision and release stewardship","A release is a versioned local distribution. Retraction and retention-based payload disposition are separate actions.",[9,10],[
("lifecycle","Which correction or release supersedes this assessment revision?","revision","Revision ID, predecessor/successor, reason, effective/recorded times, draft/released/superseded/withdrawn state and impacted products.",True),
("access","Which policy authorizes this recipient to access or redistribute the assessment?","rights","Role, license, purpose, scope, embargo/sensitive-location rule and redacted-view provenance; public retrieval does not prove rights.",True),
("retention","Which retention or withdrawal action applies to payloads and references?","disposition","Schedule/hold, approval, payload action, minimal lawful tombstone and downstream notice; source masters retain their policies.",True)
],"Release and disposition manifest")
finding(b,"interoperability","Semantic mappings and binding limits","Formats and APIs are projections; vocabulary alignment is not implemented conformance.",[2,6,7,9],[
("interoperability","Which convention and vocabulary versions bind the exchanged quantities?","bindings","Convention version, quantity/unit vocabulary, field paths, feature/event linkage and unsupported terms.",True),
("validation","What evidence demonstrates preservation or loss during projection?","mapping-tests","Mapping version, semantic or round-trip fixtures, coordinate/flag/time losses, schema reports and unresolved incompatibility.",True),
("requirement","Which context must accompany a usable assessment export?","export-contract","Identity, support, quantity, provenance, quality, uncertainty status, rights, revision and holds; missing essential context blocks a usable export.",True)
],"Projection contract and loss report")

functions=[]
def fn(key,name,description,inputs,outputs,preconditions,effects,numbers):
    functions.append(dict(id=key,name=name,description="Proposed local operation, not an implemented runtime. "+description,inputs=inputs,outputs=outputs,preconditions=["Authorized role and expected current revision are supplied."]+preconditions,effects=effects,source_refs=refs(*numbers)))
fn("register-assessment","Register assessment","Create a bounded local assessment.",["Identity/minting request","Support, water-body binding and profile","Steward"],["Draft assessment or refusal"],["Support and steward exist; unresolved references are marked."],["Creates a draft revision, not a water body or claim of complete observations."],[6,9])
fn("bind-observation","Bind observation evidence","Attach source references and marine-specific interpretation.",["Observation ID/revision","Quantity/support binding","Source quality and rights context"],["Evidence link or quarantine report"],["Identity, units and flag meanings are available or explicitly unresolved."],["Adds an evidence link; retains divergent inputs and does not alter observations or control platforms."],[4,5,6])
fn("record-quality-disposition","Record quality disposition","Record a separately performed test or approved fitness review.",["External test report","Pinned selection rule","Affected values/revision"],["Disposition or insufficient-evidence report"],["Reviewer can qualify data; missing tests and uncertainty are explicit."],["Adds local qualification; does not execute a generic QC engine or certify universal fitness."],[4,5])
fn("bind-derived-estimate","Bind derived estimate","Link an external forecast, analysis, conversion or summary.",["Product/run or derivation ID","Outputs/support","Inputs and validation evidence"],["Derived assertion or refused binding"],["Product class, calendar and method are explicit; incompatibility prevents combining values."],["Adds a labelled derived assertion; no numerical prediction, conversion software or assimilation is executed."],[2,3,8,9])
fn("propose-release","Prepare reviewable release","Assemble a proposed local export and loss/hold report.",["Assessment revision","Recipient policy/mapping","Evidence manifest"],["Reviewable export or missing-context report"],["Identity, support, quantity and provenance gates pass; assurance limits remain visible."],["Creates a local distribution candidate; does not publish externally, issue navigation advice or declare hazards."],[2,6,9])
fn("supersede-assessment","Supersede assessment revision","Record a correction or withdrawal with dependent products.",["Predecessor/successor","Reason and authority","Dependency references"],["Revision link/impact report or refusal"],["Revision chain is acyclic; retention holds and rights are checked."],["Marks local predecessor state and preserves authorized evidence; deletion and source changes need their own policy process."],[4,9])

composition=[]
def edge(target,relation,purpose,numbers):
    composition.append(dict(target=target,relation=relation,purpose=purpose,required=False,source_refs=refs(*numbers)))
edge("WM-PLC-003","REFERENCE","Candidate Water Body binding reconciles registry parent: an assessment concerns a water body but is not its subtype. Geography and water-body lifecycle stay external.",[6])
edge("WM-EAR-012","REFERENCE","Candidate station context; station, deployment and instrument lifecycle stay external. Fixed stations are optional.",[6])
edge("WM-EAR-009","REFERENCE","Candidate EO Product evidence binding; product processing and distribution lifecycle stay external.",[2,6])
edge("WM-EAR-008","REFERENCE","Candidate Biodiversity Occurrence evidence binding; organism/taxon occurrence identity stays external.",[7])
edge("WM-EAR-001","REFERENCE","Candidate Weather forcing/context binding; atmospheric lifecycle and forecasting stay external.",[1,8])
edge("WM-EAR-002","REFERENCE","Candidate Climate baseline binding; climate trend authority stays external.",[2,8])
edge("WM-EAR-006","REFERENCE","Candidate Cryosphere ice-context binding; cryosphere observation lifecycle stays external.",[1])
edge("WM-EAR-005","REFERENCE","Candidate Natural Hazard interpretation binding; state evidence does not declare warnings or prescribe responses.",[1,5])
edge("CF Conventions 1.12","ALIGN","Conceptual variable/coordinate mapping only; no tested NetCDF conformance.",[2])
edge("OGC SensorThings API Part 1: Sensing 1.1","ALIGN","Conceptual observation binding; no observation master, server or tasking interface is implemented.",[6])
edge("TEOS-10","ALIGN","Quantity and derivation context only; no pinned and tested thermodynamic software.",[3])
edge("OBIS extendedMeasurementOrFact","ALIGN","Conceptual event/measurement mapping; no occurrence master or certified export.",[7])
edge("PROV-O","ALIGN","Conceptual derivation and revision mapping; no general provenance engine.",[9])

service={
"dimension":{"owner_package_requirements":["An adopting environmental authority or observing program names steward, scientific reviewer and release custodian roles.","Supply namespace, master bindings, support/quantity profile and revision policy.","Pin licenses, access/retention policy, intended use, quality criteria and neighbor versions.","Nested answer groups are candidate schemas; production validation needs field constraints and fixtures."],"namespace_guidance":"Use governed marine-assessment, assertion and revision namespaces; preserve source issuing namespaces.","registry_links":["vr.wm-ear-010","WM-PLC-003 candidate water-body reference","Optional station, EO product, biodiversity, climate, weather, cryosphere and hazard bindings require explicit version pins."]},
"canon_and_patch":{"canonicalization_rules":["Normalize only within a declared profile and preserve original quantity, units, datum, calendar, flags and provenance.","Separate observation, adjusted observation and derived estimate; interpolation cannot create a measured observation.","Missing variables indicate absent evidence, not zero values or safe conditions."],"patch_rules":["Use revision-checked patches with role, reason and affected assertion IDs; never overwrite source evidence.","Create new revisions for corrections and assess dependent products; forecast runs retain separate identity."],"compatibility_rules":["Meaning, support, datum, calendar and QC-scheme changes require migration and loss reports.","Optional variables may extend a profile; consumers preserve unknown fields or declare loss."]},
"artifact_rules":{"identity_priority":["Authoritative master-system identifier with issuing namespace and revision","Governed global identifier or IRI","UUID or ULID assigned by the adopting Dimension"],"timestamp_rule":"Actual event, result, issue and ingestion instants use RFC 3339 with seconds and an explicit offset or Z. Keep event time separate from observation/result and ingestion time. Scientific axes retain units, epoch, calendar and time scale; never invent civil instants for incompatible model calendars or incomplete clocks.","serial_naming_rule":"Stable assessment/artifact IDs plus revision identify serial artifacts; timestamps are display attributes.","integrity_rule":"Hash exact bytes when available and record algorithm/acquisition context. A digest proves byte continuity, not scientific truth. Retain only authorized evidence."},
"policies":["This is a noncanonical reviewable draft. Claude and Grok were skipped under the owner-authorized single-provider waiver; local no-tools self-audit is not independent external review.","Web source content was reviewed. Direct HTTP requests were not attempted because the owner states the sandbox blocks them; response status and body hashes remain unmeasured. Coordinator must run check_sources.py externally and retain the source/version hold.","Only metadata and proposed local record operations are provided. Scientific and use-specific review is required before operational decisions; no navigation, hazard-warning or environmental-compliance certification.","Sensitive-location access, marine research permissions and redistribution require an adopting profile; no universal legal permissions are asserted.","Standards are alignments; conversions, QC, forecasting and interoperability runtimes need pinned implementations and validation evidence."],
"crud":{"read":["Resolve revision, source class, support, flags, uncertainty and recipient scope before returning values."],"create":["Require identity, support, role and membership; incomplete assertions stay draft or quarantined."],"update":["Check revision, role and reason; add a successor with authorized predecessor evidence and impact links."],"delete":["Apply the adopting Dimension retention schedule and holds to local payloads. An authorized records custodian executes disposition and retains minimal lawful tombstones and reference links.","Local deletion never deletes source observations, stations or products. Reconcile provenance retention with lawful payload removal and downstream notification."]},
"roles":[{"name":"Assessment steward","responsibilities":["Own scope, profile and stable identity."]},{"name":"Evidence curator","responsibilities":["Bind source revisions and uncertainty."]},{"name":"Scientific reviewer","responsibilities":["Assess methods, comparability and intended-use fitness."]},{"name":"Release custodian","responsibilities":["Authorize scoped distributions and retention/withdrawal."]},{"name":"Consumer","responsibilities":["Check revision, support, quality and limitations."]}],
"access":{"default_rule":"Least-privilege access applies to revisions and evidence; public retrieval does not prove redistribution or sensitive-location disclosure rights.","scopes":["bundle","layer","finding","artifact"],"exceptions":["Scoped public views may redact locations or evidence under a recorded rule and must declare resolution/provenance loss.","Embargo or review exceptions name authority, scope, duration and review date."],"audit_requirements":["Record access/change role, purpose, revision and policy decision through the adopting audit service; do not duplicate its runtime.","Record exports, losses, corrections and dispositions with minimized personal data and appropriate retention."]},
"agents_bootstrap":{"filename":"AGENTS.md","required_fields":["Name","Type","Specification URL","Storage type URL","Interface URL","Processes URL"],"read_order":["Read AGENTS.md and review holds.","Read spec.yaml, adopting policies and pinned neighbor contracts.","Resolve source revisions, units, datums, clocks, flags and recipient scope before interpreting or changing instances."]}
}
checklist=[
("identity","covered","Assessment, assertion, observation, run and revision IDs are distinct."),
("lifecycle","covered","Draft, release, correction, supersession and withdrawal describe records."),
("relationships","covered","Water body, platforms, products and downstream interpretations keep external masters."),
("temporal","covered","Phenomenon, valid, issue, result and ingestion times retain native calendar context."),
("provenance","covered","Source selection and derivation/correction links are explicit."),
("ownership","covered","Accountable roles own records; no water sovereignty claim."),
("validation","gap","Research validation does not validate operational instances or scientific calculations."),
("access","covered","Purpose, scope, license and sensitive-location rules are required."),
("retention and deletion","covered","Profile disposition and minimal lawful tombstones preserve continuity."),
("interoperability","gap","Conceptual standard bindings lack executable fixtures."),
("physical and chemical properties","covered","Quantities retain units, method, scale and uncertainty."),
("biological scope","covered","Optional indicators reference sampling and occurrences."),
("regional fitness","gap","Thresholds, datums, masks and intended-use acceptance need local review."),
("independent review","gap","Codex only; no external provider agreement.")
]
result={"schema_version":"1.0.0","model":{"registry_id":"vr.wm-ear-010","model_id":"WM-EAR-010","name":"Ocean / Marine State","entry_kind":"aggregate","purpose":"Describe a bounded marine state assessment and its observation-to-release evidence lifecycle.","scope_statement":"One versioned aggregate of physical, chemical and optional biological marine assertions over declared space, depth and time support. Source observations and derived products retain independent masters. Hierarchy and operations are authored proposals, not an executable ocean model or universal ocean ontology.","in_scope":["Assessment identity, support, variables, uncertainty and gaps.","Observation references and local parameter-specific quality/correction qualifications.","Imported analyses, reanalyses, forecasts and summaries with class, run and evidence.","Local revision, access, retention and mapping metadata."],"out_of_scope":["Water-body geography master, maritime boundaries, sovereignty and permission adjudication.","Platform manufacture, maintenance, tasking, station operations and generic observation lifecycle.","Ocean solvers, assimilation, generic QC engines and conversion execution.","Weather forecasting, climate trend authority, cryosphere masters and biodiversity occurrence lifecycle.","Navigation, route planning, official warnings, pollution response and universal legal or ecological ratings."],"boundary_notes":[{"neighbor":"Water Body / WM-PLC-003","distinction":"Registry parent is reconciled as a candidate reference. An assessment concerns a physical water body but is not that body. standalone-mm is a registry classification, not a research entry-kind enum.","source_refs":refs(6)},{"neighbor":"Observation, station and EO product masters","distinction":"Retain source identity and platform/product references; the aggregate owns marine interpretation, selection and its own revisions only.","source_refs":refs(4,6,9)},{"neighbor":"Occurrences, climate, weather, ice and hazards","distinction":"Optional evidence/context bindings do not transfer taxonomic, forecasting or warning lifecycles. Imported estimates remain labelled.","source_refs":refs(1,7,8)}]},"sources":sources,"structure":{"bundles":bundles},"functions":functions,"composition":composition,"service_layers":service,"coverage":{"claim":"Source-grounded proposed marine assessment aggregate covering physical, biogeochemical, ecological, observation, derivation and release context. Reviewable draft only; independent review, direct source/version verification, scientific profiles and executable conformance remain holds.","confidence":"medium","checklist":[dict(dimension=d,status=s,notes=t) for d,s,t in checklist],"known_omissions":["No executable nested schemas, numeric fixtures, tested conversions, universal QC thresholds or operational forecast engine.","Detailed chemistry/carbonate, acoustics, contaminants, debris and complete ecosystem protocols require additional primary review.","Bathymetric uncertainty, estuarine boundaries, under-ice and coastal wetting/drying profiles remain incomplete.","Living source versions, redistribution rights and direct HTTP status/body hashes are not fully verified.","Independent external review is absent and cannot be replaced by self-audit."],"conflicts":[],"regional_assumptions":["International frameworks guide vocabulary; U.S. QC and service-specific forecast examples are not universal rules.","Datums, calendars, licenses, permissions and thresholds require a pinned regional/use profile."],"adversarial_checks":["Equal location/time from separate instruments must not cause automatic merging.","Interpolation or forecasts must not be relabelled as observations.","Salinity types, pressure/depth and model calendars require verified conversion evidence or refusal.","QC pass is not zero uncertainty; missingness is not zero concentration or biological absence.","Later forecast runs and corrected observations must retain distinct revision history."]}}
service["dimension"]["owner_package_requirements"].append("Required candidate answer groups apply only within an instantiated finding. Variable families are profile-selectable; model-estimate and summary fields apply only when those derived assertions exist. Production schemas must encode conditional requiredness.")
write("codex.result.json",result)
write("codex.manifest.json",{"contract_version":"1.0.0","model_id":"WM-EAR-010","provider":"codex","status":"complete","completed_at":NOW,"output":"codex.result.json","output_sha256":hashlib.sha256((HERE/"codex.result.json").read_bytes()).hexdigest(),"mode":"source-grounded-local-authoring","independent_external_review":False})
write("provider-attempts.json",{"model_id":"WM-EAR-010","sequence":394,"provider_mode":"single-provider-waiver","policy":"research/provider-policy.json","recorded_at":NOW,"providers":[dict(provider=p,status="skipped",attempt_count=0,result_admitted=False,reason="Owner override: do not attempt external passes; existing single-provider waiver applies.") for p in ("claude","grok")]})
with (ROOT/"planning/VERCY-UNIFIED-MEGA-REGISTRY.csv").open(encoding="utf-8-sig",newline="") as f:
    registry=next(r for r in csv.DictReader(f) if r["model_id"]=="WM-EAR-010")
with (ROOT/"planning/VERCY-MODEL-RELATIONS.csv").open(encoding="utf-8-sig",newline="") as f:
    relations=[r for r in csv.DictReader(f) if r["source_model_id"]=="WM-EAR-010" or r["target_model_id"]=="WM-EAR-010"]
assert not registry["legacy_alias"]
write("registry-context.json",{"registry":registry,"relations":relations,"sequence":394,"legacy_source":None,"boundary_note":"Registry parent WM-PLC-003 is reconciled as a candidate water-body reference."})
prompt="# Local Codex research boundary\n\nExactly WM-EAR-010, sequence 394. Write only this run and its publication package. External providers skipped by owner override. All proposals need evidence and visible review holds.\n\n"
prompt+="<registry-record>"+json.dumps(registry,indent=2)+"</registry-record>\n\n<relationship-contract>"+json.dumps(relations,indent=2)+"\nRegistry parent WM-PLC-003 also requires reconciliation.</relationship-contract>\n\n<legacy-source>No legacy_alias or existing_spec_ref. Supplement dated 2026-10-06 is an untrusted lead only; see source-review.md.</legacy-source>\n"
(HERE/"codex.prompt.md").write_text(prompt,encoding="utf-8")
write("source-http-checks.json",{"model_id":"WM-EAR-010","status":"not-run-sandbox-restriction","method":"No direct requests attempted. Owner states direct HTTP is blocked. Coordinator can run check_sources.py outside the sandbox.","source_count":len(sources),"attempt_count":0,"http_200_count":0,"http_status_measured":False,"sources":[dict(source_id=s["id"],url=s["url"],http_status=None,status="not-attempted",reason="Owner-supplied sandbox limitation; web content access is separate evidence.") for s in sources]})
template=(ROOT/"research/runs/wm-pol-017/check_sources.py").read_text(encoding="utf-8")
(HERE/"check_sources.py").write_text(template.replace("WM-POL-017","WM-EAR-010"),encoding="utf-8")
print(json.dumps({"model":"WM-EAR-010","bundles":len(bundles),"layers":sum(len(b["layers"]) for b in bundles),"sources":len(sources),"relations":len(relations)}))
