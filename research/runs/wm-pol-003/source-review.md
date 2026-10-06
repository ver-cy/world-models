# Election source review

Reviewed by Codex on 2026-10-06. Seven primary sources from six organizations
were accessed through the web tool. Available text was inspected in the cited
sections, not line by line across every document. No independent reviewer or
current domestic election-law survey is claimed. The Bundle/Layer hierarchy,
candidate data objects and local functions are proposed modeling choices, not
structures prescribed by these sources.

Direct HTTP checks were not attempted because the owner reported that sandbox
HTTP is blocked. No response status, redirect chain or body digest was measured.
The count of measured HTTP 200 responses is zero, not seven failed requests.
`check_sources.py` reproduces the WM-POL-017 checker with only the model ID changed.
The coordinator can run it outside the sandbox. A successful HTTP response will
still not establish claim support, document currency, licensing or legal effect.

| Source | Browser evidence and selected support | Limits |
|---|---|---|
| SRC-001 | [ICCPR](https://2covenants.ohchr.org/About-ICCPR.html), Article 25 text accessible; participation and secret voting baseline. | Treaty applicability, reservations and interpretive jurisprudence unreviewed. |
| SRC-002 | [Venice Code](https://www.venice.coe.int/webforms/documents/default.aspx?pdffile=CDL-AD(2002)023rev2-cor-e), 30-page PDF text accessible. Sections I.1-I.4 and II.3 identify registers, nominations, electoral conditions, observation and appeals. | Good-practice recommendations are not universal domestic rules. Its roll-publication guidance is modeled as a jurisdiction-qualified access question. |
| SRC-003 | [NIST SP 1500-100r2](https://tsapps.nist.gov/publication/get_pdf.cfm?pub_id=927308), 140-page PDF text accessible. Classes Election, Contest, ElectionReport, CountStatus and reporting units support separate identities and scope. | PDF says November 2019; the official landing page dates publication December 2019. The unversioned pages.nist.gov documentation inspected during discovery displays Version 1.0, so it is not used as Revision 2.0 evidence. No mapping implementation tested. |
| SRC-004 | [VVSG 2.0](https://www.eac.gov/sites/default/files/TestingCertification/Voluntary_Voting_System_Guidelines_Version_2_0.pdf), 326-page PDF text accessible. Principles 5-10; sections 9.4 and 10.1-10.2 inspected for auditability and secrecy. | Base document dated February 10, 2021; later interpretations unreviewed. Specialized encrypted pending-ballot associations do not authorize exposed voter-choice links. No equipment certification claimed. |
| SRC-005 | [IDEA electoral-system overview](https://www.idea.int/sites/default/files/publications/chapters/electoral-system-design/electoral-system-design-the-new-international-idea-handbook-summary.pdf), 24-page PDF accessible. Pages 4-5 explain formula, ballot structure, district magnitude and institutional context. | Historical overview of the 2005 handbook; not a source of current national allocation rules or an executable counting algorithm. |
| SRC-006 | [ODIHR campaign-finance handbook](https://odihr.osce.org/sites/default/files/f/documents/f/8/135516.pdf), 78-page PDF accessible via its official publication page. Chapters 2 and 4-7 identify disclosures, limits, oversight and appeals. | No local threshold, reporting currency or sanction is supplied; underlying account lifecycle is delegated. Reuse permissions need checking before redistribution of source bodies. |
| SRC-007 | [ODIHR dispute-resolution handbook](https://odihr.osce.org/sites/default/files/f/documents/9/7/429566_0.pdf), 80-page PDF accessible. Time-limit, competent-forum and result-challenge passages inspected. | Guidance explicitly depends on dispute type and context. No recommended period is asserted as a universal deadline; finality requires evidence. |

Discovery also reached the official ODIHR election-administration landing page,
but its linked PDF repeatedly returned a web-tool internal error. The CRPD
instrument page and attempted EML page also failed retrieval. These were not
admitted as sources, and no facts depend solely on those failed reads. The
unreviewed supplement's named ICCPR and Venice leads were independently opened.
No supplement provider attribution is adopted as independent research evidence.

The field groups are candidates for future typed schemas. Their optional
cardinality does not mean an operational election may omit authority, applicable
rules or secrecy controls. Missing mandatory profile facts must block operational
use. Retention schedules, deadlines, election conduct and release permissions
require adopting-jurisdiction review. Structural validity is a research gate.
