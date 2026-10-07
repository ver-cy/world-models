"""Serialize the source-grounded WM-SPC-002 proposal; write only this run."""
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
    return [f'SRC-{n:03d}' for n in numbers]

source_rows = [
 ('IAU Resolutions B5 and B6: Definition of a Planet in the Solar System and Pluto', 'International Astronomical Union', 'https://www.iau.org/static/resolutions/Resolution_GA26-5-6.pdf', '2006 resolutions; indexed text reviewed 2026-10-07; direct browser PDF fetch failed', 'classifier', 'Solar System classification scope only; indexed B5 criteria do not define all exoplanets or all bodies.'),
 ('Horizons System Manual', 'NASA Jet Propulsion Laboratory', 'https://ssd.jpl.nasa.gov/horizons/manual.html', '4.98e, 2026-08-25, as displayed on 2026-10-07', 'first-party-doc', 'Target versus coordinate center; frame, time scale, solution and prediction limitations.'),
 ('Small-Body Database API', 'NASA Jet Propulsion Laboratory', 'https://ssd-api.jpl.nasa.gov/doc/sbdb.html', '1.3, 2021 September, as displayed on 2026-10-07', 'first-party-doc', 'Designations, alternative identifiers, orbit solution metadata, physical parameters and null or ambiguous matches.'),
 ('SIMBAD User Guide: The Contents of SIMBAD', 'Centre de Donnees astronomiques de Strasbourg', 'https://simbad.cds.unistra.fr/Pages/guide/ch15.htx', 'Undated evolving guide; selected sections read 2026-10-07; current catalogue release unpinned', 'first-party-doc', 'Stellar position, proper motion, parallax, spectral and variability evidence; positional cross-match does not guarantee identity.'),
 ('Astronomical Measurements Model: generated model documentation', 'International Virtual Observatory Alliance', 'https://www.ivoa.net/documents/Meas/20221004/Meas-v1.0.html', 'URL release folder 20221004 and filename v1.0; page reports version 2.0 and date 2021-10-19; mismatch unresolved', 'schema', 'Conceptual value, physical context and error representation only; no normative-version conformance claim.'),
 ('Planetary Systems and Planetary Systems Composite Parameters Table Definitions', 'NASA Exoplanet Archive', 'https://exoplanetarchive.ipac.caltech.edu/docs/API_PS_columns.html', 'Undated evolving table definitions; selected sections read 2026-10-07', 'first-party-doc', 'Planet, host and system distinctions; parameter references, limit flags, stellar properties and mass versus projected mass.'),
 ('Sentry: Earth Impact Monitoring - Introduction', 'NASA Jet Propulsion Laboratory', 'https://cneos.jpl.nasa.gov/sentry/intro.html', 'Undated explanatory page; selected sections read 2026-10-07', 'first-party-doc', 'Nominal orbits and uncertain alternatives support qualified references to published assessments; not a live risk snapshot.'),
 ('PROV-O: The PROV Ontology', 'World Wide Web Consortium', 'https://www.w3.org/TR/prov-o/', 'W3C Recommendation, 2013-04-30', 'ontology', 'Attribution, derivation, revision and invalidation relations for evidence records; not truth certification.'),
]
sources = [dict(id=f'SRC-{i:03d}', title=t, organization=o, url=u, version_or_date=v, source_type=k, primary_source=True, authority_tier=1, accessed_at=NOW, relevance=r) for i,(t,o,u,v,k,r) in enumerate(source_rows,1)]

