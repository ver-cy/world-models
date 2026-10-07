# Frozen boundary design

WM-VRT-013, Digital Thread, sequence 364. Registry kind: pattern.
The registry has no legacy_alias or existing_spec_ref. There are no explicit
rows involving this model in the relationship table at the time of freezing.
The row's parent WM-VRT-001 is retained as an optional conceptual alignment to
Digital Twin, not silently approved as subtype inheritance or containment.

The pattern application governs a local graph of qualified lifecycle links.
The model is not reclassified as an entity merely because each application and
assertion needs a stable ID. Design definitions, physical items, assemblies,
operations, maintenance and twin states retain their own masters. The graph may
be cyclic or partial and may connect several subject classes with explicit
membership and effectivity rather than collapsing them into one asset.

The unreviewed card supplement dated 2026-10-06 was read as a lead and left
unchanged. Its lifecycle federation, source authority, baseline and access
themes survived source review with these qualifications:

- A stored link is a claim, not automatically authoritative. Acceptance needs
  a relation-specific authority and evidence record.
- One product can have multiple thread applications. A product ID and owner
  are not a sufficient thread ID; an endpoint pair is not a sufficient claim ID.
- Concept links can be useful when resolution context is preserved. A version
  URI alone does not prove content immutability or permanent availability.
- Physical measurements do not apply to the pattern itself, but direct
  nonphysical properties such as scope, context and freshness do apply.
- A twin is optional. A local view of selected records does not certify a
  physical configuration or authorize alteration of source records.
- A blanket prohibition on removing safety evidence does not replace a real
  retention, hold and disposal policy. Preserve only authorized evidence.

The proposed structure has six bundles with two layers each. Each layer has
one finding, four distinct questions, four candidate data elements and one
revisioned artifact. Candidate fields are not executable nested schemas.
Six proposed local operations provide explicit authority and evidence checks,
refusal results and local effects. No external action is implemented.
