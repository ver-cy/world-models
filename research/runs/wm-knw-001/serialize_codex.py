"""Serialize the source-grounded WM-KNW-001 proposal; no external calls."""
import csv
import hashlib
import json
import sys
from datetime import datetime, timezone
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
sys.path.insert(0, str(ROOT / 'tools'))
from run_model_research import load_registry_row, load_relations

NOW = datetime.now(timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ')
def write(name, value):
    (HERE/name).write_text(json.dumps(value, ensure_ascii=True, indent=2)+'\n', encoding='utf-8')
def refs(*nums):
    return [f'SRC-{n:03d}' for n in nums]

source_rows = [
 ('OWL 2 Web Ontology Language Structural Specification and Functional-Style Syntax (Second Edition)', 'World Wide Web Consortium', 'https://www.w3.org/TR/owl2-syntax/', 'Recommendation 2012-12-11', 'standard', 'Sections 2.1 and 3 distinguish abstract ontology, document, ontology/version IRIs, imports and structural equivalence. Local governance rules are authored proposals, not OWL requirements.'),
 ('RDF 1.1 Concepts and Abstract Syntax', 'World Wide Web Consortium', 'https://www.w3.org/TR/rdf11-concepts/', 'Recommendation 2014-02-25', 'standard', 'Sections 1 and 3-4 distinguish resources, graphs, datasets, concrete syntaxes and graph comparison. Format-neutral asset description does not require every model to use RDF.'),
 ('SKOS Simple Knowledge Organization System Reference', 'World Wide Web Consortium', 'https://www.w3.org/TR/skos-reference/', 'Recommendation 2009-08-18', 'standard', 'Sections 4-5 and 10 support concept-scheme and label distinctions and typed mappings. A concept match is not identity or class equivalence.'),
 ('Shapes Constraint Language (SHACL)', 'World Wide Web Consortium', 'https://www.w3.org/TR/shacl/', 'Recommendation 2017-07-20', 'standard', 'Section 3 separates data graph, shapes graph, validation report, conformance and failures; recursion is implementation-dependent. Supports scoped assessment evidence, not universal certification.'),
 ('RDF Dataset Canonicalization', 'World Wide Web Consortium', 'https://www.w3.org/TR/rdf-canon/', 'Recommendation 2024-05-21, RDFC-1.0', 'standard', 'Sections 1 and 4 support explicit canonicalization scope and isomorphism. Content fingerprints do not establish general semantic equivalence; no canonicalization implementation is delivered.'),
 ('PROV-O: The PROV Ontology', 'World Wide Web Consortium', 'https://www.w3.org/TR/prov-o/', 'Recommendation 2013-04-30', 'ontology', 'Entity, activity, agent, attribution, derivation and revision support evidence traceability. Attribution is not ownership or an authorization decision.'),
 ('Meta Object Facility (MOF) Core Specification', 'Object Management Group', 'https://www.omg.org/spec/MOF/2.5.1/PDF', '2.5.1; specification catalog lists formal/19-10-01; adoption October 2016', 'standard', 'Clauses 1-3 support metamodel definition and distinct EMOF/CMOF compliance points. Only selected clauses reviewed; no MOF implementation conformance is asserted.'),
 ('Date and Time on the Internet: Timestamps', 'Internet Engineering Task Force', 'https://www.rfc-editor.org/rfc/rfc3339.html', 'RFC 3339, July 2002, section 5.6', 'standard', 'Timestamp syntax with seconds and offset. Proposed service rules separately distinguish effective, event and observation times.'),
]
sources=[dict(id=f'SRC-{i:03d}', title=s[0],organization=s[1],url=s[2],version_or_date=s[3],source_type=s[4],primary_source=True,authority_tier=1,accessed_at=NOW,relevance=s[5]) for i,s in enumerate(source_rows,1)]

model=dict(registry_id='vr.wm-knw-001',model_id='WM-KNW-001',name='Model / Ontology',entry_kind='entity',
 purpose='Describe a semantic asset with stable identity, explicit meaning, version-bound dependencies, qualified mappings and assessment evidence.',
 scope_statement='One model, metamodel, schema, vocabulary or ontology as a maintained semantic asset. Versions, representations and scoped claims describe this asset; the root is neither a catalogue of all models nor the instances, software or specification documents that use or embody it. Proposed governance supports draft and retired assets as well as released ones.',
 in_scope=['Asset identity, kind, purpose, steward reference, namespace bindings and declared formalism', 'Version-specific semantic inventories, restrictions, imports, mappings, content fingerprints and change assertions', 'Local release status, conformance claims, external assessment references, access and retirement decisions'],
 out_of_scope=['Dataset instances and domain entities described by the asset; trained parameter sets and runtime simulation executions', 'Authoritative document and standards issuance, software execution, identifier-scheme administration, translation and intellectual-property adjudication', 'Universal ontology truth, automatic semantic-equivalence proofs, executing migrations or certifying implementations'],
 boundary_notes=[
  dict(neighbor='WM-REC-005 Standard / Spec Artifact',distinction='The registered N6 split assigns the semantic asset here and the published standard/specification artifact there. Link a version-specific specification without acquiring its issuer or publication lifecycle.',source_refs=refs(1,7)),
  dict(neighbor='WM-REC-001 Document / Record',distinction='Files and governed documents are representations or evidence; their storage identity and records lifecycle remain external.',source_refs=refs(1,2)),
  dict(neighbor='WM-DAT-001 Dataset',distinction='Instance datasets and assessment fixtures are referenced by snapshot; their content and access rights are not owned by this semantic asset.',source_refs=refs(2,4)),
  dict(neighbor='WM-SFT-001 Software Product',distinction='Parser, reasoner and validator implementations are referenced with versions. This asset records outputs without owning tool execution or software lifecycle.',source_refs=refs(4,7)),
  dict(neighbor='WM-XCT-011 Identifier Scheme',distinction='Store scoped identifier and namespace bindings; naming-scheme ownership, issuance and resolution policies remain external.',source_refs=refs(1,2)),
  dict(neighbor='WM-KNW-002 Language / Terminology and WM-KNW-003 Intellectual Property Right',distinction='Keep language tags, term references and rights evidence local to the asset; language management, translation and determination of rights remain outside its boundary.',source_refs=refs(3,6))])

# Each tuple declares a local proposed finding, its questions and answer groups.
# Source citations support the underlying distinction, not a normative mandate
# for this hierarchy, policy, field spelling or function.
rows=[
 ('identity','Asset identity',[1,2,7], 'Identify the maintained semantic asset separately from any registry listing or downloadable file. An anonymous source ontology can receive a local registration ID without inventing a source IRI.', [
  ('identity','Which master identifier identifies this asset rather than a version or document?',['master_id','identifier_scheme','source_iri_state']),
  ('classification','Which asset kind and modeling level are declared for this registration?',['asset_kind','modeling_level','classification_basis']),
  ('definition','What intended domain and competency scope delimit this asset?',['purpose','domain_scope','excluded_questions'])],
  [('identity-record','Identity binding','object','1',True,'Master identifier, scheme and original source identifiers with explicit absent or unknown states.'),('kind-scope','Kind and scope','object','1',True,'Asset kind, modeling level, domain, purpose and competency questions; no forced OWL typing.')], 'Asset registration record'),
 ('namespace','Namespace and recognition',[1,2,3], 'Recognize a version through declared identifiers, names and representation evidence. Prefixes and labels are aliases, not authority proofs; namespace availability does not prove ownership.', [
  ('relationship','Which namespace bindings and external naming authorities apply to this asset?',['namespace_bindings','authority_refs','binding_status']),
  ('quality','Which labels and language tags help distinguish this asset from similarly named assets?',['labels','language_tags','ambiguity_notes']),
  ('evidence','Which observations support recognizing a representation as belonging to this asset?',['representation_ref','observed_at','recognition_basis','uncertainty'])],
  [('namespace-bindings','Namespace bindings','collection','0..n',False,'IRI, prefix alias, authority reference and resolution observation; absence is permitted.'),('recognition-record','Recognition evidence','object','0..1',False,'Version-bound labels and recognition observations; resemblance does not establish identity.')], 'Recognition and namespace record'),
 ('structure','Semantic inventory',[1,2,7], 'Record what a selected version declares, including its formalism and element roles. The inventory can point into an authoritative representation without copying every domain object.', [
  ('composition','Which local elements and modules comprise the selected version?',['version_ref','element_refs','module_boundaries']),
  ('definition','Which formal language and interpretation regime apply to its declarations?',['formalism_ref','language_version','interpretation_regime']),
  ('constraint','Which terms or constructs are unavailable or deliberately outside this profile?',['unsupported_constructs','profile_limits','rationale'])],
  [('semantic-inventory','Semantic inventory','object','0..1',False,'Version reference, modules, term identifiers, element roles and authoritative definition locators.'),('formalism-profile','Formalism profile','object','0..1',False,'Pinned language and interpretation regime; informal models explicitly state lack of formal semantics.')], 'Version semantic inventory'),
 ('constraints','Axioms and validation rules',[1,4,7], 'Keep descriptive axioms, application constraints and examples distinguishable. A constraint profile is a referenced evaluation basis rather than a claim that the asset or all its instances pass.', [
  ('requirement','Which axioms or constraints are normative for the selected profile?',['rule_refs','normative_status','profile_ref']),
  ('validation','What entailment and data-closure assumptions apply when checking those rules?',['entailment_regime','closure_assumptions','target_selection']),
  ('exception','How are unsupported rules and undecidable or failed checks reported?',['unsupported_rule_refs','failure_states','escalation_ref'])],
  [('rule-manifest','Rule manifest','collection','0..n',False,'Rule reference, role, status, applicability and profile binding.'),('evaluation-assumptions','Evaluation assumptions','object','0..1',False,'Entailment, closure, target selection and failure handling are explicit for each evaluation profile.')], 'Constraint profile record'),
 ('release','Version and release state',[1,6,8], 'Use distinct identity for the asset, its version and each representation. Local immutable release snapshots and change classes are proposed stewardship rules; a current alias never supplies a historical pin.', [
  ('lifecycle','Which state and predecessor relations describe this version?',['version_id','state','predecessor_refs','change_class']),
  ('temporal','When did the release decision take effect and when was it recorded?',['effective_at','decision_at','recorded_at']),
  ('authority','Which recorded approval authorizes designating this version as released or current?',['approval_ref','authorized_role','current_alias_scope'])],
  [('version-record','Version record','object','1',True,'Local version ID, source version IRI if any, predecessor links, state and change rationale.'),('release-decision','Release decision reference','reference','0..1',False,'Approval reference with effective and recorded time; drafts need not have a release.')], 'Version state record'),
 ('fingerprint','Representation and integrity',[2,5], 'Bind integrity evidence to declared input content, algorithm and transformations. Isomorphic RDF datasets can canonicalize alike; a hash is not proof of semantic equivalence, licensing or authenticity.', [
  ('identity','What exact representation or dataset scope is covered by this fingerprint?',['representation_id','input_scope','media_type']),
  ('process','Which canonicalization and digest algorithms produced this value?',['canonicalizer_version','digest_algorithm','digest_value','processing_parameters']),
  ('quality','Which exclusions or processing failures limit comparison with another fingerprint?',['excluded_content','comparison_basis','failure_status'])],
  [('representation-manifest','Representation manifest','object','0..1',False,'Representation master ID, media type, location and input scope including named graphs or excluded annotations.'),('integrity-record','Integrity record','object','0..1',False,'Algorithm identifiers, canonicalizer version, digest, parameters, input reference and result status; zero or many records per version allowed.')], 'Scoped integrity evidence'),
 ('dependencies','Imports and external dependencies',[1,7], 'Track declared imports separately from the resolved dependency snapshot. Unresolved references and cycles remain visible; automatic retrieval of arbitrary import URLs is outside local record maintenance.', [
  ('composition','Which imports or extensions are declared and at what exact target versions?',['dependency_refs','relation_kinds','requested_versions']),
  ('state','Which dependency versions were actually resolved for this assessment or release?',['resolution_snapshot','unresolved_refs','observed_at']),
  ('security','Which retrieval policy and limits apply to untrusted or cyclic dependencies?',['retrieval_policy_ref','cycle_policy','resource_limits'])],
  [('dependency-declarations','Dependency declarations','collection','0..n',False,'Typed import or extension references, version pins and optionality; no wildcards treated as reproducible pins.'),('resolved-closure','Resolution evidence','object','0..1',False,'Resolved content IDs, cycle and missing-reference status, observation time and external resolver reference.')], 'Dependency binding manifest'),
 ('alignment','Mapping and compatibility',[1,3,6], 'Treat a mapping as a scoped assertion between pinned endpoints with review evidence. Concept matching, identity, logical equivalence, transformation and compatibility are different relations.', [
  ('interoperability','Which versioned terms are connected by each mapping and in what direction?',['source_term_ref','target_term_ref','mapping_type','direction']),
  ('provenance','Who asserted and reviewed the mapping and what evidence supports its scope?',['assertor_ref','review_ref','evidence_refs','coverage_limits']),
  ('decision','Which consumer-specific compatibility claim survives the stated changes and losses?',['consumer_profile_ref','compatibility_claim','losses','counterexamples'])],
  [('alignment-records','Alignment assertions','collection','0..n',False,'Version-pinned endpoints, mapping relation, direction, confidence, proposer and review status.'),('compatibility-record','Compatibility assessment reference','object','0..1',False,'Consumer scope, change basis, losses and external assessment evidence; never inferred from matching version labels.')], 'Mapping and compatibility record'),
 ('claim','Conformance claim scope',[4,7], 'A claim names its subject, profile, claimant and evidence status. A self-declaration can be recorded as unverified; it must never be displayed as assessed or certified without matching evidence.', [
  ('validation','Which exact subject and profile version does this conformance claim cover?',['subject_kind','subject_version_ref','profile_version_ref']),
  ('ownership','Which claimant is accountable for the assertion and its limitations?',['claimant_ref','accountability_basis','limitations']),
  ('state','Is this claim asserted, supported, disputed, withdrawn or awaiting assessment?',['claim_state','assessment_refs','dispute_refs'])],
  [('conformance-claims','Conformance claims','collection','0..n',False,'Typed subject such as model syntax, implementation or instance dataset; profile, claimant, state and limits.'),('claim-evidence-bindings','Claim evidence links','collection','0..n',False,'Claim-specific report references with version applicability and contradictory evidence.')], 'Scoped conformance claim'),
 ('assessment','Assessment evidence',[4,6,8], 'Record the outcome of an external assessment with its inputs, tool and conditions. A successful check answers only the defined test; failure, not run and unknown remain distinct from pass and nonconformance.', [
  ('evidence','Which immutable inputs and evaluator configuration produced this report?',['input_snapshot_refs','tool_version_ref','configuration_ref']),
  ('measurement','What results, omissions and execution status were actually reported?',['reported_result','execution_status','finding_counts','coverage_limits']),
  ('temporal','When was the assessment run and is its evidence still applicable to this version?',['run_at','observed_at','applicability_decision','staleness_reason'])],
  [('assessment-records','Assessment evidence records','collection','0..n',False,'External run/report IDs, typed subject, snapshots, evaluator, configuration, time and complete or failed status.'),('assessment-applicability','Evidence applicability','object','0..1',False,'Version match, profile match, unresolved inputs and explicit applicability or uncertainty decision.')], 'Assessment evidence index'),
 ('stewardship','Authority and permitted use',[3,6], 'Record accountable roles and policy references rather than assuming registration grants rights. Local handling rules are proposed safeguards, not legal conclusions from provenance or labels.', [
  ('authority','Which steward delegation permits changing this asset record or approving a release?',['steward_ref','delegation_ref','permitted_actions']),
  ('access','Which audience may see drafts, mappings and assessment details?',['audience_scopes','access_policy_ref','redaction_basis']),
  ('requirement','Which rights evidence and reuse restrictions apply to the asset and each imported part?',['rights_refs','reuse_constraints','unresolved_permissions'])],
  [('authority-bindings','Steward authority bindings','collection','1..n',True,'Neutral role references, authority basis, scope and effective interval; registry operator and author are distinct roles.'),('use-policy-bindings','Use policy bindings','collection','0..n',False,'Access, rights and reuse policy references for local and imported material; unknown permission does not authorize distribution.')], 'Stewardship policy record'),
 ('retirement','Deprecation and continuity',[1,6,8], 'Deprecation is a local status decision, not erasure of every dependent reference. Retention and disposal are governed by the adopting Dimension; immutable release history does not require perpetual retention of restricted payloads.', [
  ('lifecycle','Which deprecation decision and successor reference govern continued use?',['deprecation_ref','successor_ref','effective_at','continued_use_policy']),
  ('relationship','Which known consumers or mappings are affected by retirement or a split?',['consumer_refs','affected_mappings','impact_evidence','unknown_consumers']),
  ('retention','What may be retained, redacted or disposed of and under which authority?',['retention_policy_ref','hold_refs','disposition_ref','tombstone_scope'])],
  [('retirement-record','Retirement record','object','0..1',False,'Decision, successor or split references, dates, rationale and scope; no silent identifier reuse.'),('continuity-plan','Continuity and disposition plan','object','0..1',False,'Known dependency impacts, retention/hold references, lawful tombstone fields and external disposal execution reference.')], 'Retirement and continuity record'),
]

bundles=[]
bundle_defs=[
 ('registration','Identity and scope','Establish the semantic asset and its recognition evidence.',[1,2,3,7]),
 ('meaning','Meaning and rules','Describe the selected version without equating axioms, constraints and data.',[1,2,4,7]),
 ('versions','Versions and integrity','Keep release decisions and scoped content checks distinct.',[1,2,5,6,8]),
 ('reuse','Dependencies and mappings','Make reuse explicit, pinned and qualified by scope.',[1,3,6,7]),
 ('assurance','Claims and evidence','Separate assertions from version-matched assessment evidence.',[4,6,7,8]),
 ('governance','Stewardship and continuity','Govern changes, access and retirement through accountable roles.',[1,3,6,8])]
for bi,(bid,bname,bdesc,brefs) in enumerate(bundle_defs):
    layers=[]
    for key,name,ns,desc,qs,fields,aname in rows[bi*2:bi*2+2]:
        fid='finding-'+key
        finding=dict(id=fid,name=name,description=desc+' This finding is a proposed local record design.',source_refs=refs(*ns),
          questions=[dict(id=fid+f'-q{i}',text=q[1],kind=q[0],answer_data=q[2]) for i,q in enumerate(qs,1)],
          data_elements=[dict(id='data-'+f[0],name=f[1],description=f[5],value_kind=f[2],cardinality=f[3],required=f[4],source_refs=refs(*ns)) for f in fields],
          artifacts=[dict(id='artifact-'+key,name=aname,description='Versioned evidence for '+name.lower()+', preserving author, source references, uncertainty and access scope.',media_or_form=['Governed record or linked document; storage binding selected by adopter'],serial=True,identity_strategy='Authoritative master-system record ID first; governed global ID next; otherwise Dimension-assigned UUID or ULID. Revision and content digest are separate from identity.',source_refs=refs(*ns))],inline_only_rationale=None)
        layers.append(dict(id='layer-'+key,name=name,description=bdesc+' '+desc,source_refs=refs(*ns),findings=[finding]))
    bundles.append(dict(id='bundle-'+bid,name=bname,description=bdesc,rationale='Proposed grouping for accountable asset maintenance; source distinctions guide the design without prescribing this hierarchy.',source_refs=refs(*brefs),layers=layers))

function_rows=[
 ('register','Register asset description','Create a local semantic-asset record with explicit unknowns.', ['Master identity or authorized allocation','Kind, scope and steward authority'],['New draft record or collision/refusal report'],['Create only local registration metadata; no namespace or rights grant'],[1,2,7]),
 ('revise','Propose a version revision','Append a version proposal against a known predecessor.', ['Predecessor snapshot','Change rationale and expected revision'],['Draft revision and declared change scope or conflict report'],['Preserve released content; do not infer compatibility'],[1,6]),
 ('bind-integrity','Attach integrity evidence','Bind externally produced content checks to a specific representation.', ['Input scope and representation reference','Algorithm identifiers and external check evidence'],['Integrity record or incomplete-evidence refusal'],['Attach scoped evidence; perform no semantic-equivalence certification'],[2,5]),
 ('record-mapping','Record proposed mapping','Append a typed mapping between pinned term references.', ['Versioned endpoints','Mapping type, direction, proposer and evidence'],['Proposed mapping or unresolved-endpoint report'],['Keep unreviewed mapping state; no rewriting of target terms or consumer data'],[1,3,6]),
 ('link-assessment','Link assessment result','Record externally produced report and applicability to a claim.', ['Claim and subject snapshot','Evaluator, configuration and report reference'],['Version-bound evidence link or mismatch/refusal report'],['Retain contradictory results and failure states; no runtime validation or certification'],[4,6,7]),
 ('record-state','Record authorized lifecycle decision','Append release, current-version or retirement decision metadata.', ['Decision evidence and role scope','Target version and expected record revision'],['New local state record or authority/conflict refusal'],['Record the decision without distributing packages, deleting payloads or migrating dependents'],[1,6,8])]
functions=[dict(id='function-'+key,name=name,description=desc+' Proposed local operation only; unimplemented.',inputs=inputs,outputs=outputs,preconditions=['Adopting Dimension authorizes this action for this asset and purpose','Caller has scoped role and access; referenced evidence is available or explicitly unresolved','Expected record revision matches; refuse unauthorized writes and stale updates'],effects=effects,source_refs=refs(*ns)) for key,name,desc,inputs,outputs,effects,ns in function_rows]

composition=[dict(target=t,relation=r,purpose=p,required=False,source_refs=refs(*ns)) for t,r,p,ns in [
 ('WM-REC-005','REFERENCE','Proposed version-pinned specification artifact link following the N6 split; issuer and artifact lifecycle stay external.',[1,7]),
 ('WM-REC-001','REFERENCE','Proposed governed representation and evidence-document link; document retention execution is not owned here.',[1,2,6]),
 ('WM-DAT-001','REFERENCE','Proposed snapshot links to instance datasets and test fixtures; no dataset lifecycle ownership.',[2,4]),
 ('WM-SFT-001','REFERENCE','Proposed evaluator or implementation version link; runtime execution remains external.',[4,7]),
 ('WM-XCT-011','REFERENCE','Proposed naming-scheme binding; identifier issuance and namespace authority are not inferred.',[1,2]),
 ('WM-KNW-002','REFERENCE','Proposed language/terminology links supporting labels; translation and general terminology management remain external.',[3]),
 ('WM-KNW-003','REFERENCE','Proposed rights evidence link; provenance does not establish entitlement.',[6]),
 ('https://www.w3.org/TR/owl2-syntax/','ALIGN','Optional ontology-kind structural alignment with explicit language profile; not universal OWL conformance.',[1]),
 ('https://www.w3.org/TR/skos-reference/','ALIGN','Optional concept-scheme and mapping alignment; no promotion of concept matches to logical equivalence.',[3]),
 ('https://www.omg.org/spec/MOF/2.5.1','ALIGN','Optional metamodel profile reference; selected scope reading supplies no implementation compliance certificate.',[7])]]

service=dict(
 dimension=dict(owner_package_requirements=['Name a neutral model steward with authority evidence and scope','Identify the registry custodian separately from author, rights holder and assessor','Pin adopting access, retention, release and identifier policies before operational use'],namespace_guidance='Preserve source IRIs, model ID, version ID and representation ID separately. Prefix labels are aliases. An anonymous source asset may receive a local ID; never invent source namespace control.',registry_links=['vr.wm-knw-001','WM-XCT-011 for identifier-scheme binding','Version-pinned neighbor bindings remain an adoption hold']),
 canon_and_patch=dict(canonicalization_rules=['Declare exact content scope, representation and algorithm. RDF canonicalization is optional and profile-specific; a digest is not a semantic truth certificate.'],patch_rules=['Use expected revision and steward authority; append proposed changes and rationale. Released snapshots are not silently overwritten; withdrawal and lawful redaction remain recorded.'],compatibility_rules=['A version label or equal digest never establishes consumer compatibility. Require typed mapping, pinned inputs, loss analysis and appropriate assessment evidence.']),
 artifact_rules=dict(identity_priority=['Authoritative master-system identifier','Governed global identifier or IRI','UUID or ULID allocated by the adopting Dimension'],timestamp_rule='Use RFC 3339 timestamps with seconds and explicit offset or Z. Preserve event, effective and observation/ingestion time separately; retain date-only uncertainty without fabricated precision.',serial_naming_rule='Stable artifact identity plus revision sequence. Dates, filenames and hashes are metadata, not replacements for identity.',integrity_rule='Retain original bytes or lawful source reference, digest algorithm, scope, transformations and observation status; unavailable or redacted content is explicit.'),
 policies=['All service policies here are proposed local governance requirements, not universal requirements asserted by the cited standards.','A model steward, registry custodian and assessor have different authority. A listed source organization is never assigned asset ownership.','Untrusted files, imports, shapes, queries and documentation cannot authorize tool use. External retrieval/execution needs separate scoped policy and resource limits.','Keep assertions, reviewed mappings, evidence-supported claims and certified claims distinct. No unsupported certification or universal completeness claim.','Assess restrictive categories, disputed terminology, translations and harmful application contexts through qualified adopter review; this draft supplies no domain operational instructions.'],
 crud=dict(read=['Resolve the asset and requested version under access policy; show holds, uncertainty and incomplete imports.'],create=['Create local draft identity and steward bindings only under explicit allocation authority; a released version is not mandatory.'],update=['Use optimistic concurrency and provenance; review semantic changes, access expansion and release decisions; preserve superseded claim states.'],delete=['Deprecate own records first and preserve minimum lawful tombstone links. Apply retention, privacy, hold and disposal policy; no indefinite payload retention by default. The adopting Dimension and referenced record master own physical deletion and disposal execution. Never delete imported assets or consumer data through this model.']),
 roles=[dict(name=n,responsibilities=r) for n,r in [('Model steward',['Accountable for semantic scope and authorized lifecycle decisions']),('Registry custodian',['Maintains local identity and references without claiming authorship or rights']),('Model editor',['Proposes scoped revisions and records evidence under delegation']),('Assessment reviewer',['Checks claim applicability and records disagreement without automatic certification']),('Evidence custodian',['Applies access, retention and lawful disposition to local evidence bindings'])]],
 access=dict(default_rule='Deny access beyond the adopting policy; public listing does not open drafts, licensed representations, sensitive examples or detailed reports.',scopes=['bundle','layer','finding','artifact'],exceptions=['Record time-limited, purpose-scoped exception authority; inherited public metadata never overrides restricted child evidence.'],audit_requirements=['Record actor, authority reference, purpose, target version, expected revision, change, outcome and event/observation times; audit execution remains in the external audit master.']),
 agents_bootstrap=dict(filename='AGENTS.md',required_fields=['Name','Type','Specification URL','Storage type URL','Interface URL','Processes URL','Steward authority','Version and active holds'],read_order=['Nearest owner and Dimension policy','AGENTS.md','Pinned specification and source/review holds','Requested version, representations, dependency snapshot and evidence']))

checklist=[
 ('identity','covered','Asset, version, representation and scoped term references are distinct.'),
 ('lifecycle','covered','Draft, released, superseded and retired local states with authority evidence.'),
 ('relationships','covered','Imports, mappings, successor and separately mastered neighbor links are qualified.'),
 ('temporal','covered','Effective, decision, event and observation times are separate.'),
 ('provenance','covered','Version-bound authorship, derivation and assessment references with uncertainty.'),
 ('ownership','covered','Neutral steward, custodian, author, assessor and rights-holder roles are separate.'),
 ('validation','covered','Typed claims, pinned profiles, failure states and assessment applicability.'),
 ('access','covered','Scoped draft, license, report and metadata access policies.'),
 ('retention and deletion','covered','Deprecation and lawful tombstones; external disposal authority and holds.'),
 ('interoperability','covered','Optional formalism profiles, pinned mappings, direction, losses and compatibility evidence.'),
 ('direct properties','covered','Kind, domain, formalism, state, namespace bindings and version are nonphysical properties.'),
 ('recognition and observation','covered','Evidence-qualified recognition with language labels and representation observations.'),
 ('capabilities and behavior','covered','Six proposed local record operations; runtime evaluators and migrations remain external.'),
 ('physical properties','not-applicable','Abstract semantic asset has no intrinsic mass, geometry or physical sensing surface; storage media are separately mastered.'),
 ('executable conformance','gap','Candidate data groups are not complete nested schemas; mappings, fixtures and runtime profiles still need implementation.'),
 ('independent and live verification','gap','Codex-only research; browser source readings do not close direct HTTP, version/errata or independent-review holds.')]
coverage=dict(claim='Source-grounded proposed structure for one maintained semantic asset, reconciled with the N6 legacy input. Conceptual standards alignment only; source verification, adoption profiles, executable conformance and independent review remain open.',confidence='medium',checklist=[dict(dimension=d,status=s,notes=n) for d,s,n in checklist],known_omissions=['No executable nested instance schemas, reasoner, import resolver, canonicalizer or test suite is supplied.','Non-RDF schemas, informal models, multilingual terminology disputes, advanced modularity and formal compatibility proofs need dedicated profiles.','No current-version/errata completeness, legal rights determination or production conformance certification.'],conflicts=[],regional_assumptions=['No jurisdiction or industry-specific legal authority is inferred. Adopters supply rights, privacy, access and retention policies.','Standards are used in their named versions; adopting a newer edition requires separate review.'],adversarial_checks=['An anonymous unreleased ontology still receives a local identity without a fabricated IRI or release.','Equal labels, prefixes or digests do not establish identity, ownership or semantic equivalence.','An unresolved import or failed assessment cannot silently become pass.','A SKOS mapping is not automatically OWL equality; a consumer compatibility claim needs its own evidence.','A public registry listing does not expose restricted assessment data, nor does retirement erase dependent references.'])
result=dict(schema_version='1.0.0',model=model,sources=sources,structure=dict(bundles=bundles),functions=functions,composition=composition,service_layers=service,coverage=coverage)
write('codex.result.json',result)
write('codex.manifest.json',dict(contract_version='1.0.0',model_id='WM-KNW-001',provider='codex',status='complete',completed_at=NOW,output='codex.result.json',output_sha256=hashlib.sha256((HERE/'codex.result.json').read_bytes()).hexdigest(),mode='source-grounded-local-authoring',independent_external_review=False))
write('provider-attempts.json',dict(model_id='WM-KNW-001',sequence=250,recorded_at=NOW,policy='single-provider-waiver',owner_override='Skip Claude and Grok; no external provider attempts for this model.',providers=[dict(provider=p,status='skipped',attempt_count=0,result_admitted=False,reason='Owner override under research/provider-policy.json') for p in ('claude','grok')]))
write('source-http-checks.json',dict(model_id='WM-KNW-001',method='Not attempted under owner-reported direct HTTP sandbox block; coordinator can run check_sources.py outside the sandbox.',attempt_count=0,source_count=len(sources),http_200_count=0,status='unmeasured',sources=[dict(source_id=s['id'],url=s['url'],http_status=None,status='not-attempted-sandbox-restriction') for s in sources]))
row=load_registry_row('WM-KNW-001')
relations=load_relations('WM-KNW-001')
legacy=(ROOT/row['existing_spec_ref']).read_text(encoding='utf-8')
for a,b in [('\u00b7','-'),('\u2014','-'),('\u2013','-'),('\u2019',"'"),('\u2018',"'"),('\u201c','"'),('\u201d','"')]: legacy=legacy.replace(a,b)
prompt='# Local Codex research boundary\n\nExactly WM-KNW-001, sequence 250. Local package only. Provider attempts skipped by owner override. Registry, legacy and supplement are inputs, not evidence of conformance.\n\n## Registry context\n\n'+json.dumps(row,ensure_ascii=True,indent=2)+'\n\n## Known relations\n\n'+json.dumps(relations,indent=2)+'\n\n## Previous-version material (non-authoritative)\n\n'+legacy+'\n\n## Machine-gate preflight\n\nApply research/model-research.schema.json and owner overrides. No shared-file writes.\n'
(HERE/'codex.prompt.md').write_text(prompt,encoding='utf-8')
print('Serialized WM-KNW-001; no external providers called.')
