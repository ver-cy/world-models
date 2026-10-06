"""Serialize the locally authored, source-grounded WM-SFT-003 research only."""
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
    ('OpenAPI Specification v3.1.1', 'OpenAPI Initiative', 'https://spec.openapis.org/oas/v3.1.1.html', '3.1.1', 'standard', 'Selected description, operation, server and security sections inform HTTP alignment; not runtime proof.'),
    ('AsyncAPI Specification 3.0.0', 'AsyncAPI Initiative', 'https://www.asyncapi.com/docs/reference/specification/v3.0.0', '3.0.0', 'standard', 'Application perspective, channels, operations, replies and message references inform asynchronous alignment.'),
    ('RFC 9110: HTTP Semantics', 'Internet Engineering Task Force', 'https://www.rfc-editor.org/rfc/rfc9110.html', 'RFC 9110, June 2022', 'standard', 'Method effects, conditions, representations and response semantics inform the HTTP profile.'),
    ('JSON Schema Core', 'JSON Schema project', 'https://json-schema.org/draft/2020-12/json-schema-core', 'Draft 2020-12', 'schema', 'Dialect identity and reference resolution support pinned external payload schema dependencies.'),
    ('Semantic Versioning 2.0.0', 'Semantic Versioning project', 'https://semver.org/spec/v2.0.0.html', '2.0.0', 'first-party-doc', 'Optional version policy and released-content immutability; a version label alone is not compatibility evidence.'),
    ('RFC 9457: Problem Details for HTTP APIs', 'Internet Engineering Task Force', 'https://www.rfc-editor.org/rfc/rfc9457.html', 'RFC 9457, July 2023', 'standard', 'Problem type versus occurrence identity, status and safe error descriptions.'),
    ('RFC 9745: The Deprecation HTTP Response Header Field', 'Internet Engineering Task Force', 'https://www.rfc-editor.org/rfc/rfc9745.html', 'RFC 9745, March 2025', 'standard', 'Deprecation hints, scope and migration documentation; deprecation alone does not change behavior.'),
    ('RFC 8594: The Sunset HTTP Header Field', 'Internet Engineering Task Force', 'https://www.rfc-editor.org/rfc/rfc8594.html', 'RFC 8594, May 2019; Informational', 'standard', 'Expected withdrawal time, qualified scope and migration links; not an availability guarantee.'),
]
sources = [dict(id=f'SRC-{i:03d}', title=r[0], organization=r[1], url=r[2], version_or_date=r[3], source_type=r[4], primary_source=True, authority_tier=1 if r[4]=='standard' else 2, accessed_at=NOW, relevance=r[5]) for i,r in enumerate(source_rows,1)]