model = {
 'registry_id':'vr.wm-spc-002', 'model_id':'WM-SPC-002', 'name':'Celestial Body', 'entry_kind':'entity',
 'purpose':'Describe one natural astronomical body through governed identity and qualified physical, positional and contextual assertions.',
 'scope_statement':'One individually identified natural body, including stars, stellar remnants, planets, natural satellites and small bodies, or a provisional candidate for such a body. The record is distinct from its observations, orbit solutions and catalogue entries. Class-specific fields may be unknown or inapplicable; no orbit or solid surface is universally required.',
 'in_scope':['Authority-scoped designations, candidate identity and classification assertions with alternatives.', 'Referenced astrometric and dynamical solutions, physical estimates, variability and qualified relations to other bodies.', 'Evidence associations, revision history and policy-level references to published close-approach or impact assessments.'],
 'out_of_scope':['Artificial spacecraft and debris, instrument operations, mission command and navigation execution.', 'Observation acquisition, calibration, data-product lifecycle and generic provenance-engine implementation.', 'System barycenters, Lagrange points, galaxies, clusters and diffuse nebulae as single body instances; unresolved multi-body detections remain candidate associations until resolved.', 'Physical ownership rights, resource claims, legal authorization, autonomous public warnings and impact mitigation operations.', 'A universal astronomical taxonomy, numerical orbit solver or executable instance conformance certification.'],
 'boundary_notes':[
  {'neighbor':'WM-SPC-001 Space Object / Orbit','distinction':'Proposed optional alignment for shared orbital terminology; artificial-object identity and operations stay external. A natural-body orbit solution is a referenced estimate, not the identity of the body.', 'source_refs':refs(2,3)},
  {'neighbor':'WM-SPC-003 Astronomical Observation','distinction':'Reference observation products and association confidence. Its registry parent pointer is contextual, not a claim that an observation is a subtype or owned lifecycle of a body.', 'source_refs':refs(4,5,8)},
  {'neighbor':'WM-SPC-004 Satellite Mission / Programme','distinction':'Mission target or encounter references may attach to a body. Programme, spacecraft, payload and operational decisions remain externally mastered.', 'source_refs':refs(2,8)},
  {'neighbor':'Other celestial bodies and astronomical systems','distinction':'Represent host, satellite and component associations with qualified external identifiers; a barycenter is a coordinate origin, not a physical body. Whole-system records must not silently replace individual components.', 'source_refs':refs(2,6)},
 ]
}

