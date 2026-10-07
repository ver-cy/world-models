"""Serialize the locally researched Simulation dossier; no external calls."""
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
for i, (title, org, url, version, typ, relevance) in enumerate([
    ('Functional Mock-up Interface Specification', 'Modelica Association', 'https://fmi-standard.org/docs/3.0.2/', '3.0.2, 2024-11-27', 'standard', 'Sections 1.2, 2.2-2.5, 4 and 5: interfaces, variables, units, execution status and coupling. Selected sections reviewed; not a universal simulation schema or credibility certificate.'),
    ('Simulation Experiment Description Markup Language: Level 1 Version 4', 'SED-ML Editorial Board', 'https://sed-ml.org/documents/sed-ml-L1V4.pdf', 'Level 1 Version 4, 2021-09-28', 'standard', 'Sections 2.2.5-2.2.11: model references, simulation algorithms, tasks, repeated tasks, data generators and outputs. Chosen version is a scoped alignment, not a claim of latest release.'),
    ('NASA-STD-7009B: Standard for Models and Simulations', 'National Aeronautics and Space Administration', 'https://standards.nasa.gov/sites/default/files/standards/NASA/B/1/NASA-STD-7009B-Final-3-5-2024.pdf', 'Revision B, 2024-03-05', 'standard', 'Sections 4.1-4.3: intended use, criticality, capability and use assessments, uncertainty, failure reporting and decision communication. Its agency requirements are not universal obligations.'),
    ('A Summary of Industrial Verification, Validation, and Uncertainty Quantification Procedures in Computational Fluid Dynamics', 'National Institute of Standards and Technology', 'https://nvlpubs.nist.gov/nistpubs/ir/2020/NIST.IR.8298.pdf', 'NIST IR 8298, 2020', 'public-authority', 'Sections 3-5 distinguish verification, validation, numerical/input/experimental uncertainty and limits of validation. CFD examples do not establish applicability to every simulation method.'),
    ('PROV-O: The PROV Ontology', 'World Wide Web Consortium', 'https://www.w3.org/TR/prov-o/', 'W3C Recommendation, 2013-04-30', 'ontology', 'Sections 3.1-3.3 distinguish activity, used and generated entities, agent responsibility, derivation and qualified provenance. Attribution does not establish accuracy, ownership rights or permission.'),
    ('RFC 3339: Date and Time on the Internet: Timestamps', 'Internet Engineering Task Force', 'https://www.rfc-editor.org/rfc/rfc3339', 'RFC 3339, July 2002', 'standard', 'Section 5.6 supports timestamp syntax. Wall-clock event and ingestion timestamps use this profile; simulated time, iteration indices and durations do not become calendar timestamps.'),
], 1):
    sources.append(dict(id=f'SRC-{i:03d}',title=title,organization=org,url=url,version_or_date=version,source_type=typ,primary_source=True,authority_tier=1 if typ!='public-authority' else 2,accessed_at=NOW,relevance=relevance))

model = dict(registry_id='vr.wm-vrt-003', model_id='WM-VRT-003', name='Simulation', entry_kind='event',
    purpose='Describe a computational execution that imitates a real or hypothetical system under stated conditions, with traceable setup, results and limits of use.',
    scope_statement='One identified simulation execution occurrence and its evidence dossier, including planned, interrupted or failed attempts. The local event kind represents a bounded activity, not an instantaneous event. Repeated runs and ensemble members have separate occurrence identities. A simulation can compute a steady state without an evolving simulated time axis.',
    in_scope=['Run identity, intended use, model and scenario bindings, input snapshot and configuration.', 'Recorded execution state, environment, coupling, restart lineage and simulated coordinate semantics.', 'Output lineage, repeatability evidence, verification and validation references, uncertainty and scoped review.', 'Run-specific access, retention, custody and controlled release metadata.'],
    out_of_scope=['Development or lifecycle of the mathematical model, reusable scenario, dataset, asset or digital twin.', 'Solver implementation, scheduler orchestration, real-world actuation, autonomous certification or substantive decision authority.', 'A universal physics, training, social or regulatory profile; operational details of dangerous applications.'],
    boundary_notes=[
        dict(neighbor='WM-KNW-019 Mathematical / Computational Model',distinction='A model version is used by the occurrence; its equations, development lifecycle and reusable validation baseline remain externally mastered.',source_refs=refs(1,2,5)),
        dict(neighbor='WM-VRT-012 Simulation Scenario',distinction='Reference a reusable scenario when one exists and preserve the actual applied conditions. A separately registered scenario is optional; a run need not execute exactly one scenario.',source_refs=refs(2)),
        dict(neighbor='WM-VRT-001 Digital Twin',distinction='A run may be invoked by or use data from a twin. This record does not own asset synchronization. Lack of synchronization is not a defining prohibition on simulations.',source_refs=refs(1,5)),
        dict(neighbor='Experiment, ensemble and dataset masters',distinction='An experiment can group many occurrences; outputs and observation datasets retain separate identities and origin labels. This dossier references them without adopting their lifecycles.',source_refs=refs(2,5)),
    ])

