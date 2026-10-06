# WM-KNW-004 source review

Reviewed by Codex on 2026-10-06. Eight primary sources from five organizations
were available through the browser research service. Selected relevant sections
were inspected, not every line of each standard. This is not independent review.
No direct HTTP requests were attempted under the owner-reported sandbox block.
No HTTP status, response digest or current release pin has been locally measured.
The timestamp in each source record marks this research session, not a source
publication date or a successful direct HTTP check.

| ID | Source and inspected support | Qualification |
| --- | --- | --- |
| SRC-001 | [KCS v6 Article Structure](https://library.serviceinnovation.org/KCS/KCS_v6/KCS_v6_Practices_Guide/030/040/010/020), overview, basic fields and resolution discussion | Reusable context differs from an individual case; cause is optional. The proposed hierarchy and fields are original design, not a prescribed KCS schema. |
| SRC-002 | [KCS v6 Article State](https://library.serviceinnovation.org/KCS/KCS_v6/KCS_v6_Practices_Guide/030/040/010/030), confidence, audience, governance and archive discussion | Incomplete articles and revisable confidence are admitted. Examples do not establish a universal approval workflow or retention obligation. |
| SRC-003 | [KCS v6 Reuse is Review](https://library.serviceinnovation.org/KCS/KCS_v6/KCS_v6_Practices_Guide/030/030/040/020), demand-driven review and feedback | Supports optional demand triggers. No numerical performance or reuse threshold is adopted. |
| SRC-004 | [TechArticle](https://schema.org/TechArticle), type hierarchy, dependencies, proficiencyLevel, articleBody, version and inherited metadata | Page explicitly says development version. Align technical articles conditionally; nontechnical articles do not inherit this type automatically. Release pin remains open. |
| SRC-005 | [DCMI Metadata Terms](https://www.dublincore.org/specifications/dublin-core/dcmi-terms/), identifier, language, rights/accessRights, version/format and replacement terms | Page displays Recommendation issued 2020-01-20. Descriptive rights metadata is not access enforcement. Version change and format change are distinct. |
| SRC-006 | [PROV-O](https://www.w3.org/TR/prov-o/), entity, attribution, primary-source and revision derivation concepts | Recommendation 2013-04-30 displayed. Provenance is not truth or authority; no tested RDF mapping is supplied. |
| SRC-007 | [WCAG 2.2](https://www.w3.org/TR/WCAG22/), selected language, structure and alternative-content criteria | Recommendation 2024-12-12 displayed. Questions elicit rendition-specific checks, not a claim of article, page or site conformance. |
| SRC-008 | [RFC 3339](https://www.rfc-editor.org/rfc/rfc3339), section 5.6 grammar | Browser redirected to the RFC information page with RFC text. July 2002 text inspected; direct redirects, bytes and status remain unmeasured. Timestamp syntax does not choose review policy. |

The initial search surfaced newer KCS paths whose navigation advertised a 2027
guide, and one fetch timed out. Those pages are excluded from the admitted source
set. The inspected v6 pages above are used with an explicit mutable-version hold.
No DITA, vendor API, performance statistic or secondary source is admitted.

## Evidence and inference

Sources support the named concepts. Article/revision keys, scoped local
operations, refusal behavior, concurrency guards, minimum tombstones and the
Bundle/Layer grouping are authored design proposals. They are not statements
that a source mandates or implements this model. Governance, privacy, retention
and domain safety rules require adopting-profile review. No universal legal
requirement is asserted.

## Supplement reconciliation

The 2026-10-06 unreviewed supplement was read only as a lead. The retained ideas
of bounded issue, audience, version, stewardship and correction were checked
against the sources above. The following claims were narrowed or rejected:

- Fixed review cycles are profile choices; demand-driven review also fits.
- A separate human approver for every publication is not a universal source
  requirement. This draft records the actual policy and decision authority.
- Article consumption by an agent does not make it an executable skill.
- Informational entities have nonphysical properties such as language,
  confidence and applicability; absence of physical quantities is narrower.
- A case link or reuse count does not prove successful resolution.
- DITA bindings were not verified and remain deferred.

The registry has no legacy alias, existing specification reference or known
relationship-ledger edge for WM-KNW-004. Candidate neighbors were independently
checked for registry identity and remain optional unpinned references, not new
shared registry assertions. The registry's standalone-mm value describes the
record plane; entity is the proposed subject kind.

## Coordinator source gate

Run check_sources.py outside the sandbox. It uses the same HTTP checking code
as wm-pol-017 with only the model ID substituted. A successful response alone
does not close substantive claim support, version, license or applicability
checks. source-http-checks.json currently records zero attempts and unmeasured
statuses, not blocked requests that were never made. Preserve the hold until
the coordinator records direct checks and a reviewer verifies the source pins.