# Each row supplies an atomic finding, four distinct questions, candidate fields and one evidence artifact.
rows = [
 ('identity','Identity and classification','designations','Designation and matching','identity-assertion','Body identity assertion',
  'Keep a local body identifier separate from scoped catalogue designations and tentative association hypotheses. A name or position match alone cannot merge records.', [3,4],
  [('identity','Which authority-scoped identifiers resolve this body and which remain provisional?', 'master namespace, identifier, alias, candidate status'),
   ('authority','What evidence permits accepting a designation or alias assignment?', 'assigning role, source record, decision basis'),
   ('exception','Which matching candidates remain ambiguous or point to a different component?', 'candidate references, match method, competing matches'),
   ('lifecycle','How are a duplicate record correction and physical fragmentation distinguished?', 'correction type, predecessor links, new body links, review decision')],
  'Identity association dossier'),
 ('identity','Identity and classification','class-profile','Classification and applicability','classification-assertion','Qualified body class',
  'Record physical, dynamical and catalogue class assertions with criteria and scope. Solar System planet criteria do not automatically classify extrasolar bodies; unknown is not false.', [1,3,4,6],
  [('classification','Which classification scheme, version and criteria support each assigned body class?', 'scheme URI, version, class, criteria evidence'),
   ('definition','Does this record denote one natural body, a candidate body or a system-level detection?', 'subject granularity, natural origin evidence, unresolved alternatives'),
   ('state','Which class assertions are disputed, superseded or awaiting evidence?', 'assertion status, validity interval, contrary source'),
   ('constraint','Which fields are applicable to this class and which require an explicit unknown or inapplicable reason?', 'profile version, applicability map, missing-data reason')],
  'Classification review record'),
 ('position','Position and dynamics','astrometry','Astrometric context','position-assertion','Position and motion context',
  'A sky position requires a coordinate frame and epoch; motion, distance and observing context remain qualified estimates. Reference catalogues may describe more object kinds than admitted here.', [2,4,5],
  [('spatial','In which frame, origin and observer context is the positional assertion expressed?', 'coordinate values, units, frame realization, origin, observer reference'),
   ('temporal','What epoch and time scale apply to the position and motion parameters?', 'epoch value, representation, time scale, reference epoch'),
   ('measurement','Which proper motion, parallax or radial velocity measurements support this body position?', 'measurement references, uncertainties, method, missing components'),
   ('quality','What prevents confusing apparent, astrometric and geometric positions in this record?', 'position convention, applied corrections, error model, transformation provenance')],
  'Astrometric assertion snapshot'),
 ('position','Position and dynamics','dynamical-solution','Orbit and ephemeris context','orbit-solution','Referenced dynamical solution',
  'Bind an orbit or ephemeris to its solution and applicable body profile. Retain center, frame, time scale and uncertainty; a new solution does not create a new body.', [2,3,7],
  [('identity','Which solution identifier and target identifier distinguish the orbit estimate from the body?', 'solution identifier, target binding, version, producing source'),
   ('measurement','What state vector or orbital parameter set is supplied with units and covariance context?', 'representation, elements or vector, units, covariance, covariance epoch, parameter order'),
   ('temporal','Over what interval and assumptions is this solution usable?', 'solution epoch, validity bounds, model reference, extrapolation limits'),
   ('validation','What should block use of a stale, unbound or incompatible solution?', 'missing metadata, frame mismatch, time-scale mismatch, refusal reason')],
  'Orbit solution manifest'),
 ('physical','Physical characterization','bulk-properties','Bulk and structural properties','bulk-estimates','Qualified physical estimates',
  'Size, mass and shape describe the body through measurements or inferred models. Preserve limits and definitions; radius, diameter, gravitational parameter and projected mass are distinct quantities.', [3,5,6],
  [('measurement','Which size, mass, density or shape estimates are supported for this body?', 'quantity kind, value, unit, shape definition, reference'),
   ('evidence','Which estimates are direct measurements, derived results or assumptions?', 'derivation type, measurement reference, model assumptions, method'),
   ('quality','How are asymmetric errors, limits and unknown uncertainties preserved?', 'error form, bound direction, confidence convention, missing reason'),
   ('interoperability','Which quantity definitions and conversion constants must match before comparing physical estimates?', 'mass versus projected mass, GM distinction, unit mapping, constants version')],
  'Physical parameter set'),
 ('physical','Physical characterization','radiative-properties','Radiative and material characteristics','radiative-estimates','Spectral and thermal assertions',
  'Record qualified photometric, spectral, thermal and compositional interpretations. A catalogue class or inferred temperature is not a complete material inventory or habitability decision.', [3,4,5,6],
  [('measurement','Which photometric band, magnitude system or spectral range defines the reported brightness?', 'bandpass, magnitude or flux, calibration reference, geometry, epoch'),
   ('classification','What scheme and evidence support the spectral type or material interpretation?', 'spectral class, scheme version, source spectrum reference, interpretation status'),
   ('evidence','Which temperature or albedo assertions depend on an adopted physical model?', 'quantity definition, thermal model, albedo convention, uncertainty'),
   ('exception','Which atmospheric or composition claims are unconstrained or only upper limits?', 'claim, detection status, limit, evidence scope, unknown reason')],
  'Radiative characterization dossier'),
 ('behavior','Behavior and physical continuity','rotation-variability','Rotation and variability','behavior-assertion','Observed or inferred behavior',
  'Record spin and variability as evidence-bearing assertions with applicability and intervals. Observability is conditional; describing behavior does not grant a model operation authority over the body.', [2,3,4],
  [('measurement','Which rotational period, pole or variability period is supported and under which convention?', 'period, unit, pole frame, convention, error, evidence'),
   ('temporal','For what observing interval does the stated behavior hold?', 'coverage interval, observation references, revision epoch'),
   ('quality','Could brightness variation, aliasing or an assumed rotation model explain the behavior claim?', 'alternative explanations, model assumptions, confidence, method'),
   ('process','Which analysis or observation capability could refine this assertion without implying a guaranteed result?', 'external capability reference, prerequisites, expected evidence, limitations')],
  'Behavior assessment snapshot'),
 ('behavior','Behavior and physical continuity','continuity','Change and continuity','continuity-assertion','Physical change versus record change',
  'Separate reclassification and record revision from a reported physical event. Fragment or merger relations require evidence and explicit component identity decisions; this is a proposed local continuity policy.', [3,4,8],
  [('event','Which reported physical event or change is associated with this body?', 'event reference, affected property, evidence, uncertain event time'),
   ('lifecycle','Does the evidence support continuing identity, a new component or an unresolved association?', 'continuity decision, predecessor, successor, component roles'),
   ('state','What remains unknown about disappearance, inactivity or loss of detection?', 'detection status, observing coverage, alternative explanations'),
   ('provenance','Which earlier assertion was revised and why?', 'prior assertion identifier, revision reason, reviewer role, source reference')],
  'Continuity decision record'),
 ('context','Relations and use context','systems','Hosts, companions and components','system-association','Qualified system association',
  'A body can participate in multiple qualified system relations. Host, companion and component roles do not establish physical ownership, and dynamical reference points have a different kind.', [2,3,6],
  [('relationship','Which host, satellite, companion or component relationships are evidenced?', 'subject reference, relation kind, target reference, source'),
   ('composition','Does a referenced system record represent the whole system or this resolved component?', 'system reference, component identifier, granularity, resolution evidence'),
   ('temporal','During which interval and under which solution is the system association asserted?', 'association interval, solution reference, confidence'),
   ('validation','How are cycles, disputed associations and coordinate-center links distinguished from physical containment?', 'relation validation, cycle exception, center type, dispute status')],
  'System association map'),
 ('context','Relations and use context','assessment-links','Assessment and mission references','use-context','Qualified external use assessments',
  'Carry references to published encounter or impact assessments and mission target context. A close approach or hazardous-object flag is not a predicted impact. No fresh risk calculation, warning or mission selection is performed here.', [2,3,7],
  [('evidence','Which published assessment refers to this exact body and solution?', 'assessment URI, target identity, solution, publisher role, retrieved time'),
   ('temporal','Which assessment interval and issue time constrain its interpretation?', 'issue time, assessment horizon, revision, supersession status'),
   ('decision','What uncertainty and review requirements govern reuse of the assessment?', 'reported uncertainty, limitations, intended audience, review role'),
   ('relationship','Which mission or encounter references concern this body without transferring operational authority?', 'mission reference, target role, encounter reference, external decision owner')],
  'External assessment reference record'),
 ('evidence','Evidence and stewardship','recognition','Observation associations and provenance','recognition-evidence','Recognition evidence and alternatives',
  'Link asserted body properties to observation or publication records while preserving tentative and rejected associations. Evidence lineage is a record of derivation, not proof that the identified body or value is correct.', [4,5,8],
  [('provenance','Which observations and derivation steps support the accepted body assertion?', 'observation reference, derived assertion, activity reference, attribution'),
   ('evidence','Which independent or contrary observations challenge that identification?', 'contrary evidence references, association alternatives, review outcome'),
   ('quality','Could an image artifact, blend or artificial object account for the detection?', 'confounder, discrimination evidence, unresolved ambiguity'),
   ('interoperability','What binding preserves the distinction between body, detection, dataset and catalogue record?', 'typed identifiers, relation mapping, source schema version, loss report')],
  'Observation association manifest'),
 ('evidence','Evidence and stewardship','curation','Curation and governed reuse','curation-record','Record stewardship and release context',
  'Stewardship controls local assertions and their distribution, not ownership of celestial bodies. Proposed local rules attach permission, retention and correction context to evidence references.', [8,3,6],
  [('ownership','Which role maintains the body record and which roles control referenced datasets?', 'record steward role, dataset custodian role, responsibility scope'),
   ('access','What release, licence or embargo conditions govern each linked artifact?', 'licence reference, access scope, embargo condition, redacted view'),
   ('retention','What disposition preserves necessary reference continuity when local data are withdrawn?', 'retention policy, withdrawal basis, tombstone, authorized executor'),
   ('validation','What evidence and compatibility checks are required before accepting a revised body profile?', 'profile version, validation report, reviewer role, unresolved holds')],
  'Curation and release manifest'),
]

