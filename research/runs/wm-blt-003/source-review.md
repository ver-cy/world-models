# Source review - WM-BLT-003

Reviewed 2026-10-06 by Codex using browser open/find results. All eight admitted
documents returned readable content through the browser tool. Review was limited
to the concepts and selected sections below, not every provision or attachment.
No direct HTTP request was attempted: the owner reports the sandbox blocks them.
No response status was measured. A zero measured HTTP 200 count is not a failed
URL count. The coordinator can run check_sources.py outside the sandbox; it is
the wm-pol-017 implementation with only the model identifier changed.

| Source | Reviewed evidence and use | Limit |
|---|---|---|
| SRC-001 [Transport Networks](https://inspire-mif.github.io/technical-guidelines/data/tn/dataspecification_tn.html) | Executive summary, common network mechanisms and Annex D Network, NetworkElement, NetworkConnection: membership, external connections and dataset versions. | Header identifies v3.3.0 dated 2024-01-31; narrative still says 3.2rc1/3.2. Exact adopted version needs reconciliation. |
| SRC-002 [Utility and Government Services](https://inspire-mif.github.io/technical-guidelines/data/us/dataspecification_us.html) | UtilityNetwork and UtilityNetworkElement in section 5.7; utility class and authority roles, currentStatus, validFrom/validTo versus dataset times. | Header identifies v3.2.0 dated 2024-01-31; introduction says 3.0. No universal operational topology claim. |
| SRC-003 [InfraGML Part 2](https://docs.ogc.org/is/16-102r2/16-102r2.html) | Section 7 Facility and table 1 distinguish facilities, parts and physical elements. | 1.0 dated 2017-08-16. Encoding concepts do not validate this format-neutral proposal. |
| SRC-004 [InfraGML Part 3](https://docs.ogc.org/is/16-103r2/16-103r2.html) | Sections 7.1 and 7.2 describe alignment and linear referencing concepts. | 1.0 dated 2017-08-16. No direct review or conformance claim for ISO 19148. |
| SRC-005 [SSN/SOSA](https://www.w3.org/TR/2017/REC-vocab-ssn-20171019/) | Observation subject, property, procedure, result and phenomenon/result time. | Pinned 2017 recommendation. Sensor capability is not a capacity rating for a physical network. |
| SRC-006 [PROV-O](https://www.w3.org/TR/prov-o/) | Entity, attribution, derivation and revision relations, including qualified derivation. | 2013 recommendation. Provenance cannot certify truth, measurement accuracy or authority. |
| SRC-007 [NIST SP 800-82r3](https://doi.org/10.6028/NIST.SP.800-82r3) | Executive security guidance and access-control discussion on least privilege and separation of duties. | September 2023 publication. Policy-level application only; this model contains no control or security procedure. |
| SRC-008 [FHWA life-cycle planning handbook](https://www.fhwa.dot.gov/asset/guidance/hif19006.pdf) | Network-level planning, condition, treatment and maintenance context. | January 2019 transport example. Does not supply generic network capacity equations, utility limits or universal grades. |

The hierarchy, all questions, candidate fields, function contracts and adoption
policies are proposed local design derived from these concepts. Sources do not
mandate this exact structure. Capacity records retain an external engineering
statement and its conditions; the sources do not establish its numerical value.
No source text was copied into the model beyond short names and terms.

Discovery exclusions: the attempted LandInfra 15-111r1 HTML address returned a
browser error; it is not admitted. An initial FHWA /asset/pubs/hif19006.pdf
address also failed; the admitted /asset/guidance/hif19006.pdf returned readable
content. Neither browser result is a measured direct HTTP response.

Open gates: direct reachability, content hashes, maintained versions, licenses
for an adopting use, claim-level independent verification and sector/jurisdiction
applicability. Browser access alone closes none of these gates.
