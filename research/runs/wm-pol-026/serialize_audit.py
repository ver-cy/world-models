"""Record the completed no-tools assessment; this script does no research."""
import json
from pathlib import Path

HERE=Path(__file__).resolve().parent
ROOT=HERE.parents[2]
freeze=json.loads((HERE/'audit-freeze.json').read_text(encoding='utf-8'))
decisions=[
 ('Persistent declaration boundary','accepted','The declaration persists across messages and revisions. Clearance acts are scoped evidence and external references, not a second root or an owned border-management process. Entity is an appropriate semantic kind; standalone-mm is a registry-plane label.'),
 ('Parent and neighboring masters','qualified','The registry parent remains an alignment. No relation-ledger row mandates inheritance or containment. Goods, parties, authority acts and review cases retain their own masters, and no function operates those external lifecycles.'),
 ('Official and provisional identity','accepted','Draft and non-electronic forms can use provisional local identity. Issuer-qualified official identity takes priority when available. This avoids the supplement assumption that every instance has an official movement reference.'),
 ('Commodity code versus line identity','corrected from untrusted lead','Local lines retain stable identities and sequence mappings. Classification codes identify commodity classes and cannot distinguish two declaration lines in the same class.'),
 ('Origin and valuation assertions','accepted with qualification','Origin differs from dispatch location. Preference claims, accepted treatment, declared value and assessed value remain attributed, potentially conflicting assertions. No binding rule evaluation or tariff computation is implemented.'),
 ('Lifecycle and monetary finality','separated','Technical receipt, acceptance, release, physical exit, discharge and final monetary determination are separate evidence states. Mixed line states and remaining obligations prevent a blanket clearance flag from silently implying completion.'),
 ('Amendment and concurrency','accepted','A proposed local revision is not an effective official amendment. Source identity, expected revision, original messages and authority disposition prevent a late-arriving message from silently overriding a legally controlling assertion.'),
 ('Policy controls and restriction handling','accepted within limited scope','The draft records policy basis, permit scope, unresolved restrictions and attributed control outcomes. It contains no operational control tactics or directions for controlled-item movement. Missing evidence never grants permission.'),
 ('Local function authority','accepted as unimplemented proposals','All six functions operate on local context, evidence or proposed views with authority and revision preconditions plus refusal outputs. None files a declaration, transfers money, issues a guarantee or releases goods.'),
 ('Confidentiality and retention','qualified','The service rules require an adopting legal profile, scoped disclosure, lawful holds and minimised disposal. Treaty exchange confidentiality is not generalised into a universal privacy regime, and historical continuity does not require perpetual personal-data storage.'),
 ('Source currency and implementation','held','Selected official browser text supports conceptual distinctions, but direct HTTP has not been run. The EUCDM page has inconsistent version labels, and current consolidated legal texts and transitions are not established. These limits prohibit operational or current-law certification.'),
 ('Question and data-schema completeness','accepted as research only','All 48 questions elicit distinct declaration context. Optional candidate object groups are insufficient for executable instance validation, and mappings and national profiles remain unimplemented. This is an explicit conformance hold rather than a critical contradiction in the research draft.'),
 ('Provider assurance','waived and held','Only Codex supplied evidence. This frozen local no-tools self-audit is a separate phase, not an independent provider result. No agreement with skipped providers or canonical completeness may be claimed.'),
]
plan=dict(base_provider='codex',confidence='medium',coverage_claim='Source-grounded reviewable draft for one persistent customs declaration, with line-scoped assertions and qualified clearance evidence. A separate frozen no-tools local self-audit found no critical conflicts. Source/version checks, current legal profiles, independent review and executable conformance remain open; no operational or universal legal completeness is claimed.',boundary_decision=dict(entry_kind='entity',status='accepted',rationale=decisions[0][2]),add_findings=[],add_functions=[],merge_service_layers=True,decisions=[dict(concept=c,disposition=d,rationale=r) for c,d,r in decisions],critical_conflicts=[],publication_holds=[
 'Independent external review is absent under the owner-authorised single-provider waiver. Claude and Grok were skipped with zero attempts; the separate local Codex no-tools self-audit is not independent review.',
 'Source and version verification is incomplete. Eight official pages were readable through browser retrieval, but direct HTTP checks were not attempted because of the sandbox restriction; zero HTTP 200 responses were measured. The coordinator must run check_sources.py. EUCDM page labels 7.0.11 and 7.0.1 conflict; current consolidated legal texts, transitions and exact schema releases remain unverified.',
 'Treaty implementation, jurisdiction, procedure, legal authority, exceptions, restrictions, deadlines, financial effects, remedies, licensing and records/privacy obligations require qualified profile review before operational use. No filing, legal-compliance or clearance certification is provided.',
 'Nested instance schemas, pinned external masters, national message/code-list profiles, exact WCO/EUCDM mappings and adversarial conformance fixtures remain incomplete. All six local functions are proposed and unimplemented.'
],deferred_research=[
 'Verify current legal instruments, amendments and transitional application for each adopting customs territory; resolve the EUCDM version conflict against released schemas and legal data requirements.',
 'Create profile-specific nested schemas and conformance fixtures covering provisional IDs, multiple lines with one tariff code, partial or conditional release, late responses, denied amendments and lawful disposal.',
 'Restore independent external review before any canonical or publishable-draft promotion; investigate procedure-specific export, transit, low-value and other exceptions separately.'
])
(HERE/'synthesis-plan.json').write_text(json.dumps(plan,ensure_ascii=True,indent=2)+'\n',encoding='utf-8')
memo='''# Separate local no-tools adversarial audit

- Model: WM-POL-026, queue sequence 203
- Auditor: Codex local self-audit; not an independent provider
- Input: frozen audit-evidence-pack.json and the full result represented in the authoring context
- Frozen result SHA-256: {result_hash}
- Frozen evidence pack SHA-256: {pack_hash}
- Mode: separate semantic assessment after freeze; no browsing, commands, file reads or other tools during assessment; no new facts added
- Outcome: reviewable draft, zero critical conflicts

The assessment considered the 12 findings, all 48 questions, six proposed
functions, seven composition links, eight service sections and stated gaps.
The main boundary challenge is whether clearance makes the root a process or
aggregate. Stable declaration identity is sufficient here: clearance acts,
external decisions and outstanding obligations are linked context. The record
does not own border management, migration, goods movements or an audit case.

The supplement's identity and lifecycle shortcuts do not survive the admitted
result. Provisional local identity handles an unaccepted or non-electronic
declaration. Stable local line identity is independent of a tariff code. Release
does not imply final assessment, exit, discharge or the end of review. Questions
about mixed scopes elicit the applicable policy instead of asserting that every
jurisdiction allows the same form of partial release.

Financial and origin records separate claims, decisions and evidence. A
guarantee reference is not payment, dispatch location is not origin, and a
permit reference is not proof of validity or remaining entitlement. Authority
and representation evidence are required for local actions. Missing evidence
cannot confer permission. All operational control matters stay at policy level.

The six functions are proposals only. They preserve expected revisions,
source attribution and explicit refusal outputs. No local edit amends an
official declaration, and no projection files it or makes a release decision.
External decisions and review proceedings remain separately mastered.

Retention rules reconcile history with lawful minimisation and legal holds.
They do not turn treaty exchange-confidentiality rules into a worldwide privacy
regime. Access projections remain recipient- and purpose-specific.

The most material evidence gap is source currency: readable official guidance
does not prove current law, direct HTTP status or version conformance. The
contradictory EUCDM labels and unavailable consolidated legal text remain held.
No direct source request occurred, so an observed network-failure count or eight
verified responses would be false. The supplied checker is pending coordinator
execution. An exact runtime schema is not implied by candidate object fields.

These gaps constrain use but do not contradict the declared research boundary.
The plan records 13 dispositions, four explicit holds and three deferred items.
No waived-provider nodes or facts were added. Serialization and repository
schema validation occur after the no-tools assessment, not during it.
'''.format(result_hash=freeze['sha256']['codex.result.json'],pack_hash=freeze['sha256']['audit-evidence-pack.json'])
(HERE/'no-tools-audit.md').write_text(memo,encoding='utf-8')
template=(ROOT/'research/runs/wm-pol-017/record_adjudication.py').read_text(encoding='utf-8')
(HERE/'record_adjudication.py').write_text(template.replace('WM-POL-017','WM-POL-026'),encoding='utf-8')
print('Recorded completed local no-tools audit and synthesis plan.')