bundles = []
for bid,bname,lid,lname,fid,fname,desc,snums,questions,artifact_name in rows:
    sr=refs(*snums)
    finding={'id':fid,'name':fname,'description':desc,'source_refs':sr,'questions':[], 'data_elements':[],
      'artifacts':[{'id':fid+'-artifact','name':artifact_name,'description':'Versioned supporting record for '+fname.lower()+'. Preserve source references, uncertainty, review status and access restrictions.', 'media_or_form':['structured record','evidence manifest'],'serial':True,
       'identity_strategy':'Authoritative master-system artifact identifier first; governed IRI next; otherwise Dimension-assigned UUID or ULID. Separate stable logical identity from immutable revision and content digest; filenames and dates are not identity.', 'source_refs':sr}], 'inline_only_rationale':None}
    for n,(kind,q,fields) in enumerate(questions,1):
        finding['questions'].append({'id':fid+'-q'+str(n),'text':q,'kind':kind,'answer_data':fields.split(', ')})
        finding['data_elements'].append({'id':fid+'-data'+str(n),'name':kind.title()+' answer context','description':'Candidate field group: '+fields+'. Unknown, withheld and inapplicable values require separate reason codes. Nested instance schema remains a hold.', 'value_kind':'object','cardinality':'0..n','required':False,'source_refs':sr})
    if not bundles or bundles[-1]['id']!=bid+'-bundle':
        bundles.append({'id':bid+'-bundle','name':bname,'description':'Proposed body-specific context for '+bname.lower()+'.','rationale':'Keep these assertions explicit so an adopter can inspect applicability, evidence and uncertainty without transferring neighboring model responsibilities.','source_refs':[],'layers':[]})
    bundles[-1]['source_refs']=sorted(set(bundles[-1]['source_refs']+sr))
    bundles[-1]['layers'].append({'id':lid+'-layer','name':lname,'description':desc,'source_refs':sr,'findings':[finding]})

