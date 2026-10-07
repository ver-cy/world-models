"""Serialize source-grounded WM-LIV-009 research; writes only this run."""
import csv
import hashlib
import json
from datetime import datetime, timezone
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
MODEL = "WM-LIV-009"
NOW = datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")

def write(name, value):
    (HERE / name).write_text(json.dumps(value, ensure_ascii=True, indent=2) + "\n", encoding="utf-8")

def refs(*numbers):
    return [f"SRC-{n:03d}" for n in numbers]

sources = []
source_rows = [
    ("Darwin Core Quick Reference Guide", "Biodiversity Information Standards (TDWG)", "https://dwc.tdwg.org/terms/", "Living reference retrieved 2026-10-07; release not pinned", "schema", "Organism, organismID, organismScope, Identification, Occurrence and MaterialEntity distinctions; conceptual alignment only."),
    ("Terrestrial Animal Health Code Chapter 4.3: Design and implementation of identification systems to achieve animal traceability", "World Organisation for Animal Health", "https://www.woah.org/fileadmin/Home/eng/Health_standards/tahc/current/en_chapitre_ident_design.htm", "Current-path chapter retrieved 2026-10-07; edition not established", "standard", "Individual and group identifiers, keeper and establishment references, movement history and continuity into product tracing. International guidance, not a local legal rule."),
    ("MIAPPE Checklist Data Model", "MIAPPE community", "https://raw.githubusercontent.com/MIAPPE/MIAPPE/master/MIAPPE_Checklist_Data_Model.html", "Master-branch HTML retrieved 2026-10-07; file metadata changed 2024-01-26; commit not pinned", "schema", "Biological material, source material, observation units, samples and observed variables. Plant phenotyping concepts inform a proposed farm-record projection; research submission requirements are not imposed on farms."),
    ("Semantic Sensor Network Ontology", "World Wide Web Consortium", "https://www.w3.org/TR/2017/REC-vocab-ssn-20171019/", "W3C Recommendation 19 October 2017", "ontology", "Observation subject, property, procedure, result, phenomenon time, result time and sample relations; alignment does not implement sensing or actuation."),
    ("PROV-O: The PROV Ontology", "World Wide Web Consortium", "https://www.w3.org/TR/prov-o/", "W3C Recommendation 30 April 2013; latest-path document retrieved 2026-10-07", "ontology", "Entity, activity, agent, derivation and revision support evidence lineage and responsibility links without certifying truth, ownership or permissions."),
    ("Terrestrial Animal Health Code Chapter 7.1: Introduction to the recommendations for animal welfare", "World Organisation for Animal Health", "https://www.woah.org/fileadmin/Home/eng/Health_standards/tahc/current/en_chapitre_aw_introduction.htm", "Current-path chapter retrieved 2026-10-07; edition not established", "standard", "Animal welfare concerns condition and behavior; care and husbandry are distinct from the state assessed. Supports policy-level welfare evidence and qualified review, not treatment instructions."),
]
for n, row in enumerate(source_rows, 1):
    title, organization, url, version, kind, relevance = row
    sources.append(dict(id=f"SRC-{n:03d}", title=title, organization=organization, url=url, version_or_date=version, source_type=kind, primary_source=True, authority_tier=1, accessed_at=NOW, relevance=relevance))

bundles = []
def bundle(key, name, description, rationale, source_numbers):
    b = dict(id=key, name=name, description=description, rationale=rationale, source_refs=refs(*source_numbers), layers=[])
    bundles.append(b)
    return b

def finding(b, key, name, description, source_numbers, questions, artifact_name):
    sr = refs(*source_numbers)
    qs, data = [], []
    for n, (kind, question, field_name, fields) in enumerate(questions, 1):
        data_id = f"{key}-data-{n}"
        qs.append(dict(id=f"{key}-q-{n}", text=question, kind=kind, answer_data=[data_id]))
        data.append(dict(id=data_id, name=field_name, description=fields + " Candidate field group; nested implementation schema and profile validation remain pending.", value_kind="object", cardinality="1" if key == "managed-unit" and n == 1 else "0..n", required=key == "managed-unit" and n == 1, source_refs=sr))
    f = dict(id=key, name=name, description=description, source_refs=sr, questions=qs, data_elements=data,
             artifacts=[dict(id=key+"-evidence", name=artifact_name, description="Versioned evidence for " + name.lower() + "; retains issuer, subject, asserted time, evidence status and revision link. A local copy is not the external master.", media_or_form=["Structured record", "Referenced supporting document"], serial=True, identity_strategy="Authoritative master-system identifier first; otherwise governed IRI, then Dimension UUID or ULID. Separate logical artifact identity from revision ID and content digest; dates and filenames are not keys.", source_refs=sr)], inline_only_rationale=None)
    b["layers"].append(dict(id=key+"-layer", name=name+" context", description=description, source_refs=sr, findings=[f]))