# Each row is an original candidate context design grounded in the cited concepts.
# The hierarchy, local operations and governance rules are proposals, not quoted requirements.
rows = [
('identity','Run identity and purpose','occurrence','Occurrence identity','Execution identity and lineage',
 'Distinguish this occurrence from its model, queued request, retry and ensemble membership. Cancellation before execution does not prove a computation occurred.', [2,5],
 [('identity','Which authoritative run identifier and master system distinguish this occurrence?','run_identity','identifier'),
  ('classification','Which computational mode and intended system are represented by this run?','run_classification','object'),
  ('relationship','Which request, experiment, retry or ensemble member links explain its place among related runs?','occurrence_links','collection'),
  ('ownership','Which accountable steward, operator and reviewer are recorded for this occurrence?','responsibility_assignments','collection')], 'Run identity record'),
('identity','Run identity and purpose','use','Intended use','Decision context and acceptance basis',
 'Attach a bounded purpose and acceptance basis to the run. Precision and a completed job do not establish fitness for a consequential use.',[3,4],
 [('definition','What question or decision is this run intended to inform?','intended_use','text'),
  ('constraint','What domain, assumptions and excluded uses limit this result?','use_limits','object'),
  ('authority','Who sets the acceptance criteria and who may approve the stated use?','acceptance_authority','reference'),
  ('requirement','What evidence and consequence assessment are required before relying on this run?','evidence_requirements','collection')], 'Intended-use and acceptance record'),
('setup','Model and input setup','model','Model binding','Executable model and environment snapshot',
 'Identify the actual model version, implementation and environment used. A nominal model name or portable interface is insufficient to establish repeatability.',[1,2,5],
 [('provenance','Which model revision, executable digest and configuration snapshot were actually used?','model_snapshot','object'),
  ('composition','Which component models and external dependencies make up the executed configuration?','component_bindings','collection'),
  ('interoperability','Which interface version and supported capabilities were checked for each component?','capability_bindings','collection'),
  ('security','Which environment restrictions and reviewed dependencies bounded execution of imported code?','execution_policy','reference')], 'Model and environment manifest'),
('setup','Model and input setup','inputs','Applied conditions','Input pedigree and scenario realization',
 'Record applied values and transformations separately from a reusable scenario. Distinguish measured, estimated and synthetic origins and preserve unknown or withheld inputs.',[2,3,5],
 [('composition','Which scenario references, parameters and initial or boundary conditions were applied?','applied_conditions','object'),
  ('provenance','What input dataset versions, acquisition times and transformations produced the run inputs?','input_lineage','collection'),
  ('measurement','What units, scales, coordinate frames and admissible ranges govern the inputs?','input_semantics','collection'),
  ('exception','Which missing, substituted, stale or restricted inputs affect interpretation?','input_exceptions','collection')], 'Applied input manifest'),
('execution','Execution and control record','configuration','Numerical configuration','Algorithm, time and randomness',
 'Preserve algorithm and stochastic settings as applied, distinguishing simulation coordinates from elapsed wall-clock time. A steady-state task may have no simulated time axis.',[1,2,4,6],
 [('process','Which algorithm, solver tolerances, discretization and stopping rules were applied?','numerical_configuration','object'),
  ('temporal','How are simulated time, output sampling, event order and wall-clock timestamps distinguished?','time_semantics','object'),
  ('quality','Which random generator, stream assignment and seeds or unavailable randomness sources are recorded?','randomness_configuration','object'),
  ('constraint','What resource limits, precision and parallelism settings could change the computed result?','execution_limits','object')], 'Execution configuration record'),
('execution','Execution and control record','state','Run lifecycle','Status, coupling and restart evidence',
 'Record what the runtime reported, including partial progress and failures. Preserve coupling order, checkpoints and continuation lineage where relevant without implementing the runtime.',[1,3,5,6],
 [('state','What is the last evidenced run state and is execution confirmed or merely requested?','run_state','code'),
  ('event','What start, completion, failure or cancellation events were reported and when were they observed?','execution_events','collection'),
  ('interoperability','Which coupling topology, synchronization and exchange rules were actually in force?','coupling_record','object'),
  ('lifecycle','What checkpoint, restart or reset decision connects this segment to earlier execution?','continuation_lineage','object')], 'Execution event and continuation record'),
('results','Results and provenance','outputs','Output semantics','Results, observations and post-processing',
 'Keep computed values distinct from empirical observations. Preserve raw-to-derived lineage and output selection so a visualization cannot silently replace its underlying evidence.',[2,5],
 [('identity','Which stable output identifiers bind each result to this occurrence and model revision?','output_bindings','collection'),
  ('measurement','What variable meanings, units, coordinates and simulated positions qualify the reported values?','output_semantics','collection'),
  ('provenance','Which post-processing equations, filters and software versions transformed the raw output?','derivation_chain','collection'),
  ('quality','Which output regions are incomplete, invalid, non-finite or unavailable?','output_quality','collection')], 'Result and derivation manifest'),
('results','Results and provenance','repeatability','Repeatability evidence','Reruns and ensemble comparison',
 'A recorded seed is evidence to inspect, not a promise of bitwise equality. Related executions preserve their own identities and disclose comparison criteria and selection rules.',[2,4,5],
 [('validation','Which rerun comparison was performed under what equality or tolerance criterion?','rerun_assessment','object'),
  ('relationship','Which member identifiers and inclusion rules define the compared ensemble?','ensemble_selection','object'),
  ('exception','Which failed or excluded members remain accounted for and why were they excluded?','member_exclusions','collection'),
  ('quality','What environment changes or uncontrolled effects limit repeatability?','repeatability_limits','collection')], 'Repeatability and ensemble comparison report'),
('credibility','Credibility and interpretation','verification','Verification and validation','Evidence applicability to this run',
 'Separate evidence about implementation and numerical solution from comparison with a reference system. Transfer a model-level assessment only with an explicit argument for this run and use.',[3,4],
 [('validation','What code or solution verification evidence applies to this configuration?','verification_evidence','collection'),
  ('evidence','Which reference observations or benchmarks support validation and what independence do they have from calibration?','validation_references','collection'),
  ('quality','What metrics, tolerances and discrepancies were assessed within which validation domain?','validation_assessment','object'),
  ('decision','What unresolved mismatch or extrapolation prevents the proposed use from being accepted?','applicability_decision','object')], 'Run credibility assessment'),
('credibility','Credibility and interpretation','uncertainty','Uncertainty and sensitivity','Uncertainty characterization and limits',
 'Attach uncertainty meaning, basis and omissions to outputs. A safety factor, input spread or sensitivity ranking is not automatically a probability statement about total result error.',[3,4],
 [('measurement','Which output uncertainties are quantified or explicitly unquantified and with what interpretation?','uncertainty_statements','collection'),
  ('process','Which propagation or estimation method and dependence assumptions produced those statements?','uncertainty_method','object'),
  ('quality','Which input variations materially affect the outputs within the explored range?','sensitivity_assessment','object'),
  ('exception','Which model discrepancies, numerical effects or omitted processes remain outside the uncertainty account?','uncertainty_omissions','collection')], 'Uncertainty and sensitivity report'),
('governance','Review and record governance','release','Use review and release','Review disposition and controlled communication',
 'Record reviewer conclusions, dissent and disclosed limitations for a specified audience and use. This is a local evidence record, not a safety certificate or an authorization to act.',[3,5],
 [('authority','Which qualified reviewer assessed the result for which use and under which authority?','review_binding','object'),
  ('decision','What acceptance, rejection, conditional acceptance or unresolved disposition is recorded?','review_disposition','object'),
  ('access','Which audience may receive which result view under the applicable disclosure policy?','release_scope','object'),
  ('evidence','Which defects, waivers, uncertainty statements and dissent accompany the released view?','release_disclosures','collection')], 'Review and release dossier'),
('governance','Review and record governance','custody','Custody and retirement','Record continuity and lawful disposition',
 'Preserve traceable corrections and access decisions while allowing policy-governed payload disposal. Provenance attribution alone neither licenses data nor proves authority.',[3,5,6],
 [('privacy','Which input or output content has privacy, license or sensitive-use restrictions?','handling_constraints','collection'),
  ('retention','Which retention schedule, hold and disposition authority apply to each retained artifact?','retention_bindings','collection'),
  ('lifecycle','How are corrected or withdrawn conclusions linked to the prior disclosed versions?','revision_and_withdrawal','collection'),
  ('access','What minimum tombstone and access evidence may remain after authorized payload disposal?','disposition_record','object')], 'Custody and disposition record'),
]
bundles = {}
for bkey,bname,lkey,lname,fname,description,source_numbers,questions,artifact in rows:
    r=refs(*source_numbers)
    b=bundles.setdefault(bkey,dict(id='sim-b-'+bkey,name=bname,description='Run-specific context for '+bname.lower()+'.',rationale='Keep this concern separately reviewable while referencing externally mastered definitions and evidence.',source_refs=[],layers=[]))
    b['source_refs']=sorted(set(b['source_refs']+r))
    fid='sim-f-'+lkey
    qq=[]; dd=[]
    for n,(kind,text,field,vkind) in enumerate(questions,1):
        qq.append(dict(id=f'{fid}-q{n:02d}',text=text,kind=kind,answer_data=[field,'evidence_reference','assessment_state: supplied, unknown, withheld or not-applicable with rationale']))
        dd.append(dict(id=f'{fid}-d{n:02d}',name=field,description='Candidate answer for: '+text+' Preserve evidence, author and assessment state; detailed instance constraints require an adopting profile.',value_kind=vkind,cardinality='0..n' if vkind=='collection' else '0..1',required=False,source_refs=r))
    finding=dict(id=fid,name=fname,description=description,source_refs=r,questions=qq,data_elements=dd,artifacts=[dict(id=fid+'-artifact',name=artifact,description='Versioned evidence for '+fname.lower()+', with unresolved assertions and access restrictions retained.',media_or_form=['Structured record','Human-readable report'],serial=True,identity_strategy='Use the authoritative master-system artifact identifier plus revision; otherwise governed IRI, then Dimension-assigned UUID or ULID. Link run identity and record digest separately. Dates and file names are not identity.',source_refs=r)],inline_only_rationale=None)
    b['layers'].append(dict(id='sim-l-'+lkey,name=lname,description=description,source_refs=r,findings=[finding]))

