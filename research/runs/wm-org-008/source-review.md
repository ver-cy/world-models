# WM-ORG-008 source review, 2026-10-06

The hierarchy, candidate fields, questions and proposed operations are local
design inferences informed by primary sources. They are not verbatim source
schemas, legal advice or claims of implemented conformance. Only selected
sections were reviewed through the web tool. Direct HTTP was not attempted,
following the owner's reported sandbox restriction: zero measured statuses,
not eight failed requests. The coordinator checker is copied from WM-POL-017
with only the model identifier changed.

| Source | Reading and admitted support | Limitation |
| --- | --- | --- |
| SRC-001 | [JobPosting](https://schema.org/JobPosting), definition and property table: identifier, hiring organization, dates, skills, compensation, location and opening count. | Development page, not a pinned release. Public vocabulary does not define the entire interaction aggregate. |
| SRC-002 | [ESCO classification](https://esco.ec.europa.eu/en/classification), occupations, skills and qualifications overview. | Page reports v1.2.1; no dataset or crosswalk was downloaded. Codes do not verify a person's competence. |
| SRC-003 | [ILO fair recruitment guidelines](https://www.ilo.org/sites/default/files/wcmsp5/groups/public/@ed_protect/@protrav/@migrant/documents/publication/wcms_536263.pdf), definitions, general principles 1-13 and operational guidelines 17-19. | 2016 non-binding guidance. Fee policy, clear terms, voluntary agreement and grievance concepts require jurisdiction-specific implementation. No later consolidated edition was verified. |
| SRC-004 | [EEOC employment tests](https://www.eeoc.gov/laws/guidance/employment-tests-and-selection-procedures), governing laws and testing best practices. | Technical assistance issued 2007-12-01, expressly non-binding. Used as a US example of job relevance, validation, impact and accommodation concerns, not as current universal law. |
| SRC-005 | [ICO Recruitment rewired](https://ico.org.uk/about-the-ico/what-we-do/recruitment-rewired/), executive summary. | Voluntary employer engagement, not an audit. Supports scrutiny of automation at individual stages; no universal human-review mandate is inferred. |
| SRC-006 | [ICO lawful basis](https://ico.org.uk/about-the-ico/what-we-do/recruitment-rewired/key-findings-how-are-employers-automating-their-recruitment-processes/lawful-basis/), findings, consent discussion and changed-law discussion. | UK-specific regulatory positions. Used to reject consent as the only possible basis, not to prescribe a basis for an adopter. |
| SRC-007 | [ICO keeping recruitment records](https://ico.org.uk/for-organisations/uk-gdpr-guidance-and-resources/employment/recruitment-and-selection/keeping-recruitment-records/), retention, employment handoff, new purpose and statistics. | Explicitly draft and under review after legislative changes. No fixed retention period or legal certification is adopted. |
| SRC-008 | [PROV-O](https://www.w3.org/TR/prov-o/), sections 3.1 and 3.2: entities, activities, attribution, derivation and revisions. | Conceptual evidence alignment; no implemented RDF mapping or assurance of truth, authority or suitability. |

Each source was available as substantive browser text. This does not establish
direct HTTP success, content hashes, complete document review, release pins or
current applicability. The initial guessed ILO URL returned an internal error;
the official publication page supplied the admitted PDF link. Two official
GDPR URLs returned only a short non-substantive response; GDPR is not admitted
as a source. HR Open, O*NET and ISCO are unverified leads, not admitted evidence.

# Legacy and supplement reconciliation

Inputs: models/organizations/O6-labor-market-and-vacancy.md and the unreviewed
card-supplements/world-o6-labor-market-and-vacancy.json. Both remain unchanged;
their hashes are recorded in boundary-inputs.json.

- Retain vacancy, candidacy, proposal, offer and placement as evidence concerns.
  Define a vacancy-centered aggregate rather than an entire labor market.
- Separate source vacancy identity from channel aliases, position references and
  occupation classification. Model multiple openings and unknown counts.
- Replace the legacy one-to-one offer and placement chain with versioned optional
  references. Match proposals can exist without submissions; failed starts and
  partial fills remain explicit. These are proposed modeling choices.
- Replace legacy employment COMPOSE with optional WM-ORG-005 REFERENCE. O3 also
  maps to Membership, which is not imported into this subject.
- Treat candidate-side ownership language as stewardship and scoped rights,
  not unrestricted property rights or universal recipient consent requirements.
- Do not admit the supplement's blanket human-review statement as worldwide law.
  The proposed local functions do not execute hiring decisions; an operational
  profile must evaluate automation and review requirements for each stage.
- Do not infer anonymity merely from aggregate reporting. Pseudonymisation,
  lawful retention and controlled disclosure remain separate review concerns.
- Defer wildcard standards imports and legacy conformance claims. The registry's
  standalone-mm value is a record-plane designation, not the subject-kind enum.
- The relation ledger has no matching row. The incoming registry parent hint
  from WM-ACT-039 is recorded and qualified as domain alignment. Every proposed
  function and finding preserves recruitment process and external master scope.

# Remaining source gate

Run check_sources.py outside the sandbox and retain its output in this run.
An HTTP 200 does not by itself close version, applicability, claim support or
independent-review holds. The source-verification queue remains unverified
until the coordinator records the corresponding evidence.