b = bundle("identity", "Managed subject identity", "Define the living subject and its asserted biological classification.", "Separate a continuing subject from names, tags, types and observation records. This hierarchy is a proposed local design.", [1,2,3])
finding(b,"managed-unit","Managed unit and identity scope","One record denotes an individual plant or farm animal, a crop stand, or a defined herd or flock. A required scope discriminator and continuity rule prevent silent switching between individual and group. A mixed-species management group may be recorded, but cannot be mapped as one taxonomically homogeneous Darwin Core Organism.",[1,2,3],[
    ("identity","What persistent subject does this record identify?","Subject binding","Master system and subject ID; local record ID; unit scope; individual or group discriminator; continuity policy and management basis"),
    ("composition","Which living members or membership criteria delimit the managed unit?","Extent definition","Member references or explicit inclusion criteria; crop stand establishment boundary; membership time; unknown enumeration and exclusions"),
    ("validation","How are duplicate or conflicting identifiers reconciled without equating a tag with an organism?","Identifier reconciliation","Identifier issuer, scheme, status and validity; duplicate candidates; evidence; authorized resolver; unresolved identity state"),
    ("exception","How is identity preserved when an animal tag is lost or a perennial stand spans seasons?","Continuity exception","Replacement identifier links and evidence; perennial continuity rule; season references; explicit refusal to use field-plus-year as a universal identity key")
],"Subject identity record")
finding(b,"classification","Taxon and managed type assertions","Species, cultivar and breed describe classifications or external types. Unknown, mixed and contested assertions remain expressible; a type name does not establish individual identity or genetic purity.",[1,2,3],[
    ("classification","Which taxon, cultivar or breed assertion applies to the subject or a specified subgroup?","Classification assertion","Taxon reference; optional cultivar or breed reference; scope; vocabulary version; assertion status and effective interval"),
    ("provenance","Who supplied the classification and what evidence supports it?","Determination provenance","Determiner role; source label or assessment; evidence reference; date; method; confidence and alternative determinations"),
    ("exception","How are mixed stands, crossbred animals or unknown varieties represented?","Mixed type qualification","Component assertions and proportions where known; unknown proportion flag; cross reference to subgroup; no invented pedigree"),
    ("interoperability","Which external type mapping is exact, broader or unresolved?","Mapping qualification","Source and target identifiers and versions; mapping relation; taxonomic homogeneity test for Darwin Core projection; reviewer and loss note")
],"Classification assertion history")

b = bundle("continuity", "Origin and membership continuity", "Record where the living unit came from and how its extent changes.", "Lineage and membership references support continuity without absorbing pedigree or agricultural activity masters.", [1,2,3,5])
finding(b,"origin","Establishment and biological origin","Record evidenced birth, propagation, planting or entry into management. Seed lots, source plants, parent animals and accession records are distinct references. A cultivated status can begin after biological life begins.",[1,2,3,5],[
    ("lifecycle","Which event established the living subject and which event began its managed status?","Origin events","Birth or propagation event reference; planting or introduction reference; managed-from interval; estimated dates and evidence"),
    ("relationship","Which source lot, parent organism or lineage record is linked to this unit?","Origin references","Source material ID; parent or lineage reference; relationship type; assertion status; no inferred parentage from shared location"),
    ("temporal","How precise is the establishment or birth time?","Origin time qualification","Date, interval or timestamp with precision; recorded time separately; uncertainty reason; no fabricated midnight precision"),
    ("evidence","What evidence distinguishes replacement stock from continuation of an existing stand or animal?","Continuity evidence","Establishment or replacement record; prior subject link; decision rule; assessor; unresolved replacement case")
],"Origin and establishment dossier")
finding(b,"membership","Membership, split and merge history","A group has its own managed identity and time-qualified membership or count estimates. Additions, removals and divisions do not rewrite earlier membership or merge individual organisms. Split and merge records reference externally mastered acts.",[1,2,5],[
    ("composition","Which members or estimated count belonged to the group at the requested time?","Membership snapshot","Group ID; member IDs where known; count and unit; estimate flag; effective interval; census evidence; overlap exclusions"),
    ("event","Which additions, removals, splits or merges changed the managed group?","Membership change","Predecessor and successor group IDs; affected members or count; event reference; effective time; recorded time; reason"),
    ("quality","How are uncertain counts and overlapping subgroups prevented from producing false totals?","Count quality","Measurement or estimate method; uncertainty; inclusion overlap; reconciliation basis; unresolved difference; no automatic sum of overlapping groups"),
    ("constraint","Which rule decides whether a group retains its identifier after a change?","Group identity policy","Adopter profile and version; continuation versus successor criteria; authority role; explicit prohibition on reusing retired IDs for unrelated groups")
],"Membership continuity ledger")