# Each row is a proposed local context finding, not a normative standard clause.
# Questions identify candidate answer fields, not executable instance schemas.
rows = [
 ('contract-identity','Logical contract identity',[1,2,5],
  'One enduring logical interface is the entity root. Revision identity and a deployment locator are separate.',
  [('identity','Which master identifier and namespace distinguish this contract from similarly named interfaces?','master-id, namespace, aliases'),
   ('ownership','Which accountable role controls this contract and its delegated maintenance authority?','owner-role-ref, steward-role-ref, delegation-ref'),
   ('classification','Which interaction families and intended audience define the contract boundary?','interaction-family, audience, purpose, exclusions')]),
 ('revision-integrity','Immutable contract revision',[4,5],
  'Proposed revision records pin content and a dependency closure. Released content is immutable; lifecycle annotations have separate history.',
  [('provenance','Which revision identifier, parent and content manifest establish the admitted release?','revision-id, parent-ref, manifest-ref, digest-algorithm, digest'),
   ('constraint','How are contract version, description-format version and implementation version kept distinct?','contract-version, version-policy-ref, format-version, implementation-ref'),
   ('validation','What happens when a referenced document changes or a published revision digest disagrees?','dependency-pins, mismatch-evidence-ref, quarantine-state, correction-ref')]),
 ('operation-surface','Request and response operations',[1,3],
  'Declare callable capability and input/output bindings without copying implementation control flow.',
  [('definition','Which operation identifiers, methods and relative routes belong to this revision?','operation-id, method, route-template, revision-ref'),
   ('composition','Which parameter, request and response positions bind to external schema revisions?','position, schema-revision-ref, requiredness, serialization-profile'),
   ('exception','Which response alternatives distinguish acceptance, completion and partial failure?','response-code, meaning, completion-evidence-ref, exception-policy-ref')]),
 ('message-surface','Asynchronous interaction description',[2],
  'Declare application-relative send or receive capabilities with channel and reply references. Message instances and event occurrences remain external.',
  [('relationship','From whose application perspective is each channel operation described?','application-ref, operation-id, direction, channel-ref'),
   ('composition','Which message types and reply correlations are allowed by the interface revision?','message-type-ref, reply-channel-ref, correlation-location, schema-pin'),
   ('requirement','Which ordering, delivery and replay promises are explicitly declared or unknown?','guarantee-profile-ref, declared-limits, unknowns, evidence-ref')]),
 ('payload-dependencies','Payload schema and dialect bindings',[4],
  'Resolve dependency identities and dialects here; payload meaning, validation constraints and data obligations remain schema/data-contract owned.',
  [('interoperability','Which schema resource, revision and dialect does each payload binding require?','resource-id, revision-ref, dialect-uri, binding-location'),
   ('validation','Which reference-resolution environment reproduces the complete dependency closure?','base-uri, resolver-profile, pinned-resources, unresolved-refs'),
   ('security','Which dependency-fetch restrictions prevent untrusted references from changing validation inputs?','allowed-origins, offline-manifest, depth-limit, refusal-reason')]),
 ('failure-contract','Error and problem semantics',[6],
  'Separate reusable failure type from occurrence evidence. Error contracts must not disclose secret diagnostic material.',
  [('identity','Which failure type identifies the contractual error independently of its displayed title?','problem-type-uri, error-code, documentation-ref'),
   ('constraint','How do error payload status and transport status relate for the selected binding?','transport-status, payload-status, mismatch-policy'),
   ('privacy','Which diagnostic fields are allowed in public and restricted error projections?','field-policy, audience, redaction-rule, occurrence-ref')]),
 ('behavior-promises','Effects, retries and operational limits',[3],
  'Describe intended effects and bounded promises. For HTTP, idempotence concerns intended effect, not identical responses or exactly-once execution.',
  [('process','Which preconditions and intended effects distinguish safe reads from state-changing operations?','precondition-refs, intended-effects, reversibility, method-profile'),
   ('exception','When may a consumer retry after an ambiguous outcome and when must it reconcile first?','retry-policy-ref, ambiguity-case, reconciliation-ref, deduplication-scope'),
   ('measurement','Which timeout, size or throughput limits are contractual and how is evidence qualified?','limit-kind, value, unit, conditions, evidence-ref, unknowns')]),
 ('security-declarations','Declared access requirements',[1,2],
  'Describe operation-specific requirements and alternatives. A declaration does not grant credentials or prove enforcement.',
  [('access','Which combinations of schemes and scopes apply to each operation or channel?','scheme-refs, scope-sets, alternative-groups, operation-ref'),
   ('authority','Who approves anonymous access, exceptions and material access changes?','approver-role-ref, decision-ref, effective-interval, exception-scope'),
   ('security','How are credentials and sensitive examples excluded from contract artifacts?','example-review-ref, secret-scan-ref, replacement-ref, restricted-evidence-ref')]),
 ('consumer-pins','Declared consumer dependencies',[5],
  'Proposed local dependency declarations tie external consumers to exact revisions and selected capabilities; unknown consumers remain an explicit gap.',
  [('relationship','Which consumer revision depends on which exact contract revision and operation subset?','consumer-ref, consumer-revision, contract-revision-ref, operation-subset'),
   ('temporal','During what interval and from what observation is a consumer pin believed valid?','effective-from, effective-to, observed-at, attestor-ref'),
   ('quality','How is declared consumer coverage distinguished from inferred usage and undiscovered consumers?','coverage-basis, confidence, usage-evidence-ref, unknown-population')]),
 ('compatibility-evidence','Directional compatibility assessment',[5,4,6],
  'Proposed assessment records name revision direction, consumer assumptions and test evidence. Passing examples or a version label cannot prove universal compatibility.',
  [('validation','For which old-consumer and new-provider pair is compatibility claimed?','from-revision, to-revision, direction, consumer-profile, scope'),
   ('evidence','Which checks, fixtures and counterexamples support or limit that compatibility claim?','tool-version, fixture-refs, results-ref, excluded-cases, counterexamples'),
   ('decision','Who accepts a breaking change and records unresolved migration risk?','decision-ref, approver-role-ref, breaking-elements, mitigation-ref, unresolved-risk')]),
 ('endpoint-bindings','Contract-to-endpoint bindings',[1,2],
  'Proposed binding records reference externally mastered endpoint and environment revisions. A contract can exist without a live endpoint.',
  [('relationship','Which endpoint revision and environment are asserted to implement this contract revision?','binding-id, endpoint-revision-ref, environment-ref, contract-revision-ref'),
   ('temporal','When is the binding intended to apply and when was that assertion observed?','effective-from, effective-to, observed-at, provenance-ref'),
   ('constraint','Which routing or negotiation rule selects a revision when one endpoint serves several contracts?','selection-rule-ref, protocol-profile, ambiguous-case, fallback-rule')]),
 ('conformance-evidence','Implementation evidence and drift',[1,3,4],
  'Link bounded external observations to a contract revision. Contract syntax, runtime conformance and current reachability are different claims.',
  [('evidence','Which implementation build, binding and fixture set does a conformance report actually cover?','build-ref, binding-ref, revision-ref, test-run-ref, fixture-refs'),
   ('quality','Which observed differences or untested operations limit the claimed conformance?','difference-refs, observed-at, untested-surface, freshness-policy'),
   ('authority','What permission and isolated environment are required before executing a contract test?','test-authorization-ref, environment-ref, side-effect-class, refusal-reason')]),
 ('retirement-notices','Deprecation and sunset declarations',[7,8],
  'Separate deprecation from expected withdrawal. Scope, notice evidence and migration references are local records; actual shutdown remains endpoint-owned.',
  [('lifecycle','Which revision or operation is deprecated and what precisely is the notice scope?','subject-ref, lifecycle-state, notice-scope, policy-ref'),
   ('temporal','How are deprecation, expected sunset and observed availability recorded without conflating them?','deprecation-at, expected-sunset-at, observed-at, availability-evidence-ref'),
   ('process','Which migration path, known consumer notices and approved exceptions support retirement?','successor-ref, migration-guide-ref, notice-evidence-refs, consumer-review-ref, exception-ref')]),
 ('record-continuity','Contract evidence retention and disposal',[5,6,8],
  'Proposed governance preserves necessary revision references while allowing authorized payload disposal. Archival availability is distinct from service availability.',
  [('retention','Which retention rules and holds apply to revisions, examples, pins and assessment artifacts?','record-class, policy-ref, hold-ref, disposition-authority'),
   ('privacy','How can sensitive examples be withdrawn while preserving a minimal lawful correction trail?','withdrawal-ref, restricted-original-ref, replacement-revision-ref, minimal-tombstone'),
   ('lifecycle','What references remain resolvable after a contract is retired or its evidence is disposed?','contract-tombstone, disposition-ref, retained-manifest, unresolved-ref-status')]),
]