function_rows=[
 ('resolve-body-reference','Resolve a body reference','Compare supplied identifiers with an authorized catalogue snapshot and preserve ambiguous outcomes.', ['supplied identifiers','catalogue namespace and version','matching policy'], ['resolved body binding or candidate list','evidence and ambiguity report'], ['Source snapshot is readable and identifies its authority','No automatic merge on a name or position alone'], ['Produces a local proposal only; refuses ambiguous merge'], [3,4]),
 ('attach-property-assertion','Attach a property assertion','Validate metadata before proposing a versioned physical or positional assertion.', ['body reference','quantity and context','source evidence','expected record revision'], ['accepted proposal or refusal with missing metadata'], ['Curator write scope established','Units, method, epoch and uncertainty status supplied where applicable'], ['Appends a local assertion proposal without replacing contrary evidence'], [3,5,6]),
 ('bind-dynamical-solution','Bind a dynamical solution','Check a supplied solution manifest against target, frame and temporal requirements.', ['body reference','solution manifest','intended use interval','required frame and time scale'], ['binding proposal','incompatibility or staleness report'], ['Target identity resolves','Solution version and producer known','No implicit time-scale conversion'], ['Records local binding or refusal; performs no propagation or navigation'], [2,3]),
 ('review-observation-association','Review an observation association','Record a proposed body-to-observation link with alternatives and discrimination evidence.', ['body candidate','observation reference','association method','contrary evidence'], ['qualified association proposal','unresolved candidate list'], ['Observation master remains external','Reviewer has access to evidence'], ['Changes local association review state only; no discovery submission or observation acquisition'], [4,8]),
 ('reference-use-assessment','Reference a published assessment','Bind supplied public assessment metadata to the correct body and preserve its limits.', ['body reference','assessment snapshot','solution and issue metadata'], ['qualified assessment link or refusal'], ['Assessment source is attributed','Body and solution match are explicit','Reviewer scope established'], ['Adds local reference only; does not calculate risk, issue warnings or select missions'], [3,7]),
 ('revise-body-record','Revise or retire a local record','Propose a correction or retirement while preserving governed continuity and disposition rules.', ['record revision','change reason','replacement reference if any','policy authority'], ['revision proposal or refusal','continuity and disposition record'], ['Optimistic concurrency passes','Curator and retention authority established','No unsupported physical identity merge'], ['Revises local record only; retirement does not assert physical destruction or erase external masters'], [8,3]),
]
functions=[dict(id=i,name=n,description='Proposed, unimplemented local function. '+d,inputs=ins,outputs=outs,preconditions=pre,effects=eff,source_refs=refs(*sr)) for i,n,d,ins,outs,pre,eff,sr in function_rows]

