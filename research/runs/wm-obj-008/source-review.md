# Source review for WM-OBJ-008

Reviewed 2026-10-07 by Codex using the web tool. These are selected-section
readings, not a complete standards review or independent verification. The nine
admitted primary sources represent five organizations. Source organizations are
evidence publishers, not model owners. The hierarchy, questions, local functions
and governance rules are proposed design choices, not verbatim requirements of
the sources. Source metadata accessed_at records this research session.

| Source | Selected evidence and local use | Limitation |
|---|---|---|
| SRC-001 [RFC 8348](https://www.rfc-editor.org/rfc/rfc8348) | Component inventory, issuer-qualified serials, containment, revisions and separate administrative and operational state in sections 3 and 7. Supports unit recognition, topology and state distinctions. | Management-server scope does not itself establish the physical master; map identifiers explicitly. Browser resolved through the RFC information URL. |
| SRC-002 [SSN/SOSA 2017](https://www.w3.org/TR/2017/REC-vocab-ssn-20171019/) | Sections 4.2, 4.9 and 5.1 distinguish sensors, platforms, deployments, capabilities and conditional operating/survival properties. | Broader human and virtual sensor semantics are excluded locally. Physical dimensions and supply fields are local candidates requiring instance evidence. |
| SRC-003 [WoT TD 1.1](https://www.w3.org/TR/2023/REC-wot-thing-description11-20231205/) | Sections 5.3 and 6 separate interaction metadata, forms and security definitions. Supports interface references and separation of description from invocation. | Things can be physical or virtual. This model admits only physical units; no TD conformance tested. |
| SRC-004 [NISTIR 8259A](https://doi.org/10.6028/NIST.IR.8259A) | PDF Table 1 covers identification, configuration, protection, interface access, updates and security state. | Selected baseline guidance; no universal device capability or compliance claim. |
| SRC-005 [SensorThings 1.0](https://docs.ogc.org/is/15-078r6/15-078r6.html) | Section 8.2 separates Thing, Location, Sensor, Datastream, Observation and FeatureOfInterest. Supports unit-side bindings with payload ownership elsewhere. | Explicit historical edition; newer editions and errata are not assessed. Sensor representation is not equated with a hardware master. |
| SRC-006 [RFC 9334](https://www.rfc-editor.org/rfc/rfc9334.html) | Sections 3, 7 and 8 separate evidence, verifier appraisal and relying-party use; target and freshness are material. | No attestation implementation, verifier trust decision or operational authorization is supplied. |
| SRC-007 [SP 800-193](https://doi.org/10.6028/NIST.SP.800-193) | Selected sections 3 and 4 distinguish protection, detection and recovery, including policy restrictions on recovery. | Supports firmware evidence and policy references, not a universal recovery design or executable update function. |
| SRC-008 [Metrological traceability policy](https://www.nist.gov/calibrations/traceability) | Policy statements 1, 3 and 5 connect calibration chains and uncertainty to measurement results; traceability alone does not establish fitness for purpose. Page states updated 2024-06-17. | A reference or certificate does not certify this unit, every reading or legal metrology compliance. |
| SRC-009 [ComputerSystem v1.24.0](https://redfish.dmtf.org/schemas/v1/ComputerSystem.v1_24_0.json) | ProcessorSummary, MemorySummary and SystemType qualify resource and physical/virtual mappings. | The schema includes virtual, partitioned and composed views. These cannot all map to one physical unit; implementation mappings remain a hold. |

All nine URLs returned readable text or PDF content through the web tool. This
does not measure direct HTTP status, final response bytes, challenge pages or
content digests in the local sandbox. Direct HTTP was not attempted because the
owner explicitly reported it blocked. source-http-checks.json therefore records
zero measured statuses, not nine failed requests. check_sources.py preserves the
WM-POL-017 checker implementation, with only model_id changed, for the coordinator
to run outside the sandbox. HTTP success will not close substantive source review.

The BIPM VIM PDF and a VIM term-page retrieval returned web-tool internal errors;
neither was admitted or counted. The official traceability policy above supports
the narrower calibration claim. No claim of current legal applicability, latest
standard editions, complete errata review or exhaustive claim support is made.

The legacy M8 specification and 2026-10-06 supplement were read only as leads.
Neither is counted as primary evidence or an external research pass. There were
no matching current relationship-ledger rows. Legacy inheritance and reference
edges are reconciled as proposed bindings; neighbor revision pins remain open.
