# WM-AI-012 source review

Reviewed 2026-10-21 by Codex using the web retrieval service. This is selected
source-grounding, not independent external review, full normative review or
direct HTTP verification. No benchmark execution or real score was verified.
The model structure, questions, operations and local lifecycle rules are proposed
design inferences. Cited sources support their concepts, not this exact schema.

| Source | Admitted evidence and locator | Limits |
| --- | --- | --- |
| SRC-001 | [W3C PROV-O](https://www.w3.org/TR/prov-o/), abstract, starting-point Entity/Activity/Agent terms and wasRevisionOf definition. Supports separating result from execution and identifying derivation and revision. | Recommendation dated 2013-04-30. No tested RDF mapping or conformance claim. |
| SRC-002 | [W3C DQV](https://www.w3.org/TR/vocab-dqv/), sections 3 and 4.1-4.2. Distinguishes metric, value, unit and resource measured; provenance can describe measurements. | Working Group Note, not a Recommendation. Dataset quality is the intended scope; AI result alignment is an analogy. Exact edition pin remains open. |
| SRC-003 | [W3C DCAT 3](https://www.w3.org/TR/vocab-dcat-3/), abstract, changes summary and versioning links. Supports dataset/distribution descriptions, versions and distribution checksums. | Recommendation dated 2024-08-22. Metadata does not prove benchmark validity or permission to copy data. |
| SRC-004 | [NIST AI RMF Core](https://airc.nist.gov/airmf-resources/airmf/5-sec-core/), MAP 2.3 and MEASURE 1-4, especially 1.3 and 2.1-2.5. Supports documented evaluation context, limitations, uncertainty and assessment roles. | Voluntary AI RMF 1.0 (2023) excerpt. Page explicitly says a revision is in progress. No compliance or deployment approval inferred. |
| SRC-005 | [NIST uncertainty basics](https://physics.nist.gov/cuu/Uncertainty/basic.html), measurement equation and Type A/Type B sections. Supports declaring a measurement model and sources of variation. | Summary adapted from TN 1297; not a benchmark-specific statistical method. No automatic normality, independence or confidence-interval prescription. |
| SRC-006 | [MLPerf Inference Submission Guide](https://docs.mlcommons.org/inference/submission/), sections 2-4. Supports scenario/division distinctions, configuration, accuracy checks and result-package preparation. | Living guide without a pinned release. Used as one open benchmark profile; no schedules, numeric thresholds or universal submission obligations adopted. |
| SRC-007 | [General MLPerf Submission Rules](https://github.com/mlcommons/policies/blob/master/submission_rules.adoc), sections 5.5-5.11, 6.1-6.8 and 7-8 headings. Supports evidence logs, unique dependency identifiers, replication material, scoped review and withdrawal. | Mutable master branch, no commit pin. Some sections contain unfinished material. No incomplete rule or product example adopted. Peer review does not automatically mean successful independent reproduction. |

All seven admitted URLs supplied readable selected text through the web service.
The preliminary benchmark URL redirected to the inference overview; that
overview and other discovery pages are not additional admitted sources.
No source page bodies are copied into the run.

Direct HTTP requests were not attempted because the owner reports sandbox
blocking. Therefore HTTP status, final redirect destination as measured by the
local checker, response bytes and body hashes are unmeasured. Zero measured
HTTP 200 responses means zero attempts here, not seven failed requests.
`source-http-checks.json` records this accurately. `check_sources.py` is the
wm-pol-017 checker with only its model identifier changed; the coordinator can
run it outside the sandbox. HTTP success alone cannot close semantic, version,
licensing or profile applicability holds.

The evidence is seven primary sources from three organizations: W3C, NIST and
MLCommons. None is named as the adopting result's owner. Ownership is assigned
to accountable roles. No external provider pass is inferred from the registry
provenance field. No legacy specification or model-specific supplement exists.