service={
 'dimension':{'owner_package_requirements':['Name a record steward role and dataset custodian roles; neither implies physical ownership of a body.', 'Declare body profile, identity namespace, evidence policy, validation version and permitted local operations.', 'Provide Name, Type, Specification URL, Storage type URL, Interface URL and Processes URL in the adopting package.'], 'namespace_guidance':'Use governed stable identifiers for bodies, assertions, solutions and artifacts in distinct namespaces. Preserve external identifiers with their source authority; do not mint official astronomical designations.', 'registry_links':['vr.wm-spc-002','Proposed bindings to WM-SPC-001, WM-SPC-003 and WM-SPC-004 require version review.']},
 'canon_and_patch':{'canonicalization_rules':['Select preferred assertions by a declared evidence policy while retaining alternatives and the reason for preference.', 'Normalize units only through documented conversions; preserve original values, precision, limits, conventions and source versions.', 'Do not promote this single-provider reviewable draft to canonical status.'], 'patch_rules':['Require expected revision, authorized role, changed assertion IDs, reason and evidence; never silently overwrite an orbit solution.', 'Identity merges, component splits, class changes and access expansion require explicit review of their effects on references.'], 'compatibility_rules':['Frame, origin, time-scale, unit or quantity-definition changes are semantic changes and require mapping plus validation.', 'Unknown, not measured, not applicable, withheld and zero remain distinct; record loss when exporting to a less expressive schema.']},
 'artifact_rules':{'identity_priority':['Authoritative master-system identifier scoped by namespace','Governed global identifier or IRI','Dimension-assigned UUID or ULID'], 'timestamp_rule':'Record-management timestamps use RFC 3339 with seconds and an explicit offset or Z; distinguish event time, observation time and ingestion time. Scientific epochs retain original numeric representation, precision and named time scale (for example JD with TDB); never relabel these as UTC. Any RFC 3339 projection needs an explicit conversion method, version and precision-loss record.', 'serial_naming_rule':'Use stable body and artifact keys plus explicit revision labels. Dates may be display metadata but cannot substitute for identity.', 'integrity_rule':'Keep digest, size, media type, source locator and revision for retained artifacts. A digest proves byte continuity only. Respect source licence, retention and access restrictions.'},
 'policies':['These service and operation rules are proposed local governance, informed by evidence conventions; cited standards do not mandate this complete design.', 'Retain uncertain and contrary assertions with their provenance; reject undocumented precision and implied scientific certainty.', 'Keep risk communication and mission activity at policy and reference level; require accountable external review for operational use.', 'Adopting roles define licences, embargoes, retention and lawful disposal; public catalogue metadata does not automatically make all referenced payloads public.'],
 'crud':{'read':['Return profile, assertion status, provenance, applicable epoch and all review holds with each view.'], 'create':['Establish natural-body or candidate scope and separate master identity before accepting a record; permit provisional local identity with evidence.'], 'update':['Append reviewed revisions under optimistic concurrency; preserve superseded identifiers and qualified associations.'], 'delete':['Retire incorrect or duplicate local records with resolvable tombstones where policy permits. The adopting Dimension retention authority authorizes payload deletion and its storage service executes it; do not delete referenced observation or catalogue masters.']},
 'roles':[{'name':n,'responsibilities':[r]} for n,r in [('Record steward','Maintains body boundary, namespace and profile decisions.'),('Scientific curator','Reviews identity, quantities, methods and uncertainty.'),('Evidence custodian','Maintains artifact integrity, licences, embargoes and disposition.'),('Independent reviewer','Challenges assumptions, scope and evidence without silently changing sources.'),('Read consumer','Uses permitted projections within stated validity and review limits.')]],
 'access':{'default_rule':'Read only policy-released metadata by default; local mutations require scoped authorization and version checks.', 'scopes':['bundle','layer','finding','artifact'], 'exceptions':['Embargoed evidence and private contributor information require restricted projections; disclose the missing-evidence status without exposing the payload.'], 'audit_requirements':['Record actor role, purpose, target revision, access decision, changes and disposition reference in the adopting audit service; this model stores references rather than owning a generic audit engine.']},
 'agents_bootstrap':{'filename':'AGENTS.md','required_fields':['Name','Type','Specification URL','Storage type URL','Interface URL','Processes URL'], 'read_order':['AGENTS.md','spec.yaml including publication holds','Adopting Dimension policy and class profile','Pinned reference bindings and evidence manifests']}
}
composition=[
 {'target':'WM-SPC-001','relation':'ALIGN','purpose':'Proposed optional orbital terminology alignment; no artificial-object lifecycle ownership and no asserted runtime conformance.','required':False,'source_refs':refs(2,3)},
 {'target':'WM-SPC-003','relation':'REFERENCE','purpose':'Proposed optional binding to observation products and provenance; acquisition, calibration and dataset lifecycle remain external.','required':False,'source_refs':refs(4,5,8)},
 {'target':'WM-SPC-004','relation':'REFERENCE','purpose':'Proposed optional mission target or encounter reference; mission decisions and operations remain external.','required':False,'source_refs':refs(2,8)},
 {'target':'WM-SPC-002','relation':'REFERENCE','purpose':'Qualified relations to separately identified hosts, satellites and resolved companion bodies; exclude barycenters from physical-body identity.','required':False,'source_refs':refs(2,3,6)},
 {'target':'https://www.w3.org/TR/prov-o/','relation':'ALIGN','purpose':'Conceptual evidence attribution and revision mapping; executable ontology conformance is unimplemented.','required':False,'source_refs':refs(8)},
 {'target':'https://www.ivoa.net/documents/Meas/20221004/Meas-v1.0.html','relation':'ALIGN','purpose':'Conceptual measurement and uncertainty alignment only; version-label mismatch must be resolved before any conformance claim.','required':False,'source_refs':refs(5)},
]
checklist=[
 ('identity','covered','Scoped body IDs, candidates, ambiguous matches and continuity decisions.'),
 ('lifecycle','covered','Physical change and record revision separated; specialized stellar evolution remains a gap.'),
 ('relationships','covered','Host, companion, observation and mission links preserve external masters.'),
 ('temporal','covered','Scientific epochs retain time scale and precision separately from record timestamps.'),
 ('provenance','covered','Assertion derivation, attribution, alternatives and revisions.'),
 ('ownership','covered','Record stewardship roles do not claim physical ownership.'),
 ('validation','gap','Research schema gate only; nested instance schemas and conformance fixtures need implementation.'),
 ('access','covered','Scoped release, restricted evidence and embargo-aware projections.'),
 ('retention and deletion','covered','Policy-controlled local retirement, tombstones and external execution ownership.'),
 ('interoperability','gap','Conceptual alignments supplied; normative version pinning and round-trip tests incomplete.'),
 ('direct properties','covered','Qualified bulk, radiative, rotation and variability estimates with applicability.'),
 ('recognition and observation','covered','Ambiguous body associations and confounders retained; no observation acquisition.'),
 ('capabilities and actions','covered','Conditional analysis capabilities distinguished from proposed local record operations.'),
 ('hazards','covered','Published assessment references only; no autonomous warnings or operational prediction.'),
 ('independent review','gap','External passes explicitly skipped under the owner-authorized waiver.'),
 ('source verification','gap','Seven browser-readable documents and one indexed-text-only resolution; direct HTTP unattempted under reported sandbox restriction; live version and claim review incomplete.'),
]
coverage={'claim':'Source-grounded proposed body-record structure spanning Solar System bodies, stars and selected exoplanet properties. It is a reviewable draft with class-specific applicability and explicit gaps, not an exhaustive astronomy ontology or operational prediction system.', 'confidence':'medium', 'checklist':[dict(dimension=d,status=s,notes=n) for d,s,n in checklist],
 'known_omissions':['Independent second-provider review is absent; a separate local no-tools audit is required.', 'Direct HTTP verification awaits coordinator execution. IAU resolution PDF retrieval failed in the browser; indexed B5 text and official resolution list support only limited use.', 'IVOA generated-document version labels disagree. Catalogue versions, redistribution terms and adopting profiles remain unpinned.', 'Nested quantity and uncertainty schemas, identity reconciliation fixtures, time-scale conversion tests and executable neighbor bindings are not implemented.', 'Detailed stellar evolution, compact-object physics, surface geology, atmospheres, rings and population/system models need separate reviewed extensions.'],
 'conflicts':[], 'regional_assumptions':['Scientific classification schemes have differing scopes; no universal planet classification or jurisdictional ownership claim is assumed.', 'Adopting institutions must set data rights, attribution, access and retention policies for their own records.'],
 'adversarial_checks':['Reject treating a system barycenter, artificial object or unresolved blend as an established individual natural body.', 'Reject conflating a new orbit solution, renamed object or catalogue revision with a new physical body.', 'Reject relabeling TDB or other scientific epochs as UTC and comparing incompatible frame or observer contexts.', 'Reject treating projected mass as mass, upper limits as detections, missing uncertainty as zero or a hazardous-object class as predicted impact.', 'Reject extending Solar System planet criteria universally or using local stewardship to claim ownership of celestial bodies.']}