b = bundle("management-context", "Location and management context", "Bind a living unit to places, responsible roles and time-bounded management episodes.", "Context is referenced; land, organizations, agricultural acts and legal ownership remain separately mastered.", [2,3,5])
finding(b,"placement","Placement and responsible roles","Location, keeper, owner and record steward are different relationships. Subject placement can be a place reference or uncertain spatial observation; movement evidence does not itself transfer ownership or permit movement.",[2,3,5],[
    ("spatial","Where was this subject kept or observed during the specified interval?","Placement assertion","Holding and enclosure or field reference; geometry where needed with CRS and uncertainty; interval; movement record; unresolved location"),
    ("ownership","Who is asserted to own, keep and steward records for the subject?","Role bindings","Separate party references for owner, keeper and data steward; role evidence; validity interval; disputed or unknown ownership"),
    ("authority","Which role can correct placement or responsibility links?","Correction authority","Adopter delegation reference; scope; source-system priority; conflict resolver; official register reconciliation state"),
    ("privacy","Which location and keeper details may be disclosed for the stated purpose?","Disclosure decision","Recipient role; purpose; field and artifact scope; minimization rule; restricted coordinates; applicable policy and approval reference")
],"Placement and responsibility history")
finding(b,"management-episodes","Cultivation episodes and activity links","Management episode links group seasons or care periods without defining the organism's lifespan. Completed and planned agricultural operations remain distinct external records; local links do not schedule, execute or attest a treatment.",[2,3,5],[
    ("temporal","Which cultivation or care episode applies without resetting the subject's life history?","Episode reference","External cycle or season ID; purpose; start and end interval; perennial or recurrent episode relation; subject continuity"),
    ("process","Which completed or planned agricultural acts refer to this living unit?","Activity bindings","Operation reference and revision; planned, reported or verified state; subject scope; effective time; no execution instructions"),
    ("constraint","What profile-specific restrictions must be consulted before a proposed intervention?","Policy references","Applicable policy version; jurisdiction and species scope; competent reviewer; unresolved restrictions; external decision reference only"),
    ("provenance","Which source records support an assertion that an input or care action affected this subject?","Exposure evidence","Operation and material references; recorded exposure extent; reporter; evidence and uncertainty; no local dosage recommendation")
],"Management episode index")

b = bundle("observed-condition", "Properties and recognition", "Separate physical measurements and recognition evidence from stable identity and type.", "Observations are qualified by method, context, time and uncertainty; samples and devices retain their own masters.", [1,3,4])
finding(b,"measurements","Physical and developmental observations","Represent age estimates, size, mass, count, growth stage and condition as observations with defined subject and scale. Group averages do not become individual measurements; growth-stage vocabularies require species-appropriate profile selection.",[3,4],[
    ("measurement","What property was observed on which individual, group or plant part?","Observed value","Subject or part reference; variable definition; value; unit or scale; quantity kind; missing, zero and not-applicable states"),
    ("quality","Which method and conditions determine whether observations can be compared?","Method context","Procedure and version; instrument or observer reference; calibration evidence if relevant; conditions; uncertainty; scale comparability"),
    ("temporal","When did the observed condition apply and when was its result recorded?","Observation times","Phenomenon interval; result time; ingestion time; precision; stale-after rule and timezone where known"),
    ("validation","Which checks prevent an aggregate value or incompatible unit from becoming an individual fact?","Measurement validation","Sampling level; denominator and coverage; unit conversion basis; permissible range from profile; rejection and review state")
],"Condition observation series")
finding(b,"recognition","Recognition and sample linkage","Tag readings, visible traits, photographs and laboratory sample links provide attributed evidence of a match. Ambiguous, unreadable and stale evidence must remain unresolved; image recognition is a hypothesis until reviewed under an adopted policy.",[1,3,4],[
    ("evidence","What observation supports matching this record to the living subject?","Recognition evidence","Identifier read or observed distinguishing feature; observation time and place; method; candidate subject IDs; confidence"),
    ("exception","How are unreadable tags, similar animals or volunteer plants handled?","Ambiguity disposition","Candidate matches; conflict reason; corroborating evidence needed; review role; unresolved state; no automatic identity merge"),
    ("relationship","Which sampled material was taken from which subject or part?","Sample link","External sample ID; sampled subject and part; sampling event reference; collection time; chain-of-custody reference where relevant"),
    ("access","Who may inspect recognition images or sensitive sample provenance?","Recognition access","Artifact classification; authorized role; purpose; redaction; retention reference; access audit record reference")
],"Recognition evidence set")

