# WM-FLW-001 source review

Research date: 2026-10-06. Codex is the sole researcher. The eight admitted
references are primary publications from five organizations. Selected browser
text was inspected; this is not full-document verification, independent review,
proof of current normative applicability or a direct HTTP availability check.
All new questions, grouping, identifiers, proposed functions and service rules
are local design proposals grounded in these concepts, not requirements copied
from the sources. Sources do not endorse this hierarchy.

| ID | Evidence inspected and admitted use | Limit |
| --- | --- | --- |
| SRC-001 | [IRES 2018](https://unstats.un.org/unsd/energystats/methodology/documents/IRES-web.pdf), title, selected chapters 3-5 and 8, especially 4.32-4.35, 5.16, 8.17-8.24 and 8.45-8.46. Product categories, energy basis, stock sign and statistical difference inform the proposed account questions. | Selected passages only. No universal settlement, reserve, licensing or national-account conformance claim. Territory and residence concepts require explicit mapping. |
| SRC-002 | [NIST SP 811 chapter 4](https://www.nist.gov/pml/special-publication-811/nist-guide-si-chapter-4-two-classes-si-units-and-si-prefixes), table 3 and quantity discussion. Joule and watt describe different quantity dimensions; unit alone is insufficient. | Uses stable dimensional concepts only. Latest edition and full current SI definitions/prefixes were not verified. |
| SRC-003 | [EIA natural-gas heat-content definitions](https://www.eia.gov/dnav/ng/TblDefs/ng_cons_heat_tbldef2.asp), definition table and gross/net note. Supports stating calorific basis and retaining the physical quantity. | Undated page; no default factor, mixture rule or fixed gas reference condition is imported. |
| SRC-004 | [IEC 61968-9:2024](https://webstore.iec.ch/en/publication/75041), public scope and edition metadata. Meter-data exchange can cover electrical and some non-electrical uses; protocols are outside its stated scope. | Public abstract only. The paid standard was not obtained. No class-level mapping, control permission or implementation conformance asserted. |
| SRC-005 | [EIA-930 instructions](https://www.eia.gov/survey/form/eia_930/instructions.pdf), general instructions, data definitions, storage examples and data-quality sections, PDF pages 3-10. Physical perimeter, signed interchange, actual/forecast separation and corrections are a bounded US example. | Retrieved form displays approval expiry 2029-07-31, not a publication date. General instructions say hourly integrated megawatts while examples use MWh. A binding must resolve representation explicitly; the draft does not silently rewrite source units. No filing advice or global reporting obligation adopted. |
| SRC-006 | [NIST IR 7628 Revision 1](https://csrc.nist.gov/pubs/ir/7628/r1/final), final-publication landing page, September 2014 date, abstract and privacy/security keywords. Supports risk-based access and disclosure assessment. | The three-volume body was not reviewed. Detailed controls, legal obligations and present adequacy remain unverified. Fine-grained access rules are local design safeguards, not claimed verbatim controls. |
| SRC-007 | [PROV-O](https://www.w3.org/TR/prov-o/), introduction, starting terms and revision/derivation entries. Supports a conceptual model of input evidence, activity, attribution and successor revisions. | No RDF mapping, reasoning engine or authentication proof. The local namespace, hash, retention and authority rules are design decisions. |
| SRC-008 | [EIA storage explanation](https://www.eia.gov/energyexplained/electricity/energy-storage-for-electricity-generation.php), introductory storage and capacity/duration sections. Supports separating stored energy, power rating and duration. | Historical statistics, named assets and forecasts were excluded. No engineering sizing, strategic-reserve entitlement or operational availability certification. |

The IRES stock-change definition uses closing minus opening; its display signs
must not be confused with that definition. The local draft requires a named
equation and source-sign mapping instead of hardcoding an equation for all
profiles. EIA storage can be represented in net generation; a local import must
avoid counting a separate charge term again. These are explicit design checks.

Browser failures and rejected discovery leads: the two English BIPM landing
URLs returned browser internal errors; neither is an admitted source. An EIA
measuring-energy URL also failed. The grid-monitor about route exposed mostly
navigation, so the actual EIA-930 instructions were used. Indexed search snippets
alone did not establish source conformance. No secondary source was admitted.

Direct HTTP was not attempted, following the owner's stated sandbox restriction.
The local report has zero attempts, zero measured responses and null statuses.
This does not mean the sources returned failures. `check_sources.py` reproduces
the wm-pol-017 checker with only the model ID changed; the coordinator can run it
outside the sandbox. An HTTP 200 would establish response availability, not
version currency, claim support or legal/technical applicability.

Source and version verification remains an open publication hold. The resumable
queue must retain unverified live/version status and only a qualified local
claim-review note. No private meter data or operational infrastructure data was
accessed.
