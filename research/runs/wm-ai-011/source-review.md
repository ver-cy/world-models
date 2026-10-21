# WM-AI-011 source review

Selected primary-source content was read through the web tool on 2026-10-21.
This is a local claim-support review, not independent review, a full-document
audit, a current-version certification or a direct HTTP availability test.
The source `accessed_at` values record this research session, not measured
response timestamps. Direct HTTP was not attempted because the owner reports
the sandbox blocks it. No measured HTTP success or failure is claimed.

The hierarchy, data fields, functions and governance rules are authored profile
proposals. Source references identify conceptual support, not claims that the
sources prescribe these exact records, tests or thresholds. Detailed statistical
methods, implemented mappings and empirical qualification remain open work.

| Source | Reviewed support and location | Limits |
| --- | --- | --- |
| SRC-001 [AI RMF Playbook - Measure](https://airc.nist.gov/airmf-resources/playbook/measure/) | Measure 1.1, 1.2, 2.1, 2.13: measurement selection, documentation and reassessment. | Living guidance; page says revision is pending. No mandated hierarchy, scoring formula or acceptance threshold inferred. |
| SRC-002 [NIST AI 600-1](https://nvlpubs.nist.gov/nistpubs/ai/NIST.AI.600-1.pdf) | July 2024 title; selected extracted text on printed pages 31, 34, 36 and 38: qualified generalization, provenance, contamination and metric error. MS-2.13-001 discusses construct validity, bias and variance. | Selected text only. No complete legal, safety or sector profile; no empirical calibration experiment. |
| SRC-003 [Building Evaluation Probes into Agentic AI](https://www.nist.gov/programs-projects/building-evaluation-probes-agentic-ai) | Overview, Objectives, Approach: experimental rubric-based judges compare claims with a curated corpus and return structured verdicts with supporting rationale. Page displays updated 2026-05-05. | Research example, not a normative standard or proven universal judge. Detailed bias checks are proposed qualification questions, not observed findings. |
| SRC-004 [PROV-O](https://www.w3.org/TR/prov-o/) | Recommendation 2013-04-30; Entity, Activity, Plan and hadPlan support distinguishing method from execution and attribution. | Proposed mapping only. Attribution and byte integrity do not establish truth, authority or reproducibility. |
| SRC-005 [EARL 1.0 Schema](https://www.w3.org/TR/EARL10-Schema/) | Working Group Note 2017-02-02; sections 2 and 3 separate assertion roles and result states, including indeterminate and untested. Introduction limits its procedure-description coverage. | Work in progress, not Recommendation. Extending it with numeric scores or failure taxonomy requires explicit mapping and loss analysis. |
| SRC-006 [RFC 8785](https://www.rfc-editor.org/rfc/rfc8785.html) | Informational independent-stream RFC, June 2020; section 3 defines JSON canonicalization. | Optional byte binding only; no claim that repository JSON serialization implements JCS. |
| SRC-007 [RFC 3339](https://www.rfc-editor.org/rfc/rfc3339.html) | July 2002, section 5.6 defines timestamp components, seconds and offsets. | Does not define procedure identity, retention periods or temporal event roles. |
| SRC-008 [OWASP LLM01:2025](https://genai.owasp.org/llmrisk/llm01-prompt-injection/) | Definition and mitigation section motivate untrusted-content boundaries and restricted authority. | Policy-level use only. No exploit payloads, implementation assessment or prevention guarantee. |

Eight admitted sources represent NIST, W3C, RFC publishing bodies and OWASP.
RFC Editor and IETF are not counted as two independent evidence communities
for the diversity claim. The minimum three are met without that distinction.

Discovery limits: the lowercase EARL URL failed retrieval and an incorrect
2017 Working Draft path returned a web-tool 404. The correct case-sensitive
Working Group Note page was then retrieved and is the admitted URL. A general
metrics implementation guide was viewed during discovery but was not admitted
or copied. Search summaries were not used in place of the admitted primary
content. Broader search results and page navigation were not treated as evidence.

## Verification handoff

`check_sources.py` uses the completed example's checker, changing only the model
ID. The coordinator can run it outside the sandbox. Its output will measure
status, redirects, content hashes and possible challenge pages. HTTP success
alone will not close version, claim-support, licensing or applicability checks.
Reconcile its report with this memo and `source-verification.csv`; do not silently
remove publication holds. No live deployment or remote publication was checked.