bundlespec = [
 ('identity-and-revisions','Identity and revisions','Separate stable subject identity from immutable contractual content.',rows[0:2]),
 ('interaction-surface','Interaction surface','Describe calls and exchanges without taking ownership of execution or delivery.',rows[2:4]),
 ('data-and-failures','Data and failures','Bind payload dependencies and describe failures without copying their masters.',rows[4:6]),
 ('behavior-and-permission','Behavior and permission','State effects, limits and declared access requirements.',rows[6:8]),
 ('change-and-dependence','Change and dependence','Ground change decisions in consumer declarations and bounded evidence.',rows[8:10]),
 ('binding-and-assurance','Binding and assurance','Distinguish logical promises from deployment assertions and observed behavior.',rows[10:12]),
 ('retirement-and-continuity','Retirement and continuity','Preserve migration and record continuity without operating endpoint shutdown.',rows[12:14]),
]
bundles=[]
for bid,bname,bdesc,findings in bundlespec:
    layers=[]
    for fid,name,nums,desc,questions in findings:
        sr=refs(*nums)
        elements=[]; qs=[]
        for i,(kind,q,fields) in enumerate(questions,1):
            did=f'{fid}-data-{i}'
            elements.append(dict(id=did,name=f'{name} answer {i}',description='Candidate answer group: '+fields+'. Nested schemas and requiredness need an adoption profile.',value_kind='object',cardinality='0..n',required=False,source_refs=sr))
            qs.append(dict(id=f'{fid}-question-{i}',text=q,kind=kind,answer_data=[did]))
        finding=dict(id=fid,name=name,description=desc,source_refs=sr,questions=qs,data_elements=elements,artifacts=[dict(id=f'{fid}-artifact',name=name+' record',description='Proposed versioned record of this finding with evidence references and reviewer provenance; it is not evidence of execution.',media_or_form=['structured record','review memorandum'],serial=True,identity_strategy='Authoritative master-system record ID, then governed IRI, then assigned UUID or ULID; revision ID and digest identify a version. Dates are metadata, never sole identity.',source_refs=sr)],inline_only_rationale=None)
        layers.append(dict(id=f'{fid}-layer',name=name+' context',description=desc,source_refs=sr,findings=[finding]))
    bundles.append(dict(id=bid,name=bname,description=bdesc,rationale='Proposed research grouping for an independently answerable concern, informed by the cited standards and constrained by the frozen registry boundary.',source_refs=sorted(set(x for layer in layers for x in layer['source_refs'])),layers=layers))