result=dict(schema_version='1.0.0',model=model,sources=sources,structure={'bundles':bundles},functions=functions,composition=composition,service_layers=service,coverage=coverage)
write('codex.result.json',result)
write('codex.manifest.json',{'model_id':'WM-SPC-002','provider':'codex','status':'complete','completed_at':NOW,'method':'Local source-grounded research; browser content and indexed evidence reviewed; direct HTTP not attempted.','output':'codex.result.json','output_sha256':hashlib.sha256((HERE/'codex.result.json').read_bytes()).hexdigest()})
write('provider-attempts.json',{'model_id':'WM-SPC-002','sequence':393,'policy':'single-provider-waiver','recorded_at':NOW,'providers':[{'provider':p,'status':'skipped','attempt_count':0,'result_admitted':False,'reason':'Owner explicitly instructed no external pass under research/provider-policy.json.'} for p in ['claude','grok']]})
write('source-http-checks.json',{'model_id':'WM-SPC-002','status':'not-attempted','reason':'Owner reports direct HTTP blocked in sandbox; coordinator must run check_sources.py outside sandbox. Browser retrieval is recorded separately.','source_count':len(sources),'attempt_count':0,'http_200_count':0,'sources':[{'source_id':s['id'],'url':s['url'],'http_status':None,'status':'not-attempted'} for s in sources]})
with (ROOT/'planning/VERCY-UNIFIED-MEGA-REGISTRY.csv').open(encoding='utf-8-sig',newline='') as f:
    registry=next(r for r in csv.DictReader(f) if r['model_id']=='WM-SPC-002')
