# Proposed acceptance cases

These are semantic review scenarios, not executed instance tests. The research
schema validates the dossier; executable office schemas and mapping tests remain
a publication hold.

- A vacant office with no known holder remains a valid office; missing evidence
  cannot produce a confirmed vacancy.
- Two joint holders or two disputed claimants retain separate tenure IDs and
  capacity or dispute qualifiers; a query returns ambiguity where appropriate.
- An acting official may exercise specified duties without becoming the
  substantive holder. The legal basis is referenced and never inferred.
- A renamed office preserves identity only with reviewed continuity evidence;
  abolition and successor creation must not be reduced to a title edit.
- A corrected tenure start changes an assertion revision, not the tenure key;
  actual event time and the correction's recorded time stay distinct.
- A nomination or election result alone does not prove every assumption
  requirement is met. Missing oath evidence is unknown where applicability is
  unresolved, not automatic invalidity.
- A public contact view omits private contacts and declaration payloads unless
  specifically authorized; an export with essential qualifier loss is refused.
- A filing allegation does not become a sanction. Legal holds delay eligible
  disposal, while lawful erasure does not require indefinite personal history.
- A Popolo projection must retain tenure relationships; an ORG current-holder
  shortcut does not silently replace temporal or contested evidence.
