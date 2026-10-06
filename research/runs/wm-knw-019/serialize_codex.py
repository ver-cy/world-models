"""Serialize locally authored research; writes only this model run."""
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
MODEL = 'WM-KNW-019'

def write(name, value):
    (HERE / name).write_text(json.dumps(value, ensure_ascii=True, indent=2) + '\n', encoding='utf-8')

def refs(*numbers):
    return [f'SRC-{n:03d}' for n in numbers]

source_rows = [
('NASA-STD-7009B: Standard for Models and Simulations', 'NASA', 'https://standards.nasa.gov/sites/default/files/standards/NASA/B/1/NASA-STD-7009B-Final-3-5-2024.pdf', 'Revision B, approved 2024-03-05', 'standard', 'Sections 4.2-4.3 support assumptions, permitted uses, credibility evidence and uncertainty. Agency requirements are scoped examples, not universal mandates.'),
('MathML 3.0 Second Edition, Chapter 4: Content Markup', 'W3C', 'https://www.w3.org/TR/MathML3/chapter4.html', 'Second Edition, 2014-04-10', 'standard', 'Sections 4.1-4.2 distinguish expression meaning, variable binding and symbol dictionaries from presentation. Selected edition is not asserted latest.'),
('CellML 2.0: Normative Specification', 'CellML Project', 'https://www.cellml.org/cellml/2.0', 'CellML 2.0 normative web specification; retrieved 2026-10-06', 'standard', 'Sections 2-3 describe variables, unit definitions, components, imports and mathematical interpretation. Used as a domain-specific exchange alignment.'),
('Functional Mock-up Interface Specification', 'Modelica Association', 'https://fmi-standard.org/docs/3.0.2/', 'Version 3.0.2, 2024-11-27', 'standard', 'Sections 1.2 and 2 distinguish model exchange, co-simulation and scheduled execution and describe typed model variables. No implementation conformity inferred.'),
('Simulation Experiment Description Markup Language: Level 1 Version 5', 'SED-ML Editorial Board', 'https://sed-ml.org/documents/sed-ml-L1V5.pdf', 'Level 1 Version 5, 2024-01-03', 'standard', 'Overview and technical specification distinguish model references, modifications, simulations, tasks and reported outputs; supports external experiment binding.'),
('SBML Level 3 Version 2 specification release page', 'SBML Editorial Board', 'https://sbml.org/documents/specifications/level-3/version-2/', 'Core Release 2, 2019-03-29; release page retrieved 2026-10-06', 'first-party-doc', 'Release identification and package table support explicit core/package/version declarations only. Full normative core was not retrieved; no detailed core semantics are inferred.'),
('PROV-O: The PROV Ontology', 'W3C', 'https://www.w3.org/TR/prov-o/', 'Recommendation, 2013-04-30', 'ontology', 'Sections 3.1-3.3 and revision relations support separating conceptual entities, activities, attribution and derivation. Provenance does not certify truth.'),
('RFC 3339: Date and Time on the Internet: Timestamps', 'IETF', 'https://www.rfc-editor.org/rfc/rfc3339', 'July 2002; page notes update by RFC 9557', 'standard', 'Sections 4-5 support recording instants with offsets; simulated time coordinates and durations are different quantities.')
]
sources = [dict(id=f'SRC-{i:03d}', title=r[0], organization=r[1], url=r[2], version_or_date=r[3], source_type=r[4], primary_source=True, authority_tier=1, accessed_at=NOW, relevance=r[5]) for i,r in enumerate(source_rows,1)]