with (ROOT/'planning/VERCY-MODEL-RELATIONS.csv').open(encoding='utf-8-sig',newline='') as f:
    relations=[r for r in csv.DictReader(f) if any('WM-SPC-002' in str(v).upper() for v in r.values())]
write('frozen-registry.json',registry)
write('frozen-relations.json',relations)
(HERE/'codex.prompt.md').write_text('# WM-SPC-002 research boundary\n\nExactly sequence 393. Owner override limits writes to this run and its publication folder. No external provider calls, shared updates, Git or deployment.\n\n## Registry context\n\n'+json.dumps(registry,indent=2)+'\n\n## Known relations\n\n'+json.dumps(relations,indent=2)+'\n\n## Previous-version material (non-authoritative)\n\nNo legacy_alias or existing_spec_ref. The 2026-10-06 card supplement was inspected only as an untrusted lead. The neighboring observation registry parent is contextual, not body subtype inheritance.\n\n## Machine-gate preflight\n\nUse repository research schema and semantic validators. Preserve provider, source/version and conformance holds.\n',encoding='utf-8')
original=(ROOT/'research/runs/wm-pol-017/check_sources.py').read_text(encoding='utf-8')
(HERE/'check_sources.py').write_text(original.replace('WM-POL-017','WM-SPC-002'),encoding='utf-8')
print('Serialized WM-SPC-002: 8 sources, 6 bundles, 12 layers, 12 findings, 48 questions, 12 artifacts, 6 functions.')
