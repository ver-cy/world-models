"""Serialize the completed local no-tools assessment and validate its schema."""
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
def write(name,value):
    (HERE/name).write_text(json.dumps(value,ensure_ascii=True,indent=2)+'\n',encoding='utf-8')
freeze=read('audit-freeze.json')
for name,expected in freeze['sha256'].items():
    assert digest(HERE/name)==expected, name
assert digest(ROOT/'tools/adjudicate_model_research.py')==freeze['adjudication_tool_sha256']
decisions=[
('Root identity','accepted with profile qualification','The root persists as one declared strain or isolate subject. Registry standalone-mm is a record-plane designation, not the schema entry kind. Exact profile-level split and equivalence rules remain a conformance hold.'),
('Taxonomy versus subject','separated','Taxon references carry authority and release; a shared name cannot merge isolates. Taxonomic reclassification changes an assertion without automatically changing subject identity.'),
('Origin and derivation','accepted','Origin and lineage questions preserve specimen links, event precision, uncertain equivalence and separate derivative identity. They do not copy material-processing histories or infer inherited properties.'),
('Identification authority','qualified','Recognition records report method categories, evidence, limitations and review status. The unreviewed supplement cannot impose sequencing as a universal identity criterion.'),
('Properties and behaviour','accepted at descriptive level','Properties and traits preserve observation scope, units where relevant, provenance and uncertainty. The draft supplies no biological parameters, manipulation instructions or optimization targets.'),
('Host and disease association','separated','Host association, occurrence and causal interpretation are not merged into a pathogen boolean. The questions demand evidence and limitations and do not diagnose or infer outbreaks.'),
('Holding and sequence identifiers','qualified','Collection and sequence accessions remain scoped references. A catalogue link does not establish viable stock, current custody, ownership or subject equivalence by itself.'),
('Risk and operational authority','separated','Risk assertions require jurisdiction, authority, effective time and version. The WHO overview supports case-specific assessment, not a risk table or automatic containment assignment. Missing status remains unknown.'),
('Access and benefit sharing','conditional','Article 6 is used to ask for applicable profiles and evidence. The result does not extend one instrument to every material or sequence use; exemptions and changed purpose need recorded review.'),
('Neighbor ownership','accepted as proposed references','The frozen ledger has no declared relations. Optional taxon, specimen, sequence, disease and repository links leave each target lifecycle external and do not claim reviewed runtime bindings.'),
('Proposed functions','accepted as record operations only','All six operations have scoped role and evidence preconditions, revision checks for mutation and refusal outcomes. None identifies material experimentally, assigns risk, grants rights, transmits data or changes physical custody.'),
('Retention and artifact identity','accepted with implementation hold','Opaque identifiers and versioned evidence support continuity. Lawful erasure and minimal tombstones qualify history retention; local deletion is not biological disposal. Required field-group types remain unimplemented.'),
('Source support and version assurance','limited','Eight primary references support a research design, with selected sections reviewed. The evidence admits neither full WHO manual review nor current national profiles, pinned live datasets or measured direct HTTP success.'),
('Independent review','waived and held','This separate semantic phase is a local Codex self-audit of frozen input. Claude and Grok were skipped; no agreement or independence can be inferred from the deterministic comparison or audit.'),
]
holds=[
'Independent external review is absent under the owner-authorized single-provider waiver. Claude and Grok were skipped; the separate local Codex no-tools self-audit is not an independent second-provider review.',
'Live source and version verification remains incomplete. Direct HTTP checks were not attempted because the owner states sandbox networking blocks them: zero attempts and zero measured HTTP 200 responses. The coordinator must run check_sources.py and review redirects, versions and claim support; selected browser readings are documented in source-review.md.',
'Organism and jurisdiction profiles require qualified review, including strain/isolate identity rules, fungal and protist nomenclature, nonviral acellular boundaries, national risk listings, privacy, rights, access terms and sequence-information obligations. No operational biosafety, clinical or legal certification is claimed.',
'Nested instance schemas, profile-specific required fields, controlled assertion states, pinned neighbor bindings, tested metadata/provenance mappings and adversarial conformance fixtures remain incomplete. All six functions are proposed record operations, not implemented services.',
]
plan=dict(base_provider='codex',confidence='medium',coverage_claim='Bounded source-grounded design for one explicitly scoped microbial strain or isolate record. Identity, safe characterization, evidence, external holdings and governance references are covered as a reviewable draft; independent review, source pins, profile applicability and executable instance conformance remain open.',boundary_decision=dict(entry_kind='entity',status='accepted',rationale='A persistent strain or isolate subject with explicit granularity is the root. Taxa, physical samples, sequences, disease, communities and repositories retain separate identity. The registry standalone-mm value classifies the record plane; profile-specific equivalence rules remain deferred.'),add_findings=[],add_functions=[],merge_service_layers=True,decisions=[dict(concept=c,disposition=d,rationale=r) for c,d,r in decisions],critical_conflicts=[],publication_holds=holds,deferred_research=['Restore independent external review before any canonical or publishable-draft promotion.','Run direct source checks outside the sandbox and pin relevant taxonomy/schema versions; review full authoritative biosafety and applicable legal profiles.','Define and test strain/isolate identity, uncertain mixtures, derivatives, disputed taxonomy, unavailable holdings, restricted host context and lawful erasure fixtures with nested schemas.','Validate neighbor bindings and loss-aware metadata/provenance mappings for organism-specific profiles.'])
Draft202012Validator(PLAN_SCHEMA).validate(plan)
write('synthesis-plan.json',plan)
memo='''# Separate local no-tools adversarial audit

- Model: WM-LIV-007, sequence 388
- Auditor: Codex, local self-audit; not independent external review
- Input: frozen audit-evidence-pack.json and result already authored/read in this session
- Mode: a separate semantic assessment after freeze, with no tools, commands,
  browsing or new facts during that assessment
- Outcome: accepted as a reviewable draft with zero critical conflicts

The assessment covered all 12 findings, all 36 questions and their candidate
answer groups, 12 artifacts, six proposed functions, composition and all eight
service sections. The strongest challenge was the combined strain/isolate
boundary. Declared granularity and conservative identity matching make an
entity defensible for this research draft, but profile-specific uniqueness,
equivalence and split rules must precede instance validation.

Identity and taxonomy stay separate; origin and lineage do not establish
equivalence from similarity. Recognition and property questions preserve
method category, scope and uncertainty. Host associations and biological traits
are contextual evidence claims; no diagnostic or biological action follows.
Holding attestations do not establish viable stock or transfer permission.
Risk assertions retain jurisdiction and authority and do not select containment.
Rights questions retain conditional applicability instead of assuming a treaty
is universal. Record continuity permits lawful payload erasure.

All six functions record or project evidence locally, with refusal conditions.
Candidate field groups are not executable instance schemas. Source overview
material supports the proposed inquiry surface but cannot establish operational
conformance, current national rules or verified taxonomy placements. The source
hold correctly distinguishes browser reading from zero attempted direct HTTP
checks. No facts or nodes were added from waived providers.

The plan records 14 concrete dispositions, four substantive publication holds
and four deferred research items. The deterministic synthesizer may add the
standard waiver hold. No tool was used during the semantic assessment; tools
were resumed only to serialize and validate this completed assessment.
'''
memo+='\nFrozen result SHA-256: '+freeze['sha256']['codex.result.json']+'\n\nFrozen evidence pack SHA-256: '+freeze['sha256']['audit-evidence-pack.json']+'\n'
(HERE/'no-tools-audit.md').write_text(memo,encoding='utf-8')
write('adjudication-run.manifest.json',dict(contract_version='1.0.0',model_id='WM-LIV-007',provider='codex',provider_model='local Codex self-audit',provider_mode='single-provider-waiver',active_providers=['codex'],waived_providers=['claude','grok'],started_at=freeze['frozen_at'],completed_at=datetime.now(timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ'),tools_enabled=[],status='complete',return_code=0,input_sha256=digest(HERE/'audit-evidence-pack.json'),output='synthesis-plan.json',output_sha256=digest(HERE/'synthesis-plan.json'),audit_memo='no-tools-audit.md',audit_memo_sha256=digest(HERE/'no-tools-audit.md'),independent_external_review=False,method='Local semantic assessment followed by serialization and PLAN_SCHEMA validation using tools/adjudicate_model_research.py helpers. The external-provider CLI was not invoked.'))
print('Frozen evidence intact; local no-tools plan valid; zero critical conflicts.')
