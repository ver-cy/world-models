# Source review and limits

WM-OBJ-010, sequence 333. Reviewed 2026-10-07 by Codex. All structural nodes are proposed modeling choices supported by the cited source topics, not statements that those sources prescribe this hierarchy.

Direct HTTP checks were not attempted because the owner reports they are blocked in the sandbox. There are zero measured HTTP statuses, not eight failed requests. `check_sources.py` follows the wm-pol-017 checker exactly except for the model identifier. The coordinator can run it outside the sandbox. An HTTP 200 still requires challenge-page, version and claim-support review.

| Source | Selected evidence reviewed | Limits |
| --- | --- | --- |
| SRC-001 | [EU PPE consolidated text](https://eur-lex.europa.eu/legal-content/EN/TXT/?uri=CELEX:02016R0425-20260529), scope, manufacturer evidence, Article 19, Annex II 1.3-1.4 and certificate content in Annex V | Browser text accessible. The May 2026 consolidation includes crisis provisions. Their full operation, current harmonized standards and applicability are not validated. Third-party assessment is route-dependent. |
| SRC-002 | [EU textile regulation original text](https://eur-lex.europa.eu/eli/reg/2011/1007/oj/eng), scope, declarations and labelling | Browser text accessible; original 2011 act, not verified current consolidation. No universal list, tolerance or legal threshold encoded. |
| SRC-003 | [Textile and wool labelling guidance](https://www.ftc.gov/business-guidance/resources/threading-your-way-through-labeling-requirements-under-textile-wool-acts), coverage, label mechanics and traceability | Official indexed text accessed. US guidance only; full legal amendment and exception review pending. Origin, fibre and responsible-party assertions stay attributed. |
| SRC-004 | [Care labelling guidance](https://www.ftc.gov/business-guidance/resources/clothes-captioning-complying-care-labeling-rule), evidence basis, warnings and vocabulary differences | Browser text accessible. Historical proposals are not adopted rules. No assertion that an ISO symbol mapping is universally accepted. |
| SRC-005 | [OSHA 1910.132](https://www.osha.gov/laws-regs/regulations/standardnumber/1910/1910.132), paragraphs a-g | Browser text accessible. Paragraph g limits d/f applicability. Training, hazard assessment and fit remain externally governed. No respiratory or electrical procedure is derived. |
| SRC-006 | [Flammable Fabrics Act guidance](https://www.cpsc.gov/Business--Manufacturing/Business-Education/Business-Guidance/Flammable-Fabrics-Act), apparel, sleepwear and furnishing distinctions | Browser redirect resolved from Clothing to this page. Linked regulations and exceptions need profile review. No operational test instructions or pass thresholds admitted. |
| SRC-007 | [ISO 3758:2023 public catalogue](https://www.iso.org/standard/74401.html), edition/date and scope | Public abstract only. Industrial laundering and professional carpet cleaning are excluded from that scope. Full normative text, symbol rights and mappings were not reviewed. |
| SRC-008 | [PROV-O](https://www.w3.org/TR/prov-o/), sections 3.1-3.3 | Browser text accessible. Supports conceptual attribution and derivation, not truth, legal validity or implemented conformance. |

## Supplement reconciliation

The 2026-10-06 supplement explicitly says no new sources were read. It is not cited as authority. Composition, labelling and care topics survived independent source checks. Universal certification language was rejected: routes vary, and declaration, test report, certificate and marking are different evidence. PPE is not limited to flexible fibre products. Nominal size does not establish personal fit. Certificate expiry is not automatically physical end-of-life. Reuse and recycling claims require actual disposition evidence. Raw-material, catalogue, wearer and risk-assessment masters remain external. The proposed functions record local evidence only; automatic PPE selection was not admitted.

## Registry reconciliation

The registry row has no legacy alias or specification reference and no incident relationship rows. The root is one physical item, including an identified roll; catalogue types and batches are references. New successor identities are required for split items. `standalone-mm` is the registry plane classification, not an allowed semantic entry kind. `entity` is the research classification. Neighbor bindings are candidate references pending versioned adoption, not newly asserted registry edges.
