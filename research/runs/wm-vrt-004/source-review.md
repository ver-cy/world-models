# Source review and boundary reconciliation

WM-VRT-004, queue sequence 281, 2026-10-06. Codex performed browser-based
primary-source research. Eight official documents were accessible as browser
text; the assessment used selected sections, not exhaustive conformance review.
Browser access is not a direct HTTP status measurement. No direct HTTP request
was attempted because the owner reports that the sandbox blocks it. All eight
statuses remain unmeasured, with zero measured HTTP 200 responses.

The coordinator can run `check_sources.py` outside the sandbox. Its implementation
matches the WM-POL-017 checker, with only the model identifier changed. It hashes
response bodies but retains no bodies. A successful response cannot by itself
close version, substantive support, applicability or independent-review holds.

| Source | Official evidence reviewed | Admitted use and limits |
| --- | --- | --- |
| SRC-001 | [RFC 3986](https://www.rfc-editor.org/rfc/rfc3986), sections 1.1, 3.5, 5 and 6 | Identifier/resource distinction, reference resolution, fragments and qualified comparison. The official browser page redirected to the RFC information page with full text. It identifies updates including RFC 7320 and RFC 8820; their complete implications and errata remain unreviewed. |
| SRC-002 | [RFC 9110](https://httpwg.org/specs/rfc9110.html), sections 3.1-3.2, 6.4, 8, 9, 11-13 and 15 | HTTP resource/representation, request context, metadata, methods and conditional responses. The RFC Editor browser request produced an internal error; the official HTTP working group full text was accessible and is the admitted URL. No measured status is inferred from either outcome. |
| SRC-003 | [RFC 9111](https://www.rfc-editor.org/rfc/rfc9111), sections 3-5 | Scoped cache storage, freshness, variation and validation. Used to design an assessment record, not to implement a cache or certify a simplified algorithm. |
| SRC-004 | [RFC 8288](https://www.rfc-editor.org/rfc/rfc8288), sections 2-3 | Context, relation, target, attributes and anchor handling. Canonical and other link declarations remain attributed assertions; no automatic equivalence follows. |
| SRC-005 | [RFC 9309](https://www.rfc-editor.org/rfc/rfc9309), sections 1-3 | Robots matching and access-result context; crawler rules are expressly separate from authorization. Reuse rights and local rate budgets are proposed policy dependencies, not permissions supplied by this RFC. |
| SRC-006 | [Web architecture](https://www.w3.org/TR/webarch/), sections 2-3 | Stable identification across changing states, URI opacity and representation separation. The page identifies the 15 December 2004 Recommendation. Used as architectural evidence, not current browser conformance certification. |
| SRC-007 | [PROV-O](https://www.w3.org/TR/prov-o/), sections 3-4 | Entity/activity/agent attribution, derivation and revision distinctions. Page identifies the 30 April 2013 Recommendation. Local capture and audit design is a proposed conceptual alignment; no RDF mapping or legal admissibility claim. |
| SRC-008 | [URL Standard](https://url.spec.whatwg.org/), goals and URL parsing, serializing, equivalence, origin and rendering sections | Browser-oriented algorithm choice and validation diagnostics. The page displayed Last Updated 6 October 2026. An immutable revision and executable compatibility tests remain unpinned. This is not treated as interchangeable with generic URI syntax. |

Source organizations are standards bodies, not model owners. Resource custodian,
publisher, operator and reviewer are generic roles whose authority must be
established in the adopting instance. Node source references support design
motivation; local safeguards, field grouping, retention policy and proposed
operations are model design decisions, not quoted normative requirements.

The registry names Web Resource, vr.wm-vrt-004, and classifies the registry entry
as standalone-mm. This record-plane classification is not the research subject
kind. A persistent resource is modeled as an entity. No legacy_alias or
existing_spec_ref exists, and no relationship row mentions this model. Therefore
no legacy successor reconciliation or inherited composition edge is asserted.
Optional links to WM-REC-001, WM-DAT-001 and WM-SFT-003 are proposals derived from
the boundary, not claims that those bindings already exist or are validated.

The 2026-10-06 supplement was inspected as an untrusted lead and left unchanged.
Its URI, representation, caching, robots, change and reuse themes were checked
against the sources above. The following qualifications control admission:

- An API response is an observation/representation, not automatically the root.
- Retrieval failure does not erase identity, and successful retrieval does not
  prove truth, safety, publisher identity or reuse permission.
- Nonphysical resources still have direct and observed properties. Only physical
  dimensions are inapplicable; metadata and measurement conditions are explicit.
- Negotiation, caching, validators and archival availability are conditional,
  not universal capabilities possessed by every resource.
- Canonical links, redirects, matching bytes and similar addresses do not alone
  justify merging identities.
- Archive links are optional evidence. The supplement's archival protocol lead
  was not independently researched and no such conformance is admitted.
- Prompt-injection isolation, destination restrictions, bounded fetching and
  protected audit references are proposed local policy. No browser, crawler or
  remote action is implemented by the model functions.

Independent review, direct source/version verification, adoption-profile review
and executable conformance remain open. Current legal rights, licensing, privacy
regimes and domain-specific content obligations were not researched as law.