b = bundle("care-and-capability", "Health, welfare and biological capabilities", "Keep biological observations, welfare concerns and action permissions distinct.", "Condition evidence and externally reviewed policy dependencies support safe interpretation without prescribing or operating on organisms.", [3,4,6])
finding(b,"health-welfare","Health and welfare assertions","Record plant condition and animal health evidence with assessed versus suspected status. Animal welfare is a conditional animal facet, not a synonym for productivity or a field imposed on crop stands. Diagnosis, official notification and care execution are delegated.",[3,4,6],[
    ("state","Which condition is observed, suspected or professionally assessed for the subject?","Condition assertion","Condition reference; affected members or extent; status; assessor role; observation time; supporting report; uncertainty"),
    ("quality","Which welfare indicators and assessment context support an animal welfare conclusion?","Welfare assessment link","Species-specific external assessment reference; indicator definitions; behavioral and physical evidence; limitations; not-applicable reason for plants"),
    ("authority","Which competent reviewer handles health or welfare concerns and reporting obligations?","Review route","Responsible role; escalation policy; external case or report reference; required authorization; pending, acknowledged or unresolved state"),
    ("constraint","What evidence distinguishes a reported concern from a diagnosis or movement clearance?","Assertion limits","Assessment scope and issuer; evidence quality; clearance document reference if any; expiry or revocation; missing clearance state")
],"Health and welfare evidence index")
finding(b,"capability","Capabilities, behavior and action constraints","Growth, reproduction, movement and recurring production are conditional biological capabilities or observed behavior. They do not establish readiness, permission or a guaranteed yield. Proposed care, harvest and disposition decisions stay with authorized operational processes.",[3,4,6],[
    ("definition","Which biological capability is asserted for this subject and under what conditions?","Capability assertion","Capability code; species and stage scope; evidence; conditions; distinction from observed event; uncertainty or not-applicable reason"),
    ("state","What behavior or development was actually observed rather than predicted?","Behavior evidence","Observed behavior or development; time; environmental context; observer; prediction flag kept separate; stale observation warning"),
    ("requirement","Which authority, welfare and condition prerequisites govern a proposed action?","Action prerequisites","External proposed operation; policy references; required role; evidence freshness; welfare review; unresolved prerequisites; no local actuation"),
    ("exception","How are hazard concerns or failed prerequisites presented without issuing an unsafe instruction?","Constraint outcome","Concern category; evidence; refusal or referral status; authorized reviewer; no treatment, culling or controlled-input procedure")
],"Capability and constraint profile")

b = bundle("outputs-and-retirement", "Output links and record lifecycle", "Preserve organism continuity across yields, transitions and record corrections.", "Outputs, samples, dead material and archived records are distinguished from the managed living subject.", [1,2,3,5])
finding(b,"output-links","Harvest and recurring output provenance","Link a living unit to externally mastered output lots or collection events. Partial harvest, milk, eggs or wool need not end the producer's life; a harvested lot has its own identity. Traceability is limited to evidenced scope and does not certify food safety.",[2,3,5],[
    ("relationship","Which output lot or collection record is attributed to this living unit?","Output provenance","External lot or material ID; collection or harvest event; source unit; time; attribution evidence; contribution scope"),
    ("measurement","What quantity and allocation basis connect a unit to a mixed or partial output?","Output attribution","Quantity and unit; method; contribution fraction if known; mixed-source links; uncertainty; no unsupported mass balance"),
    ("lifecycle","Did collection leave the managed organism or stand alive and continuing?","Post-collection status","Partial or terminal collection distinction; remaining living extent; status observation; successor reference where justified; evidence"),
    ("interoperability","What traceability detail is lost when exporting output links to another system?","Traceability projection","Target schema version; mapping; source granularity; missing contributor references; provenance loss; unresolved downstream identity")
],"Output attribution register")
finding(b,"retirement","Biological end, managed-status end and record revision","Death, removal from management, group dissolution and record retirement are different events. The subject's historical identity remains resolvable while derived material and successor units receive separate references. Local deletion does not perform physical disposition or erase external records.",[1,2,5],[
    ("lifecycle","What event ended life, managed status or group continuity?","End-state assertion","Distinct life and management states; effective interval; event reference; evidenced or suspected cause; unknown state; successor or material link"),
    ("provenance","Which correction supersedes an earlier assertion while preserving its origin?","Revision chain","Logical record ID; revision ID; prior revision; correcting role; reason; evidence; effective and recorded times; conflict state"),
    ("retention","Which record payloads must be retained, restricted or lawfully erased after retirement?","Retention decision","Adopter retention schedule; jurisdiction; purpose; legal hold if applicable; authorized disposal reference; minimal tombstone and evidence limits"),
    ("security","What prevents a retired identifier or revoked assertion from being reused as a current living subject?","Retirement safeguards","Identifier tombstone; revocation status; current-view filter; authority and concurrency checks; external master reconciliation")
],"Lifecycle and revision record")

model = dict(registry_id="vr.wm-liv-009", model_id=MODEL, name="Cultivated Organism", entry_kind="entity",
    purpose="Describe managed crop stands and farm animals as living subjects with identity, changing condition, care context and output provenance.",
    scope_statement="A persistent managed living unit: an individual plant or terrestrial farm animal, a crop stand, or a defined herd or flock. Each instance declares its scope and continuity rule. Managed status qualifies a biological subject; it does not create a second biological identity. Group instances reference members and preserve membership history. The entity classification refers to the continuing unit; it does not claim that a herd is one biological individual.",
    in_scope=["Master identity bindings, scope, type assertions and uncertainty", "Origin, membership, placement and management episode references", "Physical, developmental, recognition, health and conditional welfare evidence", "Conditional capabilities, policy dependencies, output attribution and distinct end states"],
    out_of_scope=["Agricultural operation planning or execution, machinery control, input optimization and treatment prescribing", "Farm business, land parcel, holding, ownership adjudication, inventory and output lot masters", "Taxon, cultivar, breed, pedigree, disease definition, biological specimen and genetic-resource masters", "Universal support for aquaculture, microbial cultures, fungi or controlled organisms; additional reviewed profiles required", "Operational notification, clearance, certification, slaughter, culling, animal transport or physical disposal procedures"],
    boundary_notes=[])
