# Source review - WM-SFT-005

Reviewed 2026-10-06 through the browser research tool. Primary source text was available for the selected sections below. No direct HTTP request was attempted; no HTTP status, response hash or live availability is claimed. Rolling documentation needs release pinning. Source IDs map to codex.result.json.

The hierarchy, questions, fields and local operations are authored design proposals inferred from these sources, not a taxonomy prescribed by them. Selected sections were reviewed, not every provision or linked document.

## SRC-001 - Git repository layout

[Git repository layout](https://git-scm.com/docs/gitrepository-layout)

Rolling manual accessed 2026-10-06; release pin unresolved. DESCRIPTION, objects, refs, HEAD and format versions: store structure, incomplete object stores and symbolic references. Git is one binding, not the universal repository model.

## SRC-002 - Git clone

[Git clone](https://git-scm.com/docs/git-clone)

Rolling manual accessed 2026-10-06; release pin unresolved. OPTIONS: bare, mirror, shared, filter, depth and recurse-submodules distinguish copies, selected history, missing objects and dependent stores.

## SRC-003 - SLSA Source: Requirements for producing source

[SLSA Source: Requirements for producing source](https://slsa.dev/spec/v1.2/source-requirements)

SLSA v1.2, Approved Source track. Definitions, onboarding and Source Control System requirements distinguish repository, revision, named reference, proposed change and evidence of control continuity. Alignment only; no Source level awarded.

## SRC-004 - Secure Software Development Framework Version 1.1

[Secure Software Development Framework Version 1.1](https://nvlpubs.nist.gov/nistpubs/SpecialPublications/NIST.SP.800-218.pdf)

NIST SP 800-218, February 2022, SSDF 1.1. PS.1.1, PS.2.1 and PS.3.1 support least privilege, integrity information and protected archives. Selected practices, not a complete compliance assessment.

## SRC-005 - SWHID Specification Version 1.2 - Clause 4: Syntax

[SWHID Specification Version 1.2 - Clause 4: Syntax](https://www.swhid.org/specification/v1.2/4.Syntax/)

Specification 1.2, Clause 4. Core object identifiers and optional context qualifiers support object-level archival references, not a substitute for a governed repository master identifier.

## SRC-006 - SPDX Specification v2.3.1 - Annex D: SPDX license expressions

[SPDX Specification v2.3.1 - Annex D: SPDX license expressions](https://spdx.github.io/spdx-spec/v2.3.1/SPDX-license-expressions/)

2.3.1, Annex D; 2.3 URL redirects to this edition. Simple and compound expressions, LicenseRef and operator semantics support recorded licensing assertions. Expression syntax alone does not establish rights or compatibility.

## SRC-007 - PROV-O: The PROV Ontology

[PROV-O: The PROV Ontology](https://www.w3.org/TR/prov-o/)

Recommendation 2013-04-30, sections 3.1 and 3.2. Entities, activities, agents, attribution, derivation and collections support evidence lineage. Conceptual mapping only; attribution is not identity verification.

## SRC-008 - Date and Time on the Internet: Timestamps

[Date and Time on the Internet: Timestamps](https://www.rfc-editor.org/rfc/rfc3339.html)

RFC 3339, July 2002, section 5.6. Timestamp syntax with seconds and offsets supports normalized observation records while preserving raw source time and uncertainty.

## SRC-009 - Git fsck

[Git fsck](https://git-scm.com/docs/git-fsck)

Rolling manual accessed 2026-10-06; release pin unresolved. DESCRIPTION and OPTIONS support object connectivity and validity checks with explicit scan scope. Successful checking does not establish author authority or software safety.

## SRC-010 - Git bundle

[Git bundle](https://git-scm.com/docs/git-bundle)

Manual last updated 2.48.0; rolling page accessed 2026-10-06. DESCRIPTION, verify and object prerequisites support scoped object/ref transfer and incremental backup dependencies. A bundle is not assumed to include hosting metadata or all external content.

## SRC-011 - Git submodules

[Git submodules](https://git-scm.com/docs/gitsubmodules)

Manual last updated 2.52.0; rolling page accessed 2026-10-06. DESCRIPTION distinguishes embedded repository history, superproject gitlink revision and acquisition URL. Nested repositories remain separately identified.

## SRC-012 - Git cryptographic signature formats

[Git cryptographic signature formats](https://git-scm.com/docs/gitformat-signature)

Rolling manual accessed 2026-10-06; release pin unresolved. DESCRIPTION and tag/commit signatures identify signed payload scope and show a good signature with uncertified key ownership. Verification and trust decisions must remain separate.

## Supplement reconciliation

- Full history is not assumed for every repository observation; shallow, partial and dependent copies exist.
- Locator continuity needs master identity evidence; archive identifiers identify objects.
- Commit identifiers need scheme and object context; hashes do not prove truth or authorized origin.
- Branch protection, signatures and review are policy evidence, not universal properties.
- Change requests are optional separately mastered child references under the registry CONTAINS relation.
- Nonphysical properties include copy completeness, operating state and observation freshness.
- Agent execution and destructive actions are not implemented by the proposed local record functions.
- The supplement contributed no admitted provider result or independent source evidence.

## Remaining source gate

Coordinator: run check_sources.py outside the sandbox, inspect redirects/challenges, pin document editions and perform independent claim-to-source review. HTTP success alone cannot close the substantive evidence or conformance holds.
