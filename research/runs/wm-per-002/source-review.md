# WM-PER-002 source review

Research date: 2026-10-06. Nine primary documents from four standards/public
authority organizations were accessed through the browser research tool.
Selected sections informed the proposal; no complete standards compliance
review was performed. The hierarchy, questions, candidate fields and local
functions are authored design proposals, not quotations or normative schemas.

| Source | Admitted reading | Limit |
| --- | --- | --- |
| SRC-001 | [SP 800-63A-4](https://pages.nist.gov/800-63-4/sp800-63a.html), introduction, subscriber accounts and termination: contextual identity, proofing records, multiple accounts and disposal. [Publication metadata](https://csrc.nist.gov/pubs/sp/800/63/a/4/final) identifies the revision. | Applies to natural persons; does not establish worldwide uniqueness, legal existence or organization assurance. |
| SRC-002 | [SP 800-63B-4](https://pages.nist.gov/800-63-4/sp800-63b.html), binding, recovery, notifications and session management. [Publication metadata](https://csrc.nist.gov/pubs/sp/800/63/b/4/final). | Local metadata cannot perform recovery or prove remote sessions ended. No numeric security parameters are prescribed by this draft. |
| SRC-003 | [SP 800-63C-4](https://pages.nist.gov/800-63-4/sp800-63c.html), section 3.8 including account linking, notices and separation of access decisions. [Publication metadata](https://csrc.nist.gov/pubs/sp/800/63/c/4/final). | Federation execution, trust validation and authorization remain external. |
| SRC-004 | [RFC 7643](https://www.rfc-editor.org/rfc/rfc7643), common attributes and User schema: stable resource identity and administrative state. Browser URL redirected to the RFC information page containing the full document. | Only conceptual mapping; no claim that every account is a SCIM User or that all SCIM attributes belong here. |
| SRC-005 | [RFC 7644](https://www.rfc-editor.org/rfc/rfc7644.html), modification, versioning and deletion sections. | Protocol resource removal does not establish physical erasure, lawful disposition or remote session revocation. |
| SRC-006 | [OpenID Connect Core 1.0, errata set 2](https://openid.net/specs/openid-connect-core-1_0.html), sections 2, 5.7 and 8. Issuer plus subject is scoped identity; pairwise subjects and mutable email claims constrain linkage. Header dated 2023-12-15. | No token validation implementation or broader OAuth conformance. |
| SRC-007 | [DID Core v1.0, dated Recommendation](https://www.w3.org/TR/2022/REC-did-core-20220719/), definitions and controller/subject discussion, method operations and privacy. | DID control is not civil identity proof; methods and nonhuman assurance remain unprofiled. The undated URL redirects to /TR/did/, so the dated URL is retained. |
| SRC-008 | [Web Authentication Level 2](https://www.w3.org/TR/webauthn-2/), user handle, section 5.4.3 and privacy section 14.6; header identifies 2021-04-08. | Selected pinned Level 2 evidence, not a latest-version claim or ceremony implementation. |
| SRC-009 | [RFC 3339](https://www.rfc-editor.org/rfc/rfc3339.html), section 5.6 timestamp syntax. | Syntax does not prove clock precision, ordering or deadline semantics. |

Direct HTTP checks: zero attempts and zero measured HTTP 200 responses. The
owner reports direct HTTP is blocked in this sandbox. This run did not test
that restriction or fabricate an error response. check_sources.py is the
WM-POL-017 checker with only its model identifier changed, prepared for the
coordinator to run outside the sandbox. Browser access is not a direct HTTP
measurement. accessed_at records research access, not source release time.
Full current-version, errata, licensing and deployment applicability review
remains open even where a document header or publication date was visible.

## Legacy and supplement reconciliation

The R4 predecessor and world-r4-identity-register supplement were read as
untrusted inputs. The supplement is dated 2026-10-06 and explicitly reports
that it used no new source readings. Both describe a register boundary shared
with WM-XCT-016. The new entity keeps scoped identity, binding and evidence
concepts; it does not inherit register-wide uniqueness, automatic legal effect,
automatic death-based retirement, unconditional self-access or public lookup.
Natural-person, organization and thing assurance are not interchangeable.

The exact registry flag is translated into English in codex.prompt.md; input
hashes identify the original files without copying non-English content. The
inbound WM-VRT-005 candidate REFERENCE remains directional: service-account
state, content and entitlements stay with that separate model. The optional
back-reference is navigational only, not an invented containment contract.
