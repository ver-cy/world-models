# Source review - WM-REC-002

Selected primary-source content was read through the browser tool on 2026-10-06.
This is Codex claim review, not independent verification. Direct HTTP checks were
not attempted under the owner-reported sandbox restriction: zero requests and
zero measured HTTP 200 responses. These figures do not mean the sources failed.
Run check_sources.py outside the sandbox and retain substantive/version review
as a separate gate. The checker matches WM-POL-017 except for the model ID.

| Source | Selected support and reading scope | Limit |
| --- | --- | --- |
| SRC-001 | [DCMI Metadata Terms](https://www.dublincore.org/specifications/dublin-core/dcmi-terms/): 2020-01-20 heading and identifier, audience, rightsHolder, issued, isVersionOf, source and language terms. | Metadata terms inform distinctions; they impose no universal reporting mandate or access grant. |
| SRC-002 | [PROV-O](https://www.w3.org/TR/prov-o/): recommendation date; sections 3.1 and 3.2 distinguish entity, activity, agent, generation, attribution, derivation, revision and alternate representation. | Model-owned issue transitions and authority gates are proposed design choices. Provenance is not proof of truth or independent assurance. |
| SRC-003 | [XBRL OIM 1.0](https://www.xbrl.org/Specification/oim/REC-2021-10-13/oim-REC-2021-10-13.html): 2021 recommendation, sections 2 and 3, contextual numeric/non-numeric facts, nil, decimals, period, language and units. | Nil semantics are implementation-dependent. Local time must not acquire an invented timezone. This profile is optional; no universal numeric-report requirement follows. |
| SRC-004 | [RDF Data Cube](https://www.w3.org/TR/vocab-data-cube/): sections 4, 5 and 12, dimensions/measures/attributes, observation context and exchange conformance. | Section 5 is explanatory and non-normative. Report population and grain are proposed applications; narrative reports are not forced into cubes. |
| SRC-005 | [DQV](https://www.w3.org/TR/vocab-dqv/): status, quality measurement and metric definitions, subject-bound quality/provenance examples. | This is a Working Group Note, not a Recommendation; dated release pin remains open. Does not certify a report or implement an audit engine. |
| SRC-006 | [ODRL 2.2](https://www.w3.org/TR/odrl-model/): policy/rule, target, party, permission/prohibition, constraint and profile structure. | The exact disclosure tuple and fail-closed gate are local design choices grounded in the relation ledger, not claimed to be mandated by ODRL. No disclosure-control algorithm or legal authorization inferred. |
| SRC-007 | [RFC 3339](https://www.rfc-editor.org/rfc/rfc3339): section 5.6 timestamp syntax including seconds and offset; browser redirected to the RFC information page containing text. | Applies to operational timestamps; reporting dates and local-time periods retain native precision. Updates/errata and deployment parser behavior need checking. |
| SRC-008 | [SDMX technical specifications](https://sdmx.org/standards-2/): landing page identifies 3.1 release in May 2025 and versioned information-model and serialization resources. | Landing page only. Linked packages not opened or validated. Only an optional exchange alignment is admitted, never class-level or executable conformance. |

All eight sources have browser content access evidence. They represent five
named publishing organizations. Broad latest-version, licensing, applicability
and direct network status checks remain open. A UNECE process-model search was
considered as a lead; its document retrieval failed and it was not admitted.

The proposed hierarchy is an interpretation across sources and repository
boundaries. Source references identify conceptual support, not an assertion that
the source specifies this exact hierarchy, operation or universal obligation.

# Legacy and supplement reconciliation

Legacy input: models/knowledge-information/N2-report-and-statement.md, alias N2,
version 0.2.0. Supplement: card-supplements/world-n2-report-and-statement.json,
authored 2026-10-06 and explicitly unreviewed without new sources. Neither is
external evidence and neither contributes a provider result.

- Keep contextual figures, assertions, quality evidence and correction lineage.
- Broaden beyond mandatory numeric figures: OIM itself distinguishes non-numeric
  facts; DCMI/PROV support statement identity and attribution independent of format.
- Remove mandatory filing, receiver acceptance and attestation from generic issue
  readiness. Preserve them as external references or adoption-profile rules.
- Replace mandatory document composition with the ledger's optional record
  references. The record master owns custody, fixity and payload retention.
- Remove universal exclusive reporter ownership and owner-only access claims.
  Reporting accountability, rights, custody and policy authority are distinct.
- Separate report issue from run, calendar, publication operation and edition.
  Keep mandatory preparation evidence and disclosure/calendar bindings explicit;
  unresolved bindings may exist in drafts but block operational readiness.
- Replace wildcard imports and legacy conformance labels with pinned optional
  alignments and open executable-conformance holds.

# Acceptance design

Adoption fixtures must include a narrative-only report, conflicting duplicate
figures, suppressed versus zero data, local-time periods, expired disclosure
evidence, two concurrent draft edits, a successful run without issue authority,
post-issue restatement, translated renditions and payload disposal with a hold.
No executable instance tests are claimed in this research package.
