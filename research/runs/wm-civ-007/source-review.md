# Source review for WM-CIV-007

Reviewed 2026-10-07 by Codex. Eight primary documents were accessible through
the web research tool. Review covered the selected concepts below, not every
line, erratum or linked schema. No direct HTTP request was attempted under the
owner-reported sandbox restriction. No HTTP response status or body hash was
measured. The coordinator can run check_sources.py outside the sandbox.

The questions, grouping, optional candidate records and local functions are
authored design proposals. Sources support their conceptual basis; they do not
prescribe this exact hierarchy or certify its implementation. No source text is
copied into the proposed data model.

| Source | Selected evidence and limitation |
| --- | --- |
| SRC-001 [NewsML-G2](https://www.iptc.org/std/NewsML-G2/guidelines/) | Displayed version 2.35, revised 2025-10-13. Sections 6, 21 and 24 support identity, content, rights and change management. Section 24.3 separates usable, withheld and canceled; 24.4 separates embargo. Canceled content requires deletion of all versions including archives under this exchange profile. No unconditional archival retention or universal legal claim is admitted. Sections 24.5-24.6 distinguish dateline from event location and updates from corrections. Mutable guide and underlying schemas still need pin verification. |
| SRC-002 [ninjs guide](https://www.iptc.org/std/ninjs/userguide/) | Displayed revision 2025-11-05, covering 3.2, 2.3 and 1.7. Sections 3, 5, 6 and 9 describe representation completeness, metadata, media links and validation. The standards overview still named 3.0 while this guide names 3.2; no claim that the overview proves the current release. Exact schema files were not executed. |
| SRC-003 [NewsArticle](https://schema.org/NewsArticle) | Type definition covers reporting and background context. Dateline/locationCreated and contentLocation differ; correction is a link/text-capable property. Article-like projection is narrower than this format-neutral item. Release pin unresolved. |
| SRC-004 [IFJ Charter](https://www.ifj.org/who/rules-and-policy/global-charter-of-ethics-for-journalists) | Adopted 2019-06-12. Selected ethics on origins, verification, correction, confidentiality, privacy and clear embargo commitments inform proposed review questions. It is not a universal legal regime or a runtime rule set. |
| SRC-005 [PROV-O](https://www.w3.org/TR/2013/REC-prov-o-20130430/) | Dated recommendation. Attribution and derivation/revision links support evidence lineage. The draft adds no truth inference from those links; exact mapping unimplemented. |
| SRC-006 [RFC 3339](https://www.rfc-editor.org/rfc/rfc3339) | July 2002, section 5.6 syntax reviewed. Browser redirected to the RFC information page with rendered text. Seconds and offsets apply to known instants; precision policy is an authored extension. No direct redirect or status measurement. |
| SRC-007 [ODRL 2.2](https://www.w3.org/TR/2018/REC-odrl-model-20180215/) | Dated recommendation; asset, party, permission, prohibition, duty and constraint concepts. Binding a policy is distinct from evaluating or enforcing it. No operational or legal conformance claimed. |
| SRC-008 [SKOS Reference](https://www.w3.org/TR/2009/REC-skos-reference-20090818/) | Dated recommendation; concept schemes and qualified mapping relations. Topic equivalence is not item identity. Vocabulary pins and actual mappings remain adoption work. |

## Source gate

Eight browser-readable primary references from five issuing communities or
organizations support a bounded draft. Browser access does not close live HTTP,
version, licence, applicability or independent claim-review gates. All source
verification queue rows remain unverified pending coordinator checks and
qualified review. HTTP success alone will not close substantive verification.