functions=[]
for key,name,description,inputs,output,effect,nums in [
 ('register','Register a run dossier','Record the proposed occurrence and its explicit evidence state.', ['Master run identity or authorized new identifier','Purpose and responsibility assignments'], 'Run dossier or identity-conflict refusal','Creates a local record; never claims a requested run actually started.',[2,5]),
 ('bind','Bind a configuration snapshot','Link versioned model, input, numerical and environment records.', ['Run revision','Resolved model and input references','Applied configuration'], 'Snapshot binding or unresolved-reference report','Records a frozen binding; changes after execution create a new revision or related occurrence, never rewrite applied facts.',[1,2,5]),
 ('ingest','Record execution evidence','Accept authorized runtime evidence with origin and observation times.', ['Run revision','Runtime event or checkpoint reference','Authenticated source context'], 'Event receipt, conflict marker or rejection','Appends local state evidence without launching code, controlling a scheduler or actuating an external system.',[1,5,6]),
 ('link-results','Link results and derivations','Bind outputs and transformations to the generating occurrence.', ['Run revision','Output identities and integrity metadata','Derivation and quality flags'], 'Result manifest or lineage-gap report','Links results locally without converting simulated values into empirical observations.',[2,5]),
 ('assess','Record a scoped credibility assessment','Capture qualified review and uncertainty evidence for the declared use.', ['Use and acceptance criteria','Verification and validation references','Uncertainty and sensitivity statements','Reviewer authority'], 'Assessment with unresolved issues or insufficient-evidence result','Records a review disposition; does not certify a system or make the downstream decision.',[3,4]),
 ('prepare-view','Prepare a governed result view','Produce a local release candidate carrying limitations and authorized artifact references.', ['Audience and disclosure policy','Current review disposition','Retention and licensing constraints'], 'Local review package or denied-view result','Produces a review candidate only; external transmission and payload disposal are separate authorized actions.',[3,5]),
]:
    functions.append(dict(id='sim-fn-'+key,name=name,description='Proposed, unimplemented local operation. '+description,inputs=inputs,outputs=[output],preconditions=['Authorized role and purpose under the adopting Dimension policy','Expected record revision matches and inputs have explicit evidence states','Applicable restrictions and unresolved references are checked; refusal leaves the record unchanged'],effects=[effect,'Record actor, reason, prior revision and evidence references in the local change history.'],source_refs=refs(*nums)))

