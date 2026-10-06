# WM-DAT-012 source and preparation review

Reviewed 2026-10-06 by Codex. Seven primary sources from four organizations.
Source access used the web tool's extracted official document content. This is
selected content review, not independent verification, an HTTP probe, a licence
audit or a current-law opinion. No source text is copied into this dossier.
The proposed field names, state vocabulary and local operations are research
design choices inferred from the sources, not prescribed source requirements.

| Source | Selected evidence reviewed | Admission and limits |
| --- | --- | --- |
| SRC-001 | [DCAT 3](https://www.w3.org/TR/vocab-dcat-3/), Recommendation 2024-08-22; sections 6.4, 6.6, 6.8, 11 and catalogue overview | Product, dataset, distribution and version distinctions; digest, rights and status metadata. A candidate local mapping only. Errata and implementation conformance remain unchecked. |
| SRC-002 | [PROV-O](https://www.w3.org/TR/prov-o/), Recommendation 2013-04-30; starting-point terms and qualified generation | Entity, activity and agent separation with derivation and generation links. Supports a run-reference design, not proof that a run is correct or authorized. |
| SRC-003 | [DQV](https://www.w3.org/TR/vocab-dqv/), Working Group Note; abstract and sections 4.1-4.7 | Metric, computed resource, value, units, annotation and policy distinctions. Note status retained; dated-edition pin and a tested profile are still needed. |
| SRC-004 | [NIST SP 800-226](https://nvlpubs.nist.gov/nistpubs/SpecialPublications/NIST.SP.800-226.pdf), March 2025; selected sections 2 and 3.6, PDF pages 21-25 and 55-58 | Synthetic data may have disclosure risk; utility can vary across groups. Formal claims need contextual parameters and composition evidence. This dossier proposes evidence bindings rather than implementing a privacy mechanism. Full report and formal guarantees were not independently audited. |
| SRC-005 | [NIST SP 800-188 official record](https://csrc.nist.gov/pubs/sp/800/188/final), September 2023; abstract | Sharing model, review responsibility and measurable risk assessment. Only the official abstract was read. No detailed full-report requirement is asserted. |
| SRC-006 | [ONS synthetic data policy](https://www.ons.gov.uk/aboutus/transparencyandgovernance/datastrategy/datapolicies/syntheticdatapolicy), sections 2-5 | Purpose-specific suitability, documented generation, disclosure review and qualified sharing. Sampling real rows alone is not synthesis. Institutional policy is used as an example, not universal law; exact revision remains unpinned. |
| SRC-007 | [ICO introduction to anonymisation](https://ico.org.uk/for-organisations/uk-gdpr-guidance-and-resources/data-sharing/anonymisation/introduction-to-anonymisation/), anonymous information, processing and pseudonymisation sections | Separate lawful input processing from output identifiability. Synthetic classification cannot decide legal status. UK guidance only; legal currency and jurisdictional applicability remain unresolved. |

## Verification limits

All seven URLs yielded official content through the web tool. Direct HTTP was
not attempted because the owner states it is blocked in this sandbox. No HTTP
status, redirect chain, response digest or measured HTTP 200 count is claimed.
`source-http-checks.json` records unmeasured statuses. `check_sources.py` is the
WM-POL-017 checker with only its model identifier changed. The coordinator can
run it outside the sandbox. HTTP success alone will not close version,
claim-support, legal-applicability or independent-review holds.

## Registry and supplement reconciliation

The queue fixes sequence 295. The registry identifies one Synthetic Data
Product, with candidate parent WM-DAT-008. Its `standalone-mm` value belongs to
the record plane; the chosen subject kind is `entity`. There are no matching
relationship-ledger rows, no legacy alias and no existing-spec reference.
The draft does not ratify executable parent inheritance.

The unreviewed supplement was read without modification. Its evidence,
generation and release themes survive only after primary-source review.
Specific dispositions:

- Reject the absolute assurance that generated rows cannot correspond to real
  units. Generation intent is not evidence against copying or disclosure.
- Qualify the trained-on-real-data assumption. Rule-based generation and
  public input bases can be represented without inventing private training.
- Reject the blanket exclusion of hand-created fixtures based on technique
  alone. Classification depends on declared generation basis and purpose.
- Distinguish masking alone from generated or mixed components; partial
  synthesis does not make retained real records synthetic or anonymous.
- Reject the claim that the information object has no properties. Schema,
  origin, scope, size, integrity and qualified evidence are direct properties;
  physical measurements of the product root are not applicable.
- Qualify agent conduct: this draft binds externally computed evaluations and
  authorized decisions; it does not own generation, attacks or release actions.
- Do not admit the supplement's ISO reference or public-discovery mapping as
  verified evidence. Neither was read for this run.

## Coverage and acceptance design

The twelve findings cover identity, classification, input authority, run
attestation, content contracts, utility, disclosure, formal privacy, release
qualification, distribution, reassessment and retention. Forty-eight distinct
questions elicit evidence, unknowns and exceptions. Candidate object fields
are not complete instance schemas. No metric thresholds or universal safe
privacy parameters are invented. Multimodal, complex relational and domain
profiles are deferred. Dangerous-domain extensions remain policy-level.

Operational adoption should supply negative fixtures for mixed real records,
unverified privacy claims, stale assessment digests, untested groups, invalid
source permissions, metadata disclosure, unauthorized audience expansion and
incomplete withdrawal. No such executable fixtures or privacy tests were run.