boundaries = [
    ("WM-ACT-011 Agriculture Operation", "Legacy K9 primarily describes agricultural activities. Only subject-specific context links belong here; field acts, input execution, harvest events and care workflows remain operation-owned.", [2,3,5]),
    ("WM-LIV-002 Organism Individual and WM-LIV-003 Population", "Reference biological individual identity and population definitions. This model adds managed-unit context without issuing conflicting biological identities. A managed group is not automatically an ecological population.", [1,2]),
    ("WM-LIV-001 Taxon, WM-LIV-018 Crop Variety / Cultivar and WM-LIV-019 Livestock Breed", "Store versioned assertions and references; do not copy type definitions, infer pure lineage or require a known cultivar or breed.", [1,3]),
    ("WM-LIV-017 Pedigree / Biological Lineage and WM-LIV-008 Genetic Resource", "Origin and parent references do not own pedigrees or accessions. Genetic type, accession and physical planted stock are distinct.", [2,3]),
    ("WM-LIV-015 Phenotype / Trait and WM-LIV-021 Disease / Biological Condition", "Trait and condition vocabularies are external; subject observations and evidence links are local. Diagnosis and risk evaluation are not implemented here.", [3,4,6]),
    ("WM-LIV-023 Clinical / Biological Specimen and output material masters", "Samples, dead material and harvested products receive external identities. A sample result is scoped to its evidence and cannot silently characterize every group member.", [1,3,4]),
    ("Holding, location, party and policy masters", "Only effective-dated bindings belong here. Keeper, legal owner and data steward are separate; neither location nor a provenance attribution proves legal ownership.", [2,3,5]),
]
for neighbor, distinction, nums in boundaries:
    model["boundary_notes"].append(dict(neighbor=neighbor, distinction=distinction, source_refs=refs(*nums)))

function_rows = [
    ("register-unit", "Register a managed-unit record", "Create a local binding with an explicit individual or group scope; do not issue official identifiers.", ["Master subject reference or justified provisional ID", "Scope, continuity policy, evidence and role"], ["Draft unit record or duplicate/conflict refusal"], ["No conflicting master binding", "Adopter scope accepted"], ["Adds one local identity revision; unresolved classification remains unknown"], [1,2,3]),
    ("reconcile-membership", "Record a membership change", "Attach a reported group change and preserve earlier intervals without changing external member masters.", ["Group revision", "Membership change evidence and effective time"], ["Revised membership view or overlap/identity conflict"], ["Group scope declared", "Split or merge continuity policy selected"], ["Creates local change record and predecessor/successor links; no physical movement"], [1,2,5]),
    ("bind-management-context", "Bind placement and management evidence", "Reference keeper, location, episode and operation records with their evidence status.", ["Unit revision", "External records and effective intervals"], ["Context revision or unresolved reference report"], ["Authority for requested fields", "External bindings have an issuer and scope"], ["Updates local context; does not transfer title or execute an agricultural operation"], [2,3,5]),
    ("record-observation", "Record a qualified observation", "Attach measured or observed condition with subject, variable, method, time and uncertainty.", ["Subject or sample binding", "Observation value, units, procedure and times"], ["Observation revision or unit/granularity rejection"], ["Observation scope resolved", "Method and scale known or explicitly missing"], ["Adds evidence; no identity merge, diagnosis or automatic group-to-individual propagation"], [1,3,4]),
    ("link-care-review", "Link health and welfare review evidence", "Attach an external assessment or policy concern for authorized review at record level.", ["Unit revision", "Assessment reference, role and applicability"], ["Qualified review link or authority/applicability refusal"], ["Health status distinguished from suspected concern", "Animal welfare applicability recorded"], ["Records pending or reviewed concern; does not prescribe, notify an authority, grant clearance or operate equipment"], [4,5,6]),
    ("record-output-and-end-state", "Record output attribution or end-state evidence", "Link an external output and separately record whether living or managed continuity ended.", ["Unit revision", "Output or end-event references", "Quantity scope and status evidence"], ["Provenance and state revision or insufficient-evidence refusal"], ["Partial versus terminal event distinguished", "Retention and successor policy resolved"], ["Adds local links and retirement markers; no harvest, slaughter, disposal or external record deletion"], [1,2,3,5]),
]
functions=[]
for key,name,description,inputs,outputs,preconditions,effects,nums in function_rows:
    functions.append(dict(id=key,name=name,description="Proposed unimplemented local record operation. " + description,inputs=inputs,outputs=outputs,preconditions=["Authorized role and purpose", "Expected revision matches current record; retry is idempotent by operation ID"]+preconditions,effects=effects,source_refs=refs(*nums)))

