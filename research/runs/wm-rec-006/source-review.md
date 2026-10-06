# Source review for WM-REC-006

Codex reviewed selected official source text through the browser research tool on
2026-10-06. This is claim-oriented local review, not independent review, a current
version certification, or a direct HTTP probe. Eight admitted URLs returned
readable browser content. Direct requests were not attempted under the owner's
reported sandbox restriction: zero attempts and zero measured HTTP 200 responses.
The coordinator can run check_sources.py outside the sandbox. It matches the
WM-POL-017 checker except for the model identifier. HTTP success alone does not
close claim support, version, applicability or licensing gates.

| Source | Read scope and admitted support | Limit |
| --- | --- | --- |
| SRC-001 | [Technical Requirements Definition](https://www.nasa.gov/reference/4-2-technical-requirements-definition/), 4.2.1.2: intent, rationale, requirements validation and controlled baseline adoption | Agency engineering guidance, not universal law or the local aggregate schema |
| SRC-002 | [Requirements Management](https://www.nasa.gov/reference/6-2-requirements-management/), 6.2.1.2: sources, ownership, bidirectional tracing, self-derived requirements and change review | No universal approval role or implemented workflow inferred |
| SRC-003 | [ReqIF 1.2 PDF](https://www.omg.org/spec/ReqIF/1.2/PDF), 10.2-10.4, Identifiable, SpecObject and SpecRelation: stable identifiers, attributes and directed links | Read parsed PDF text. A stable identifier and lastChange do not guarantee immutable revisions, baseline authority or acceptance semantics. No mapping conformance claim |
| SRC-004 | [OSLC RM 2.1 Part 1](https://docs.oasis-open-projects.org/oslc-op/rm/v2.1/requirements-management-spec.html), 1, 2.1, 2.8 and 3: requirements, collections and integration contract | Versioned family URL, immutable release pin unresolved; no server implementation or detailed vocabulary conformance claimed |
| SRC-005 | [OSLC Configuration 1.0 overview](https://docs.oasis-open-projects.org/oslc-op/config/v1.0/oslc-config-mgt.html), terminology and 1.3: concept/version identity, selections, configurations, baseline distinction | Immutable release pin unresolved. Local sealed revisions and view policy are design choices; no requirement that every external version resource is immutable |
| SRC-006 | [PROV-O](https://www.w3.org/TR/prov-o/), entity, attribution, derivation, wasRevisionOf and qualified relations | Provenance vocabulary supports attribution, not truth, approval, access control or a retention schedule |
| SRC-007 | [RFC 3339](https://www.rfc-editor.org/rfc/rfc3339), 5.6: seconds and offset syntax | Browser redirected to the RFC information page with full text. RFC 9557 update noted but not implemented. Temporal meaning and policy remain local |
| SRC-008 | [Good Requirement checklist](https://www.nasa.gov/reference/appendix-c-how-to-write-a-good-requirement/), C.2-C.4: ambiguity, unresolved values, assumptions and verifiability | A quality target does not exclude incomplete drafts or impose one universal wording convention |

The Bundle/Layer/Finding hierarchy, candidate data groups, ownership allocation,
assessment state suggestions, access/retention rules and six local functions are
proposed design synthesis. Source references indicate conceptual support, not a
claim that the referenced standard mandates those structures. No source bodies
or long quotations are copied into this run. Nested schemas and operational
conformance remain open.

# Supplement reconciliation

The 2026-10-06 supplement identifies itself as unreviewed and says no new sources
were read. It is not admitted as a source or as external provider review.

- Stable requirement identity, outward traces and verifiability have support in
  the sources above; immutable revisions are adopted as the frozen registry's
  local governance policy, not attributed to ReqIF.
- Rejected a broad no-properties interpretation: the record has statement,
  type, priority, applicability and criticality; physical properties belong to
  its subject and may occur as criterion operands.
- Qualified any single current-revision claim: selection needs configuration
  context. Stable identity is distinct from a particular revision address.
- Qualified the criteria claim: drafts may have no resolved criteria, with the
  gap visible. Such drafts cannot silently become verified.
- Qualified baselining capability: authoritative baselines remain external;
  this aggregate can only reference them or produce derived views.
- Do not infer a universal general-rule versus system-specific split: criteria
  may reference rule revisions, while rule expression and lifecycle remain
  external. Proposed model bindings are candidate references.
- The supplement's additional version-history dependency is not made mandatory
  without a pinned and reviewed binding. Version semantics are expressed locally.
- The named requirements-engineering standards and guide in the supplement were
  not admitted without reading; no paywalled clause or regulated-sector mandate
  is asserted from those titles.

# Frozen boundary reconciliation

The registry has no legacy_alias or existing_spec_ref. Its standalone-mm field
describes the record plane; aggregate is the subject-kind decision because the
root governs revisions, criteria and owned outgoing assertions. Candidate
references to rule, task, test, evidence and decision retain those masters.
Inbound references from change request, design and defect are not containment.
The registry's unresolved authoritative-baseline allocation stays explicit.