# Each tuple is an authored elicitation design, not a quotation or an assertion
# that the cited standard mandates the local hierarchy.
rows = [
('identity', 'Model identity', 'Logical model and immutable revision', [7,3],
 'Identify a formal knowledge object across revisions, copies and encodings. A name, file hash or timestamp alone does not establish model identity.', [
 ('identity','Which authoritative identifier and namespace identify this logical model?', 'model-id|master-namespace'),
 ('lifecycle','Which immutable revision is under review and which earlier revision does it supersede?', 'revision-id|predecessor-ref|revision-state'),
 ('provenance','Which derivation evidence distinguishes an alias, a copied representation and a newly forked model?', 'derivation-ref|alias-evidence|fork-rationale')]),
('intent', 'Purpose and referent', 'Question and intended use', [1,2],
 'Describe what the model represents or formalizes and the question it serves. Abstract mathematical structures need not claim an empirical referent or prediction capability.', [
 ('definition','What question and referent or abstract structure does this model address?', 'purpose|referent-ref|abstraction-description'),
 ('classification','Which mathematical families and deterministic, stochastic, static or dynamic characteristics apply?', 'family-codes|behavior-class|classification-rationale'),
 ('authority','Who may accept this revision for a specified use and what decision evidence is required?', 'acceptance-authority-ref|use-context-ref|acceptance-criteria-ref')]),
('expressions', 'Formal statements', 'Equations, rules and constraints', [2,3],
 'Keep expressions, quantified variables, definitions and constraints interpretable independently of typography. Declare incomplete formalization without presenting it as executable mathematics.', [
 ('definition','Which equations, transition rules, constraints or objectives constitute the formal statement?', 'statement-artifact-ref|formalism|statement-completeness'),
 ('constraint','Which variable scopes, domains, quantifiers and operator definitions determine the expression meaning?', 'binding-scopes|value-domains|operator-dictionary-refs'),
 ('validation','Which consistency, existence, uniqueness or feasibility claims have evidence and which remain unproved?', 'claim-ref|proof-or-analysis-ref|unresolved-claims')]),
('symbols', 'Variables and units', 'Symbol and quantity declarations', [2,3,4],
 'Distinguish inputs, outputs, state variables, parameters and constants. Unit and coordinate declarations describe represented quantities, not physical properties of the knowledge object.', [
 ('composition','Which symbols serve as inputs, outputs, state variables, parameters or constants?', 'symbol-table|symbol-role|definition-ref'),
 ('measurement','Which value types, shapes, units, scaling conventions and admissible ranges apply to each symbol?', 'value-type|shape|unit-ref|scale|admissible-range'),
 ('spatial','Which coordinate frame, orientation and transformations apply where the model represents spatial quantities?', 'frame-ref|orientation|transform-ref|spatial-applicability')]),
('assumptions', 'Abstraction conditions', 'Assumptions and exclusions', [1,2],
 'Make simplifications, omitted interactions and logical premises inspectable. Unknowns are not automatically assumptions accepted by the use authority.', [
 ('constraint','Which simplifying assumptions or formal premises are necessary for this formulation?', 'assumption-id|assumption-statement|premise-ref'),
 ('evidence','What evidence or rationale supports each assumption and what contrary evidence is recorded?', 'support-ref|counterevidence-ref|assumption-status'),
 ('exception','Which conclusions must be reconsidered if an assumption fails?', 'affected-claim-refs|failure-condition|review-action')]),
('domain', 'Applicability envelope', 'Domain and boundary conditions', [1,3,8],
 'Record conditions for interpretation and permissible use separately from the domain actually tested. Mathematical time coordinates are not wall-clock timestamps.', [
 ('constraint','Which initial, boundary, admissibility or environmental conditions delimit the stated problem?', 'initial-condition-set|boundary-condition-set|environment-ref'),
 ('temporal','Which time coordinate, origin, unit and horizon apply, or why is the model atemporal?', 'time-coordinate|time-unit|horizon|atemporal-rationale'),
 ('decision','Where does the proposed use exceed the supported domain and which scoped exception or refusal is recorded?', 'proposed-use-ref|supported-domain-ref|extrapolation-gap|exception-ref')]),
('parameters', 'Parameter sets', 'Values and parameter provenance', [1,3,7],
 'Bind an identified parameter set to the model revision. Preserve measured, fitted, assumed and derived origins and distinguish unknown values from zero.', [
 ('measurement','Which parameter values, units and ranges belong to this named parameter set?', 'parameter-set-id|model-revision-ref|parameter-values'),
 ('provenance','For each parameter, which measurement, calibration, assumption or derivation supplied its value?', 'parameter-origin|source-ref|derivation-ref'),
 ('quality','Which uncertainties, dependencies or missing values qualify the parameter set?', 'uncertainty-description|dependence-ref|missing-value-reason')]),
('calibration', 'Calibration binding', 'Fitting evidence and separation', [1,5,7],
 'Reference calibration activities and datasets without owning their execution. Data reuse and parameter identifiability are explicit evidence questions; a fitted value is not a validation result.', [
 ('process','Which external calibration activity, objective and constraints produced this parameter set?', 'calibration-run-ref|objective-ref|fit-constraints'),
 ('relationship','Which data partitions were used for fitting and which were reserved for evaluation?', 'calibration-data-ref|evaluation-data-ref|overlap-declaration'),
 ('quality','What evidence supports parameter identifiability or records multiple equivalent fits?', 'identifiability-evidence-ref|alternative-fit-refs|fit-limitations')]),
('implementation', 'Implementation binding', 'Representation and solver references', [4,5,7],
 'Bind a formal revision to optional implementations and numerical-method profiles. A model may be purely analytical; importing a runnable artifact does not authorize execution.', [
 ('relationship','Which software release or analytical method implements this formal revision?', 'implementation-ref|release-pin|method-ref|implementation-status'),
 ('constraint','Which discretization, tolerance, precision and event-handling choices qualify the implementation binding?', 'numerical-profile-ref|discretization-ref|tolerance|precision|event-policy-ref'),
 ('security','Which implementation artifacts require an external execution authority and isolation policy?', 'executable-artifact-ref|execution-policy-ref|authorization-ref')]),
('reproduction', 'Run evidence binding', 'Reproduction claim and result lineage', [5,7,8],
 'Keep experiment and simulation runs externally mastered. Local bindings identify model revision, inputs, configuration and reported reproduction evidence, including unsuccessful attempts.', [
 ('provenance','Which external run binds the exact model revision, inputs, parameter set and environment?', 'run-ref|revision-ref|input-refs|parameter-set-ref|environment-ref'),
 ('validation','What reproduction criterion and observed attempt outcome support a reproducibility claim?', 'reproduction-criterion|attempt-ref|outcome|difference-report-ref'),
 ('temporal','How are wall-clock execution and observation instants distinguished from simulated time and randomization settings?', 'execution-instants|observation-instant|simulation-time-ref|generator-version|seed-or-state-ref')]),
('verification', 'Verification evidence', 'Formal and implementation checks', [1,2,4],
 'Index scoped evidence about formal consistency, implementation fidelity and solution error. These claims do not establish empirical fitness for a new use.', [
 ('validation','Which formal, code or solution verification claim is supported for this revision and binding?', 'verification-kind|claim-scope|revision-and-binding-ref'),
 ('evidence','Which analytical comparisons, invariant checks or numerical refinement studies support that claim?', 'verification-report-ref|criterion|observed-discrepancy'),
 ('exception','Which failed, untested or numerically unstable cases restrict the verification claim?', 'failed-case-refs|untested-region|numerical-limitation')]),
('credibility', 'Use-specific credibility', 'Validation, uncertainty and sensitivity', [1,5,7],
 'Record a qualified assessment against a stated question and evidence base. Empirical validation may be inapplicable to a purely abstract model; formal claims still require their own evidence.', [
 ('validation','Which use-specific criterion and independent referent evidence support or contradict empirical validation, or explain its inapplicability?', 'context-of-use-ref|criterion|referent-evidence-ref|independence-statement|applicability-rationale'),
 ('quality','Which uncertainty and sensitivity studies delimit the robustness of the claimed conclusions?', 'uncertainty-study-ref|sensitivity-study-ref|dependence-assumptions|robustness-limits'),
 ('decision','What qualified acceptance, rejection or unresolved assessment was issued for which revision and use?', 'assessment-id|assessor-ref|revision-ref|use-ref|disposition|limitations')]),
('exchange', 'Exchange and composition', 'Pinned mappings and coupling contracts', [2,3,4,6],
 'Keep the formal model format-neutral. An encoding or coupled subsystem requires explicit profile, symbol mapping and loss declarations; compatibility and scientific adequacy are separate.', [
 ('interoperability','Which exact exchange version, profile and optional packages describe this representation?', 'format-ref|version-pin|profile-ref|package-refs'),
 ('composition','Which referenced submodels and mapped variables form the local coupling definition?', 'submodel-revision-refs|port-map|unit-conversion|coupling-assumptions'),
 ('validation','Which mapping tests or loss declarations support the claimed round-trip and coupling compatibility?', 'mapping-test-ref|loss-declaration|unsupported-feature-list')]),
('stewardship', 'Stewardship and change', 'Rights, review and retirement', [1,7,8],
 'Apply adopting-Dimension governance to the model dossier and local assertions. Semantic changes trigger review of affected uses; local retirement does not retire referenced software, data or runs.', [
 ('ownership','Which role is the steward and which rights or access restrictions govern each model artifact?', 'steward-ref|rights-ref|access-scope|restriction-reason'),
 ('lifecycle','Which semantic change, defect or supersession requires reassessment of affected use claims?', 'change-ref|affected-use-refs|defect-ref|reassessment-state'),
 ('retention','What retention, hold and disposition rules govern this dossier and its restricted evidence references?', 'retention-policy-ref|hold-ref|disposition-authority|tombstone-ref')])
]