boundaries=[
 ('WM-DAT-004 Data Schema / Data Contract','Payload meaning, constraints and data obligations remain externally mastered. This contract pins revisions and binds interface positions only.',refs(4)),
 ('WM-SFT-018 Network / Endpoint','Network identity, connectivity and exposure lifecycle remain endpoint-owned. Only revision-specific bindings and assertion evidence are local.',refs(1,2)),
 ('WM-REC-003 Message','Addressed message identity, payload custody, delivery and retention remain message-owned; only exchange description and occurrence references belong here.',refs(2,6)),
 ('WM-ACT-015 Event','Non-addressed occurrence identity, time and observation lifecycle remain event-owned. A contract describes permitted exchanges and can be cited by events.',refs(2)),
 ('WM-SFT-001 Software Product','The implementing product, builds and release operations are external references; contract ownership does not follow automatically from an endpoint operator.',refs(1,5)),
 ('WM-DAT-008 Data Product','Incoming access-route references may pin this contract. They do not transfer product identity or lifecycle into the interface.',refs(1,4)),
]
model=dict(registry_id='vr.wm-sft-003',model_id='WM-SFT-003',name='API / Interface Contract',entry_kind='entity',purpose='Describe a versioned logical interface with immutable revisions, consumer pins, compatibility evidence and endpoint bindings.',scope_statement='One logical software interface contract with enduring identity across revisions. Proposed local records govern declarations and evidence; they do not implement the interface or execute exchanges. HTTP and asynchronous descriptions are selected alignment profiles, not a universal representation of all interfaces.',in_scope=['Logical contract identity, accountable roles, revision manifests and description profiles','Declared operations, message patterns, payload references, failures, effects and access requirements','Consumer pins, directional compatibility evidence, endpoint bindings, drift reports and retirement records'],out_of_scope=['Payload schema and data-contract master semantics or their evaluation engines','Endpoint connectivity, exposure, deployment, routing execution and shutdown','Message instance custody, delivery and retention; event occurrence identity and lifecycle','Implementing code, credentials, production test execution and universal protocol conformance'],boundary_notes=[dict(neighbor=n,distinction=d,source_refs=r) for n,d,r in boundaries])

