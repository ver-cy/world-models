# Source review and admission limits

Model: WM-VRT-005. Date: 2026-10-06. Researcher: Codex.

All eight admitted sources were accessed through the browser research tool on
this date. Selected passages were reviewed, not every clause of each document.
No direct HTTP check was attempted: the owner reports sandbox restrictions.
The measured HTTP 200 count is zero with zero attempts, not eight failures.
No response-body hash, current-version verification or independent review is
claimed. The coordinator can run check_sources.py outside the sandbox.

The hierarchy, candidate fields, questions, local functions and governance
rules are original modeling proposals. Citations anchor their concepts; they
do not imply that the standards mandate this hierarchy or implement it.

| Source | Reviewed support | Admission limit |
| --- | --- | --- |
| SRC-001 | [RFC 7643](https://www.rfc-editor.org/rfc/rfc7643), sections 3.1, 4.1 and 9: resource identity, account/profile attributes, privacy. The active attribute has service-defined administrative semantics. | SCIM User is a mapping candidate, not proof that all account classes implement SCIM. Publisher lists RFC 9865 and RFC 9967 updates; update effects and errata remain unreviewed. |
| SRC-002 | [RFC 7644](https://www.rfc-editor.org/rfc/rfc7644), sections 3.3-3.6: resource operations. Deleting a resource need not mean physical destruction of all retained data. | Publisher lists later updates. No current consolidated implementation or universal erasure behavior is asserted. |
| SRC-003 | [OpenID Connect Core](https://openid.net/specs/openid-connect-core-1_0.html), sections 2, 5.7 and 16.15: issuer and subject together qualify subject identity; issuer paths matter. | Only an optional local binding is modeled. Token verification, linking ceremony and pairwise-subject migration need a tested deployment profile. |
| SRC-004 | [NIST SP 800-63B-4](https://pages.nist.gov/800-63-4/sp800-63b.html), sections 4 and 5: binding, recovery, session continuity and independent session boundaries. | No recovery secrets are retained. Human subscriber guidance is not automatic assurance for non-human or shared accounts. Legal applicability is not inferred. |
| SRC-005 | [RFC 9700](https://www.rfc-editor.org/rfc/rfc9700), section 2.3: limit access-token privileges to the application need. | Source anchors grant scope and least privilege, not an implemented authorization engine or protocol certification. |
| SRC-006 | [WebAuthn Level 2](https://www.w3.org/TR/webauthn-2/), section 1 and privacy section outline: scoped public-key credentials, registration and authentication are separate ceremonies. | Selected 2021 edition only. Later editions, algorithm profiles and conformance tests remain unreviewed. Method presence does not itself certify assurance. |
| SRC-007 | [RFC 7009](https://www.rfc-editor.org/rfc/rfc7009), sections 2-3: revocation affects a token and potentially related grants, with implementation-dependent propagation. | Account closure and global session logout are not entailed. Endpoint behavior needs implementation evidence. |
| SRC-008 | [PROV-O](https://www.w3.org/TR/prov-o/), section 3: entities, activities, attribution and derivation. | Conceptual evidence alignment only. Provenance does not prove ownership, authority or truth; no executable ontology mapping is delivered. |

## Registry and supplement reconciliation

The registry row describes a service-local account and explicitly preserves
its distinction from federated digital identity. Entry kind standalone-mm is a
registry classification; the subject is modeled as an entity. There is no
legacy_alias or existing_spec_ref. The WM-PER-002 reference remains optional and
candidate. The proposed WM-PER-001 holder link also needs a reviewed version pin.

The supplement is dated 2026-10-06 and declares itself unreviewed without new
source reading. Its local-account boundary is supported by the selected SCIM,
OpenID Connect and WebAuthn concepts. Its classification of properties as
not-applicable is narrowed: only physical measurements are inapplicable;
profile, status and preference properties are relevant. No universal merge
capability is admitted. Recovery escalation depends on account class and
policy rather than a blanket requirement for human action. Protocol references
are optional alignments, not universal support. The supplement's legacy-style
identity neighbor is not admitted as a canonical model binding. The registry's
WM-PER-002 candidate takes precedence. No supplement text is evidence of
external provider review, and the supplement was not edited.

## Remaining gates

- Independent provider review is absent under the explicit waiver.
- Direct HTTP statuses, response hashes, current versions, errata, update
  effects and full licensing/applicability review remain unverified.
- Organizational, non-human, shared, guardian-managed, succession, portability
  and jurisdiction-specific profiles need qualified adoption review.
- Nested schemas, protocol mappings, neighboring version pins and adversarial
  instance tests remain incomplete. The result is a reviewable research draft.
