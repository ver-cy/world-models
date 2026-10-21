"""Serialize completed no-tools audit decisions and validate the local plan."""
import hashlib
import json
import sys
from datetime import datetime, timezone
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
sys.path.insert(0,str(ROOT/'tools'))
from adjudicate_model_research import PLAN_SCHEMA
from jsonschema import Draft202012Validator

def read(name):
    return json.loads((HERE/name).read_text(encoding='utf-8'))

def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()

def write(name,value):
    (HERE/name).write_text(json.dumps(value,ensure_ascii=True,indent=2)+'\n',encoding='utf-8')

freeze=read('audit-freeze.json')
for name, expected in freeze['sha256'].items():
    assert digest(HERE/name)==expected, 'Frozen evidence changed: '+name
assert digest(ROOT/'tools/adjudicate_model_research.py')==freeze['adjudication_tool_sha256']

decisions = [
    ('Event versus item and activity', 'accepted', 'The root describes creation of one output version, not the persistent item or duration of an extraction run. Unknown activity or time does not justify fabricating those values.'),
    ('Registry parent and source authority', 'qualified', 'WM-MEM-002 is a required externally mastered output reference. The standalone-mm registry plane is not the subject-kind enum. No relation-ledger row or legacy alias exists; proposed neighbor bindings are not externally ratified edges. Registry provenance text is historical metadata, not evidence of external review for this run.'),
    ('Failed and disputed creation claims', 'separated', 'A failed activity with no created output is outside the occurrence model. A reported occurrence may carry disputed or missing receipt evidence; consumers must not treat that report state as proof that an item exists.'),
    ('Batch and co-generation', 'accepted with qualification', 'One event root identifies one output version and can reference batch context. PROV uniqueness is scoped to entity and activity; simultaneous co-generation by multiple activities is not prohibited or collapsed into a false universal one-activity constraint.'),
    ('Transport duplicate and replay', 'separated', 'CloudEvents source and id can distinguish redelivery, but neither message acknowledgment nor equal payload proves creation or establishes exactly-once persistence. Explicit occurrence and item-version identities remain necessary.'),
    ('Lineage and imported records', 'accepted', 'Inputs require output-specific influence evidence rather than assuming every used input derived every output. Original formation, replica transport and creation of a new local version remain distinct; absent source evidence is visible.'),
    ('Time and report state', 'accepted', 'Formation, observation and ingestion times are separated. Unknown event time, clock discrepancy and causal consistency limits survive projection. Corroboration is an evidence state and does not imply trust or permission.'),
    ('Confidence semantics', 'accepted with hold', 'Target, metric, value, evaluator and calibration limits make the proposed descriptor inspectable. Optional and unknown confidence are legitimate. The pack provides no calibrated probability model or universal truth scale.'),
    ('Review and authority ownership', 'separated', 'Decision, trust, quarantine, sharing and retention records remain references. Historical formation authority is not current recall permission. The proposed functions only record evidence or prepare local views.'),
    ('Correction and disposal', 'accepted with policy dependency', 'Stable occurrence identity and report revisions are distinct from new item versions. Expected-revision checks prevent silent overwrite. Minimum lawful provenance and disposal rules constrain retained history; no perpetual personal-data retention follows from versioning.'),
    ('Security and privacy', 'bounded', 'Untrusted inputs stay data, concerns stay at policy level and external owners retain investigation and enforcement. Event metadata, selectors and equality-revealing digests need controlled views even if the item is readable.'),
    ('Sources and standards', 'limited', 'Seven primary records support selected conceptual distinctions across four organizations. Browser-mediated access is not a direct HTTP measurement or complete current-version audit. The source ledger discloses discovery failures, a pending DQV edition pin and the historical NIST baseline.'),
    ('Instance conformance and operational claims', 'deferred', 'The candidate object fields and functions are research proposals, not executable schemas. Nested constraints, neighbor pins, permission implementation, mappings and adversarial fixtures remain open before runtime adoption.'),
    ('Independent review', 'waived and held', 'Claude and Grok have zero attempts for this run. This separate phase is a Codex self-audit of frozen evidence and cannot substitute for an independent provider or justify canonical promotion.'),
]
holds = [
    'Independent external review is absent. Claude and Grok were skipped with zero attempts under the owner-authorized single-provider waiver. The separate Codex no-tools self-audit is not an independent second-provider review.',
    'Direct HTTP source checks were not attempted because of the sandbox restriction; statuses and response hashes are unmeasured. Selected browser content supports the cited concepts, but current versions, errata, exact DQV edition and licensing checks remain open. Run check_sources.py outside the sandbox and separately verify claims and versions.',
    'Adopting profiles must establish applicable authority, tenant scope, retention, disclosure rules, creation-receipt semantics and confidence calibration limits. No legal-compliance, factual-truth or exactly-once persistence assurance is provided.',
    'Concrete nested instance schemas, pinned neighbor bindings, executable PROV-O/DQV/CloudEvents mappings and adversarial conformance fixtures remain incomplete. Proposed operations are unimplemented and cannot be used as runtime certification.',
]
plan=dict(base_provider='codex',confidence='medium',coverage_claim='Source-grounded proposed structure for one agent-memory formation occurrence, with separate occurrence, report, activity and output-version identities. Separate local no-tools self-audit completed. Reviewable draft with source-verification, profile, executable-conformance and independent-review holds.',boundary_decision=dict(entry_kind='event',status='accepted',rationale='The subject is the occurrence completing creation of one memory-item version, described through a separately revisable record. The registry parent identifies the item reference and does not make an event an entity subtype. Generating activities and persistent memory lifecycle remain separately mastered.'),add_findings=[],add_functions=[],merge_service_layers=True,decisions=[dict(concept=c,disposition=d,rationale=r) for c,d,r in decisions],critical_conflicts=[],publication_holds=holds,deferred_research=['Restore independent provider review before any canonical or publishable-draft promotion.', 'Verify source reachability, response integrity, editions, errata, licensing and selected claims; do not close semantic gates on HTTP success alone.', 'Implement and test instance schemas and mappings with replay, batch outputs, simultaneous co-generation, denied lineage, unknown time, ambiguous writes, imported replicas, stale corrections and disposal scenarios.', 'Develop adopting profiles for creation evidence, calibration, authorization and scoped retention using qualified review.'])
Draft202012Validator(PLAN_SCHEMA).validate(plan)
write('synthesis-plan.json',plan)
memo='''# Separate local no-tools adversarial audit

- Model: WM-MEM-006; sequence 96
- Auditor: Codex local self-audit, not an independent provider
- Frozen result SHA-256: {result_hash}
- Frozen evidence pack SHA-256: {pack_hash}
- Mode: separate semantic assessment after freeze. No tools, file reads, commands, browsing or new facts during the assessment. Tools resumed only to serialize and validate these decisions.
- Outcome: accepted as a noncanonical reviewable draft; zero critical conflicts

The assessment covered all six bundles, twelve layers and findings, forty-eight questions and their candidate data, twelve artifacts, six functions, composition links and all eight service sections. It used the already available frozen result and source review.

The main challenge was whether the root models creation, an extraction run, a memory item or a report. The proposed boundary distinguishes these identities. A report may be disputed without asserting a second real occurrence. A failed attempt without output belongs to an activity record. Receipt evidence is needed before corroboration; a transport acknowledgment is insufficient. One output per event is a local profile choice, not a universal PROV restriction. Simultaneous co-generation remains representable through activity references.

The parent item reference does not authorize inheritance of item lifecycle. Other links are proposed contextual references because the relation ledger has no rows for this model. The registry's historical provenance wording cannot be counted as a current external provider pass. No legacy specification or supplement exists to reconcile.

The input questions avoid assuming all available context influenced the output. Method declarations preserve unknown configuration and nondeterminism. Confidence descriptors separate metric meaning and assessed target from evaluator claims. Calibration remains a gap; an unqualified number must not become a truth probability or grant. Review, quarantine, conflict and sharing decisions retain external ownership.

The time questions distinguish formation from observation and ingestion, preserving unknowns and clock limitations. Description correction requires revision evidence and does not undo an occurrence or create a new item version. Retention rules permit removal of sensitive lineage and restrict surviving history; versioning is not a perpetual retention mandate. Functions only write description evidence or produce local permitted views.

Seven admitted primary sources support conceptual alignments, not the domain-specific hierarchy itself. Direct HTTP was not attempted and no measured response exists. Browser content, selected dated baselines and an unresolved DQV edition pin cannot establish complete current-version assurance. Schema validity establishes research structure, not source truth or executable instance conformance.

Fourteen dispositions, four explicit publication holds and four deferred research items are serialized in the plan. The synthesizer adds its mandatory waiver hold. No nodes from waived providers are added. The separate self-audit cannot close the independent-review hold.
'''.format(result_hash=freeze['sha256']['codex.result.json'],pack_hash=freeze['sha256']['audit-evidence-pack.json'])
(HERE/'no-tools-audit.md').write_text(memo,encoding='utf-8')
write('adjudication-run.manifest.json',dict(contract_version='1.0.0',model_id='WM-MEM-006',provider='codex',provider_model='local Codex self-audit',provider_mode='single-provider-waiver',active_providers=['codex'],waived_providers=['claude','grok'],started_at=freeze['frozen_at'],completed_at=datetime.now(timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ'),tools_enabled=[],status='complete',return_code=0,input_sha256=digest(HERE/'audit-evidence-pack.json'),output='synthesis-plan.json',output_sha256=digest(HERE/'synthesis-plan.json'),audit_memo='no-tools-audit.md',audit_memo_sha256=digest(HERE/'no-tools-audit.md'),independent_external_review=False,method='Local no-tools semantic assessment followed by serialization and PLAN_SCHEMA validation using tools/adjudicate_model_research.py helpers; its external-provider CLI was not invoked.'))
print('Frozen evidence intact; no-tools audit plan valid; no critical conflicts.')