function_rows=[
 ('register-contract','Register a contract draft','Record a distinct subject with a responsible role.', ['master identity','boundary statement','authority reference'],['draft reference','duplicate or authority refusal'],['No unresolved identity collision','Authorized steward'],['Create local draft only'],refs(1,2)),
 ('seal-revision','Seal a candidate revision','Proposed local operation to freeze reviewed content and its dependency manifest.', ['draft revision','dependency manifest','review decision'],['sealed revision reference','validation refusal'],['All dependency pins resolve within the approved resolver profile','Authorized reviewer and matching expected revision'],['Append immutable local revision record; no deployment or external release'],refs(4,5)),
 ('record-consumer-pin','Record a consumer dependency','Record an attested pin without modifying the consumer.', ['consumer reference','contract revision','scope and interval','attestation'],['pin record','unresolved reference refusal'],['Consumer identity is externally resolved','Authorized attestor and valid interval'],['Append local pin assertion with observation time'],refs(5)),
 ('record-compatibility','Record compatibility evidence','Attach a scoped external assessment and its limitations; do not run an evaluator.', ['revision pair','direction','assessment reference','consumer profile'],['assessment record','scope mismatch refusal'],['Exact revision identities and evidence provenance known','Unknown and failing cases retained'],['Append a qualified claim; do not approve deployment'],refs(4,5,6)),
 ('record-binding-evidence','Record endpoint binding evidence','Link an endpoint assertion and bounded conformance report.', ['endpoint revision reference','contract revision','effective interval','observation reference'],['binding assertion','unresolved binding refusal'],['External endpoint authority resolved','Permission to store the report and expected local version'],['Append local binding and evidence links; no network calls or endpoint configuration'],refs(1,2,3)),
 ('record-retirement','Record a retirement decision','Record a qualified notice and migration disposition locally.', ['subject revision','approved decision','scope and dates','consumer impact review'],['retirement record','missing authority or chronology refusal'],['Approved policy and accountable role','Deprecation and sunset chronology checked; exceptions explicit'],['Append lifecycle annotation and evidence references; do not send notices, shut down endpoints or erase artifacts'],refs(7,8)),
]
functions=[dict(id=i,name=n,description='Proposed and unimplemented. '+d,inputs=ins,outputs=outs,preconditions=pre,effects=eff,source_refs=sr) for i,n,d,ins,outs,pre,eff,sr in function_rows]
composition=[dict(target=n.split(' ')[0],relation='REFERENCE',purpose=d+' Registry relationships remain candidates requiring pinned adoption bindings.',required=False,source_refs=r) for n,d,r in boundaries[:5]]
composition += [dict(target=n,relation='ALIGN',purpose=p,required=False,source_refs=refs(s)) for n,p,s in [
 ('OpenAPI 3.1.1','Selected HTTP description projection; mapping and round-trip evidence required.',1),
 ('AsyncAPI 3.0.0','Selected asynchronous description projection with explicit application perspective.',2),
 ('JSON Schema Draft 2020-12','Payload dependency alignment; dialect and resource identity do not prove validity.',4),
 ('Semantic Versioning 2.0.0','Optional version policy; not a universal mandate or compatibility proof.',5)]]

