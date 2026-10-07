# WM-LIV-016 source review

Reviewed 2026-10-07 by Codex. Nine admitted primary documents represent five
maintaining communities. Browser content was available for all nine URLs;
review was limited to the sections below. This is selected claim support, not
independent verification, a complete standards review or a release checksum.
The accessed_at fields record local evidence assembly time on the review date.

Direct HTTP checks were not attempted because the owner reports that they are
blocked in this sandbox. No HTTP status or response digest was measured.
check_sources.py is copied from WM-POL-017 with only the model ID changed for
the coordinator to run outside the sandbox. Its future successful HTTP result
will still not establish substantive correctness, applicability or version pins.

| Source | Selected support | Limits |
| --- | --- | --- |
| [SRC-001 Data Model](https://reactome.org/documentation/data-model) | Key data classes and Event sections support distinguishing contextual participants and a pathway grouping. | One knowledge representation; no universal molecular ontology or current release guarantee. |
| [SRC-002 Identifiers](https://reactome.org/documentation/faq/37-general-website/201-identifiers) | Stable identifiers include revision information distinct from internal identifiers. | Do not generalize one database's identifier syntax to all sources. |
| [SRC-003 GO annotations](https://www.geneontology.org/docs/go-annotations/) | Standard annotation principles, relations and NOT sections support qualified assertions and explicit uncertainty. | Term releases and full inference rules are not pinned or implemented. |
| [SRC-004 GO-CAM](https://geneontology.org/docs/gocam-overview/) | Activity context and typed causal relations support separating role and connection semantics. | Overview only; no implemented GO-CAM schema binding or inference engine. |
| [SRC-005 Evidence codes](https://www.geneontology.org/docs/guide-go-evidence-codes/) | Evidence category guidance supports retaining assertion support type. | Not a numerical certainty scale or certification that an imported claim is correct. |
| [SRC-006 BioPAX annotations](https://www.biopax.org/owldoc/Level3/datatypes/string___799955032.html) | Selected comments for Control, Pathway order, Stoichiometry, TemplateReaction and reference types support context and representation limits. | Generated documentation build is unpinned. Missing coefficients are unknown; ordering need not be a timeline. |
| [SRC-007 Conversion](https://www.biopax.org/owldoc/Level3/classes/Conversion___1594156767.html) | Conversion class documentation scopes participant completeness to that representation. | Does not license imposing closed-world biological completeness on every pathway or abstract step. |
| [SRC-008 SBML version page](https://sbml.org/documents/specifications/level-3/version-2/) | The page identifies Core Version 2 Release 2 and separately selected packages. | Full normative text was not read; no kinetics, executable transformation or conformance claimed. |
| [SRC-009 PROV-O](https://www.w3.org/TR/prov-o/) | Starting point and expanded/qualified term descriptions inform local attribution and revision provenance. | Local roles, access and retention rules are proposed application governance, not PROV-O requirements. |

The attempted browser retrieval of the BioPAX Level 3 OWL serialization at
https://www.biopax.org/release/biopax-level3.owl failed with unsupported content
type. That URL is not admitted as a read source. Generated Level 3 HTML was
used instead. An initial misspelled GO-CAM URL could not be opened; the correct
gocam-overview URL above was subsequently read. No missing document was
represented as fully reviewed.

## Boundary reconciliation

The registry row has no legacy_alias and no existing_spec_ref. No legacy world
specification is registered for reconciliation. The relationship ledger has no
incoming or outgoing rows for this model. The row's parent_ids value points to
WM-LIV-002 Organism Individual; it is retained as a candidate context reference,
not biological inheritance. The standalone-mm registry value classifies the
record plane. The proposed subject kind is pattern, describing reusable process
knowledge, not a living individual or a timed process occurrence.

The unreviewed 2026-10-06 supplement was used only as a lead. Primary documents
support its distinction between reusable knowledge and a single observation,
source-qualified identities, contextual participants and explicit inference.
Its claim of an ordered set is qualified by branches, cycles, incomplete models
and connectivity that does not assert time. Its blanket no-properties statement
is rejected: scope, topology, version and evidence state are meaningful direct
properties, while physical dimensions of the abstract pattern are inapplicable.
The draft does not execute enrichment or promote an analysis association into
a mechanistic or clinical conclusion. No supplement-authored provider result
was admitted and the supplement was not edited.

## Proposal versus source requirement

Bundles, question sets, local artifacts, CRUD rules, role names and operations
are proposed design derived from these distinctions. They are not presented as
mandatory clauses of the cited standards. Candidate nested object fields need
instance schemas and fixtures before operational use. Neighbor model bindings
are optional proposals whose schemas and versions remain unverified.

Holds: independent external review; live source/version verification; qualified
scientific, rights and disclosure profile review; executable schemas and tested
interoperability. These hold canonical promotion, not a labeled reviewable draft.
