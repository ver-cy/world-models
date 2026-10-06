# WM-PER-006 source review

Reviewed by Codex on 2026-10-06. This is selected claim support, not independent
review, current-law certification or a completed URL/version gate. All structural
groupings, question wording and proposed local operations are authored design.
Sources support the concepts; they do not mandate this hierarchy or implement it.

Direct HTTP requests were not attempted because the owner reported that they are
blocked in this sandbox. No HTTP status was measured. The zero measured HTTP 200
count is not evidence of source failure. `check_sources.py` follows the WM-POL-017
checker exactly apart from the model ID and is ready for the coordinator.

| ID | Source and reviewed locator | Browser evidence and limit | Admitted use |
|---|---|---|---|
| SRC-001 | [UN CRVS Revision 3](https://unstats.un.org/unsd/demographic/standmeth/principles/m19rev3en.pdf), paragraph 2, paragraphs 304-305 and 369-373 | 238-page PDF available; selected passages read, not every page | Event categories, legal-profile dependence, separate occurrence/registration, late records and access governance. Statistical recommendations are not universal civil law. |
| SRC-002 | [Convention on the Rights of the Child](https://www.unicef.org/child-rights-convention/convention-text), Articles 7-8 | Official reproduced treaty text available; alternative OHCHR fetch returned an internal error | Birth registration and identity rights. Reject missing registration as a basis to model a child as nonexistent. |
| SRC-003 | [Apostille Convention](https://www.hcch.net/en/instruments/conventions/full-text/?cid=41), Articles 1-5 | Convention text available; selected articles reviewed | Scope and origin authentication. No claim that an apostille certifies underlying facts or grants recognition of civil effects. Treaty participation and exceptions require profile checks. |
| SRC-004 | [Regulation 2016/1191](https://eur-lex.europa.eu/eli/reg/2016/1191/oj/eng), recital 18 | Official indexed excerpt retrieved; direct browser ELI and PDF opens returned only a three-line response, not the act | Limited corroboration that simplification does not itself determine substantive recognition. Full/current text not verified. |
| SRC-005 | [European e-Justice public documents guidance](https://e-justice.europa.eu/topics/your-rights/public-documents_en), scope, authenticity, effects and translation sections | Full page available; displayed update 05/11/2025 | Document presentation, translation aids, authenticity checks and separately assessed effects. Official guidance is not a complete legal profile. |
| SRC-006 | [Correct a birth registration](https://www.gov.uk/correct-birth-registration), scope and correction appearance | Full guidance page available | England and Wales example of authorized annotation alongside original information. Do not generalize its retention or certificate format worldwide. |
| SRC-007 | [GDPR](https://eur-lex.europa.eu/eli/reg/2016/679), selected Articles 5 and 6 | Official indexed text supports purpose/storage limitation and legal obligation/public authority basis. ELI and PDF opens returned only three-line responses | Regional privacy constraints only; current consolidated text, exceptions, applicability and implementation remain held. |
| SRC-008 | [PROV-O](https://www.w3.org/TR/prov-o/), starting-point terms, derivation and revision | Full recommendation available; selected terms reviewed | Attribution, derivation and revision links; neither truth certification nor a deployed mapping. |
| SRC-009 | [RFC 3339](https://www.rfc-editor.org/rfc/rfc3339), section 5.6 | Browser redirected to /info/rfc3339/ and supplied RFC text | Seconds and offset for known instants; civil dates and uncertainty are retained separately as proposed model fields. |

Seven admitted sources had substantive browser document content available.
Two EUR-Lex sources have selected official indexed evidence only. No source is
marked fully live/version verified. Source metadata `accessed_at` records this
research consultation, including indexed access, not a successful direct GET.
The source-verification queue must stay open for all nine sources.

# Legacy and supplement reconciliation

Inputs read: `models/society/B12-life-events-and-civil-status.md` and
`card-supplements/world-b12-life-events-and-civil-status.json`. The latter states
that it is unreviewed and that no new sources were read. Neither is admitted as
an evidentiary source. The registry has legacy alias B12 and no matching rows in
the current relationship ledger; legacy links are reconciled explicitly below.

- Retain the broad concerns of occurrences, status evidence and certification.
  Choose a subject/profile-scoped dossier aggregate to make their ownership
  boundary explicit. This is a design decision, not a source-mandated root.
- Reject the claim that civil existence begins with registration or that only
  registered events can have civil effect. Record missing evidence honestly and
  require the applicable law for any claimed effect.
- Reject a universally computed current status and the supplement's ban on
  independently attested status. A supported status attestation can be recorded
  with an incomplete event chain and an explicit gap.
- Reject mandatory one-to-one event/entry links. Keep registration absence,
  transcriptions, multiple jurisdictions and competing evidence representable.
- Replace the legacy registry EXTEND and public event-log COMPOSE assumptions
  with conceptual registry alignment and an optional restricted event reference.
  Certificate and identity lifecycles remain externally mastered.
- Qualify name and family-change coverage; recorded marker changes, presumed
  death, displaced-person cases and specialized adoption profiles are deferred.
- Reject automatic identity retirement, public notifications, benefit decisions
  and blanket archival access. Proposed functions only record local evidence.
- Person interests, registrar authority and custodian duties are distinct roles;
  neither personal involvement nor infrastructure ownership authorizes all acts.

# Acceptance design

The local package may be reviewable only if the repository validator passes,
the frozen no-tools audit has no unresolved critical contradiction, and every
hold survives into the specification, manifest and human page. Operational
acceptance additionally needs typed field schemas, pinned legal/neighbor profiles
and fixtures for missing registration, late entry, duplicate subjects, disputed
death, retrospective correction, conflicting jurisdictions, sealed history,
stale certificates and authenticity without effect recognition. Those fixtures
are proposed future work, not tests performed in this run.