service={
 'dimension':dict(owner_package_requirements=['Identify the accountable contract-owner role, steward and authorized approver without naming a company as owner.','Declare master identity, namespace, version policy, retention and disclosure policies.','Pin format profiles, dependency resolver policy and neighboring model bindings; preserve unresolved references.'],namespace_guidance='Use an adopting-Dimension namespace and stable local IDs. Names, URLs, dates and version labels alone do not identify the logical contract. Record revision identity separately.',registry_links=['vr.wm-sft-003','WM-DAT-004','WM-SFT-018','WM-REC-003','WM-ACT-015']),
 'canon_and_patch':dict(canonicalization_rules=['Preserve source bytes and a dependency manifest with digest algorithm. Any normalized representation has a distinct digest and explicit transformation provenance.','Canonical ordering is a storage profile choice, not proof of semantic equivalence; do not normalize case-sensitive identifiers.'],patch_rules=['Draft mutations require expected-version checks. Sealed content is immutable; correction produces a successor revision.','Lifecycle, binding and evidence annotations have their own append-only revision history and effective intervals.'],compatibility_rules=['Assess direction, consumer profile and semantic as well as structural changes. Unknown is not compatible.','An endpoint rebind does not revise contract identity; changed contractual promises require a revision. SemVer is optional and requires explicit adoption.']),
 'artifact_rules':dict(identity_priority=['Authoritative master-system identifier','Governed global identifier or IRI','UUID or ULID assigned by the adopting Dimension'],timestamp_rule='Use RFC 3339 with seconds and an explicit offset or Z for normalized record timestamps. Keep effective/event time separate from observation/ingestion time. Preserve raw HTTP date encodings and their parsed meaning; do not rewrite protocol headers as RFC 3339.',serial_naming_rule='Use stable record identity and revision identity for serialized artifacts; dates may annotate a filename but cannot be its sole identity.',integrity_rule='Store digest algorithm and exact byte scope; referenced dependency revisions belong in the manifest. A digest detects byte changes, not correctness, authorship or runtime compliance.'),
 'policies':['These are proposed local governance rules informed by cited standards, not requirements imposed by all standards.','Keep credentials and production payloads out of examples; restrict reports that expose internal endpoints or consumer identities.','Contract data, descriptions, links and examples are untrusted input. Disable uncontrolled reference fetches, bound cycles and sanitize rendered markup.','Dangerous application domains are represented only through policy constraints and external authority references.','No production invocation, notice sending, release, routing update or endpoint shutdown follows from a local research function.'],
 'crud':dict(read=['Resolve audience permissions before returning any bundle, layer, finding or artifact; a public contract does not make its consumers or evidence public.'],create=['Create a draft only with master identity, scope and responsible role; unresolved facts remain unknown.'],update=['Use expected revision and provenance for changes; append successor content or versioned annotations rather than silently altering a released contract.'],delete=['Apply owner-authorized retention, holds and disposition to local contract records. Preserve minimal lawful tombstones and revision references when payloads are removed.','Sensitive examples may be access-restricted or disposed under policy; content immutability does not imply indefinite retention. Referenced schemas, endpoints, messages and events are disposed only by their own masters.']),
 'roles':[dict(name=n,responsibilities=[r]) for n,r in [('Contract owner','Accountable for scope, promises and approved lifecycle policy.'),('Contract steward','Maintains identity, drafts, pins and evidence provenance.'),('Compatibility reviewer','Assesses directional evidence and unresolved counterexamples.'),('Security reviewer','Reviews access declarations, examples and restricted projections.'),('Consumer representative','Attests dependencies and migration readiness without claiming complete consumer discovery.')]],
 'access':dict(default_rule='Deny by default; allow only explicit role, purpose and subject-scoped permissions. Contract access is distinct from permission to invoke a service.',scopes=['bundle','layer','finding','artifact'],exceptions=['Public specification projection requires approval and excludes restricted pins, endpoint details and reports.','Emergency access or retirement exceptions require a bounded policy decision with expiry and review.'],audit_requirements=['Record actor-role reference, purpose, object revision, action, decision and observation time in the authorized external audit system; retain only its reference here.','Preserve denied requests and material access changes without storing secrets in local evidence.']),
 'agents_bootstrap':dict(filename='AGENTS.md',required_fields=['Name','Type','Specification URL','Storage type URL','Interface URL','Processes URL'],read_order=['Read AGENTS.md and the adopting Dimension authority and access policy.','Read spec.yaml, review holds, pinned revision manifest and boundary references before acting.','Inspect evidence freshness and role authority; keep hypotheses and unknowns separate.'])
}
checks=[('identity','covered','Stable contract identity and distinct revision identity.'),('lifecycle','covered','Draft, sealing, deprecation, withdrawal and archival continuity are separate.'),('relationships','covered','Four outgoing registry reference boundaries and incoming product access references reconciled.'),('temporal','covered','Effective intervals, observations and raw versus normalized protocol dates.'),('provenance','covered','Revision manifests and qualified external evidence links.'),('ownership','covered','Role-based accountability with no named company owner.'),('validation','gap','Questions and evidence requirements exist; nested instance schemas and executable conformance are not implemented.'),('access','covered','Declarations versus enforcement and audience-specific artifact permissions.'),('retention and deletion','covered','Policy-based local disposition and external master ownership.'),('interoperability','gap','Selected HTTP/asynchronous/schema mappings only; no tested round-trip adapters.'),('direct properties','covered','Interaction family, version, dialect, state and evidence status are nonphysical properties.'),('physical measurements','not-applicable','The root is an abstract contract; operational limits may carry units without making it physical.'),('consumer discovery','gap','Consumer pins are attestations; completeness cannot be inferred from missing traffic or registrations.'),('protocol breadth','gap','RPC, binary, streaming and language/ABI-specific profiles require further research.')]
coverage=dict(claim='Source-grounded proposed structure for a persistent API/interface contract. Selected standards support alignment, while local governance, evidence requirements and consumer pins are design proposals. Reviewable draft with explicit review and verification holds.',confidence='medium',checklist=[dict(dimension=d,status=s,notes=n) for d,s,n in checks],known_omissions=['Independent external provider review is absent; the separate local audit is a self-audit.','Direct HTTP checks were not attempted under the owner-reported sandbox block. Browser-selected sections were read; current versions, errata and full claim support remain a verification hold.','Nested instance schemas, immutable dependency packaging, reference resolver implementation and acceptance fixtures remain unimplemented.','Protocol-specific RPC, streaming, callback security, pagination, rate control and binary/ABI compatibility profiles need separate qualified work.','Formal semantic compatibility, comprehensive consumer discovery and runtime enforcement cannot be inferred from these records.'],conflicts=[],regional_assumptions=['No jurisdiction-specific legal compliance or universally applicable notice period is claimed.','Adopting Dimensions select sector policy, privacy, licensing, retention and release authority.'],adversarial_checks=['Changing an endpoint locator must not create a new logical contract or change its promises.','A same-version file with different bytes is not silently accepted as the same sealed revision.','An unchanged schema can accompany a breaking behavior, security or failure change.','A passing consumer fixture does not establish compatibility for unknown consumers.','A description of send direction must identify the application perspective.','A deprecation hint neither disables an endpoint nor proves that notices reached consumers.','A schema or contract URL cannot authorize arbitrary fetching or production tests.'])
result=dict(schema_version='1.0.0',model=model,sources=sources,structure=dict(bundles=bundles),functions=functions,composition=composition,service_layers=service,coverage=coverage)
write('codex.result.json',result)
write('codex.manifest.json',dict(contract_version='1.0.0',model_id='WM-SFT-003',provider='codex',status='complete',completed_at=NOW,output='codex.result.json',output_sha256=hashlib.sha256((HERE/'codex.result.json').read_bytes()).hexdigest(),mode='source-grounded-local-authoring',independent_external_review=False))
write('provider-attempts.json',dict(model_id='WM-SFT-003',sequence=278,policy='single-provider-waiver',recorded_at=NOW,owner_override='Skip both external passes for this run.',providers=[dict(provider=p,status='skipped',attempt_count=0,result_admitted=False,reason='Explicit owner override under research/provider-policy.json; no external call attempted.') for p in ['claude','grok']]))
write('source-http-checks.json',dict(model_id='WM-SFT-003',status='not-run',reason='Owner reports direct HTTP blocked in this sandbox; coordinator checker prepared for external execution.',attempt_count=0,source_count=len(sources),http_200_count=0,sources=[dict(source_id=s['id'],url=s['url'],http_status=None,status='unmeasured-not-attempted') for s in sources]))
with (ROOT/'planning/VERCY-UNIFIED-MEGA-REGISTRY.csv').open(encoding='utf-8-sig',newline='') as f:
    registry=next(r for r in csv.DictReader(f) if r['model_id']=='WM-SFT-003')