def make_layer(row):
    key, layer_name, finding_name, nums, description, questions = row
    sr = refs(*nums)
    elements=[]
    qs=[]
    for i,(kind,text,fields) in enumerate(questions,1):
        ids=[]
        for field in fields.split('|'):
            eid=f'{key}-{field}'
            ids.append(eid)
            if not any(e['id']==eid for e in elements):
                isref=field.endswith('-ref') or field.endswith('-refs')
                elements.append(dict(id=eid,name=field.replace('-',' ').capitalize(),description=f'Candidate answer for {finding_name.lower()}: {field.replace("-"," ")}. Preserve source, status and revision scope; nested schema remains a profile task.',value_kind='reference' if isref else 'object',cardinality='0..n' if field.endswith('refs') else '0..1',required=False,source_refs=sr))
        qs.append(dict(id=f'{key}-q{i:02d}',text=text,kind=kind,answer_data=ids))
    artifact=dict(id=f'{key}-artifact',name=f'{finding_name} record',description='Versioned local dossier view or referenced evidence index; independently mastered source payloads remain external.',media_or_form=['Structured record','Human-readable review view'],serial=True,identity_strategy='Authoritative master-system ID with namespace and revision; otherwise governed IRI, then Dimension-assigned UUID. A digest checks bytes and a date records time; neither replaces logical identity.',source_refs=sr)
    finding=dict(id=f'{key}-finding',name=finding_name,description=description,source_refs=sr,questions=qs,data_elements=elements,artifacts=[artifact],inline_only_rationale=None)
    return dict(id=f'{key}-layer',name=layer_name,description=description,source_refs=sr,findings=[finding])

