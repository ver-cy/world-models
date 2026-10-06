# WM-VRT-002 source review

Review date: 2026-10-06. Reviewer: Codex. Nine primary sources from seven named
source organizations support selected concepts. The two World Wide Web
Consortium documents and two engine documents are not independent reviewers.
All nine admitted URLs returned text through the web browsing tool. Retrieval
of a long document is not a claim that every clause was reviewed. The review
was restricted to the sections below; source currency, exact release pins and
independent claim verification remain open.

Direct HTTP requests were not attempted: the owner states that sandbox checks
are blocked and directs the coordinator to run check_sources.py outside it.
source-http-checks.json records null statuses and zero measured HTTP 200
responses, not nine observed failures or proof of URL unavailability. The
checker uses the WM-POL-017 implementation unchanged except the model ID.

| Source | Retrieved evidence and admitted use | Limitation |
| --- | --- | --- |
| SRC-001 [X3D Concepts](https://www.web3d.org/documents/specifications/19775-1/V4.0/Part01/concepts.html) | Clause 4.2 authoring/playback, 4.3 scene graph and coordinates, 4.4 runtime/event model support optional scene and behavior context. | X3D does not define the whole social, commercial or governed-world entity proposed here. |
| SRC-002 [High-level multiplayer](https://docs.godotengine.org/en/stable/tutorials/networking/high_level_multiplayer.html) | Managing connections, authority modes, RPC and channels support distinct peer identity, authority and observation questions. | Rolling stable URL lacks a frozen engine release pin; this is one implementation example. |
| SRC-003 [Saving games](https://docs.godotengine.org/en/stable/tutorials/io/saving_games.html) | Identify persistent objects, serialization and loading support selective persistent state and revision-aware evidence. | Tutorial does not prove complete snapshots, crash consistency or deterministic replay; those are proposed questions and test gaps. |
| SRC-004 [glTF 2.0](https://registry.khronos.org/glTF/specs/2.0/glTF-2.0.html) | Sections 2.3-2.5 and 3.2-3.5 distinguish delivery assets, versions, units and scenes. | No inference to portable accounts, runtime behavior, legal rights or a complete world format. Maintenance snapshot not hashed. |
| SRC-005 [XR Accessibility User Requirements](https://www.w3.org/TR/xaur/) | Note dated 2021-08-25, section 4, especially navigation, motion-agnostic interaction and personalization, supports alternative-input and barrier questions. | Informative user requirements do not certify conformance; actual users and selected profiles need evaluation. |
| SRC-006 [Safety by Design](https://www.esafety.gov.au/industry/safety-by-design) | Three principles and their subsections address accountable policy roles, defaults, reports, feedback and appeals. Page displays last updated 08/01/2026. | Australian authority guidance is used as design evidence, not a universal legal obligation. |
| SRC-007 [ESRB Ratings Guide](https://www.esrb.org/ratings-guide/) | Rating categories and Interactive Elements distinguish audience information, Users Interact and purchase disclosures. | One scheme example; not proof of age, safe interaction, legal rights or coverage of every content update. |
| SRC-008 [PROV-O](https://www.w3.org/TR/prov-o/) | Recommendation dated 2013-04-30; sections 3.1-3.3 cover entity/activity/agent attribution and derivation concepts. | Proposed conceptual mapping only; provenance does not establish truth or permission. |
| SRC-009 [RFC 3339](https://www.rfc-editor.org/rfc/rfc3339) | Sections 4 and 5.6 support civil time with offsets; browser resolved to the info/rfc3339 page containing the RFC text. The page identifies RFC 9557 as an update. | Civil time does not establish simulation ordering. The base RFC 3339 profile is deliberately selected; later extensions and leap handling need adopting-profile checks. |

Discovery exclusions: the initial PEGI labels URL timed out; no PEGI claim was
admitted. An initial /principles path for eSafety was inaccessible. Its corrected
/principles-and-background path redirected to the admitted /safety-by-design
page. Search results, community discussions and the unreviewed supplement are
not admitted evidence. No verbatim source passages were copied into the model.

Every source reference supports a concept or design concern. The exact world
identity policy, bundle hierarchy, field shapes, local operations and conservative
permissions are proposed design decisions. Adopters must test them; they are not
represented as requirements imposed by the cited sources.