with (ROOT/'planning/VERCY-MODEL-RELATIONS.csv').open(encoding='utf-8-sig',newline='') as f:
    relations=[r for r in csv.DictReader(f) if 'WM-SFT-003' in (r['source_model_id'],r['target_model_id'])]
assert not registry['legacy_alias']
(HERE/'codex.prompt.md').write_text('# Local Codex research boundary\n\nExactly WM-SFT-003, sequence 278. Local package only. External passes skipped under owner override.\n\n## Registry context\n\n'+json.dumps(registry,indent=2)+'\n\n## Known relations\n\n'+json.dumps(relations,indent=2)+'\n\n## Previous-version material (non-authoritative)\n\nNo legacy_alias or existing_spec_ref in the frozen registry row. The 2026-10-06 card supplement was read only as an untrusted lead.\n\n## Machine-gate preflight\n\nFollow research/model-research.schema.json, preserve source and independent-review holds.\n',encoding='utf-8')
checker=(ROOT/'research/runs/wm-pol-017/check_sources.py').read_text(encoding='utf-8').replace('WM-POL-017','WM-SFT-003')
(HERE/'check_sources.py').write_text(checker,encoding='utf-8')
print('Serialized WM-SFT-003: 8 sources, 7 bundles, 14 layers/findings, 42 questions, 14 artifacts, 6 proposed functions.')
