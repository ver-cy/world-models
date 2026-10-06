# WM-BLT-010 source and boundary review

Reviewed on 2026-10-06 by Codex. Eight primary references were examined through
browser text extraction. This is selective claim review, not full-document,
current-version, license or implementation certification. accessed_at in the
result records research serialization time on the access date, not an HTTP
measurement. No direct HTTP requests were attempted: the owner reports that
they are blocked in this sandbox. Status codes and response hashes remain
unmeasured. check_sources.py reproduces the WM-POL-017 checker with only the
model ID changed, ready for the coordinator to run outside the sandbox.

## Admitted evidence

| ID | Primary document and inspected portion | Use and limitation |
| --- | --- | --- |
| SRC-001 | [MUDDI 1.0](https://docs.ogc.org/is/23-024/23-024.html), sections 8.3, 8.5, 8.6 and core network classes | Modular network representations, geometry and distinct object/record/system identifiers. It motivates a separate digital representation; it does not prescribe this model's exact fields or extend its underground scope to all utilities. |
| SRC-002 | [INSPIRE Utility and Government Services](https://knowledge-base.inspire.ec.europa.eu/document/download/8df6374b-f9d2-4aa3-89f2-3af56f01f3b5_en), cover, void values and Utility Networks spatial-resolution/topology discussion, PDF pages 88-90 | Cover says D2.8.III.6_v3.2.0, 2024-01-31; older foreword/conformance examples still mention 3.0/2013. Explicit node-link references can be absent. This proposal requires missing incidence to remain visible rather than claiming every spatial dataset is a usable operational graph. |
| SRC-003 | [EPANET 2.2 manual](https://nepis.epa.gov/Exe/ZyPURL.cgi?Dockey=P10113EM.txt), chapter 3, physical components and valves | Water network nodes/links and profile-specific valve states are evidence against universal binary state. Hydraulic computation remains a separate capability. No generic utility solver is inferred. |
| SRC-004 | [CGM implementation guide](https://eepublicdownloads.entsoe.eu/clean-documents/CIM_documents/Grid_Model_CIM/CGM%20BUILDING%20PROCESS%20IMPLEMENTATION%20GUIDE_v2.0.pdf), cover, model-creation discussion and section 14.6 | Edition 2.0, 2023-08-25. Connectivity inputs and derived topological nodes are distinct; reduction depends on profile rules. Electricity-only illustration, not a universal algorithm or claim that every closed switch may be collapsed. |
| SRC-005 | [IEC 61970-301 catalog](https://webstore.iec.ch/en/publication/62698), public abstract and edition metadata | Edition 7.0, 2020-06-26; public page links a 2022 amendment. Supports only CIM scope and semantic integration alignment. Paid normative text was not accessed and latest edition status is not closed. |
| SRC-006 | [PROV-O](https://www.w3.org/TR/prov-o/), starting-point terms and derivation/revision definitions | Supports attribution and derivation links. Does not certify field truth, confer authority or mandate this proposed retention policy. |
| SRC-007 | [RFC 3339](https://datatracker.ietf.org/doc/html/rfc3339), sections 5.6-5.8 | Timestamp syntax with seconds and offset. Separate observed/effective/recorded clocks are a local proposal. An initial rfc-editor.org open failed; the admitted IETF text was accessible. |
| SRC-008 | [NIST SP 800-82 Rev. 3](https://nvlpubs.nist.gov/nistpubs/SpecialPublications/NIST.SP.800-82r3.pdf), overview, change management and access guidance | Safety/reliability constraints and least-privilege context inform local governance. The official landing page advertises a Rev. 4 draft, so Rev. 3 is a selected reference, not an assertion of latest guidance. |

The Bundle/Layer hierarchy, candidate fields, questions and proposed functions
are original local design decisions informed by these sources. They are not
normative clauses or an implemented conformance profile. No long quotations or
third-party source bodies are stored here.

## Untrusted supplement reconciliation

The unreviewed 2026-10-06 supplement was read, not edited or admitted as a source.
Its separation of connectivity from physical asset condition is supported by
the scoped primary examples. Its other suggestions were narrowed:

- Node identity is not necessarily asset identity; terminals, virtual nodes and
  graph-to-asset crosswalks need their own identifiers and mapping evidence.
- A physical crossing, shared trench or matching label is not connectivity.
- Open/closed is not a universal valve-state domain. Unknown, stale,
  intermediate, assumed and simulated states remain distinct.
- Length, capacity, voltage and pressure are optional external measurements or
  profile inputs with units and conditions, not universal graph requirements.
- Reachability does not prove supply, energization or safe isolation.
- A version is not identified by timestamp alone. Persistent master keys,
  revision IDs and digests have different purposes.
- CityGML ADE and GeoPackage suggestions were not admitted as verified mappings.

## Registry and ownership boundary

WM-BLT-010 is an entity representing one persistent digital topology model.
The registry's standalone-mm is a record-plane label, not a subject-kind enum.
Its parent_ids contains WM-BLT-003, reconciled as physical-network context,
not inherited asset ownership. No relation-table edges, legacy_alias or
existing_spec_ref are registered for this model. WM-BLT-009 is a researched
candidate neighbor binding, not a newly ratified registry edge. Role-based
operator/steward ownership is used without prescribing a company.

## Remaining source gate

The coordinator must measure each source URL, inspect redirects and challenge
pages, verify exact editions and applicable rights, and review claim mappings
before closing the source hold. HTTP success alone is insufficient. Detailed
gas, heat, sewer and telecommunications profiles, normative CIM clauses,
executable fixtures and independent external review remain outstanding.
