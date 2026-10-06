# WM-MED-005 boundary decision

Queue sequence 324. The registry names Image / Graphic, registry ID
vr.wm-med-005, with parent WM-MED-002 Media Asset / Rendition. No incoming or
outgoing rows exist in the relationship ledger. Both legacy_alias and
existing_spec_ref are empty, so legacy reconciliation does not apply.

The proposed root is an entity: one managed still visual asset with persistent
identity. Registry standalone-mm describes the record plane, not the research
schema entry-kind enum. Representations and files have separate identities.
The parent EXTEND relation is a proposed specialization requiring a pinned
reviewed parent before runtime use. It does not transfer generic repository,
rights, publication or audit execution into the image model.

Photography, diagrams, icons, illustration and mixed raster/vector graphics
fit the boundary. Animation, interactive behavior, scenes and ordered document
pages do not. A still extracted from such material needs its own reference,
source selector and lineage. Depicted objects and physical carriers remain
external. Technical properties of a digital image are explicitly applicable.

## Unreviewed supplement reconciliation

The 2026-10-06 supplement was read only as an untrusted lead. Its provider
authorship is not an admitted provider research pass. Verified topics are
supported by the primary sources recorded in source-review.md.

- Retain raster/vector assets and renditions, with identity rules made explicit.
- Reject equating the master with the original or highest-quality file. Master
  selection is an evidenced role and can be disputed or change over time.
- Reject using a content hash as the logical asset ID. Hashes address exact
  bytes and are insufficient for custody, work identity or permissions.
- Reject broad property non-applicability. Pixel dimensions, samples, color,
  vector coordinates and rendering dependencies are direct technical properties.
- Retain signed provenance and generation assertions, qualified by verification
  scope. Neither a signature nor its absence determines factual truth.
- Qualify the unconditional ban on metadata removal. An authorized public
  derivative may omit sensitive metadata while preserving protected evidence
  where permitted; hiding provenance to mislead is not an authorized operation.
- Qualify blanket release/publication rules as jurisdiction- and use-dependent.
  The model records reviewed authority; it does not decide law or grant rights.
- Replace caption-presence accessibility with placement, language, function,
  decorative exceptions and equivalent alternatives.
- Defer exact Exif mappings and specialist format profiles. No claim is made
  that the supplement's uninspected source titles establish conformance.

All seven functions are proposed local record operations with refusal paths.
No function renders, generates, publishes, licenses, erases, operates a server
or runs a credential verifier. Evidence of those actions can be linked.

## Acceptance cases for future implementation

These are design scenarios, not executed runtime tests: identical bytes with
different custody; missing original; multiple disputed masters; cropped image
with altered meaning; animated PNG with extracted still; SVG with missing font
or remote reference; conflicting color declarations; unknown capture timezone;
signature valid but claim disputed; decorative versus functional use; public
location redaction; expired permission; failed fixity; migration with losses;
retirement with unresolved cached copies. Implemented schemas and fixtures
remain a visible hold.
