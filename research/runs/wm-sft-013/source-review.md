# WM-SFT-013 source review

Research date: 2026-10-06. Codex read selected primary-source sections through
the web tool. The tool exposed document text, not locally measured HTTP status
or response-body digests. None of the direct source checks was attempted:
the owner states that direct HTTP is blocked in this sandbox. Zero measured
HTTP 200 responses must not be described as eight failed requests.

`check_sources.py` is the WM-POL-017 checker with only the model ID changed.
The coordinator can run it outside the sandbox. Its successful responses would
establish retrieval, not substantive support, deployed-version applicability,
licensing permission, source independence or model conformance.

The hierarchy, field groups, discriminating questions and local functions are
proposed design choices. The sources support the underlying distinctions, not
this exact taxonomy or an implemented runtime. No source bodies are copied.

| ID | Primary source and reviewed sections | Admission and limit |
| --- | --- | --- |
| SRC-001 | [Pull requests](https://docs.github.com/en/pull-requests/reference/pull-requests), working with requests, drafts, temporary refs and comparison differences | Supports proposal boundary and distinct review/check context. Original older documentation URL redirected to this URL in the web tool. Rolling documentation is not an installed-platform contract. |
| SRC-002 | [Protected branches](https://docs.github.com/en/repositories/configuring-branches-and-merges-in-your-repository/managing-protected-branches/about-protected-branches), reviews, stale approval, status checks, bypass settings and merge queue | Supports policy-qualified gates. Settings are conditional; skipped/neutral results can satisfy particular checks. No universal human approval count or unconditional ban on authorized exceptions is inferred. |
| SRC-003 | [Merge requests API](https://docs.gitlab.com/api/merge_requests/), single-request response fields and notes, diff_refs, raw diff limits, updates and merge status | Supports scoped identity, native states, head/base/start, pipelines and outcome references. Asynchronous fields and limited diffs motivate explicit unknown/partial states. No complete API implementation or deployed-version compatibility was tested. |
| SRC-004 | [Changes](https://gerrit-review.googlesource.com/Documentation/concept-changes.html), change properties, patch sets, related changes, submit strategies and Change-Id | Supports persistent review identity distinct from commit revisions; submit strategies can omit a merge commit or change resulting commit identity. The generic model does not assume all proposals represent exactly one commit. |
| SRC-005 | [git-diff](https://git-scm.com/docs/git-diff), description, endpoints, merge-base comparison, patch and output options | Supports explicit comparison context and representation method. A diff view is not a complete change-risk measure. No Git command was executed in this research run. |
| SRC-006 | [NIST SP 800-218](https://nvlpubs.nist.gov/nistpubs/SpecialPublications/NIST.SP.800-218.pdf), February 2022 SSDF 1.1, PO.4, PS.1 and PW.7, PDF pages 16, 17 and 22 | Supports security criteria, restricted code access and attributed review/analysis dispositions. Selected PDF text was read through the web tool after following the official publication page. This is a selected historical recommendation, not a universal legal rule or certification of the newest guidance. |
| SRC-007 | [PROV-O](https://www.w3.org/TR/prov-o/), sections 3.1-3.3 and revision/attribution vocabulary | Supports conceptual provenance distinctions. Provenance terms do not establish truth, authorization, retention periods or the legality of retaining personal data. No executable mapping is supplied. |
| SRC-008 | [SLSA v1.1 provenance](https://slsa.dev/spec/v1.1/provenance), purpose, model, schema, subjects, build definition and run details | Supports the boundary between a proposal and external build attestation evidence. Historical version is intentionally pinned as an alignment; no latest-version or achieved-level claim. |

There are eight primary documents from seven named publishing organizations or
projects. The two documentation pages from one publisher are not independent
review passes. Neither document diversity nor a separate Codex audit supplies
an independent second-provider review.

All source and deployed-version gates remain open. Profile-specific approval,
access, retention, licensing, API behavior and external binding versions require
qualified review before operational adoption. No paid standard's unread clauses
are admitted from the supplement's title-only lead.