groups=[('identity-purpose','Identity and purpose','Identify the formal object and its intended question.'),('formal-definition','Formal definition','Express mathematical meaning and declared symbols.'),('applicability','Assumptions and domain','Expose conditions and limits of interpretation.'),('parameterization','Parameterization and calibration','Bind values and fitting evidence without running a fit.'),('realization','Implementation and reproduction','Connect external realizations and runs to a fixed formal revision.'),('assurance','Verification and credibility','Distinguish checks, evidence and use-specific acceptance.'),('exchange-governance','Exchange and stewardship','Control representations, coupling, rights and semantic change.')]
bundles=[]
for i,(key,name,desc) in enumerate(groups):
    layers=[make_layer(r) for r in rows[i*2:i*2+2]]
    sr=sorted(set(s for layer in layers for s in layer['source_refs']))
    bundles.append(dict(id=key+'-bundle',name=name,description=desc,rationale='Proposed local concern grouping derived from the cited distinctions; not a normative structure mandated by an external standard.',source_refs=sr,layers=layers))

links=[
('WM-KNW-001','ALIGN','Registry parent Model / Ontology is conceptual alignment only until a reviewed revision binding establishes specialization; generic vocabulary lifecycle is not copied.',[2,7]),
('WM-DAT-001','REFERENCE','Calibration, evaluation and output datasets retain separate masters; store only revision-pinned references and model-specific roles.',[1,5,7]),
('WM-SFT-001','REFERENCE','Software implementation products retain release, deployment and execution ownership; this dossier records the formal-revision binding.',[4,7]),
('WM-ACT-022','REFERENCE','Experiment Run owns calibration and verification execution, attempts and deviations; only model-scoped evidence references are local.',[5,7]),
('WM-VRT-003','REFERENCE','Simulation owns computational run state and results; the formal model owns its equations and declared conditions.',[4,5]),
('WM-VRT-012','REFERENCE','Simulation Scenario owns scenario-specific inputs and environmental setup; model applicability is a separate claim.',[1,5]),
('WM-AI-007','REFERENCE','Candidate binding for trained artifact registration when a hybrid model uses learned components. Training and inference lifecycles remain external; registry pin requires review.',[4,7]),
('MathML 3.0 Second Edition','ALIGN','Optional content-expression projection; presentation markup alone is insufficient to establish semantic equivalence.',[2]),
('CellML 2.0','ALIGN','Optional variables, units and component projection; unsupported formalisms require a declared gap.',[3]),
('FMI 3.0.2','ALIGN','Optional implementation exchange binding with explicit interface type; no automatic solver or execution permission.',[4]),
('SED-ML Level 1 Version 5','ALIGN','Reference simulation experiment descriptions without treating tasks as the formal model.',[5]),
('SBML Level 3 Version 2 Core Release 2','ALIGN','Candidate biological exchange profile with explicit package declarations. Detailed normative and conformance review is deferred.',[6]),
('PROV-O 2013','ALIGN','Proposed attribution and derivation mapping, not a trust or scientific validity certificate.',[7])
]
model=dict(registry_id='vr.wm-knw-019',model_id=MODEL,name='Mathematical / Computational Model',entry_kind='entity',purpose='Describe one formal model, its assumptions, parameterization and qualified evidence for use.',scope_statement='A persistent formal knowledge object with immutable revisions, optional representations and model-scoped evidence assertions. It can be abstract, empirical, analytical or computational; a run, implementation or trained artifact is separately mastered.',in_scope=['Formal equations, rules, objectives, constraints, symbols and assumptions','Parameter-set bindings, applicability limits and credibility evidence references','Model-specific submodel coupling, representation mapping and revision impact'],out_of_scope=['Software implementation, deployment, solver execution and simulation run lifecycle','Dataset stewardship, experiment execution, training and inference lifecycle','Generic ontology management and universal proof or conformance engines','Operational authorization or automated safety-critical decisions; dangerous applications remain policy-level only'],boundary_notes=[dict(neighbor=t,distinction=p,source_refs=refs(*ns)) for t,r,p,ns in links[:7]] + [dict(neighbor='Purely abstract models and hybrid learned components',distinction='Empirical validation can be inapplicable with rationale; proofs and consistency claims remain scoped. Learned and analytical components can coexist, so exclusion is by separately mastered artifact and activity, not a false mathematical dichotomy.',source_refs=refs(2,4,7))])

