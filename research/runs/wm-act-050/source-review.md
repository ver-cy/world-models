# Source review for WM-ACT-050

Reviewed on 2026-10-06 by Codex. This is selected claim support, not an
independent source audit, current-law certification or legal applicability check.
The proposed hierarchy, questions, fields and local operations are authored
design inferences. Sources support the subject concepts, not this exact schema.

Seven primary sources from five issuing organizations are admitted. Browser
text was available for five URLs; two UNECE URLs yielded indexed official text
after browser opens failed. Direct HTTP was not attempted under the owner's
reported sandbox restriction. There are no measured HTTP statuses, response
hashes or successful requests. The zero count means zero measured responses,
not seven measured failures. Run `check_sources.py` outside the sandbox.

| Source | Observed evidence and supported use | Limit |
| --- | --- | --- |
| SRC-001 | [EU EIA consolidation](https://eur-lex.europa.eu/legal-content/EN/TXT/?uri=CELEX:02011L0092-20140515), dated 2014-05-15. Read selected Articles 1-11 and Annexes III-IV: procedure/report distinction, project factors, route, expert examination, consultation, conclusion currency, conditions, conflicts and review interface. | Browser readable. Consolidation explicitly has documentation status; authentic acts, transposition, applicability and future amendments were not exhaustively checked. |
| SRC-002 | [England EIA guidance](https://www.gov.uk/guidance/environmental-impact-assessment), selected paragraphs 033-036, 049-053 and 063-064. Used for changes, optional formal scoping, proportionate report preparation, secured measures and monitoring interfaces. | Browser readable. Paragraph dates and historical links do not establish the current national legal regime; no fixed deadline or threshold is adopted. |
| SRC-003 | [Espoo Convention text](https://unece.org/environmental-policy/convention-environmental-impact-assessment-transboundary-context-espoo-3), official indexed text. Read selected Articles 1-7 and Appendix II on notification, affected-state participation, alternatives, reasons and post-project analysis. | Browser open failed; a separate authentic PDF returned 403 via the browser service. Search returned substantive official text including the stated 2017 reissue. Full direct retrieval, authentic-version match, party status and amendment applicability remain open. |
| SRC-004 | [UNECE public participation explanation](https://unece.org/environment-policy/public-participation/public-participation), official indexed content of the Article 6 summary: early effective notice, accessible information, participation and consideration in decisions. | Browser open failed. Indexed explanatory page is not the full Aarhus treaty or proof of applicability. No general consent or veto right is inferred. |
| SRC-005 | [England SEA and sustainability appraisal guidance](https://www.gov.uk/guidance/strategic-environmental-assessment-and-sustainability-appraisal), page updated 2020-12-31, paragraph 003 revised 2019-07-22. Read the distinction among plan assessment, project EIA and habitats assessment. | Browser readable. Only the conceptual boundary is admitted; historical legal cross-references are not current-law support. |
| SRC-006 | [PROV-O](https://www.w3.org/TR/prov-o/), Recommendation 2013-04-30, sections 3.1-3.3. Read entity, activity, agent, derivation, attribution and qualified relationship concepts. | Browser readable. Candidate mapping only; no implemented ontology conformance or scientific truth claim. |
| SRC-007 | [RFC 3339](https://www.rfc-editor.org/rfc/rfc3339.html), July 2002, section 5.6. Read the timestamp grammar including seconds and offset. | Browser readable. The local profile separates known instants from legal dates and unknown precision. No statutory calendar is supplied. |

Failed discovery candidates were not counted as additional sources: an initial
SEA directive page presented a browser challenge; the Aarhus PDF could not be
retrieved; an IAIA principles PDF open failed. No claims rely only on those
unread documents. No source body is copied into this run.

The findings are proposed questions for an adopting profile. Scientific
significance methods, threshold values, Indigenous rights and consent regimes,
sector-specific methods and national reforms need further primary research.
Privacy, custody and retention rules are explicit local governance proposals
requiring applicable records and privacy law; they are not attributed as a
complete statutory regime to the sources above.

# Boundary and supplement reconciliation

The registry row is `vr.wm-act-050`, queue sequence 286. Its record-plane kind
`standalone-mm` does not choose the subject kind. The selected subject kind is
`entity`: a stable assessment case that survives multiple events and report
revisions. It records the EIA procedure without claiming to be a process
definition. The case envelope includes preliminary screening even when no full
legal EIA is required, with that distinction explicit in identity and scope.

The registry parent WM-ACT-034 is Assessment / Evaluation. The relationship
ledger contains no incoming or outgoing edges for this model. An optional
conceptual ALIGN is proposed; inherited implementation is not presumed. There
is no legacy alias or registered legacy specification to reconcile.

The unreviewed 2026-10-06 card supplement was read only as a lead. Its project,
alternatives, report, participation and decision themes were checked against
the admitted evidence. It contributed no provider result and no source count.
Its broad claims were qualified as follows:

- A procedure does not always end in consent: the case can be screened out,
  withdrawn, incomplete or refused. Consent remains an external master.
- A formal scoping opinion is profile-dependent, not universally mandatory.
- External operational monitoring remains separate, but assessment-specific
  commitments, post-project analysis and feedback links belong in the case.
- The case has direct nonphysical properties such as stage, route and assessed
  revision; lack of physical quantities does not mean no properties.
- Participation rights and exception routes require a pinned legal profile.

Only this model's run and publication directory may be changed. The coordinator
owns shared bookkeeping. No Git command, deployment or server action is part of
this run.