composition=[]
for target,purpose,nums in [
    ("WM-ACT-011", "Optional operation references; agriculture activities own plans, execution and agricultural event records.", [2,3,5]),
    ("WM-LIV-002", "Individual instances bind a biological individual master; group instances may reference separately identified members. Candidate binding, not inheritance.", [1,2]),
    ("WM-LIV-003", "Optional population reference only when a defined population relation is evidenced; managed groups need not be populations.", [1]),
    ("WM-LIV-001", "Versioned taxonomic assertion reference including unknown and disputed states.", [1,3]),
    ("WM-LIV-018", "Optional cultivar reference; mixed and unknown crop stock allowed.", [3]),
    ("WM-LIV-019", "Optional breed reference; crossbred or unclassified livestock allowed.", [2]),
    ("WM-LIV-017", "Optional pedigree reference; no inference of ancestry from group membership.", [2,3]),
    ("WM-LIV-008", "Optional accession or genetic-resource provenance; distinct from planted physical stock.", [3]),
    ("WM-LIV-015", "External trait definition referenced by a local subject observation.", [3,4]),
    ("WM-LIV-021", "Condition definition and qualified assessment reference, without diagnosis ownership.", [4,6]),
    ("WM-LIV-023", "Optional sampled-material reference with explicit source subject and sampling event.", [1,3,4]),
    ("Adopter holding, location, party and output-lot masters", "Unpinned adopter bindings; subject context only, no ownership of external lifecycle.", [2,3,5]),
]:
    composition.append(dict(target=target,relation="REFERENCE",purpose=purpose,required=False,source_refs=refs(*nums)))
for target,purpose,nums in [
    ("Darwin Core", "Conceptual mapping of organism identity, scope and occurrence; mixed-taxon management groups require qualified decomposition.", [1]),
    ("MIAPPE", "Plant-specific conceptual alignment of material, observation unit, sample and variable; environment-only observation units are not cultivated organisms.", [3]),
    ("SOSA/SSN and PROV-O", "Conceptual observation and evidence provenance mappings; no executable conformance asserted.", [4,5]),
]:
    composition.append(dict(target=target,relation="ALIGN",purpose=purpose,required=False,source_refs=refs(*nums)))