function_rows=[
('register-formal-revision','Register formal revision','Create a local immutable formulation revision with explicit unknowns.',['master identity','formal statements','expected predecessor'],['registered revision or rejection'],['Record local revision and derivation; do not publish or execute it.'],[2,3,7]),
('bind-parameter-set','Bind parameter set','Attach a separately identified parameter set and its origin declarations.',['model revision','parameter values and units','origin evidence'],['binding record or mismatch refusal'],['Append local binding; do not fit parameters or alter datasets.'],[1,3,7]),
('record-applicability-assessment','Record applicability assessment','Store a qualified comparison supplied by a responsible reviewer.',['use context','domain evidence','reviewer assessment'],['scoped assessment with gaps or refusal'],['Record supported, unsupported or unknown status; grant no operational authority.'],[1,7]),
('link-run-evidence','Link run evidence','Index an externally mastered run and reproduction claim.',['run reference','revision and configuration pins','evidence access scope'],['lineage binding or unresolved-reference report'],['Preserve attempt outcome and restrictions; start no run.'],[5,7]),
('record-credibility-claim','Record credibility claim','Store verification, validation or uncertainty evidence with explicit scope.',['claim kind','evidence references','criterion','reviewer and disposition'],['qualified claim or rejection'],['Append local claim, including contrary evidence; issue no scientific or regulatory certification.'],[1,7]),
('record-exchange-mapping','Record exchange mapping','Register proposed symbol, unit and submodel mappings with declared losses.',['source revision','target profile and version','mapping evidence'],['mapping record and open gaps'],['Save the mapping assertion; neither transform nor execute third-party payloads.'],[2,3,4,6]),
('supersede-model-revision','Supersede model revision','Record an authorized semantic revision and affected-use review obligations.',['old and new revision','change evidence','authority and affected bindings'],['supersession record or concurrency refusal'],['Retain permitted history and mark evidence review-needed without cascading changes to external masters.'],[1,7])
]
functions=[dict(id=k,name=n,description='Proposed local operation, unimplemented. '+d,inputs=ins,outputs=outs,preconditions=['Authorized local role and purpose','Expected revision and idempotency key','Resolvable permitted evidence or an explicit pending state'],effects=effects,source_refs=refs(*ns)) for k,n,d,ins,outs,effects,ns in function_rows]
service={
 'dimension':dict(owner_package_requirements=['Role-based accountable model steward and review authority with delegation evidence','Master identity namespace, revision policy and supported mathematical profile','Access, rights, retention and evidence-handling policy with external execution boundaries'],namespace_guidance='Use a governed namespace and opaque logical identifiers; maintain independent revision and representation IDs. Do not make a name or timestamp the sole identity.',registry_links=['vr.wm-knw-019','WM-KNW-001 is a candidate conceptual parent; all neighbor runtime bindings require pinned reviewed revisions']),
 'canon_and_patch':dict(canonicalization_rules=['Preserve expression scope, operator semantics, units, coordinate frames and uncertainty qualifiers; changing notation is not proof of equivalence.','Keep assertions, observations, predictions and unknowns distinct. A parameter override is recorded against a named set and revision.'],patch_rules=['Apply expected-revision and idempotency checks with actor, reason and source; create immutable semantic revisions and explicit supersession links.','A change in equations, assumptions, domains, parameter interpretation or coupling triggers review of affected evidence.'],compatibility_rules=['Pin exchange profiles, mappings and target revisions; reject silent losses of mathematical meaning or use limitations. Same bytes do not establish semantic equivalence.']),
 'artifact_rules':dict(identity_priority=['Authoritative master-system identifier with namespace and revision','Governed persistent IRI with verified identity scope','Dimension-assigned UUID or ULID with reconciliation state'],timestamp_rule='Record event and observation or ingestion instants separately using RFC 3339 with seconds and an explicit offset or Z. Preserve precision and unknown instants. Simulated time is a coordinate with its own unit and origin, not an RFC 3339 instant by default.',serial_naming_rule='Opaque model key, artifact type and immutable revision or sequence; never use a date alone as identity.',integrity_rule='Record digest algorithm and bytes for retained representations, source and transformation provenance. Hash equality supports integrity only, not truth, equivalence, authorization or reproducibility.'),
 'policies':['Reviewable draft under the single-provider waiver; independent external review is outstanding.','Sources inform proposed local design. Sector-specific standards and exchange profiles are alignments, not universal conformance mandates.','No model claim authorizes execution, deployment, external writes or consequential use. Obtain the applicable execution and acceptance authority separately.','Minimize sensitive data; reference restricted calibration evidence through authorized views. Preserve limitations and negative findings in every permitted export.','Do not silently tune parameters to a desired result. Dangerous use cases are represented only through policy and authorization constraints.'],
 'crud':dict(read=['Resolve authorized model revision and disclose only permitted artifact views with evidence and uncertainty qualifiers.'],create=['Require steward, master namespace, purpose and revision provenance; mark incomplete formulations and unreviewed claims explicitly.'],update=['Append supported local revisions and claims after authority and concurrency checks; request reassessment when mathematical meaning or use conditions change.'],delete=['The adopting Dimension executes retention and disposition for this model dossier, subject to rights, holds and authorized erasure. Retain a minimal non-sensitive tombstone where policy permits.','Local retirement or deletion does not delete referenced datasets, software, experiments or trained artifacts; those masters apply their own disposition policies.']),
 'roles':[dict(name=n,responsibilities=[r]) for n,r in [('Model steward','Maintains identity, revisions and evidence completeness'),('Formulation author','Records mathematics, parameters, assumptions and limitations'),('Domain reviewer','Assesses formal or empirical claims for the stated use and reports unresolved gaps'),('Use acceptance authority','Accepts or rejects a named revision for a specific consequential use under an external policy'),('Records and access custodian','Controls rights, restricted views, retention and disposition')]],
 'access':dict(default_rule='Deny mutation and restricted evidence disclosure without role, purpose and scope authorization; public metadata does not grant execution or source-data rights.',scopes=['bundle','layer','finding','artifact'],exceptions=['A time-limited exception requires approving role, purpose, scope and expiry; no blanket bypass of external evidence rights.'],audit_requirements=['Send access, export and mutation events to the adopting audit service with actor, purpose, revision, scope and result; this model does not own audit-trail execution.']),
 'agents_bootstrap':dict(filename='AGENTS.md',required_fields=['Name','Type','Specification URL','Storage type URL','Interface URL','Processes URL'],read_order=['AGENTS.md and adopting-Dimension authority/access policies','spec.yaml, research holds and selected model revision','Pinned source evidence, mathematical profile and authorized neighbor bindings'])
}
checklist=[('identity','covered','Logical object, revision and representation identities distinguished.'),('lifecycle','covered','Revision, supersession and reassessment are local; external run lifecycles excluded.'),('relationships','covered','Explicit candidate links with pinned bindings required.'),('temporal','covered','Simulation coordinates separated from record and observation instants.'),('provenance','covered','Parameter origins, derivations, evidence and run references.'),('ownership','covered','Role-based stewardship and acceptance authority; no company owners.'),('validation','covered','Formal, implementation and empirical claims separated by scope.'),('access','covered','Restricted evidence and local mutation controls.'),('retention and deletion','covered','Dimension policy governs local disposition without cascading deletes.'),('interoperability','gap','Conceptual alignments recorded; executable mappings and conformance tests absent.'),('physical properties','not-applicable','The root has no intrinsic physical mass or size; represented quantities have units and frames.'),('nonphysical properties','covered','Formalism, variable type, dimensionality, assumptions and use limits are modeled.'),('recognition and capability','covered','Recognize equations/rules plus scope and provenance; no guarantee of prediction, solvability or reproducibility.'),('hazards and failure modes','covered','Extrapolation, numerical instability, data leakage, silent tuning and false certainty are challenged.'),('specialist coverage','gap','Proof systems, agent-based models, stochastic processes and domain profiles require deeper specialist review.')]
result=dict(schema_version='1.0.0',model=model,sources=sources,structure=dict(bundles=bundles),functions=functions,composition=[dict(target=t,relation=r,purpose=p,required=False,source_refs=refs(*ns)) for t,r,p,ns in links],service_layers=service,coverage=dict(claim='Proposed source-grounded dossier for one formal mathematical or computational model, covering formulation, parameterization, realization bindings and scoped evidence. Selected standards support design distinctions; this is a noncanonical reviewable draft with source, profile and independent-review holds.',confidence='medium',checklist=[dict(dimension=d,status=s,notes=n) for d,s,n in checklist],known_omissions=['Independent external review is absent; the planned local no-tools audit cannot replace it.','Direct HTTP checks are not attempted under the owner-reported sandbox block; response statuses and body hashes are unmeasured.','Full SBML normative core, current-version status, errata, licensing and detailed conformance remain unverified.','Candidate answer elements are not executable nested instance schemas. No proof checker, numerical solver, simulator or format converter is implemented.','Adoption requires specialist mathematical, statistical, domain and use-risk profiles, including stochastic and hybrid behavior and data-dependence analysis.'],conflicts=[],regional_assumptions=['NASA practices are scoped agency examples. No jurisdictional acceptance, medical or regulatory compliance is claimed.','CellML and SBML are selected domain-specific projections, not universal mathematical representations.'],adversarial_checks=['A displayed equation or content hash is not proof of semantic equivalence.','Successful calibration or execution is not independent validation.','A purely abstract model must not invent observational validation or physical properties.','Hybrid learned components do not dissolve external training, inference or artifact ownership.','Referencing an executable payload grants no permission to run it.']))
write('codex.result.json',result)
write('codex.manifest.json',dict(contract_version='1.0.0',model_id=MODEL,provider='codex',status='complete',completed_at=NOW,output='codex.result.json',output_sha256=hashlib.sha256((HERE/'codex.result.json').read_bytes()).hexdigest(),mode='source-grounded-local-authoring',independent_external_review=False))
write('provider-attempts.json',dict(model_id=MODEL,sequence=307,date='2026-10-06',policy='single-provider-waiver',owner_instruction='Skip Claude and Grok; source-grounded Codex research then separate local no-tools self-audit.',providers=[dict(provider=p,status='skipped',attempt_count=0,result_admitted=False,reason='Owner override under research/provider-policy.json') for p in ['claude','grok']]))
for p in ['claude','grok']:
    write(p+'.manifest.json',dict(model_id=MODEL,provider=p,status='skipped',attempt_count=0,reason='Owner-authorized waiver; no external pass attempted or admitted.'))
