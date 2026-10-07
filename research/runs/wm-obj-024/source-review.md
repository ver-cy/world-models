# WM-OBJ-024 source review

Research date: 2026-10-07. All eight admitted URLs returned readable text through
the web service. Review was limited to the sections described below, not an
exhaustive reading of every full document. Direct HTTP was not attempted under
the owner-reported sandbox restriction. There are zero direct attempts and no
measured response statuses. Web-service content retrieval is separate evidence.

The hierarchy, question wording, candidate answer groups and local operations
are original design proposals informed by these concepts. They are not claimed
to be normative fields or procedures prescribed by the sources. All primary
sources are standards bodies, public authorities or their official publishers.
Source publishers are not owners of the model or of any machine instance.

| ID | Official source and reviewed locator | Admitted support and limits |
| --- | --- | --- |
| SRC-001 | [ISO 8373 catalogue](https://www.iso.org/standard/75539.html), abstract and edition metadata | Vocabulary alignment; edition 3, 2021-11. The page lists revision work. Paid definitions were not retrieved, so no exact definition or current-clause conformance is claimed. |
| SRC-002 | [ISO 10218-2 catalogue](https://www.iso.org/standard/73934.html), public scope and exclusions | The 2025 industrial application/cell standard covers integration and lifecycle concerns. Its excluded sectors prevent generalizing its assurance to every machine. Full normative text was not read. |
| SRC-003 | [OPC Robotics v1.02](https://reference.opcfoundation.org/specs/OPC-40010-1/full), sections 1, 3.2, 7.1-7.2 | Device, controller, system and safety-state distinctions inform configuration links. Many components can participate in a system. NodeSet download, implementation tests and clause-level mapping were not performed. |
| SRC-004 | [NIST ALFUS Volume II](https://nvlpubs.nist.gov/nistpubs/Legacy/SP/nistspecialpublication1011-II-1.0.pdf), cover and section 2.1 C-F | December 2007, version 1.0. Capability depends on task, environment and human independence; operational mode is separate. Historical context only; no rating scale or application tactics are adopted. |
| SRC-005 | [NIST OT security](https://nvlpubs.nist.gov/nistpubs/SpecialPublications/NIST.SP.800-82r3.pdf), section 5.3.2 and 5.3.3-5.3.7 | Recovery, endpoint trust and access concerns inform proposed evidence controls. Revision 3 is dated September 2023. The official landing page lists a Revision 4 draft; no claim that Revision 3 is the latest draft or universal robot safety guidance. |
| SRC-006 | [OSHA robot chapter](https://www.osha.gov/otm/section-4-safety-hazards/chapter-4), sections VI-VIII | Risk, installation review and maintenance documentation inform assurance references. The chapter cites older industrial standards. It is guidance in US industrial context, not proof of current law or worldwide compliance. |
| SRC-007 | [SSN/SOSA Recommendation](https://www.w3.org/TR/2017/REC-vocab-ssn-20171019/), sections 4.3, 4.7, 4.8 and modelling examples | Observations, procedures, results and distinct times inform evidence envelopes. Use the dated 2017 reference; ontology alignment is not measurement truth or actuation permission. |
| SRC-008 | [VDA 5050 overview](https://www.vda.de/en/topics/automotive-industry/vda-5050.), current-version panel and interface description | Overview displays version 3.0.0, March 2026, and describes mobile-robot/master-control communication. The repository search result also mentions 3.0.1 fixes. Exact release patch, full protocol and deployed compatibility remain unverified. |

Browser retrieval references in the working session were turn2view0-5,
turn1view0, turn3view0 and selected follow-up sections. These references are
session trace aids only; the durable citations are the URLs and locators above.
No source bodies were copied into the repository.

## Supplement reconciliation

The 2026-10-06 supplement was read as an unreviewed lead and left unchanged.
Identity, configuration, contextual capability, safeguards and incident leads
survive only as scoped proposals supported by the sources above. The claim that
every machine perceives, localizes, moves and manipulates is too broad for a
mandatory field set; applicability is explicit. Fixed equipment need not have a
battery or a navigation capability. A machine may operate manually while
retaining its identity and classification.

The supplement combines collaborative interaction with manual/supervised/
autonomous modes. This draft separates application interaction conditions from
control mode and contextual capability. A generic permission for agents to
submit tasks or stop equipment is not admitted; the package only proposes local
evidence operations. Actual controller and safety authority remains external.
Power and force are not interchangeable quantities; every property answer needs
its own measurand and unit. The draft does not reproduce the supplement's unit
claim or introduce numerical safety thresholds.

ISO/TS 15066, ISO 13482, machinery law, aircraft identification and road rules
are deferred profile leads, not admitted source claims. No legal article,
certification or universal safety requirement was inferred from their names.

## Remaining source gate

The coordinator can run check_sources.py outside the sandbox. It preserves the
WM-POL-017 checker logic, changing only the model ID. A successful HTTP response
does not close edition, clause support, licensing, applicability or independent
review. Full ISO text and exact interface versions require further review.