services = {
 "dimension": {"owner_package_requirements":["Name the adopting farming person, cooperative, public body or institution by role and governed party reference; no named commercial owner is imposed.","Declare master systems for biological identity, managed groups, holding, agricultural operations, outputs and official registers where applicable.","Pin jurisdiction, species and production profile, scope discriminator, continuity policy, unit vocabularies and authorized correction roles.","Declare data stewardship separately from organism ownership; record retention, welfare escalation and restricted location policy."], "namespace_guidance":"Use a governed Dimension namespace for subject bindings, observations and revisions; external taxon and official identifiers retain their issuer namespaces. Do not use names, dates, field codes or tag strings alone as globally unique keys.", "registry_links":["vr.wm-liv-009", "WM-ACT-011 candidate operation reference", "WM-LIV-002 and WM-LIV-003 candidate subject bindings"]},
 "canon_and_patch": {"canonicalization_rules":["This research package remains a noncanonical reviewable draft under the single-provider waiver.","Separate subject identity, record revision, group scope and biological type; preserve null, zero, unknown and not-applicable meanings.","Use a time-qualified current view; preserve contrary and superseded evidence without silently promoting it to truth."], "patch_rules":["Require expected revision, operation ID, authorized role, reason and evidence for each local patch; reject stale writes and duplicate retries.","Scope changes between individual and group require an explicit migration with new bindings and lineage, never an in-place reinterpretation.","Corrections to observations create a linked revision; effective time and recorded time remain distinct."], "compatibility_rules":["Pin vocabulary, neighbor binding and profile versions; report unknown terms and lossy mappings.","Breaking identity, membership or scale semantics require a new major profile version and reviewed migration."]},
 "artifact_rules": {"identity_priority":["Authoritative master-system identifier with issuer namespace", "Governed global identifier or IRI", "UUID or ULID assigned by the adopting Dimension"], "timestamp_rule":"Precise event, observation, result and ingestion timestamps use RFC 3339 with seconds and an explicit offset or Z. Preserve date-only values, estimated intervals and unknown timezone as qualified source data; never manufacture seconds or an offset for an imprecise source.", "serial_naming_rule":"Use stable artifact ID plus monotonic revision or sequence; dates may be labels but never identity. Preserve master ID, issuer, revision and media type.", "integrity_rule":"Hash stored bytes and record retrieval time, source revision and chain of transformations. A hash proves byte continuity only. Govern redaction and lawful payload erasure with minimal retained provenance under policy."},
 "policies":["Only local record operations are proposed. Physical interventions, treatments, harvest, transport, culling and disposal remain authorized external workflows; no operational procedures are supplied.","Species, welfare, plant health, food safety, movement, controlled-input and notification requirements must be selected and reviewed by competent roles for the adopting jurisdiction; no universal deadlines or clearance criteria are asserted.","Sensitive location, keeper and health evidence is restricted by purpose; public summaries omit unnecessary personal and sensitive data.","Unknown identity, missing evidence and disputed ownership stay visible; an identifier, source citation or successful validation is not proof of biological identity, legal ownership or safety."],
 "crud": {"read":["Resolve subject scope, source revision and policy before returning a current or historical view; expose stale observations and unresolved references."], "create":["Register a unit only with explicit scope and master binding or justified provisional status; validate duplicate candidates and provenance."], "update":["Append qualified observations, context links and corrected revisions under authorized role and concurrency checks; external master changes are requests to their owning process."], "delete":["Retire local records with a resolvable tombstone and apply adopter retention, legal-hold and deletion policy to payloads. Minimal history is retained only as permitted by that policy.","The adopting Dimension's records service owns deletion execution; external master retention remains external. Record retirement never causes physical destruction or cancels notification duties."]},
 "roles":[{"name":"Record steward","responsibilities":["Resolve namespaces, continuity rules, corrections and retention under declared authority."]},{"name":"Keeper or grower","responsibilities":["Provide attributed management context and observations; ownership is separately evidenced."]},{"name":"Qualified assessor","responsibilities":["Review species-appropriate health, welfare or agronomic assertions and refer concerns through authorized processes."]},{"name":"Identity registrar","responsibilities":["Resolve official identity and replacement links where the adopted scheme provides that authority."]},{"name":"Authorized reader or auditor","responsibilities":["Inspect purpose-limited evidence and unresolved gaps without changing biological or operational state."]}],
 "access": {"default_rule":"Deny access unless adopter role, purpose and scope permit it; use minimal views for sensitive placement, keeper, health and recognition data.", "scopes":["bundle","layer","finding","artifact"], "exceptions":["Emergency or statutory disclosure follows an applicable authority and documented minimum scope; this model does not invent a general override.","Public research or trade projections must omit restricted payloads and state what traceability detail is withheld."], "audit_requirements":["Reference the external audit record for actor, purpose, time, subject and revision on reads, patches, exports and access changes.","Log refused mutations and conflict resolution references without duplicating unnecessary sensitive evidence."]},
 "agents_bootstrap": {"filename":"AGENTS.md", "required_fields":["Name","Type","Specification URL","Storage type URL","Interface URL","Processes URL"], "read_order":["Nearest owner and Dimension policy", "AGENTS.md", "spec.yaml including boundary and publication holds", "Pinned subject, operation and policy masters", "Authorized evidence for the requested unit and time"]}
}

checks = [
 ("identity","covered","Required scope discriminator, master binding and continuity exceptions."),
 ("lifecycle","covered","Biological life, managed status, season, membership and record lifecycle remain distinct."),
 ("relationships","covered","Candidate references delegate types, operations, samples and outputs; neighbor versions unpinned."),
 ("temporal","covered","Effective, observed, result and recorded times with source precision preserved."),
 ("provenance","covered","Attribution and revision evidence without truth or ownership inference."),
 ("ownership","covered","Owner, keeper, steward and registrar are distinct role assertions."),
 ("validation","gap","Repository structure can be validated; nested instance schemas, continuity fixtures and operational conformance remain unimplemented."),
 ("access","covered","Purpose-limited access, sensitive locations and recognition artifacts."),
 ("retention and deletion","covered","Policy-qualified retirement, tombstones and payload disposal; external masters remain external."),
 ("interoperability","gap","Conceptual Darwin Core, MIAPPE, SOSA/SSN and PROV-O mappings; no certified executable adapter."),
 ("direct properties","covered","Mass, size, age, count and development are method- and scale-qualified observations."),
 ("recognition","covered","Ambiguous tags, visual matches and sample links cannot silently merge subjects."),
 ("capabilities and behavior","covered","Capability, observed behavior, prediction and action authority remain separate."),
 ("health and welfare","covered","Conditional animal welfare facet and qualified concern review; no diagnosis or intervention execution."),
 ("source verification","gap","Six browser documents accessed; direct HTTP unattempted under owner-reported sandbox restriction; versions and applicability remain open."),
 ("independent review","gap","Claude and Grok skipped with zero attempts; separate local self-audit cannot substitute an independent provider."),
]
coverage = dict(claim="Proposed source-grounded structure for managed crop plants and terrestrial farm animals, including declared group units. This is a reviewable research draft with explicit profile, source-version, executable-conformance and independent-review gaps, not a universal organism model or an operational farming system.",confidence="medium",checklist=[dict(dimension=d,status=s,notes=n) for d,s,n in checks],known_omissions=["Independent external provider review is absent under the owner-authorized waiver.","Direct HTTP status, content hashes, exact living-source release pins and current applicability require coordinator verification.","Aquaculture, fungi, microbes, controlled organisms and specialized genetic-access regimes need separately researched profiles.","Species-specific growth scales, welfare instruments, legal requirements and certified mappings are not implemented.","Candidate object groups are not complete nested instance schemas; pinned neighbors and executable acceptance fixtures remain pending."],conflicts=[],regional_assumptions=["International standards are conceptual evidence, not automatically applicable national law.","No universal tagging technology, official register, mandatory cultivar, treatment interval or reporting deadline is assumed.","The terrestrial livestock and crop evidence does not establish all-organism coverage."],adversarial_checks=["A perennial stand spanning years must retain biological continuity even when cultivation episodes change.","A replaced tag and a newly acquired animal must not be conflated.","Partial harvest or recurrent produce collection must not automatically mark the producer dead.","Overlapping herds and uncertain head counts must not be summed as disjoint groups.","An environment-only observation unit must not be admitted as a cultivated organism.","Mixed species cannot silently map to a taxonomically homogeneous Darwin Core Organism.","A healthy appearance or completed care record must not grant movement clearance or certify welfare."])

