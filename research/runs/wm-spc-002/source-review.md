# WM-SPC-002 source review

Reviewed by Codex on 2026-10-07. These are selected claim checks, not exhaustive
scientific review or independent verification. Source timestamps record the
research session, not a measured direct HTTP response time. Seven documents
were browser-readable. One resolution was available only as indexed text.
Direct HTTP checks were not attempted because the owner reports a sandbox
block. The measured HTTP 200 count is zero from zero attempts. The coordinator
can run `check_sources.py`, copied from WM-POL-017 with only the model ID changed.
HTTP success alone would not verify scientific claims, current versions or licences.

| Source | Evidence reviewed | Support and limits |
| --- | --- | --- |
| SRC-001 | [IAU B5/B6 PDF](https://www.iau.org/static/resolutions/Resolution_GA26-5-6.pdf), indexed B5 text; [official resolution list](https://iau.org/Iau/Publications/List-of-Resolutions), 2006 entry | Indexed B5 text scopes the planet categories to the Solar System and excludes satellites from that partition. Browser PDF open failed with reported 404; the official list's replacement Drive link returned a loading/sign-in shell. Full document and latest status remain unverified. Used only to constrain scope, not assert a universal definition. |
| SRC-002 | [Horizons manual](https://ssd.jpl.nasa.gov/horizons/manual.html), Introduction, General Definitions, Reference Frames, Specification of Time, Statistical Uncertainties and Statement of Ephemeris Limitations | Distinguishes target, origin and observer; documents frames, scales and solution limitations. Page displays 4.98e dated 2026-08-25. No ephemeris was computed or tested. Service target eligibility is broader than this natural-body boundary. |
| SRC-003 | [SBDB API](https://ssd-api.jpl.nasa.gov/doc/sbdb.html), version heading, object fields, output sections and example solution | Supports scoped designations, ambiguous matches, orbit IDs, epochs, covariance and physical-parameter references. Page displays 1.3 (2021 September). Documentation was read; no catalogue response or current body values were fetched. |
| SRC-004 | [SIMBAD contents guide](https://simbad.cds.unistra.fr/Pages/guide/ch15.htx), classification, positional data, measurement lists, photometry and historical measurements | Supports stellar position and motion context, uncertainty, bibliography and qualified variability. Its photometry section warns that positional cross-match does not guarantee the same source. Some guide material is historical; its catalogue taxonomy and precision grades are not adopted as universal rules. |
| SRC-005 | [IVOA generated Meas documentation](https://www.ivoa.net/documents/Meas/20221004/Meas-v1.0.html), model abstract, errors, asymmetric values, bounds and ellipses | Supports conceptual separation of value, coordinate context and uncertainty. URL folder says 20221004 and filename v1.0, while the page reports version 2.0 and 2021-10-19. Attempts to open the containing directory and a guessed recommendation page failed. Normative version is unresolved; only conceptual alignment is admitted. |
| SRC-006 | [Exoplanet Archive table definitions](https://exoplanetarchive.ipac.caltech.edu/docs/API_PS_columns.html), table choice, names, system composition, mass fields and stellar parameters | Distinguishes parameter sets and references, mass from projected mass, limits and stellar properties. No current exoplanet entries were inspected; table release, field stability and unit conversions require profile verification. |
| SRC-007 | [Sentry introduction](https://cneos.jpl.nasa.gov/sentry/intro.html), orbit update and uncertainty discussion | Supports the distinction between nominal solutions, uncertainty and assessed encounter possibilities. No live threat list or current risk assessment was retrieved. Only references to externally issued assessments are in scope. |
| SRC-008 | [PROV-O](https://www.w3.org/TR/prov-o/), recommendation heading and revision/derivation definitions | Supports conceptual attribution and revision links. Recommendation dated 2013-04-30. Local CRUD, access and retention rules are proposed design decisions, not claimed requirements of this ontology. |

## Boundary and supplement reconciliation

The registry has no legacy alias and no existing specification reference. The
relation ledger has no WM-SPC-002 rows. Composition links are explicitly proposed.
WM-SPC-003's incoming registry parent pointer is interpreted as contextual
association; an observation is neither a natural body subtype nor an owned
body lifecycle. The registry's standalone-mm label is a record-plane category,
not a valid subject-kind enum. The proposed subject kind is entity.

The supplement was read and left unchanged. Natural-body scope, scoped identity,
qualified properties and observation references survive the source check.
The proposal rejects a mandatory known orbit, mandatory solid surface, uniform
units or one universal planet classifier for every body. It does not adopt the
supplement's agent permission to compute positions as an implemented function.
Its ownership and legal-context leads are not admitted as legal conclusions.
Risk and mission content remains reference and policy level. Specialized stellar
remnant physics and detailed geology are explicitly deferred.

## Design status

Every hierarchy node has source references. Questions and service rules are
proposed requirements elicitation, not quotations or assertions that the sources
mandate this exact structure. Four optional object groups per finding are
candidate answer data, not a complete nested instance schema. All six functions
are proposed local operations with preconditions and refusal outputs. Provider
waiver, version pinning, profile scope, rights and executable conformance remain
holds. Claude and Grok supplied no admitted result.
