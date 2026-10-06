# WM-REC-011 source review

Reviewed 2026-10-06 through the web research tool. All nine admitted references
are primary publications. Eight returned substantive browser-extracted text;
the GDPR reference was supported only by official indexed excerpts. This is
selected concept review, not a full clause audit. No direct HTTP request was
attempted in the sandbox. Zero measured HTTP 200 responses means zero
measurements, not nine failed requests. The coordinator can run check_sources.py
outside the sandbox; transport success alone cannot close claim-support holds.

## Admitted evidence and limits

- SRC-001: [CPSV-AP 3.2.0](https://semiceu.github.io/CPSV-AP/releases/3.2.0/).
  Browser text identified the 2024-05-06 release. Evidence, Evidence Type and
  Requirement distinguish a resource, expected characteristics and intended
  support. The use of the word proof in the vocabulary is not a runtime finding
  that a requirement is satisfied. Local supporting, contrary and qualifying
  roles are authored design choices, not extra CPSV-AP classes.
- SRC-002: [PROV-O](https://www.w3.org/TR/prov-o/).
  Selected sections 3.1-3.3 describe entities, activities, agents, attribution,
  derivation, revision and qualified relations. Used as a lineage vocabulary;
  neither factual correctness nor authority to disclose follows from attribution.
  The descriptor's entity classification is an authored modeling decision.
- SRC-003: [PREMIS 3.0](https://www.loc.gov/standards/premis/v3/premis-3-0-final.pdf).
  Selected dictionary entries and the fixity discussion cover identifiers,
  representations, digest algorithms and baselines, events and outcomes, agents,
  rights basis and restrictions. The distinction between preservation records
  and the preserved object informs the boundary. This draft does not implement
  PREMIS or assert that preservation rights cover every evidential use.
- SRC-004: [NIST IR 8387](https://nvlpubs.nist.gov/nistpubs/ir/2022/NIST.IR.8387.pdf).
  September 2022 text was accessible. Selected preservation, hash comparison,
  access, transfer-record and retention passages support recording observations
  and gaps. The landing page retrieval failed; the admitted PDF was accessible.
  No operational acquisition procedure or fixed retention period is adopted.
- SRC-005: [Web Annotation Data Model](https://www.w3.org/TR/annotation-model/).
  Body, target, selector and state concepts support locating a specific part of
  a particular representation. The text-position warning informs version pins.
  Selector use is conceptual only; protected quotations must remain access
  controlled and no executable selector resolver is supplied.
- SRC-006: [Federal Rules of Evidence](https://www.uscourts.gov/sites/default/files/2025-02/federal-rules-of-evidence-dec-1-2024_0.pdf).
  The PDF is amended to 2024-12-01 and printed in 2025. Selected Rules 104,
  105, 401-403, 901 and 1101 inform assessment separation, limited purpose and
  scope. The official current-rules page described the last evidence-rule
  amendments as 2024 when searched. This is not certification of every later
  amendment or applicable local rule. Admission and weight are external
  authority-qualified assertions; no legal conclusion is made for an instance.
- SRC-007: [GDPR](https://eur-lex.europa.eu/eli/reg/2016/679).
  Official indexed text exposed Articles 5, 17 and 18 on minimization, storage
  limitation, erasure exceptions and restriction. Page, alternate HTML and PDF
  opens returned a JavaScript or robot challenge, not the full act. Admit only
  these limited concepts as an EU example; current consolidated text,
  territorial scope, other regimes and case applicability remain held.
- SRC-008: [RFC 8493](https://www.rfc-editor.org/rfc/rfc8493.html).
  Sections 2-3 describe BagIt package membership, manifests, completeness and
  checksum validation. These inform an optional exchange projection, not a
  generated BagIt implementation, authentication certificate or admission rule.
- SRC-009: [RFC 3339](https://www.rfc-editor.org/rfc/rfc3339.html).
  Section 5.6 gives timestamps with seconds and offsets. Keeping separate event
  and observation clocks, uncertain precision and date-only assertions is an
  authored design rule; the syntax does not establish when an event occurred.

## Untrusted supplement reconciliation

The card supplement was read and left unchanged. Its own basis says no new
sources were read. It is not admitted as evidence or independent review.

- Accept the distinction between an evidential use and the claim or underlying
  record, grounded in SRC-001, SRC-002 and SRC-005.
- Qualify its case-plus-exhibit-number identity rule. A supporting record may
  exist outside a proceeding or before submission. Use master identity with
  qualified aliases; one descriptor may have several use contexts.
- Reject any inference that a digest or seal proves unchanged content since
  creation. Bind observations to exact bytes, baseline and method; keep
  authentication, truth and admission separate (SRC-003, SRC-004, SRC-006).
- Retain provenance, challenges and restricted views as source-supported leads.
  Do not adopt a universal court-style admission lifecycle for nonjudicial uses.
- Qualify preservation of originals: lawful erasure, holds and applicable
  retention obligations require review. Historical continuity does not permit
  perpetual personal-data retention (SRC-007).
- Nonphysical records still have direct properties such as type, language,
  representation reference and contextual status. Physical measurements belong
  to referenced objects, not this descriptor.
- Its ISO and signature-regime mentions are not admitted sources. No licensed
  clause access, conformance, certification or signature-validation engine is
  claimed. Proposed functions only record evidence and prepare local proposals.

## Registry and relationship reconciliation

Queue 207 and registry ID vr.wm-rec-011 match the requested model. The registry
parent is WM-REC-001; no relation-ledger row names WM-REC-011. All outgoing links
in this proposal are therefore explicit candidate alignments or optional
references, not approved new registry edges. None owns a target lifecycle.
The row has no legacy_alias or existing_spec_ref, so no legacy successor
reconciliation applies. The subject kind entity is separate from the registry
record-plane value standalone-mm.

The root owns a persistent local descriptor, while per-use relations carry
claims, context and assessment references. This avoids treating evidence as an
intrinsic truth property of a document. A pure citation relationship belongs in
the knowledge neighbor; physical or proceeding-specific exhibit management
belongs in the exhibit neighbor. Versioned neighbor bindings remain a hold.

## Verification disposition

Publication is limited to a local reviewable draft. Independent review, direct
HTTP and current-version verification, jurisdiction/profile applicability and
executable instance/mapping conformance remain open. The candidate hierarchy,
field groups and six operations are authored proposals supported by selected
concepts, not requirements imposed by every cited standard.
