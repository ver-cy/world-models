# Source review for WM-ACT-010

Reviewed by Codex on 2026-10-06 through the browser research tool. This is
selected claim support, not an independent review, conformance assessment or
verification that every document is the latest applicable edition. Full
document availability means the browser returned text; it does not mean every
clause was read. No direct HTTP checks were attempted in this sandbox, as
instructed by the owner. No response status, certificate check or body hash was
measured locally. The coordinator can run check_sources.py outside the sandbox.

The hierarchy, questions, candidate fields, record functions and service rules
are proposed local design. Sources support the underlying distinctions, not
the exact proposed hierarchy, mandatory fields, authorization policy or code.

| Source | Browser evidence and selected support | Limits |
|---|---|---|
| SRC-001 | [Job Order, section 6.3.4](https://reference.opcfoundation.org/specs/OPC-10031-4/6.3.4), full section retrieved. Order requirements and proposed times differ from actuals. Work-master alternatives or an unspecified work master are permitted. Header displays 2.00.0. | No full ISA-95 text or runtime conformance reviewed. A universal one-order/one-run mapping is not established. |
| SRC-002 | [Job Response, section 6.3.5](https://reference.opcfoundation.org/specs/OPC-10031-4/6.3.5), full section retrieved. Response ID, order ID, state, actual times and resource actuals support separate report identity. Header displays 2.00.0. | A report is not automatically one production occurrence. Field presence rules apply to this binding only. |
| SRC-003 | [Machinery Job Management](https://reference.opcfoundation.org/specs/OPC-40001-3/full), full text available; selected sections 3.2.2, 7.1, 7.2 and 9.2 read. Version 1.0.1. Its completed-run definition is narrower than this model. Output and result reporting informs qualified accounting. | Map only eligible completed units to the source run term. Continuous-window and incomplete-attempt mapping needs a tested profile. No universal yield equation follows. |
| SRC-004 | [EPCIS](https://ref.gs1.org/standards/epcis/2.0.1/), 229-page PDF text available. Section 7.4.5 distinguishes transformation inputs and outputs and possible contribution. Linked events can carry partial input/output reports. Correction-query fields confirm correction links are part of exchange. | URL says 2.0.1 while PDF footer says Release 2.0, June 2022. Patch identity needs coordinator verification. Possible contribution is not exact allocation. Not every local run qualifies as a TransformationEvent. |
| SRC-005 | [CBV](https://ref.gs1.org/standards/cbv/2.0.0/), 124-page PDF text available. Business-step and disposition entries, including inspection outcomes, were checked. Footer identifies Release 2.0, June 2022. | Vocabulary is not legal release authority, a complete quality workflow or an inspection engine. |
| SRC-006 | [PROV-O](https://www.w3.org/TR/prov-o/), full text available. Sections 3 and 5 support activity/entity distinction, qualified responsibility, usage, generation and revision provenance. Recommendation date is 30 April 2013. | Conceptual mapping only. Provenance neither proves truth nor prescribes retention. The local access and correction rules are design proposals. |
| SRC-007 | [NIST digital-thread project](https://www.nist.gov/ctl/smart-connected-systems-division/smart-connected-manufacturing-systems-group/enabling-digital), page retrieved. Historical 2013-2018 project overview supports exchange across engineering, manufacturing and quality. | Contextual primary public-authority evidence, not a normative manufacturing schema or certification. Detailed linked studies were not admitted. |
| SRC-008 | [SI Brochure](https://www.bipm.org/en/publications/si-brochure), landing page and linked 102-page English PDF retrieved. PDF title identifies 9th edition, version 4.01. Selected sections 5.4.1-5.4.7 cover quantities, units and uncertainty. The admitted source URL is the exact English PDF link in codex.result.json. | Landing page says updated in 2026; content/version pin still needs direct verification. Process tolerances and calibration validity are external inputs, not supplied by SI. |

Eight primary source records represent five organizations. Three records are
from one standards family and two from another; source count is not a claim of
eight independent reviews. No secondary source, supplement claim or provider
output was admitted as independent evidence.

The executable checker uses the WM-POL-017 implementation with only the model
identifier changed. HTTP success will establish retrieval evidence only; it
will not close the substantive, version, licensing or independent-review holds.