row=load_registry_row(MODEL)
relations=load_relations(MODEL)
assert not row['legacy_alias'] and not relations
write('frozen-registry-context.json',dict(registry_record=row,relations=relations,legacy_material=legacy_excerpt(row)))
(HERE/'codex.prompt.md').write_text('# Local Codex research boundary\n\nExactly WM-KNW-019, sequence 307. Only the model run and publication folder may be written. No external provider, shared-file, git or remote action.\n\n## Registry context\n\n'+json.dumps(row,indent=2)+'\n\n## Known relations\n\n'+json.dumps(relations)+'\nRegistry parent WM-KNW-001 is reviewed separately as candidate alignment.\n\n## Previous-version material (non-authoritative)\n\n'+legacy_excerpt(row)+'\n\n## Machine-gate preflight\n\nFollow research/model-research.schema.json. Record source and independent-review limits.\n',encoding='utf-8')
checker=(ROOT/'research/runs/wm-pol-017/check_sources.py').read_text(encoding='utf-8').replace('WM-POL-017',MODEL)
(HERE/'check_sources.py').write_text(checker,encoding='utf-8')
write('source-http-checks.json',dict(model_id=MODEL,method='Not attempted: owner reports direct HTTP blocked in sandbox. Coordinator may run check_sources.py outside sandbox.',source_count=len(sources),attempted_count=0,http_200_count=0,sources=[dict(source_id=s['id'],url=s['url'],http_status=None,status='not-attempted-sandbox-restriction') for s in sources]))
print('Authored 8 sources, 7 bundles, 14 layers, 14 findings, 42 questions and 7 local functions.')
