# WM-XCT-015 source review

Reviewed by Codex on 2026-10-06 through browser-mediated web retrieval. All eight
admitted documents were available through that channel. Only selected sections
were inspected; this is not an independent claim-by-claim verification or a
current-version certification. No direct HTTP request was attempted because
the owner states that direct HTTP is blocked in this sandbox. No HTTP status,
response-body digest or local source copy was measured. Zero measured HTTP 200
responses is not a finding that any source is unavailable.

The authored hierarchy, questions, operation contracts and local policy choices
are research proposals. References establish relevant concepts and expose
counterexamples; none of these sources prescribes this exact model hierarchy.

| Source | Inspected evidence and use | Limits |
|---|---|---|
| SRC-001 | [CloudEvents v1.0.2](https://github.com/cloudevents/spec/blob/v1.0.2/cloudevents/spec.md): required and optional context attributes, data, privacy and security. Source-qualified identity and separate schema/context versions inform identity and representation questions. | Envelope alignment only. It does not establish register durability, authorization or global ordering. Optional source time and subject fields must not become invented evidence. |
| SRC-002 | [RFC 3339](https://www.rfc-editor.org/rfc/rfc3339): sections 4 and 5, especially 5.6 syntax. Seconds and offsets are explicit. | Browser retrieval resolved to the RFC information page with full text. Syntax does not guarantee accurate clocks or distinguish causal order. Preserve unknown offset and source precision. |
| SRC-003 | [PROV-O](https://www.w3.org/TR/prov-o/): entity/activity/agent distinctions, derivation and revision definitions. | Attribution and derivation are conceptual mappings; they do not certify event truth, authority or legal effect. No complete RDF mapping is provided. |
| SRC-004 | [NIST SP 800-92](https://nvlpubs.nist.gov/nistpubs/Legacy/SP/nistspecialpublication800-92.pdf): sections 4, 5.1, 5.4 and 5.6, storage, disposal, security and operational validation. The official publication landing page also identified the September 2006 edition. | Historical security-log guidance, not universal retention law. Its dated algorithm examples and loose digest/signature terminology are explicitly excluded from contemporary cryptographic claims. |
| SRC-005 | [RFC 9162](https://www.rfc-editor.org/rfc/rfc9162.html): status and scope, section 2.1 proof concepts, section 4 checkpoint/closure concepts, section 9 algorithm agility and security limitations. | Experimental certificate-specific protocol; obsoletes the legacy RFC 6962 reference. Selected concepts do not make this a conformant CT implementation, mandate public proofs, or prove the truth of event payloads. |
| SRC-006 | [RFC 8785](https://www.rfc-editor.org/rfc/rfc8785.html): section 3 input restrictions and canonical representation. | Informational JSON-specific scheme. No generic JSON dump is claimed to implement it. Other bindings need their own tested byte rules; a signed representation must survive only compatible transformations. |
| SRC-007 | [Apache Kafka 4.1 Design](https://kafka.apache.org/41/design/design/): producer partitioning, consumer positions, delivery semantics and log compaction. | Versioned implementation example, not a mandatory product or generic guarantee. Processing effects require additional coordination; removed entries and expired delete markers can limit replay. No operational binding is delivered. |
| SRC-008 | [Time Ontology in OWL](https://www.w3.org/TR/owl-time/): displayed status, sections 3 and 4 on instants, intervals, reference systems and precision. | Retrieved page says Candidate Recommendation Draft, 2022-11-15. It is not labelled a final 2022 Recommendation here. Local uncertainty and clock-evidence fields are authored proposals. |

Primary publishers span five organizations: the cloud-native foundation, the
Internet standards organization, the web standards consortium, the national
standards institute and the open-source software foundation. Publisher names
in bibliographic metadata are not owners of adopting register instances.

Run `check_sources.py` outside this sandbox to measure retrieval status and
response hashes. Its implementation matches the completed example exactly
except for the model ID. A successful GET still does not close version, claim,
license, applicability or conformance review. `source-verification.csv` remains
an honest resumable queue after synthesis.