result=dict(schema_version="1.0.0",model=model,sources=sources,structure={"bundles":bundles},functions=functions,composition=composition,service_layers=services,coverage=coverage)
write("codex.result.json",result)
write("codex.manifest.json",dict(contract_version="1.0.0",model_id=MODEL,provider="codex",status="complete",completed_at=NOW,output="codex.result.json",output_sha256=hashlib.sha256((HERE/"codex.result.json").read_bytes()).hexdigest(),mode="source-grounded-local-authoring",independent_external_review=False))
write("provider-attempts.json",dict(model_id=MODEL,sequence=390,policy="single-provider-waiver",policy_file="research/provider-policy.json",recorded_at=NOW,owner_override="Skip Claude and Grok; local package only; shared files reserved for coordinator.",providers=[dict(provider=p,status="skipped",attempt_count=0,result_admitted=False,reason="Owner instruction under existing single-provider waiver") for p in ("claude","grok")]))
write("source-http-checks.json",dict(model_id=MODEL,method="Not attempted: direct HTTP blocked per owner-provided sandbox constraint; browser retrieval is separate evidence.",source_count=len(sources),attempt_count=0,http_200_count=0,sources=[dict(source_id=s["id"],url=s["url"],http_status=None,status="not-attempted",reason="Owner-reported sandbox restriction; coordinator checker pending") for s in sources]))
checker=(ROOT/"research/runs/wm-pol-017/check_sources.py").read_text(encoding="utf-8")
(HERE/"check_sources.py").write_text(checker.replace("WM-POL-017",MODEL),encoding="utf-8")
with (ROOT/"planning/VERCY-UNIFIED-MEGA-REGISTRY.csv").open(encoding="utf-8-sig",newline="") as f:
    registry=next(row for row in csv.DictReader(f) if row["model_id"]==MODEL)
with (ROOT/"planning/VERCY-MODEL-RELATIONS.csv").open(encoding="utf-8-sig",newline="") as f:
    relations=[row for row in csv.DictReader(f) if MODEL in (row["source_model_id"],row["target_model_id"])]
legacy_path=ROOT/registry["existing_spec_ref"]
legacy=legacy_path.read_text(encoding="utf-8")
write("registry-context.json",dict(registry_record=registry,relations=relations,legacy_path=registry["existing_spec_ref"],legacy_sha256=hashlib.sha256(legacy_path.read_bytes()).hexdigest(),legacy_text=legacy,supplement_sha256=hashlib.sha256((ROOT/"card-supplements/wm-liv-009-cultivated-organism.json").read_bytes()).hexdigest()))
prompt="# Local Codex research boundary\n\nExactly WM-LIV-009, sequence 390. Owner override: local research and package only; external providers skipped; no shared bookkeeping, git or deployment.\n\n## Registry context\n\n"+json.dumps(registry,ensure_ascii=True,indent=2)+"\n\n## Known relations\n\n"+json.dumps(relations,ensure_ascii=True,indent=2)+"\n\nNo ledger relations were found if the list is empty. New composition links are proposals, not ratified bindings.\n\n## Previous-version material (non-authoritative)\n\n"+json.dumps(legacy,ensure_ascii=True)+"\n\nLegacy K9 remains with WM-ACT-011 per the owner-approved split record. The supplement is an unreviewed lead.\n\n## Machine-gate preflight\n\nFollow model-research.schema.json and preserve review/source holds. All local record functions are proposed, unimplemented and non-actuating.\n"
(HERE/"codex.prompt.md").write_text(prompt,encoding="utf-8")
print(json.dumps({"model_id":MODEL,"sources":len(sources),"bundles":len(bundles),"relations_in_ledger":len(relations)}))
