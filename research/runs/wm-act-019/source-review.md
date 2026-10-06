# WM-ACT-019 source review

Codex reviewed selected official source content through the web tool on
2026-10-06. This is claim-level research, not independent review or a live
HTTP audit. Direct requests were not attempted because the owner reports that
the sandbox blocks them. No local HTTP status or response digest was measured.
check_sources.py is the WM-POL-017 checker with only the model ID changed.
The coordinator can run it outside the sandbox. A successful HTTP status alone
does not verify the content, version, licensing or suitability of a source.

| ID | Source and reviewed locator | Evidence admitted | Retrieval and applicability limits |
|---|---|---|---|
| SRC-001 | [NIMS Third Edition](https://training.fema.gov/EMIWeb/IS/IS700b/Handouts/National_Incident_Management%20System_Third%20Edition_October_2017.pdf), October 2017, management characteristics pp. 20-23; planning and documentation references | Incident objectives, scoped responsibilities, command transfer and external response coordination inform the authored boundary. | Official training-host PDF was accessible as extracted text, 133 PDF pages. The alternate main-site URL returned 403 through the web tool. Selected sections only; US applicability and latest-version status remain open. |
| SRC-002 | [CAP 1.2](https://docs.oasis-open.org/emergency/cap/v1.2/CAP-v1.2-os.html), 2010-07-01, sections 3.2.1-3.2.4 | Message identity and incident references differ; scope and assessment qualifiers must survive local mapping. | HTML accessible. No producer, consumer or transport conformance tests; adopted profiles and errata need verification. |
| SRC-003 | [UNDRR disaster terminology](https://www.undrr.org/terminology/disaster), 2017 | Disaster and emergency differ; impact may involve several domains; slow onset defeats a discrete-onset-only rule. | Full short entry accessible. Terminology does not supply local declaration powers or severity thresholds. |
| SRC-004 | [WHO ERF Edition 2.1](https://www.who.int/publications/i/item/9789240058064), 2024-02-12, publication overview | Assessment, grading and response are distinct institutional concerns. | Overview accessible; linked full-text retrieval returned an internal error. No detailed grading rules, deadlines or operational protocols are admitted. |
| SRC-005 | [NIST SP 800-61r3](https://nvlpubs.nist.gov/nistpubs/SpecialPublications/NIST.SP.800-61r3.pdf), April 2025, RS.MA and RC.RP, selected lessons-learned text | Operational comparison supports qualification, priority and evidence-based recovery criteria; continuous learning need not await final closure. | PDF accessible as extracted text, 48 pages. Cybersecurity-specific guidance stays bounded; no tactical guidance or universal emergency lifecycle is imported. |
| SRC-006 | [PROV-O](https://www.w3.org/TR/prov-o/), 2013-04-30, starting-point terms and derivation/revision definitions | Source attribution, derivation and supersession inform assertion provenance. | HTML accessible; ontology alignment does not certify truth, legal authority or implement a provenance service. |
| SRC-007 | [RFC 3339](https://www.rfc-editor.org/rfc/rfc3339), July 2002, section 5.6 | Timestamp syntax supports explicit time-zone offsets and seconds. | RFC text accessible through the RFC Editor redirect. Separating incident time roles is an authored design; exact clocks and causal order are not assured. |
| SRC-008 | [WHO AAR guidance](https://www.who.int/publications/i/item/WHO-WHE-CPI-2019.4), 2019-04-01, publication overview | Structured review and follow-up support a bounded learning concern. | Overview accessible; full handbook was not retrieved. No mandatory review timetable or institutional rollout is inferred. |

Eight primary sources from seven organizations are admitted. All eight URLs had
selected content accessible via the web tool; this does not mean eight locally
measured HTTP 200 responses. Source timestamps record this research access.
Current-version, licensing, adopter applicability and independent substantive
verification remain open for each source.

The legacy specification and unreviewed supplement contribute no independent
source count. Their useful leads were admitted only where the evidence above
supports them. Their occurrence inheritance, public-feed and single-closure
claims were rejected or narrowed in boundary-reconciliation.md.

Generic privacy, retention, idempotency and refusal rules are explicit authored
adoption safeguards. They are not presented as statutes or requirements of a
specific source. Qualified local legal and records-policy review is required.
