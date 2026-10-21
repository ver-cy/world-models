"""Serialize the completed no-tools assessment; validate without external calls."""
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

def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()

def write(name,value):
    (HERE/name).write_text(json.dumps(value,ensure_ascii=True,indent=2)+'\n',encoding='utf-8')

freeze=json.loads((HERE/'audit-freeze.json').read_text(encoding='utf-8'))
for name,expected in freeze['sha256'].items():
    assert digest(HERE/name)==expected, 'Frozen evidence changed: '+name

decisions=[
 ('Persistent index boundary','accepted','Logical index identity persists across rebuilds. Generation, physical bytes and refresh activities remain separate; the registry standalone-mm value is not a subject-kind enum.'),
 ('Dataset parent and neighbor references','qualified','Dataset is a candidate catalog alignment, not imposed lifecycle inheritance. The empty relationship ledger does not ratify proposed passage, recall, context, grant, retention and grounding edges.'),
 ('Empty and lexical-only profiles','accepted','The result permits an intentionally empty corpus and explicitly conditional vector representation. No embedding is mandatory for lexical-only profiles.'),
 ('Passage source coordinates','accepted with binding qualification','Passage revision, source representation and coordinate convention must be resolved. Whole-document indexing is allowed; passage master lifecycle remains external.'),
 ('Encoder-space compatibility','qualified','The design requires pinned document and query encoder revisions plus compatibility evidence. Dimensions and a similarity metric alone do not prove common semantics; this is a local design inference.'),
 ('Query evidence and downstream ownership','separated','Capability metadata does not own actual recall events, context assembly or grounding. Scores and relevance are not truth or proof of answer support.'),
 ('Refresh completion and visibility','separated','Watermarks, ingestion receipts and reader-visible state are distinct. Failed and out-of-order changes remain explicit; one API example does not establish distributed consistency.'),
 ('Generation release and recovery','qualified','The index records external activation and restoration evidence with revision and authorization checks. A prior generation cannot bypass current denial or withdrawal rules.'),
 ('Filters and authority','separated','Search filters and copied labels are not grants. Current external policy evidence governs disclosure of hits, snippets, scores and counts; missing evidence is denied.'),
 ('Suppression, preservation and erasure','separated','Serving denial, retention holds and physical removal evidence are distinct. Tombstones do not prove erasure and revision history does not justify indefinite retention of restricted payloads.'),
 ('Evaluation scope','qualified','External evaluation is bound to generation, task, query set, judgments and conditions. Thresholds and multilingual or tenant generalization require adopting-profile evidence.'),
 ('Proposed metadata functions','accepted as unimplemented','All six functions record definitions or external evidence. They do not compute embeddings, execute search, change live serving endpoints, make access decisions or delete source masters.'),
 ('Candidate fields and artifacts','deferred for execution','Stable artifact IDs and timestamp rules are adequate research context. Optional object groups, conceptual mappings and proposed operations are not executable instance schemas or conformance proof.'),
 ('Primary evidence and source limits','limited','Selected primary content from nine URLs supports a bounded design. Abstract-only access guidance, unpinned edition details and unattempted direct HTTP checks remain visible limitations.'),
 ('Independent review','waived and held','Neither waived provider supplied a result. This separate Codex no-tools self-audit cannot establish provider agreement or replace independent second-provider review.'),
]
plan={
 'base_provider':'codex','confidence':'medium',
 'coverage_claim':'Source-grounded proposed context for one persistent retrieval index and its versioned generations, covering corpus bindings, lexical and conditional vector profiles, refresh evidence, policy bindings and external assurance. Local no-tools self-audit is complete. Independent review, direct source verification, adoption profiles and executable conformance remain holds; this is a noncanonical reviewable draft.',
 'boundary_decision':{'entry_kind':'entity','status':'accepted','rationale':'The logical index persists across representation changes and generation releases. It owns index definition and evidence records, while source datasets, passages, encoder execution, recall events, context assembly and policy decisions remain external. The registry Dataset parent is retained as a qualified alignment.'},
 'add_findings':[],'add_functions':[],'merge_service_layers':True,
 'decisions':[dict(concept=c,disposition=d,rationale=r) for c,d,r in decisions],
 'critical_conflicts':[],
 'publication_holds':[
  'Independent external review is absent under the owner-authorized single-provider waiver. Claude and Grok were skipped with zero attempts; the separate local Codex no-tools self-audit is not independent second-provider review.',
  'Direct HTTP and source-version verification remains incomplete. Nine URLs supplied selected readable web-service evidence, but direct requests were unattempted under the owner-reported sandbox restriction: zero measured responses, not nine failed sources. Coordinator check_sources.py is prepared. NIST SP 800-162 was read only at abstract level; Web Annotation edition and other source errata/currentness require verification.',
  'Corpus-specific rights, access, retention, residency, embedding compatibility, segmentation, hybrid retrieval and distributed consistency profiles require qualified adoption review. No universal relevance, deletion or legal-compliance guarantee is claimed.',
  'Nested instance schemas, pinned neighbor bindings, runtime mappings, conformance fixtures and adversarial tests remain incomplete. The proposed local operations and quality evidence contracts are unimplemented; no operational or benchmark result is claimed.'
 ],
 'deferred_research':[
  'Have the coordinator verify all source URLs, editions, redirects and body integrity; review full access-control guidance and relevant errata.',
  'Develop typed instance bindings and fixtures for empty and lexical-only indexes, source edits, incompatible encoders, partial refresh, stale policies, revocation during rollback and disposal with retained copies.',
  'Validate profile-specific multilingual segmentation, hybrid ranking, approximation quality, distributed visibility and applicable rights and retention rules.',
  'Restore independent external review before any canonical or publishable-draft promotion.'
 ]}
Draft202012Validator(PLAN_SCHEMA).validate(plan)
write('synthesis-plan.json',plan)
write('adjudication-run.manifest.json',{'contract_version':'1.0.0','model_id':'WM-MEM-014','provider':'codex','provider_model':'local Codex self-audit','provider_mode':'single-provider-waiver','active_providers':['codex'],'waived_providers':['claude','grok'],'started_at':freeze['frozen_at'],'completed_at':datetime.now(timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ'),'tools_enabled':[],'status':'complete','return_code':0,'input_sha256':digest(HERE/'audit-evidence-pack.json'),'output':'synthesis-plan.json','output_sha256':digest(HERE/'synthesis-plan.json'),'audit_memo':'no-tools-audit.md','audit_memo_sha256':digest(HERE/'no-tools-audit.md'),'independent_external_review':False,'method':'Separate local semantic assessment, then serialization and validation using tools/adjudicate_model_research.py PLAN_SCHEMA. External-provider CLI not invoked.'})
print('Frozen evidence intact; local adjudication plan valid; zero critical conflicts.')
