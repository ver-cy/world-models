# WM-LIV-020 source review

Research date: 2026-10-07. Codex performed browser search and retrieval of primary
standards, first-party documentation and original research. The entries below
describe actual access, not independent verification or measured HTTP status.
All structural questions and service rules are proposed local design choices
grounded in these concepts; no cited standard prescribes this exact hierarchy.

| Source | Evidence access and admitted support | Limits |
| --- | --- | --- |
| SRC-001 | [MIxS documentation](https://genomicsstandardsconsortium.github.io/mixs/) opened successfully. Index describes sequence checklists and environmental extensions, including host-associated, soil, water and microbial mat contexts. | Rolling documentation has no pinned release in this run. Initial gensc.org/mixs route failed; the admitted URL is the accessible documentation site. No claim that every community requires sequencing. |
| SRC-002 | [Darwin Core terms](https://dwc.tdwg.org/terms/) opened successfully. Event, occurrence, material sample, location, sampling effort and quantities support field-observation evidence. | Term-set release not pinned. Proposed community continuity is local design, not a Darwin Core identity rule. |
| SRC-003 | [BioSample FAQ](https://www.ncbi.nlm.nih.gov/biosample/docs/submission/faq/) opened successfully. Physical sample metadata and accession links distinguish specimens from analysis data and community identity. | No universal accession requirement and no claim that submission proves custody, ownership or consent. |
| SRC-004 | [BIOM 2.1](https://biom-format.org/documentation/format_versions/biom-2.1.html) opened successfully. Matrix axes, identifiers, metadata and table types support exchange design. | Format 2.1 is identified; no parser, exporter or round-trip conformance tested. Not a definition of abundance units or scientific validity. |
| SRC-005 | [STORMS original article](https://www.nature.com/articles/s41591-021-01552-x) supplied substantial indexed article text through browser search, including reporting scope, design and limitations. | Direct article open failed. PMC mirror returned a browser challenge. Do not label this a direct full-text retrieval. Checklist reports transparency, not study quality. Detailed checklist implementation remains deferred. |
| SRC-006 | [Salter et al. original study](https://pmc.ncbi.nlm.nih.gov/articles/PMC4228153/) opened successfully. Original contamination evidence supports keeping controls and batch-related uncertainty. | No handling protocol, universal contamination threshold or biological hazard classification is inferred. |
| SRC-007 | [ENVO repository README](https://github.com/EnvironmentOntology/envo) opened successfully. Environment types, environmental features and materials support context bindings. | No ontology release or individual class mapping is pinned. README explicitly disclaims being an authority itself. No taxon or biological membership truth is inferred. |
| SRC-008 | [PROV-O](https://www.w3.org/TR/prov-o/) opened successfully. Header identifies the 2013-04-30 Recommendation. Entity, activity, agent and derivation concepts support evidence lineage. | Provenance records do not establish truth, rights or permission. RDF mapping and conformance untested. |
| SRC-009 | [Vandeputte et al. original study abstract](https://pubmed.ncbi.nlm.nih.gov/29143816/) opened successfully. Relative-profile limitations support keeping independent absolute quantity evidence distinct. | Publisher full article open failed. Abstract-only support; no clinical or quantitative effect claims are imported. |
| SRC-010 | [STREAMS original consensus statement](https://www.nature.com/articles/s41564-025-02186-2) opened with a cookie-related redirect but yielded title, date, public abstract and data-availability information. Its scope includes environmental, synthetic and non-human host-associated research. | Subscription preview, not full text. Full checklist and examples were not read; only scope is admitted. Exact mapping and compliance remain a hold. |

Direct HTTP requests were not attempted because the owner reports that the
sandbox blocks them. `source-http-checks.json` records request_count 0, unknown
statuses and zero measured HTTP 200 responses. It does not claim ten failed
requests or ten verified live sources. `check_sources.py` uses the same checker
as WM-POL-017 with only the model identifier changed. The coordinator can run it
outside the sandbox. HTTP success alone will not establish claim support,
current versions, licensing, applicability or independent review.

The source set represents more than three evidence-producing organizations:
the standards consortium, biodiversity standards community, public sequence
archive, format project, ontology community, web standards body and original
research groups. Hosting multiple articles on one archive does not make the
archive their author. Ten sources are admitted with explicit access limits.

No copyrighted article text is reproduced in the result; questions, boundaries
and operations are original research design proposals. No brand or company is
assigned as an owner. Rights, legal applicability, biosafety and clinical use
remain qualified policy decisions, not conclusions from these sources.
