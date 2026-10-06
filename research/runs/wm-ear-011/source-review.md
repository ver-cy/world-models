# WM-EAR-011 source review

Date: 2026-10-06. Reviewer: Codex. Eight primary sources were accessed through
the browser research tool. Selected relevant text was inspected; this is not a
claim of full-document review, independent verification or current conformance.
No source bodies are copied into this package. All field groups, local functions
and service policies are proposed modeling decisions, not quotations or claims
that a standard prescribes the Vercy hierarchy.

Direct HTTP was not attempted because the owner reports the sandbox blocks it.
No HTTP status, redirect chain or response digest has been measured locally.
`source-http-checks.json` distinguishes this from an attempted request failure.
`check_sources.py` is the completed example's checker with only its model ID
changed. The coordinator can run it outside the sandbox. HTTP success alone
will not close version, license, substantive claim or legal-applicability holds.

| Source | Selected evidence and local design use | Limit |
| --- | --- | --- |
| SRC-001 [FAO LCCS Part One](https://www.fao.org/4/y7220e/y7220e06.htm) | Chapters 2.1-2.3 distinguish observed surface cover, human activity and a map legend. Chapter 3 motivates diagnostic criteria. Anchors separate assertion families and versioned scheme bindings. | Historical conceptual manual, not a universal legend or a reviewed ISO standard. |
| SRC-002 [INSPIRE Land Cover](https://inspire-mif.github.io/technical-guidelines/data/lc/dataspecification_lc.html) | How-to-read section identifies version 3.0. Sections 5.5.2.1-5.5.2.2 describe unit geometry, observation, class code, mosaic and observation date. Anchors unit support and observation/class separation. | Selected HTML sections only. Proposed grid-cell records need a separate binding; no claim of direct vector-schema conformance. |
| SRC-003 [INSPIRE Land Use](https://inspire-mif.github.io/technical-guidelines/data/lu/dataspecification_lu.html) | Sections 5.2.4-5.2.6 and 5.3 distinguish stable identity/version time and existing/planned-use schemas. Sections 5.3.1.2-5.3.1.4 explain independent plan geometry and official documentation. Anchors optional parcel links and qualified instrument references. | Technical guidance is not proof of a specific instrument's current legal effect. No jurisdiction's zoning law was adjudicated. |
| SRC-004 [EEA CLC2018 layer metadata](https://copernicus.discomap.eea.europa.eu/arcgis/rest/services/Corine/CLC2018_LAEA/MapServer/0) | Layer description reports status MMU 25 ha, minimum width 100 m and change MMU 5 ha. Illustrates why product scale and change-map thresholds need separate fields. | Service metadata is unpinned; no dataset download or measured accuracy check. Those numbers are examples, not model defaults. |
| SRC-005 [WorldCover usage guidance](https://esa-worldcover.org/en/data-access) | Usage section identifies 2020 v100 and 2021 v200 and warns that map differences include both real change and algorithm differences. Anchors the comparability refusal gate. | No raster was processed and no local accuracy or transition was independently validated. |
| SRC-006 [W3C PROV-O](https://www.w3.org/TR/prov-o/) | Starting-point and expanded terms distinguish entities, activities, agents, derivation and revision. Anchors local evidence lineage. | Vocabulary alignment only; local roles, access, disposal and truth assessment are explicit design policies. |
| SRC-007 [OGC API - Features Core](https://docs.ogc.org/is/17-069r4/17-069r4.html) | Feature/collection terminology, Core resources and conformance sections anchor a possible identity-preserving feature delivery projection. | No endpoint or conformance suite tested; this does not supply a raster coverage API. |
| SRC-008 [Eurostat LUCAS methodology](https://ec.europa.eu/eurostat/en/web/lucas/methodology) | Field-survey, harmonized classification and quality/report references anchor source-mode and sampling questions. | Linked round-specific sampling/quality reports were not fully reviewed. No statistical estimator is implemented or prescribed. |

The main Copernicus product page and a dated PROV-O URL returned research-tool
retrieval errors. Their content was not admitted from those failed opens. The
admitted official layer metadata and general PROV-O Recommendation URL above
were successfully retrieved instead. Tool retrieval outcomes are not measured
origin-server HTTP results.

## Boundary and supplement reconciliation

The registry row has no legacy_alias or existing_spec_ref. No legacy successor
specification applies. The relation ledger has no WM-EAR-011 row; the registry's
WM-PLC-002 parent candidate still requires explicit reconciliation. It becomes
an optional parcel reference: neither a sampled point nor an arbitrary grid
cell has to be a cadastral child. Planning geometry is separately mastered.

The 2026-10-06 card supplement explicitly says no new sources were read and is
unreviewed. It was used only to identify questions. Its general distinction
between cover and use is supported by SRC-001 and SRC-003. Its compressed claim
that use is declared in plans/registers is incomplete: actual activity can be
observed or reported, as SRC-001 and SRC-008 support. This draft separates that
from planned/designated use. The supplement's parcel-parent wording is not
admitted as mandatory inheritance. Its proposed authorization question becomes
an external evidence reference, never a local determination of a violation.
ISO 19144-2 and generic map/coverage service claims were not admitted as reviewed
standards. No content is attributed to the supplement's author as an external
research pass. The supplement is unchanged.

## Remaining verification

An adopting profile must pin current source versions, original product/legend
definitions, legal instruments, redistribution licenses and geographic scope.
It must implement nested schemas, crosswalk tests, spatial comparison fixtures,
privacy/retention rules and appropriate statistical quality methods. These are
visible publication holds. Browser access plus research validation does not
close any of those gates.
