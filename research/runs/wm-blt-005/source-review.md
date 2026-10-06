# Source review and verification limits

Reviewed by Codex on 2026-10-06 through the web tool. Seven primary sources from four organizations inform the proposed record design. Browser retrieval is distinct from direct HTTP measurement, current-version verification, licensing review and implementation conformance. No direct HTTP request was attempted under the owner-reported sandbox restriction. The measured HTTP response count is zero; it is not a failure count for the source sites. check_sources.py reproduces the WM-POL-017 checker with only the model identifier changed for coordinator execution outside the sandbox.

Sources support concepts; the local hierarchy, questions, roles, fields and proposed functions are design proposals. They are not normative requirements quoted from these sources.

| ID | Official evidence reviewed | Admitted support and limits |
|---|---|---|
| SRC-001 | [IFC IfcFacility](https://standards.buildingsmart.org/IFC/RELEASE/IFC4_3/HTML/lexical/IfcFacility.htm), 4.3.2.0, semantic definition and identity/decomposition attributes | Facility subclasses and decomposition support asset classification and component references. Information ownership is not land title. Full exchange mapping was not tested. |
| SRC-002 | [InfraGML Part 2](https://docs.ogc.org/is/16-102r2/16-102r2.html), 16-102r2, sections 1 and 7.1-7.3 | Distinguishes facility/part structure from improvement projects, with geometry and linear-reference dependencies. Vercy partition and actual conformance remain proposed. |
| SRC-003 | [IFC IfcEarthworksElement](https://standards.buildingsmart.org/IFC/RELEASE/IFC4_3/HTML/lexical/IfcEarthworksElement.htm), 4.3.2.0, semantic definition and subtype listing | Engineered ground elements inform fabric scope. Does not provide a geotechnical design method or a test acceptance threshold. |
| SRC-004 | [EPA installation and maintenance guidance](https://www.epa.gov/green-infrastructure/green-infrastructure-installation-operation-and-maintenance), installation, maintenance planning and record tracking sections | Supports questions about stormwater-asset inspection, responsibilities and maintenance evidence. No universal interval, duty or design rule is asserted. Living page version requires verification. |
| SRC-005 | [SOSA/SSN](https://www.w3.org/TR/2017/REC-vocab-ssn-20171019/), Recommendation 2017-10-19, observation terms | Supports separation of feature, observed property, procedure, result, phenomenon time and result time. Units, uncertainty and assessment authority are local profile requirements, not supplied safety certification. |
| SRC-006 | [PROV-O](https://www.w3.org/TR/2013/REC-prov-o-20130430/), Recommendation 2013-04-30, starting-point and derivation/revision terms | Supports evidence attribution and revision links. Does not establish truth, access rights, retention law or approval. |
| SRC-007 | [OGC LandInfra / InfraGML overview](https://www.ogc.org/standards/infragml/), scope and parts catalogue | Supports separation of land, facilities, projects, survey and alignment. Initial LandInfra wet-infrastructure exclusion is retained as a mapping limitation. This overview is not an additional independent standards organization. |

All seven pages were available through browser text retrieval. Selected sections were inspected; no claim is made that every clause or linked schema was examined. Source timestamps denote this research access, not origin-server response timestamps.

The LandInfra conceptual document itself returned a web-tool internal error on direct opening; its indexed excerpt was only a discovery lead and is not an admitted source. The general highway asset-management landing page was inspected as a lead but not admitted because the selected maintenance evidence is more specific. No source has been marked independently verified.

Coordinator follow-up: run the checker, inspect redirects and challenge flags, verify pinned editions and living-page revisions, check source licenses and claim-to-profile applicability, then obtain independent review. An HTTP 200 by itself closes none of the semantic or version holds.
