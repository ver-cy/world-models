# Source review and verification limits

Reviewed on 2026-10-07 by Codex. URLs and bibliographic pins are in
codex.result.json. Accessed-at records this research session, not a direct HTTP
verification timestamp. Official indexed text is distinguished from retrieved
document content. No source is independently reviewed by a second provider.

| Source | Observed access | Selected support and limits |
|---|---|---|
| SRC-001 | Official Gold Book indexed text; direct web opening returned 403 or internal fetch error | Constant-composition definition and constituent entities. It is a scientific starting point, not a universal rule for regulatory grouping. |
| SRC-002 | Official ECHA indexed text; direct web opening returned 403 | Mono-constituent, multi-constituent and UVCB categories. No thresholds, current legal obligations or operational process details adopted. |
| SRC-003 | Official ECHA indexed text; full web opening failed | Names, identifiers, formulae where applicable, composition, purity and evaluated analytical information. Full current guidance remains unverified. |
| SRC-004 | Full primary paper accessible through the web tool | Read layered identity design, source-structure normalization, stereo/isotope features and historical limitations. The 2015 limits are not asserted as the current software support matrix. |
| SRC-005 | Full NIST guide accessible through the web tool | Read formula matching, phase and condition-qualified data types, fluid properties and references. Particular property values were neither imported nor independently verified. |
| SRC-006 | Full OECD overview accessible through the web tool | Read study and endpoint formats, data exchange and the explicit distinction from regulatory data requirements. Individual template and XSD packages were not inspected. |
| SRC-007 | Full official OSHA Appendix D accessible through the web tool | Read identification, ingredient, property, reactivity and revision organization. The generic hazcom/appendix-d URL failed; the admitted regulations URL opened. Its current effective applicability requires legal-profile review. |
| SRC-008 | Full W3C recommendation accessible through the web tool | Read entity/activity/agent attribution, derivation and revision concepts. Local governance and retention are authored policies, not normative PROV requirements. |
| SRC-009 | Full RFC accessible through the web tool | Read section 5.6 timestamp grammar. The model's precision and event/ingestion distinction is an authored profile using that syntax. |

Source-to-structure mapping: identity uses SRC-001 through SRC-004; composition
uses SRC-002, SRC-003 and SRC-007; representation uses SRC-004 and SRC-005;
properties use SRC-005 and SRC-006; behavior uses SRC-005 through SRC-007;
recognition uses SRC-003, SRC-005 and SRC-006; lineage and stewardship use
SRC-008 and SRC-009; safety and exchange retain scoped links to SRC-006 and
SRC-007. Every structural node and candidate field group carries source refs.
Questions, grouping and local governance are authored design, not quotations or
claims that external standards mandate this exact model.

Direct HTTP requests were not attempted, following the owner's notice that the
sandbox blocks them. There are zero measured HTTP 200 responses, not nine
measured failures. Browser retrieval is not a direct HTTP status check. Run
check_sources.py outside this sandbox to measure status, redirects and hashes.
The checker follows the completed example unchanged except for the model ID.
HTTP success will still not establish claim support, current version, license,
jurisdictional applicability or scientific adequacy. Those checks remain open.