composition=[
 dict(target='WM-KNW-019',relation='REFERENCE',purpose='Candidate binding to the mathematical/computational model master; pin exact version in an operational profile. A model is semantically necessary but this particular registry binding is not yet required.',required=False,source_refs=refs(1,2)),
 dict(target='WM-VRT-012',relation='REFERENCE',purpose='Optional reusable scenario definition; keep the actual applied condition snapshot here and scenario lifecycle outside.',required=False,source_refs=refs(2)),
 dict(target='WM-VRT-001',relation='REFERENCE',purpose='Optional requesting or contextual twin; no asset synchronization ownership or required live connection is inferred.',required=False,source_refs=refs(1,5)),
 dict(target='FMI 3.0.2',relation='ALIGN',purpose='Optional component-interface alignment subject to supported capabilities and tested mappings, not universal conformance.',required=False,source_refs=refs(1)),
 dict(target='SED-ML Level 1 Version 4',relation='ALIGN',purpose='Optional experiment-description projection; it describes setup and tasks rather than proving actual execution.',required=False,source_refs=refs(2)),
 dict(target='PROV-O',relation='ALIGN',purpose='Map an actual run to Activity and its snapshots/results to Entities; local event taxonomy is not an OWL equivalence assertion.',required=False,source_refs=refs(5)),
]
service=dict(
 dimension=dict(owner_package_requirements=['Name an accountable simulation steward and authoritative run-record master using role descriptions rather than commercial owners.','Declare intended-use profile, delegated review authority, risk classification and prohibited uses.','Pin namespace, specification revision, data rights, access and retention policies, and operational storage/interface/process bindings.'],namespace_guidance='Use a governed run namespace. Separate occurrence ID, model revision, scenario ID and result-artifact revision. Never use dates as sole identifiers.',registry_links=['vr.wm-vrt-003','WM-KNW-019 candidate reference','WM-VRT-012 candidate reference','WM-VRT-001 optional context']),
 canon_and_patch=dict(canonicalization_rules=['Preserve master identifiers and source values; normalize units only with explicit reversible conversions and original units.','Keep simulated coordinate time, iteration and wall-clock time distinct; unknown, withheld, zero and not-applicable are different states.'],patch_rules=['Require actor, reason, evidence and expected revision. Preserve the prior applied configuration and append correction links.','A new independent execution receives a new run identity; continuations preserve segment and checkpoint lineage according to a declared profile.'],compatibility_rules=['Version changes to solver settings, output semantics, review criteria or state mappings; do not silently reinterpret historical results.','Lossy format projections and unsupported FMI or SED-ML features must be reported and may prevent execution under an operational binding.']),
 artifact_rules=dict(identity_priority=['Authoritative master-system identifier with artifact revision','Governed global identifier or IRI','Dimension-assigned UUID or ULID'],timestamp_rule='Use RFC 3339 timestamps with seconds and an explicit offset or Z for wall-clock events. Record observation and ingestion time separately. Simulation coordinates and durations use their declared units and origin, not invented calendar dates.',serial_naming_rule='Use stable artifact identity plus revision and optional descriptive labels; timestamps are metadata, not identity.',integrity_rule='Record digest algorithm and digest per immutable payload revision, media type and producer. A matching digest establishes byte integrity, not truth, reproducibility, license or permission.'),
 policies=['All service rules and operations are local design proposals informed by evidence; no external standard mandates this complete hierarchy.','Simulated output must remain labelled as simulated in every derived view. Do not suppress failed or contrary runs to manufacture support.','Imported executables require a separately approved runtime and resource/security policy; this specification grants no execution or external-action authority.','Dangerous applications remain at policy level. Consequential use requires qualified review within the stated domain.','Retention and restricted-access policies apply to both raw inputs and derived outputs; public provenance must not expose protected payloads.'],
 crud=dict(read=['Apply purpose and recipient scope to bundle, layer, finding and artifact views. Surface uncertainty, withdrawal and source/review holds.'],create=['Register authorized run identity with purpose, steward, evidence state and proposed configuration; incomplete requests do not imply execution.'],update=['Use revision checks and append evidence corrections. Preserve lineage and invalidate affected review conclusions when configuration or outputs change.'],delete=['Retire local records under the adopting Dimension retention and deletion policy; inspect holds and downstream references first.','Authorized storage custodians execute payload deletion in their own masters. Retain only a permitted minimal tombstone and disposition evidence; do not promise indefinite retention of protected content.']),
 roles=[dict(name=n,responsibilities=r) for n,r in [('Simulation steward',['Maintains run identity, purpose, namespace and custody assignments.']),('Simulation operator',['Records actual setup and runtime evidence without asserting unearned validation.']),('Credibility reviewer',['Assesses bounded use, discrepancies and uncertainty under delegated authority.']),('Data custodian',['Enforces access, license, retention and approved payload disposition.']),('Result consumer',['Preserves origin labels and use limits when interpreting or deriving results.'])]],
 access=dict(default_rule='Deny access until the adopting owner policy grants purpose-specific role and scope; disclosure of metadata does not grant payload access.',scopes=['bundle','layer','finding','artifact'],exceptions=['Explicitly authorized, time-limited exceptional access must name its purpose, approver and affected artifacts; record refusal when authority is missing.'],audit_requirements=['Record actor, authority, time, artifact revision and purpose for changes and releases.','Record denied access and disclosure exceptions without duplicating protected content into audit metadata.']),
 agents_bootstrap=dict(filename='AGENTS.md',required_fields=['Name','Type','Specification URL','Storage type URL','Interface URL','Processes URL'],read_order=['AGENTS.md','spec.yaml including holds and scope','Nearest owner and Dimension policies','Pinned model, scenario and data bindings','Run evidence and access view'])
)
checks=[('identity','covered','Run, request, segment and artifact identities are separated.'),('lifecycle','covered','Requested, running, failed, cancelled, completed and withdrawn evidence is qualified by actual runtime reports.'),('relationships','covered','Model, scenario, twin, ensemble and dataset references preserve separate masters.'),('temporal','covered','Simulated coordinates, iteration, wall-clock event and ingestion times remain distinct.'),('provenance','covered','Input, runtime and output derivations retain source and revision context.'),('ownership','covered','Steward, operator, reviewer and custodian are roles; attribution is not a rights claim.'),('validation','covered','Verification, reference comparison and intended-use acceptance are separate questions.'),('access','covered','Recipient-specific views and artifact restrictions apply.'),('retention and deletion','covered','Policy-bound retirement and lawful payload disposal avoid perpetual-data assumptions.'),('interoperability','gap','FMI, SED-ML and PROV-O alignments are conceptual; executable mappings and profile tests are deferred.'),('direct properties','covered','Status, solver settings, time basis, precision and resource constraints are properties of a run; physical object properties are not assigned to it.'),('recognition','covered','Identify a run from master identity and execution evidence, not merely from an executable file or a chart.'),('capabilities and actions','covered','Local proposed operations record and inspect evidence; a runtime owns actual execution.'),('context and evidence','covered','Intended use, simulated system, uncertainty and supporting evidence accompany results.'),('profile breadth','gap','Engineering and computational-experiment sources do not prove complete coverage of social, training or interactive simulation practices.')]
coverage=dict(claim='Source-grounded candidate structure for one simulation execution and its evidence dossier. Reviewable draft only under a single-provider waiver; not universally complete, executable or independently reviewed.',confidence='medium',checklist=[dict(dimension=d,status=s,notes=n) for d,s,n in checks],known_omissions=['Executable nested instance schemas, cross-field requirements, runtime adapters and conformance fixtures are not supplied.','Full profiles for discrete-event, agent-based, social, training, real-time and hardware-coupled simulations require further evidence and domain review.','HLA federation semantics and ASME conformance were supplement leads only; neither is admitted as a reviewed normative alignment.','Independent external review and direct live HTTP/version verification remain open.'],conflicts=[],regional_assumptions=['NASA and CFD materials are bounded examples; requirements do not automatically apply outside their stated scopes.','No universal jurisdictional, privacy, licensing, export-control or certification compliance is asserted; adopting profiles must establish applicable rules.'],adversarial_checks=['A completed process can yield invalid or incomplete results; completion does not equal use acceptance.','A fixed seed does not establish bitwise reproducibility across numerical environments.','A reusable scenario, a simulation occurrence and a synchronized twin have distinct masters even when linked.','Steady-state computation is included; simulated time need not be a calendar or a progressing axis.','Failed and excluded ensemble members remain visible; selection bias and missing uncertainty are disclosed.'])
result=dict(schema_version='1.0.0',model=model,sources=sources,structure=dict(bundles=list(bundles.values())),functions=functions,composition=composition,service_layers=service,coverage=coverage)
write('codex.result.json',result)
write('codex.manifest.json',dict(contract_version='1.0.0',model_id='WM-VRT-003',provider='codex',status='complete',completed_at=NOW,method='Local source-grounded research with official web documents; no external provider result admitted.',output='codex.result.json',output_sha256=hashlib.sha256((HERE/'codex.result.json').read_bytes()).hexdigest()))
write('provider-attempts.json',dict(model_id='WM-VRT-003',sequence=366,policy='single-provider-waiver',policy_path='research/provider-policy.json',recorded_at=NOW,owner_override='Skip Claude and Grok external passes. Use Codex research and a separate local no-tools audit.',providers=[dict(provider=p,status='skipped',attempt_count=0,result_admitted=False,reason='Owner override under the existing single-provider waiver.') for p in ['claude','grok']]))
row=load_registry_row('WM-VRT-003'); relations=load_relations('WM-VRT-003')
write('registry-context.json',dict(registry=row,relations=relations,legacy_material=legacy_excerpt(row)))
prompt='# Frozen local research context\n\nExactly WM-VRT-003, sequence 366. Owner overrides restrict writes to this run and its publication folder. Source-grounded Codex research, then separate no-tools self-audit.\n\n'
for tag,value in [('registry-record',json.dumps(row,indent=2)),('relationship-contract',json.dumps(relations,indent=2)),('legacy-source',legacy_excerpt(row))]:
    prompt+=f'<{tag}>\n{value}\n</{tag}>\n\n'
(HERE/'codex.prompt.md').write_text(prompt,encoding='utf-8')
checker=(ROOT/'research/runs/wm-pol-017/check_sources.py').read_text(encoding='utf-8').replace('WM-POL-017','WM-VRT-003')
(HERE/'check_sources.py').write_text(checker,encoding='utf-8')
write('source-http-checks.json',dict(model_id='WM-VRT-003',status='not-attempted-sandbox-restriction',method='Direct HTTP not attempted under the owner-reported sandbox block. Coordinator must run check_sources.py outside this sandbox.',source_count=len(sources),attempt_count=0,http_200_count=0,sources=[dict(source_id=s['id'],url=s['url'],http_status=None,status='not-attempted') for s in sources]))
print('Serialized WM-VRT-003 only: 6 bundles, 12 layers, 12 findings, 48 questions, 6 sources.')
