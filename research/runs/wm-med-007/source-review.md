# Source review - WM-MED-007

Reviewed 2026-10-07 by Codex. All nine admitted sources are primary documents.
Access means web-tool content access and selected-section review, not a local
HTTP request, whole-document certification or confirmation of the latest edition.
The source accessed_at field records dossier serialization on the review date.
All local HTTP statuses are unmeasured. The coordinator checker is copied from
WM-POL-017 with only its model identifier changed. It has not been run locally.

| Source | Evidence reviewed | Use and limits |
| --- | --- | --- |
| SRC-001 | [ETSI EN 300 468 V1.19.1](https://www.etsi.org/deliver/etsi_en/300400_300499/300468/01.19.01_60/en_300468v011901p.pdf), full PDF accessible; selected definitions, SDT/EIT/running-status and service-move passages | Service/event distinction and scoped DVB labels support the identity design. A broadcast metadata table does not prove actual reception. Other broadcast systems need separate mappings. |
| SRC-002 | [RFC 8216](https://www.rfc-editor.org/rfc/rfc8216.html), HTML accessible; sections 2, 4.3 and 6 | Playlist/rendition distinctions, discontinuity and media-time interpretation support delivery bindings. This is an Informational Independent Submission for protocol version 7. Later extensions and their status were not reviewed. |
| SRC-003 | [RFC 3550](https://www.rfc-editor.org/rfc/rfc3550.html), HTML accessible; sections 5.1 and 6.4, including clock correspondence and reception reports | Transport quantities require units and measurement scope. A reception report cannot substantiate audience reach. Updates and all transport profiles remain unreviewed. |
| SRC-004 | [EBU R 128](https://tech.ebu.ch/docs/r/r128.pdf), five-page PDF accessible; recommendation and measurement context | Supports separating loudness, range and true peak and retaining method/profile. No single numeric target is imposed on every stream. Landing page identifies version 5.0, November 2023; mutable PDF needs coordinator hash capture. |
| SRC-005 | [WCAG 2.2 dated Recommendation](https://www.w3.org/TR/2024/REC-WCAG22-20241212/), HTML accessible; time-based-media criteria | Supports live/prerecorded distinctions and scoped accessibility review. Track presence is an input, not whole-service conformance. Broadcast law is not inferred from a web accessibility standard. |
| SRC-006 | [MRC Digital Audience-Based Measurement Standards](https://www.mediaratingcouncil.org/sites/default/files/Standards/MRC%20Digital%20Audience-Based%20Measurement%20Standards%20Final%201.0.pdf), 71-page PDF accessible; cover, duration, unique-measure basis, filtration and privacy sections | Cover states Final Version 1.0, December 2017 despite a stale PDF metadata title. Supports method disclosure and separation of machine and person measures. The model's assertion records are proposed design; no accreditation or radio-panel validation is claimed. |
| SRC-007 | [GDPR original Official Journal act](https://eur-lex.europa.eu/eli/reg/2016/679/oj/eng), English text accessible; Articles 5, 6, 17 and 32 | Used for qualified data-governance questions and retention constraints. Current consolidation, local implementation and case-specific legal basis are not verified. |
| SRC-008 | [PROV-O dated Recommendation](https://www.w3.org/TR/2013/REC-prov-o-20130430/), HTML accessible; starting-point terms and revision/derivation/attribution | Supports lineage vocabulary. Stable local record identity, concurrency controls and evidence views are model-design choices, not PROV requirements. |
| SRC-009 | [ODRL 2.2 dated Recommendation](https://www.w3.org/TR/2018/REC-odrl-model-20180215/), HTML accessible; rules, constraints, policy conflict and profile sections | Supports policy references and scoped assertions. The design does not implement ODRL evaluation or establish legal entitlement. |

The admitted standards inform original modelling questions, fields, local
operations and groupings. These design proposals are not represented as source
requirements. Repository service-layer rules supply master identity priority,
artifact naming, timestamp and bootstrap conventions.

The audiovisual directive was investigated as a supplement lead but not admitted.
Search evidence identified a newer consolidation dated 2025-02-08. Attempts to
open it returned only a short unusable page; an older-version open redirected
to an unrelated journal page. No claim of current broadcast law relies on it.
Emergency, advertising, licensing and regional obligations remain policy-level
profile questions and explicit research gaps.

No secondary source was admitted. No full source body is stored here. A local
HTTP 200 count of zero denotes zero measurements, not nine failed requests.
Browser access does not close current-version, errata, applicability, licensing,
independent-review or direct-source verification holds.
