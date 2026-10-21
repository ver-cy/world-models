"""Serialize the original, source-grounded WM-AI-013 research proposal."""
import csv
import hashlib
import json
from datetime import datetime, timezone
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
NOW = datetime.now(timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ')

def write(name, obj):
    (HERE / name).write_text(json.dumps(obj, ensure_ascii=True, indent=2) + '\n', encoding='utf-8')

def refs(*numbers):
    return [f'SRC-{n:03d}' for n in numbers]

source_rows = [
    ('One variable at a time', 'NIST', 'https://www.itl.nist.gov/div898/handbook/pri/section2/pri212.htm', 'Undated handbook section 5.2.1.2; version not pinned', 'public-authority', 'Single-factor comparisons do not identify interactions. Used to bound attribution, not prescribe an AI schema.'),
    ('Two-Sample t-Test for Equal Means', 'NIST', 'https://www.itl.nist.gov/div898/handbook/eda/section3/eda353.htm', 'Undated handbook section 1.3.5.3; version not pinned', 'public-authority', 'Defines paired observations and differences; does not justify a universal test for every metric.'),
    ('How do you select an experimental design?', 'NIST', 'https://www.itl.nist.gov/div898/handbook/pri/section3/pri33.htm', 'Undated handbook section 5.3.3; version not pinned', 'public-authority', 'Experimental objectives, factors and resources inform design selection.'),
    ('Randomized block designs', 'NIST', 'https://www.itl.nist.gov/div898/handbook/pri/section3/pri332.htm', 'Undated handbook section 5.3.3.2; version not pinned', 'public-authority', 'Nuisance factors, blocks and randomization motivate explicit control records.'),
    ('PROV-O: The PROV Ontology', 'W3C', 'https://www.w3.org/TR/prov-o/', 'W3C Recommendation 2013-04-30', 'ontology', 'Entities, activities, agents and derivations support traceable study evidence; they do not prove experimental validity.'),
    ('RO-Crate 1.2 Introduction', 'RO-Crate community', 'https://www.researchobject.org/ro-crate/specification/1.2/introduction.html', '1.2 selected profile; no latest-version claim', 'schema', 'Metadata aggregation and contextual descriptions motivate portable evidence packages. This proposal is not an implemented RO-Crate profile.'),
    ('Statistical Comparisons of Classifiers over Multiple Data Sets', 'Janez Demsar, research author', 'https://www.jmlr.org/papers/v7/demsar06a.html', 'JMLR 7, 1-30, 2006; abstract reviewed', 'scientific', 'The primary research abstract concerns comparisons across multiple datasets. It motivates a scope warning, not automatic use on per-item scores within one corpus.'),
    ('NeurIPS Paper Checklist Guidelines', 'NeurIPS research community', 'https://neurips.cc/public/guides/PaperChecklist', 'Living guidelines accessed 2026-10-21; no immutable version', 'first-party-doc', 'Research reporting guidance on reproducibility, experimental details, variability, resources and limitations. Selected sections reviewed, not a compliance certification.'),
]
sources = [dict(id=f'SRC-{i:03d}', title=t, organization=o, url=u, version_or_date=v, source_type=k, primary_source=True, authority_tier=2 if k in ('scientific','first-party-doc') else 1, accessed_at=NOW, relevance=r) for i,(t,o,u,v,k,r) in enumerate(source_rows,1)]

# Every field and question below is an original proposed local contract. Sources
# ground the design principles; they do not define this hierarchy or these IDs.
rows = [
 ('identity', 'Study identity', 'Study identity and accountable scope',
  'One persistent study record binds its purpose and accountable role across protocol revisions. A run, report or reusable experimental recipe has a different identity.', refs(3,5),
  [('identity','Which authoritative study identifier and revision distinguish this study from a rerun or replication?','Master namespace, study ID, revision ID, replication link'),
   ('ownership','Which accountable study role owns the record and which evidence custodian maintains its references?','Role identifiers, delegated scope, custody contact'),
   ('definition','What precise factor contribution is being investigated on which target population?','Hypothesis, factor, target population, intended interpretation'),
   ('classification','Is this a planned, exploratory or confirmatory study and how was that classification determined?','Study class, classification basis, decision time')],
  [('study_identity','identifier','Authoritative namespace and stable study ID, independent of timestamps.'),('accountability','object','Accountable role and evidence custodian references; no fixed company owner.'),('objective','object','Hypothesis, population, classification and classification rationale.')], 'Study charter'),
 ('protocol', 'Protocol and revision', 'Frozen comparison intent',
  'A frozen protocol revision states intended contrasts, metrics and decision rules. Amendments remain visible and post-result choices cannot be relabelled as prespecified.', refs(3,5,8),
  [('temporal','When were hypotheses and analysis rules frozen relative to the first outcome inspection?','Freeze time, first inspection time, timing uncertainty'),
   ('lifecycle','Which transitions move this study from design through execution, analysis and review to closure or withdrawal?','Current state, transition evidence, actor and reason'),
   ('event','Which protocol amendments occurred and which comparisons must be repeated or reclassified?','Amendment ID, prior revision, affected contrasts, reclassification'),
   ('authority','Who may freeze or amend the protocol and what review is required for an outcome-informed change?','Role scope, review decision, evidence reference')],
  [('protocol_ref','reference','Immutable protocol revision and content digest.'),('transition_log','collection','State transitions, amendments and affected results.'),('freeze_time','timestamp','Recorded freeze time with seconds and offset; unknown stays explicit.')], 'Protocol revision ledger'),
 ('intervention', 'Factor intervention', 'With-factor and without-factor arms',
  'Each contrast names a reference arm and an ablated arm. Removal, masking or replacement semantics are explicit; training-time changes and inference-time disabling answer different questions. Incidental changes limit attribution.', refs(1,3),
  [('composition','Which component or configuration factor is removed, masked or replaced in each arm?','Factor selector, reference value, intervention value, arm IDs'),
   ('process','Does the intervention require retraining or only alter inference and what remains fixed?','Intervention phase, training policy, invariant manifest'),
   ('validation','How is actual intervention compliance checked against intended arm configurations?','Configuration diff, verification evidence, unintended changes'),
   ('exception','What happens when removing the factor makes an arm non-executable or changes its interface?','Invalid-arm status, compatibility adaptation, exclusion rationale')],
  [('arm_manifest','collection','Arm IDs, immutable configuration references and factor settings.'),('intervention','object','Removal or substitution semantics and training versus inference phase.'),('compliance','object','Observed configuration differences, deviations and admissibility decision.')], 'Arm and intervention manifest'),
 ('controls', 'Experimental controls', 'Confounders and interaction limits',
  'The local design records nuisance variables, budget policy and blocks. A contrast at one background setting estimates only that conditional comparison; multiple removals do not automatically identify independent contributions.', refs(1,3,4),
  [('constraint','Which nuisance factors and execution budgets are controlled, blocked or left uncontrolled?','Nuisance inventory, control method, budget policy, residual limitations'),
   ('process','How are run order and repeat allocation determined within declared blocks?','Block definition, allocation rule, randomization record, exceptions'),
   ('relationship','Which other factor settings condition the contrast and which interactions are untested?','Background settings, crossed contrasts, untested interactions'),
   ('quality','Could unequal tuning or resource allowances explain the observed difference?','Tuning policy, allocated and observed resources, comparability verdict')],
  [('control_plan','object','Blocks, ordering, resource allowances and nuisance controls.'),('background_settings','collection','Other factor levels and interaction coverage.'),('deviation_register','collection','Uncontrolled changes with impact assessments.')], 'Control and deviation register'),
 ('corpus', 'Corpus binding', 'Common evaluation cases and labels',
  'Both arms reference the same frozen evaluation case set, split and label revision for a contrast. Input transformation may be the declared intervention while case identity remains stable. Membership drift and training overlap are recorded as threats.', refs(5,6,8),
  [('identity','Which dataset revision, split and ordered or keyed case membership are common to both arms?','Dataset ID, revision, split, case membership digest'),
   ('provenance','Which label revision and preprocessing lineage support each evaluation case?','Label set reference, preprocessing references, origin and revisions'),
   ('quality','What checks identify leakage, duplicate cases or exposure during tuning and training?','Overlap checks, suspected contamination, unresolved access limits'),
   ('exception','How are case omissions or label corrections handled without silently changing the paired cohort?','Missing-case manifest, correction revision, rescoring requirement')],
  [('corpus_binding','object','Case set, split, membership digest and pairing key.'),('label_binding','reference','Pinned label set or explicit no-label applicability statement.'),('cohort_deviations','collection','Omissions, duplicates, leakage evidence and corrections.')], 'Evaluation cohort manifest'),
 ('scorer', 'Scoring contract', 'One scorer definition per contrast',
  'A contrast binds one scorer version, rubric, metric direction and aggregation rule across arms. A stochastic scorer needs its own repeat policy. Changing a scorer creates a new scoring revision for both arms.', refs(2,5,8),
  [('measurement','Which metric, units, preferred direction and aggregation define the comparison score?','Metric definition, units, direction, aggregation and denominator'),
   ('identity','Which harness, scorer code or rubric revision and configuration are shared by both arms?','Harness ID, scorer revision, rubric digest, configuration'),
   ('constraint','How are scorer randomness, blinding and order effects handled?','Scorer repeat policy, blinding decision, ordering and calibration'),
   ('validation','What evidence shows both arms were scored with the pinned scoring contract?','Scoring receipt, version comparison, mismatch status')],
  [('scorer_binding','object','Scorer identity, version, configuration and optional rubric reference.'),('metric_contract','object','Metric units, direction, formula, weighting and denominator.'),('scoring_checks','collection','Scorer drift checks and stochastic evaluation policy.')], 'Scoring contract snapshot'),
 ('runs', 'Run lineage', 'Execution realization and repeats',
  'Execution remains externally mastered. The study indexes arm assignments, run attempts, environment snapshots and repetition units, preserving differences between a retry, an independent repeat and a reanalysis.', refs(4,5,8),
  [('relationship','Which external training, inference and evaluation runs realize each arm and repeat?','Run references, arm ID, repeat ID, execution role'),
   ('provenance','Which environment, configuration, seed and dependency revisions were actually used?','Execution environment manifest, seed policy, immutable digests'),
   ('temporal','When did each attempt start and end and which protocol revision governed it?','Start/end timestamps, protocol reference, clock uncertainty'),
   ('classification','Which attempts are retries, independent repeats or rescoring of existing outputs?','Attempt type, predecessor link, independence justification')],
  [('run_index','collection','External run IDs, arm and repeat assignments and predecessor links.'),('environment_refs','collection','Environment and configuration snapshots, seed and dependency references.'),('execution_window','object','Start/end times, uncertainty and governing revision.')], 'Run lineage index'),
 ('observations', 'Paired observations', 'Complete outcomes and failures',
  'Case and repeat keys join the two arms. Failures and absent results remain explicit; complete-case analysis must disclose exclusions and its population. A successful retry never overwrites a failed attempt.', refs(2,5,8),
  [('evidence','Which per-case or aggregate observations and missingness indicators back each arm score?','Observation references, values, case/repeat keys, missingness status'),
   ('validation','Do pair keys join one-to-one and how are duplicates, unmatched cases and nonfinite scores rejected?','Join audit, duplicate and missing counts, invalid-score report'),
   ('exception','Which failures, timeouts and exclusions occurred and how do they affect the denominator?','Failure categories, exclusion reasons, denominator before/after'),
   ('retention','How are original attempts preserved when a retry or rescore produces a new observation?','Prior observation reference, supersession link, retention policy')],
  [('outcome_index','collection','Original observation references and case/repeat keys.'),('pairing_report','object','Matched, missing, duplicated and invalid counts.'),('failure_policy','object','Prespecified failure scoring or exclusion rules and actual deviations.')], 'Paired outcome and failure ledger'),
 ('effect', 'Effect estimation', 'Signed comparison and uncertainty',
  'The proposed convention is delta = score_with_factor - score_without_factor. Metric direction controls interpretation. Uncertainty identifies its sampling unit and method; dataset-level test guidance is not automatically applicable to item-level observations.', refs(2,7,8),
  [('measurement','What signed difference and practical importance threshold are reported for each contrast?','With/without scores, delta, metric direction, threshold and units'),
   ('quality','Which variability sources and sampling units support the uncertainty estimate?','Sampling unit, repeat count, item clustering, variability sources'),
   ('process','Which interval or test procedure was selected and why are its assumptions appropriate?','Method/version, assumptions, diagnostics, interval type and level'),
   ('exception','How are undefined relative changes, insufficient repeats and non-estimable intervals represented?','Undefined reason, denominator status, unavailable-uncertainty marker')],
  [('contrast_estimate','object','Arm scores, signed delta, units, practical threshold and direction.'),('uncertainty','object','Method, interval, level, sampling unit, assumptions and missingness.'),('analysis_ref','reference','Analysis code/configuration and input revision provenance.')], 'Contrast estimate record'),
 ('interpretation', 'Interpretation and robustness', 'Bounded conclusions and multiplicity',
  'The study separates observed differences from explanatory claims and deployment decisions. Multiple contrasts, metrics or selected slices require a disclosed analysis family and selection history; a null result alone does not establish equivalence.', refs(1,2,7,8),
  [('decision','What conclusion is supported within this corpus, scorer and intervention setting?','Conclusion, scope, evidence links, alternative explanations'),
   ('constraint','Which hypothesis family and stopping or selection rules bound multiplicity and selective reporting?','Contrast family, adjustment policy, stopping rule, exploratory labels'),
   ('quality','Which sensitivity checks assess exclusion, scoring or seed choices and where do conclusions change?','Sensitivity variants, estimate changes, instability flags'),
   ('requirement','What additional evidence is needed before claiming equivalence, causal isolation or wider generalization?','Claim-specific assumptions, margins, missing checks, reviewer decision')],
  [('claim_register','collection','Claims with explicit scope, evidence and alternatives.'),('analysis_family','object','Contrasts, metrics, multiplicity and selection history.'),('robustness','collection','Sensitivity analyses and unresolved interpretation limits.')], 'Interpretation and sensitivity report'),
 ('review', 'Review and release', 'Evidence-backed review disposition',
  'A reviewer assesses the record and its limitations independently of execution status. Review can reject or qualify a conclusion. A local release records availability and reproducibility limits without certifying safety or external acceptance.', refs(5,6,8),
  [('authority','Which qualified reviewer evaluated the contrast and what conflicts of interest were declared?','Reviewer role, expertise scope, independence statement, conflicts'),
   ('state','What review disposition and unresolved issues apply to each reported claim?','Accepted/qualified/rejected/pending disposition, issue IDs, rationale'),
   ('interoperability','Which evidence export profile and pinned mapping preserve links and disclose losses?','Profile version, mapping manifest, omitted fields, validation report'),
   ('evidence','Which released artifacts permit recomputation and which dependencies remain unavailable?','Release manifest, accessible artifacts, restricted dependencies, reproduction status')],
  [('review_record','collection','Reviewer dispositions, qualifications and unresolved issues.'),('release_manifest','object','Released artifacts, revisions, access conditions and missing dependencies.'),('mapping_profile','reference','Pinned optional mapping with conformance status and loss report.')], 'Review and release manifest'),
 ('governance', 'Access and retention', 'Controlled evidence custody',
  'The proposed study policy separates public conclusions from restricted inputs and outputs. Disclosure, retention and disposal use local authority and rights checks. Dangerous evaluations are represented only by policy-level scope and oversight metadata.', refs(5,6,8),
  [('access','Who may view each bundle, layer, finding and artifact under the evidence access policy?','Scope, role, purpose, grant period and restriction'),
   ('privacy','Which personal or sensitive content requires minimization or redaction before release?','Classification, redaction decision, restricted original reference'),
   ('retention','Which retention schedule, preservation holds and disposal rules govern each evidence class?','Schedule authority, expiry, holds, disposal evidence, minimal tombstone'),
   ('security','What authorization and audit trail govern access changes or restricted evaluation metadata?','Authorizer, scoped change, reason, expiry, audit event')],
  [('access_policy','object','Role-scoped grants and restriction inheritance.'),('disclosure_register','collection','Rights review, redactions and release authorizations.'),('retention_policy','object','Retention classes, holds, disposal criteria and safe tombstones.')], 'Evidence custody policy'),
]

bundle_defs = [
 ('study','Study charter and protocol','Identify the study and preserve its declared intent.',(0,1)),
 ('design','Interventions and controls','Make arm changes and conditional comparison boundaries inspectable.',(2,3)),
 ('evaluation','Common evaluation contract','Bind the shared corpus and scorer before admitting comparisons.',(4,5)),
 ('execution','Execution evidence','Connect actual attempts to complete, paired observations.',(6,7)),
 ('analysis','Analysis and interpretation','Keep estimates, uncertainty and conclusions distinguishable.',(8,9)),
 ('assurance','Review and evidence governance','Support review and controlled reuse of study evidence.',(10,11)),
]
bundles=[]
for bkey,bname,bdesc,indices in bundle_defs:
    layers=[]
    for index in indices:
        key,lname,fname,desc,srefs,questions,fields,artifact=rows[index]
        fid='finding-'+key
        findings=[dict(id=fid,name=fname,description=desc,source_refs=srefs,
            questions=[dict(id=f'{fid}-q{i:02d}',kind=k,text=q,answer_data=[a]) for i,(k,q,a) in enumerate(questions,1)],
            data_elements=[dict(id=f'{fid}-data{i:02d}',name=n,description=d,value_kind=k,cardinality='0..1',required=False,source_refs=srefs) for i,(n,k,d) in enumerate(fields,1)],
            artifacts=[dict(id=fid+'-artifact',name=artifact,description='Versioned evidence for '+fname.lower()+'. Candidate form; exact instance schema remains a hold.',media_or_form=['application/json','text/plain'],serial=True,identity_strategy='Authoritative master-system ID first; otherwise namespace-scoped UUID. Revision and content digest are separate from stable identity; time is metadata.',source_refs=srefs)],inline_only_rationale=None)]
        layers.append(dict(id='layer-'+key,name=lname,description='Proposed record obligations for '+lname.lower()+'.',source_refs=srefs,findings=findings))
    bs=sorted(set(s for l in layers for s in l['source_refs']))
    bundles.append(dict(id='bundle-'+bkey,name=bname,description=bdesc,rationale='Original research structure grouping related study responsibilities; cited sources ground principles, not these node names.',source_refs=bs,layers=layers))

model=dict(registry_id='vr.wm-ai-013',model_id='WM-AI-013',name='Ablation Study',entry_kind='entity',
    purpose='Record controlled with-factor and without-factor comparisons on a common evaluation corpus using one scorer contract per contrast.',
    scope_statement='One persistent, versioned ablation study record owns its protocol, arm comparison intent, evidence references and bounded interpretations. Runs, datasets, scorer implementations and benchmark result masters remain external. This is a proposed research specification, not an executed experiment.',
    in_scope=['Study identity, hypothesis, intervention arms and protocol revisions','Common evaluation cases, scorer contract, controlled changes and deviations','Run references, failures, paired observations, effect estimates and uncertainty','Claim qualification, review, evidence access and retention'],
    out_of_scope=['Executing training, inference, scoring or deployment','Mastering datasets, labels, model weights, scorer code or general benchmark leaderboards','Universal causal identification, statistical test selection or safety certification','Operational instructions for harmful evaluations'],
    boundary_notes=[
      dict(neighbor='WM-AI-003 AI Model Evaluation',distinction='Registry parent is a conceptual specialization lead. The study adds controlled intervention contrasts; no unverified runtime inheritance or containment is asserted.',source_refs=refs(1,3)),
      dict(neighbor='WM-AI-004 AI Inference / Agent Run and WM-AI-006 Model Training / Fine-tuning Run',distinction='Execution attempts have separate masters. A study can exist before runs and may reference optional training runs when retraining is part of its intervention.',source_refs=refs(5,8)),
      dict(neighbor='WM-AI-009 Evaluation Dataset / Benchmark and WM-AI-014 Ground-truth Label Set',distinction='Frozen case and label references are used; dataset curation and label lifecycle are not owned here.',source_refs=refs(5,6)),
      dict(neighbor='WM-AI-011 Evaluation Harness and Scorer and WM-AI-012 Benchmark Result',distinction='Scorer definitions and result records remain external. The study owns the rationale for comparing arms, not the master scores or implementation.',source_refs=refs(2,5)),
      dict(neighbor='Reusable experiment design and factorial experiment',distinction='This root is an instantiated study record, not a design pattern. Multi-arm contrasts are allowed with declared settings; a single ablation cannot isolate all interactions.',source_refs=refs(1,3))])

function_rows=[
 ('register','Register study intent','study identity, accountable role and protocol draft','draft revision receipt','A new study ID is reserved without creating any execution job.',refs(3,5)),
 ('freeze','Freeze comparison protocol','arm manifest, corpus and scorer bindings, analysis and failure policies','frozen protocol receipt or refusal report','A local revision becomes immutable; unresolved critical bindings prevent ready-for-execution status.',refs(1,3,5)),
 ('link','Link execution evidence','external run receipts, arm/repeat keys and original observation references','lineage index revision and mismatch report','Verified references are appended; missing or inconsistent evidence remains flagged and no run is launched.',refs(5,6)),
 ('check','Check contrast comparability','frozen protocol, arm configuration diffs, scorer receipts and pair keys','eligible, qualified or ineligible comparison report','A local check records corpus/scorer mismatches, unexpected changes, failures and pairing defects without altering source scores.',refs(1,2,4)),
 ('record','Record analysis and interpretation','admitted contrast report, analysis outputs, assumptions and sensitivity evidence','versioned estimate and claim record or refusal','Externally computed estimates are recorded with signed convention and uncertainty; this operation neither chooses a universal test nor executes analysis.',refs(2,7,8)),
 ('review','Record review and release decision','claim record, reviewer scope, release manifest and access policy','review disposition and local release eligibility record','A local decision preserves holds and redactions; it does not publish externally, approve deployment or erase evidence.',refs(5,6,8)),
]
functions=[dict(id='function-'+key,name=name,description='Proposed, unimplemented local operation: '+name.lower()+'.',inputs=[inp,'Expected study revision and acting role'],outputs=[out,'Audit receipt or explicit refusal with reason'],preconditions=['Acting role is authorized for this study and evidence scope.','Expected revision matches current revision; referenced evidence is resolvable or explicitly marked unavailable.','Operation-specific input checks pass; missing critical inputs produce refusal.'],effects=[effect,'Append actor, operation, time and prior/new revision to a policy-controlled audit trail.'],source_refs=srefs) for key,name,inp,out,effect,srefs in function_rows]

composition=[]
for target,relation,purpose,srefs in [
 ('WM-AI-003','ALIGN','Candidate conceptual specialization from registry parent; executable inheritance remains unverified.',refs(1,3)),
 ('WM-AI-009','REFERENCE','Candidate frozen evaluation corpus binding; required case identity is a study obligation, not a forced dependency on this package.',refs(5,6)),
 ('WM-AI-011','REFERENCE','Candidate pinned scorer and harness definition; no scorer code is mastered here.',refs(2,5)),
 ('WM-AI-012','REFERENCE','Candidate external result evidence for each arm or contrast.',refs(2,5)),
 ('WM-AI-004','REFERENCE','Optional external inference run receipts indexed by arm and repeat.',refs(5,8)),
 ('WM-AI-006','REFERENCE','Optional training run references for interventions involving retraining.',refs(5,8)),
 ('WM-AI-014','REFERENCE','Optional label set revision when the evaluation uses ground truth.',refs(5,6)),
 ('https://www.w3.org/TR/prov-o/','ALIGN','Conceptual provenance mapping only; no implemented conformance claim.',refs(5)),
 ('https://www.researchobject.org/ro-crate/specification/1.2/introduction.html','ALIGN','Optional evidence packaging profile; selected 1.2 must be pinned and mapped before use.',refs(6))]:
    composition.append(dict(target=target,relation=relation,purpose=purpose,required=False,source_refs=srefs))

service=dict(
 dimension=dict(owner_package_requirements=['Accountable study steward role and delegated authority record.','Owner-controlled namespace, storage binding and revision policy.','Evidence access, retention and review policies with named responsible roles.','Pinned corpus, scorer and neighbor bindings before operational use.'],namespace_guidance='Use an owner-controlled URI namespace plus stable study and artifact IDs. Do not place dates or commercial owner names in canonical local node IDs.',registry_links=['vr.wm-ai-013','WM-AI-003 conceptual parent; binding unverified']),
 canon_and_patch=dict(canonicalization_rules=['Separate study identity, protocol revision, execution attempt, evidence digest and interpretation revision.','This research package remains reviewable-draft; canonical promotion requires independent review and closure of holds.'],patch_rules=['Use expected-revision checks and append provenance for changes.','A corpus, scorer, intervention or analysis-rule change creates a new protocol/analysis revision; preserve the old comparison and mark outcome-informed changes.'],compatibility_rules=['Renaming a display label can preserve IDs; changing metric direction, pairing unit or intervention meaning requires explicit migration.','Mappings must report dropped fields and unresolved references; similar labels do not establish equivalent semantics.']),
 artifact_rules=dict(identity_priority=['Authoritative master-system identifier in its namespace.','Stable owner-scoped identifier or UUID when no master identifier exists.','Content hash for integrity and deduplication, not a substitute for logical identity.'],timestamp_rule='Record known times in RFC 3339 with seconds and an explicit UTC offset or Z; preserve clock uncertainty and do not invent unknown times.',serial_naming_rule='Use stable study/artifact IDs and separate immutable revision IDs; filenames and timestamps are metadata, not primary identity.',integrity_rule='Record hash algorithm, digest, byte scope, media type and provenance. A matching digest proves byte consistency, not correctness or authenticity.'),
 policies=['All services are proposed local record operations, not executable training or deployment capabilities.','Restrict harmful evaluation details to policy-level purpose, authorization, oversight and disclosure decisions.','Respect source and dataset rights, personal-data minimization and release restrictions.','Preserve failed attempts and negative findings under the applicable retention policy; reproducibility does not mandate indefinite storage.'],
 crud=dict(read=['Authorize at every scope; show missing or restricted evidence rather than filling gaps with invented facts.'],create=['Create a study draft with stable identity, responsible role and objective. Empty result slots are allowed before execution, not as fabricated evidence.'],update=['Use revision preconditions, scoped authority and append-only decision provenance subject to retention policy. Never overwrite original observations with retries.'],delete=['Retire or supersede records first; deletion requires applicable retention and hold checks, authority and an audit receipt.','When lawful disposal applies, remove restricted payloads and retain only permitted minimal tombstones; historical references do not override erasure obligations.']),
 roles=[dict(name=n,responsibilities=r) for n,r in [
 ('Study steward',['Own purpose, scope, protocol revisions and lifecycle decisions.']),('Experiment operator',['Supply external run and configuration evidence without changing the frozen protocol.']),('Analysis reviewer',['Assess pairing, assumptions, uncertainty and bounded claims; declare independence limits.']),('Evidence custodian',['Enforce access, integrity, retention and disclosure rules.']),('Release reviewer',['Review rights and unresolved holds before recording release eligibility.'])]],
 access=dict(default_rule='Deny access unless owner policy grants a role and purpose at the relevant scope; public summaries do not imply public raw data.',scopes=['bundle','layer','finding','artifact'],exceptions=['Time-limited approved review access must record purpose, authority and expiry.','Redacted derivatives have separate IDs and preserve links to restricted originals without exposing their payloads.'],audit_requirements=['Record actor, purpose, scope, operation, outcome and RFC 3339 time for access changes and mutations.','Review inherited grants when a new artifact or classification is introduced.']),
 agents_bootstrap=dict(filename='AGENTS.md',required_fields=['Name','Type','Specification URL','Storage type URL','Interface URL','Processes URL'],read_order=['Read local AGENTS.md and owner policy.','Read spec.yaml, research holds and pinned dependency contracts.','Resolve actual case/scorer/run identities before populating findings.']))

checklist=[
 ('identity','covered','Stable study identity with separate protocol, run and artifact revisions.'),
 ('lifecycle','covered','Design, execution, analysis, review, closure and withdrawal decisions.'),
 ('relationships','covered','Candidate external corpus, labels, scorer, runs and results remain separately mastered.'),
 ('temporal','covered','Freeze, outcome inspection, execution and amendment times distinguish prespecification.'),
 ('provenance','covered','Configuration and evidence lineage preserve source and revision links.'),
 ('ownership','covered','Role-based stewardship, custody and delegated authority.'),
 ('validation','gap','Research structure validates; nested instance schemas and executable fixtures are not implemented.'),
 ('access','covered','Scoped grants, redaction and restricted original evidence.'),
 ('interoperability','gap','PROV-O and RO-Crate are conceptual mappings pending pinned conformance tests.'),
 ('properties','covered','Direct properties are study class, hypothesis, status, intervention phase and protocol revision.'),
 ('recognition','covered','Recognize an instance by an identified study with controlled arm contrast intent and evidence lineage.'),
 ('capabilities','covered','Six proposed local functions record and check evidence; actual execution is delegated.'),
 ('physical geometry','not-applicable','The abstract study has no intrinsic mass or geometry; execution resource measurements belong to referenced runs.'),
 ('statistical inference','gap','Metric-specific tests, dependence handling and equivalence margins need qualified profile review.'),
 ('source verification','gap','Web-service evidence reviewed; direct HTTP unattempted under sandbox restriction, immutable versions not fully verified.'),
 ('independent review','gap','Codex only; external providers waived. Separate local no-tools self-audit is still required.')]
coverage=dict(claim='Proposed evidence-backed structure for one controlled ablation study record. No experiment has been executed. This local single-provider draft covers comparison traceability and limitations, not universal statistical validity or operational conformance.',confidence='medium',checklist=[dict(dimension=d,status=s,notes=n) for d,s,n in checklist],known_omissions=['Independent external provider review is absent.','Direct HTTP status and immutable source versions remain unverified.','Nested instance schemas, profile-specific validators and acceptance fixtures remain unimplemented.','Statistical methods for particular metrics, clusters, adaptive designs and resource-constrained studies need qualified selection.','Neighbor model contracts and machine-executable mappings remain unpinned.'],conflicts=[],regional_assumptions=['No jurisdiction or sector is assumed. Adopters must supply applicable evidence rights, privacy, ethics and retention rules.','English conceptual draft; no localization or legal compliance claim.'],adversarial_checks=['A changed scorer or case cohort must not be admitted as an unchanged controlled comparison.','A retraining intervention must not be labelled as inference-only disabling.','Same seed labels do not establish independent repeats or perfect pairing.','Failed runs and missing pairs cannot disappear from the denominator without explanation.','A non-significant difference does not establish equivalence or absence of contribution.','No source or provenance vocabulary establishes causation or runtime conformance.'])
result=dict(schema_version='1.0.0',model=model,sources=sources,structure=dict(bundles=bundles),functions=functions,composition=composition,service_layers=service,coverage=coverage)
write('codex.result.json',result)
write('codex.manifest.json',dict(contract_version='1.0.0',model_id='WM-AI-013',provider='codex',status='complete',completed_at=NOW,output='codex.result.json',output_sha256=hashlib.sha256((HERE/'codex.result.json').read_bytes()).hexdigest(),mode='source-grounded-local-authoring',independent_external_review=False))
write('provider-attempts.json',dict(model_id='WM-AI-013',sequence=251,policy='single-provider-waiver',policy_path='research/provider-policy.json',recorded_at=NOW,providers=[dict(provider=p,status='skipped',attempt_count=0,result_admitted=False,reason='Explicit owner override: no external passes for this run under the existing single-provider waiver.') for p in ('claude','grok')]))
with (ROOT/'planning/VERCY-UNIFIED-MEGA-REGISTRY.csv').open(encoding='utf-8-sig',newline='') as f:
    registry=next(r for r in csv.DictReader(f) if r['model_id']=='WM-AI-013')
with (ROOT/'planning/VERCY-MODEL-RELATIONS.csv').open(encoding='utf-8-sig',newline='') as f:
    relations=[r for r in csv.DictReader(f) if any('WM-AI-013' in str(v) for v in r.values())]
write('registry-context.json',dict(registry_record=registry,relationship_rows=relations,legacy_reconciliation='legacy_alias and existing_spec_ref are empty; no legacy specification to reconcile.',supplement_review='card-supplements/wm-ai-013-ablation-study.json does not exist.'))
(HERE/'codex.prompt.md').write_text('# Local Codex research boundary\n\nExactly WM-AI-013, sequence 251. Local package only. Skip external providers under owner waiver. Registry provenance is not evidence of review for this run.\n\n## Registry context\n\n'+json.dumps(registry,indent=2)+'\n\n## Known relations\n\n'+json.dumps(relations,indent=2)+'\nRegistry parent WM-AI-003 is a conceptual specialization lead; no relation row was found.\n\n## Previous-version material (non-authoritative)\n\nNo legacy alias or existing specification reference. No card supplement exists at the expected slug.\n\n## Machine-gate preflight\n\nFollow repository schema and semantic validation; preserve provider and source holds.\n',encoding='utf-8')
write('source-http-checks.json',dict(model_id='WM-AI-013',method='Not attempted: owner reports direct HTTP is blocked in this sandbox. Coordinator may execute check_sources.py externally.',source_count=len(sources),attempted_count=0,http_200_count=0,status='unmeasured',sources=[dict(source_id=s['id'],url=s['url'],http_status=None,status='not-attempted',reason='Owner-reported sandbox restriction; no request issued.') for s in sources]))
checker=(ROOT/'research/runs/wm-pol-017/check_sources.py').read_text(encoding='utf-8').replace('WM-POL-017','WM-AI-013')
(HERE/'check_sources.py').write_text(checker,encoding='utf-8')
print('Serialized WM-AI-013: 8 sources, 6 bundles, 12 layers/findings, 48 questions, 12 artifacts, 6 functions.')
