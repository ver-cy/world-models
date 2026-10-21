# WM-MEM-001 source review

Reviewed 2026-10-21 by Codex using the web service. These are selected passages,
not a claim to have read every page, tested an implementation or independently
verified all versions. accessed_at records this research session, not a measured
origin-server response time. No source body is copied into the package.

| Source | Primary evidence reviewed | Admitted use and limit |
| --- | --- | --- |
| SRC-001 [DCAT 3](https://www.w3.org/TR/vocab-dcat-3/) | Recommendation header dated 2024-08-22; overview and sections 6.8, 6.9; version metadata | Distinguishes datasets, distributions and access services. Supports catalog alignment; does not define an agent-memory store or its ownership. |
| SRC-002 [PROV-O](https://www.w3.org/TR/prov-o/) | Recommendation header dated 2013-04-30; entity, collection, empty collection, membership, derivation, attribution and invalidation terms | Supplies provenance concepts and distinguishes items from membership. Provenance links do not establish truth, trust, permissions or full erasure. |
| SRC-003 [ODRL 2.2](https://www.w3.org/TR/odrl-model/) | Recommendation header dated 2018-02-15; policies, assets, parties, constraints and section 2.10 conflict strategies | Supports explicit policy bindings and conflict handling. The proposed fail-closed rule is a local design choice; ODRL permits profile-dependent strategies and does not enforce policies. |
| SRC-004 [NIST SP 800-53 Rev. 5](https://nvlpubs.nist.gov/nistpubs/SpecialPublications/NIST.SP.800-53r5.pdf) | PDF title and update date; AC-3 and revocation enhancement, AU-9, CP-9, SI-10, SI-11, SI-12 | Selected control concepts support access, protected evidence, backup, input validation and retention. The retrieved PDF says September 2020 with 2020-12-10 updates. Later control-catalog releases and applicability remain unverified. Controls require tailoring; no certification or universal obligation follows. |
| SRC-005 [RFC 9110](https://www.rfc-editor.org/rfc/rfc9110.html) | June 2022 header; validators in section 8.8 and If-Match in section 13.1.1 | Supports an optional conditional HTTP mutation binding. Does not supply a multi-resource transaction or distributed consistency guarantee. |
| SRC-006 [RFC 8493 / BagIt 1.0](https://www.rfc-editor.org/rfc/rfc8493.html) | October 2018 Informational status; payload manifests, section 2.4 algorithms and section 3 complete/valid bags | Optional packaging alignment for byte-level transfer evidence. This independent RFC is not an Internet Standards Track specification. Checksums do not prove authenticity, permission or semantic compatibility. |
| SRC-007 [RFC 3339](https://www.rfc-editor.org/rfc/rfc3339.html) | July 2002 header; section 5.6 grammar, restrictions and examples | Supplies operational timestamp representation with seconds and offsets. Does not establish logical order, interval semantics or uncertainty. Later updates and errata remain open. |

All seven admitted URLs supplied readable content through the web service. The
NIST landing page was used only to locate the primary PDF. An attempted OWASP
page timed out in the web service and was not admitted as a source or used to
support a finding. No external provider research was attempted.

The proposed Bundle -> Layer -> Finding -> Question hierarchy, states, operation
contracts and memory-specific safeguards are local design inferences from these
component concepts plus the registry purpose. No cited source mandates this
exact hierarchy. Source references on neighbor links support conceptual
distinctions, not conformance of the separately queued neighbor models.

Direct HTTP was not attempted because the owner reports it blocked in this
sandbox. There are zero measured HTTP 200 responses, not seven measured
failures. check_sources.py reproduces the completed example with only its model
ID changed. The coordinator can run it outside the sandbox. A successful GET
will still not close version, errata, claim-support or adoption-profile review.

Source/version, independent-review, adoption-profile and executable-conformance
holds must remain visible in the local publication.
