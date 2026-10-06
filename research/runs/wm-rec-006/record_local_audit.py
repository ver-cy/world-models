"""Serialize the completed no-tools semantic audit, then validate its plan."""
import hashlib
import json
import sys
from datetime import datetime, timezone
from pathlib import Path
HERE=Path(__file__).resolve().parent
ROOT=HERE.parents[2]
sys.path.insert(0,str(ROOT/'tools'))
from adjudicate_model_research import PLAN_SCHEMA
from jsonschema import Draft202012Validator
def read(name):
    return json.loads((HERE/name).read_text(encoding='utf-8'))
def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()
def write(name,obj):
    (HERE/name).write_text(json.dumps(obj,ensure_ascii=True,indent=2)+'\n',encoding='utf-8')
freeze=read('audit-freeze.json')
for name,expected in freeze['sha256'].items():
    assert digest(HERE/name)==expected, name
decisions=[
 ('Aggregate boundary','accepted','The root governs immutable content revisions, local criteria and owned outgoing assertions. Its derived views do not acquire ownership of other requirements. Registry standalone-mm is a record-plane value, not the subject-kind enum.'),
 ('External baseline authority','preserved','The view finding and derive-view function explicitly disclaim authoritative membership and approval. An externally allocated Requirement Baseline remains unresolved rather than being silently absorbed.'),
 ('Stable identity and revision selection','accepted','The identity and revision findings distinguish master identity, aliases, revision pins and configuration selection. There is no unconditional latest revision that can overwrite a contextual selection.'),
 ('Sealed content and appended trace records','qualified','The seal operation records an outgoing trace snapshot; later trace and assessment record revisions remain separately versioned assertions against sealed content. Appending those records must not mutate the sealed snapshot. Transactional enforcement remains a conformance hold.'),
 ('Criterion ownership and incomplete drafts','accepted','Criterion content belongs to the pinned requirement revision while reusable rule expressions remain external. Zero criteria is permitted only as an explicit draft gap, never as evidence of satisfaction.'),
 ('Direct properties and recognition','qualified','The root has statement, class, priority, applicability and criticality. Only physical properties are inapplicable to the root. Shall wording is profile-dependent and is not treated as sufficient identification.'),
 ('Quality review versus satisfaction','separated','Statement quality and stakeholder review do not establish implemented performance. Satisfaction is scoped to criteria, subject configuration, evidence and assessor authority; stale or contradictory results remain visible.'),
 ('Waiver, task and test shortcuts','rejected','Task completion, trace presence, waiver decisions and test results without the applicable revision and criterion bindings cannot automatically produce a satisfied state.'),
 ('Candidate model relationships','qualified','Rule, task, test, evidence and decision links preserve their masters. Inbound change-request, design and defect edges are not containment; executable neighbor bindings require further review.'),
 ('Local function authority','accepted as proposed only','All six operations have role, purpose, version and integrity preconditions plus refusal outputs. Recording a decision is not making that decision; previewing an exchange is not executing an external write.'),
 ('Access and partial derived views','accepted','Read rules cover metadata and evidence pointers as well as content. Derived manifests expose incompleteness without disclosing protected identities or counts; an inaccessible target is unresolved rather than absent.'),
 ('Retention and immutable history','qualified','Immutability governs ordinary content updates. Authorized payload erasure or redaction is separately evidenced with permissible minimal tombstones and explicit unavailable payloads; perpetual retention is not required.'),
 ('Evidence strength and source attribution','limited','Eight official sources support conceptual distinctions. The local hierarchy, operations and security policies are proposed synthesis, not normative source requirements. Direct HTTP was not attempted, and mutable release URLs are not verified version pins.'),
 ('Operational completeness','deferred','Candidate object groups, proposed states and conceptual mappings do not implement nested schemas, baseline allocation, round-trip fidelity or concurrency. These are explicit adoption and conformance holds.'),
 ('Independent external review','waived and held','Claude and Grok have zero attempts and no admitted outputs. This frozen phase is a separate local Codex self-audit only and cannot claim provider agreement or independent review.'),
]
holds=[
 'Independent external review is absent under the owner-authorized single-provider waiver. Claude and Grok were skipped with zero attempts; the separate local Codex no-tools self-audit is not a second-provider review.',
 'Live source and version verification remains incomplete. Direct HTTP checks were not attempted under the owner-reported sandbox restriction, with no measured HTTP status or response-body hashes. Selected browser source text was reviewed; the coordinator must run check_sources.py and verify exact versions, especially immutable OASIS release pins.',
 'Adoption requires qualified review of approval, contractual or regulatory applicability, safety, privacy, retention, source licensing and authority profiles. Authoritative Requirement Baseline allocation remains external and unresolved. No universal compliance claim is made.',
 'Nested instance schemas, controlled states, pinned neighbor bindings, tested ReqIF and OSLC mappings, concurrency semantics and adversarial conformance fixtures remain incomplete. All six functions are proposed and unimplemented.'
]
plan={'base_provider':'codex','confidence':'medium','coverage_claim':'Source-grounded proposed Requirement aggregate covering stable identity, immutable revisions, criteria, revision-pinned traces and scoped satisfaction assessments, with derived revision-set views and external baseline authority. Separate local no-tools self-audit completed. Independent review, source/version checks, adoption profiles and executable conformance remain holds; this is a noncanonical reviewable draft.','boundary_decision':{'entry_kind':'aggregate','status':'accepted','rationale':decisions[0][2]},'add_findings':[],'add_functions':[],'merge_service_layers':True,'decisions':[{'concept':c,'disposition':d,'rationale':r} for c,d,r in decisions],'critical_conflicts':[],'publication_holds':holds,'deferred_research':['Verify source availability, body hashes, immutable release pins and applicable adoption rights outside the sandbox.','Allocate and review the external authoritative Requirement Baseline boundary without converting derived views into master records.','Implement nested schemas and conformance fixtures covering stale evidence, divergent revisions, inaccessible links, empty criteria, partial views, redaction and failed concurrent writes.','Restore independent external review before any canonical or publishable-draft promotion.']}
Draft202012Validator(PLAN_SCHEMA).validate(plan)
assert not plan['add_findings'] and not plan['add_functions']
write('synthesis-plan.json',plan)
memo='''# Separate local no-tools adversarial audit

- Model: WM-REC-006, queue sequence 276
- Auditor: Codex local self-audit, not an independent external provider
- Input: frozen result, registry/relations, source review and declared omissions
- Mode: separate semantic assessment after freeze with no tools, browsing, file
  reads or new facts during the assessment; this script only serializes its outcome
- Outcome: accept as a noncanonical reviewable draft; zero critical conflicts

All 12 findings, 36 questions, six functions, candidate relationships and eight
service sections were considered. The principal challenge was whether an
aggregate that emits cross-requirement views silently becomes a baseline master.
It does not: the model, view questions and function explicitly keep authority and
membership external. The registry warning therefore remains a hold, not a
resolved allocation claim.

Sealed revision content includes a trace snapshot. Appended trace assertions and
assessment revisions reference it without rewriting that snapshot. The profile
states this distinction but does not yet implement transactional enforcement.
Stable criterion keys are resolved with their requirement revision, so old test
evidence cannot flow to changed criteria without an explicit assessment.

Incomplete drafts remain representable. Statement validation, subject
satisfaction, acceptance and waiver are distinct. Source attribution and a
digest prove neither truth nor authority. No task status or trace edge can stand
in for a qualified satisfaction assessment. No local function approves a
requirement, grants a waiver, executes a test or establishes a baseline.

The supplement's no-properties interpretation and overly broad baselining
capability were not admitted. Nonphysical properties are covered. Candidate
references preserve external rule, test, evidence, decision and task ownership.
Access filters and inaccessible targets cannot be misreported as complete
coverage. Retention permits qualified disposal without pretending missing bytes
still exist or requiring indefinite sensitive-data preservation.

The source base is conceptual support for a proposed profile. PROV-O is not an
access-control or retention standard; those policies are local governance.
ReqIF identifiers are not a built-in immutable-revision implementation. Browser
readability is not a direct HTTP measurement or a latest-version guarantee.

Fifteen dispositions and four explicit holds are serialized in the plan. Missing
nested schemas, controlled state vocabularies, executable mappings and fixtures
limit operational adoption. The sole-provider waiver limits assurance. Neither
limitation warrants inventing a second-provider result or a critical conflict.
'''
memo+='\nFrozen result SHA-256: '+freeze['sha256']['codex.result.json']+'\n\nFrozen evidence pack SHA-256: '+freeze['sha256']['audit-evidence-pack.json']+'\n'
(HERE/'no-tools-audit.md').write_text(memo,encoding='utf-8')
write('adjudication-run.manifest.json',{'contract_version':'1.0.0','model_id':'WM-REC-006','provider':'codex','provider_model':'local Codex self-audit','provider_mode':'single-provider-waiver','active_providers':['codex'],'waived_providers':['claude','grok'],'started_at':freeze['frozen_at'],'completed_at':datetime.now(timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ'),'tools_enabled':[],'status':'complete','return_code':0,'input_sha256':digest(HERE/'audit-evidence-pack.json'),'output':'synthesis-plan.json','output_sha256':digest(HERE/'synthesis-plan.json'),'audit_memo':'no-tools-audit.md','audit_memo_sha256':digest(HERE/'no-tools-audit.md'),'independent_external_review':False,'method':'Separate local no-tools semantic audit, then serialization and validation using PLAN_SCHEMA from tools/adjudicate_model_research.py. Its provider-launching CLI was not invoked.'})
print('Frozen evidence intact; local audit plan valid; zero critical conflicts.')
