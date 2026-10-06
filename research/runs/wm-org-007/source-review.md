# Source review - WM-ORG-007

Reviewed by Codex on 2026-10-06. This is local claim assessment, not independent
review, legal advice or a complete version audit. Source IDs resolve to the
exact URLs in codex.result.json. The accessed_at timestamps record research
serialization time on the access day, not measured network response times.

Direct HTTP was not attempted because the owner reports it blocked in this
sandbox. Zero HTTP 200 responses were measured, with zero direct attempts.
check_sources.py reproduces the wm-pol-017 checker with only the model ID
changed. The coordinator can run it outside the sandbox. HTTP success alone
will not close substantive claim, version or applicability holds.

| Source | Browser evidence inspected | Admitted support | Limitation |
|---|---|---|---|
| SRC-001 | CC22b, governing-document contents, purposes, adoption and dissolution sections; update displayed 2014-12-11 | Distinguish purposes, powers and governance rules; form-specific adoption | England and Wales guidance, not universal law; examples are not adopted instrument text |
| SRC-002 | Charitable company amendment guidance, sections 1, 3, 4, 5 and 6; update displayed 2026-06-25 | Amendment power can depend on law and external approval; effect triggers differ | Profile-specific guidance; no independent legal or current-version certification |
| SRC-003 | Federal Advisory Committee Charters, preparation, filing and duration; update displayed 2024-10-16 | Charter mission, duties, filing and qualified renewal/termination | US federal committee setting only; no general two-year rule |
| SRC-004 | Official search-index excerpts for Companies Act 2006 section 40 and its data.xht representation | Limited counterexample: internal constitutional limits do not universally defeat third-party reliance | Both direct browser opens failed; full section, exceptions and consolidated current version not read |
| SRC-005 | Official model articles, articles 3-16, especially 4-6 and 7-14 | Reserve powers, bounded delegation, subdelegation, withdrawal and decision-rule examples | Must verify which articles an organization adopted; no automatic model-article applicability |
| SRC-006 | ORG ontology status, sections 2.1, 2.2 and 5.2 | Separate organization, unit, post, role and membership references | Conceptual mapping only; does not establish legal capacity |
| SRC-007 | PROV-O recommendation status, attribution and revision vocabulary | Evidence attribution and version derivation | Provenance is not authenticity, truth or legal validity |
| SRC-008 | Akoma Ntoso Part 1, work/expression/manifestation and editorial distinction, modification/reference/metadata sections | Instrument identity versus versions and copies; clause mapping | Part 1 conceptual alignment, not implemented schema or naming conformance |
| SRC-009 | RFC 3339 sections 5.6-5.8 | Seconds and offset for timestamps | Legal dates are not forced into instant precision; runtime edge cases unimplemented |

All nine sources are primary publications, from at least three independent
issuing organizations. Sources support the semantic distinctions and examples.
The proposed hierarchy, local functions, field groups and service policies are
research design choices. They are not purported requirements of these sources.
Every structural node has explicit source IDs; source relevance is scoped and
does not imply that every elicitation question is a quoted normative rule.

The US Code section 1008 page returned maintenance content. The GSA charter
preparation PDF failed to open. Neither is admitted as a separate source.
No secondary-source claims were admitted. No complete source body was copied.

## Legacy and supplement reconciliation

The registry identifies legacy O4 at
models/organizations/O4-organizational-mandate-and-charter.md. No relation-ledger
rows involve WM-ORG-007. Legacy and supplement content was read as preparation.

- Retain instrument, power, amendment and accountability distinctions where
  supported by the reviewed official examples.
- Reject sole identity based on organization registration number plus date.
  One instrument persists across revisions and copies, with its own identifier.
- Reject mandatory one-to-one constitution of an organization. A charter can
  govern an existing committee, and independent instruments remain distinct.
- Qualify the claim that instruments change only under their own clauses:
  external legal powers, approval and registration conditions can matter.
- Replace categorical signing-authority answers with attributed evidence views.
  Internal limit breaches do not establish universal third-party invalidity.
- Keep adoption, granting, revocation and oversight acceptance externally
  authorized acts; local functions only record or inspect their evidence.
- Resolve the legacy employment/role shorthand with separate position,
  employment and membership references. Public-register references must not be
  mechanically mapped to WM-POL-013 Registry Mandate. Dispute cases remain
  external; general audit-trail semantics are not imported as Access Audit.
- Do not inherit legacy conformance labels, wildcard imports or ownership
  assertions. Record custodians and reviewers by roles.

## Remaining verification

Confirm final URLs, response status, body hashes, source version pins, applicable
consolidated law and exceptions. Review jurisdiction profiles and actual
adopted text. Implement and test nested instance schemas, clause mappings,
delegation-cycle detection, temporal selection and access projections. Restore
independent external review before any canonical promotion.
