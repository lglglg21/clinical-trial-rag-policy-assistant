# POL-005: Source Documentation and ALCOA+ Standards

**Document ID:** POL-005
**Site:** Riverbend Clinical Research Center (RCRC)
**Applies to:** RCRC-CARD-201 (Solenast) and RCRC-DIAB-104 (Glycomend)
**Effective date:** March 3, 2025
**Owner:** Priya Nair, RN, CCRC, Lead Clinical Research Coordinator
**Review cycle:** Annually, or upon protocol amendment

## 1. Purpose

This procedure describes RCRC's standards for creating, correcting, and maintaining
source documentation, consistent with ICH E6(R2) and the ALCOA+ principles.

**Sponsors and CRO Oversight.** RCRC-CARD-201 (Solenast) is sponsored by **Solenne
Therapeutics**, whose clinical operations for this study are managed by **Meridian
Clinical Solutions**, a contract research organization (CRO). RCRC-DIAB-104 (Glycomend)
is sponsored by **Glacera Biopharma**, whose clinical operations for this study are
managed by **Beacon Trial Partners** (CRO). The two studies do not share a sponsor or a
CRO.

RCRC does not contact either sponsor directly for routine trial conduct. Deviation
reports, safety reports, monitoring visits, and day-to-day correspondence described
elsewhere in this procedure as going "to the sponsor" are, in practice, submitted to
that study's CRO — Meridian Clinical Solutions for RCRC-CARD-201, Beacon Trial Partners
for RCRC-DIAB-104 — which receives and processes them on the sponsor's behalf under its
own standard operating procedures. Where this procedure says "the sponsor" without
further qualification, read it as "the sponsor, via its CRO," unless the matter is one
that genuinely requires sponsor-level authority exercised directly by the sponsor itself
(e.g., executing or amending the Investigator/Clinical Trial Agreement — see POL-006
Section 2.2 — or a final destruction authorization signature), in which case the CRO
facilitates the request but the sponsor itself must act or sign. This procedure
specifies "the CRO" explicitly wherever that distinction matters operationally.

## 2. What Counts as Source

Source documents are the first place data is recorded. At RCRC, source includes:

- Progress notes written by the PI, Sub-I, or CRC during study visits.
- Nursing flowsheets for vital signs and procedure completion.
- Laboratory reports (local and central lab).
- The signed informed consent form (see POL-001).
- ECG tracings, imaging reports, and other diagnostic output.
- The Drug Accountability Log (see POL-004) for dispensing and return events.
- Documented minor and major deviations, and AEs/SAEs within the appropriate logs that
  occurred onsite or off-site (i.e., patient reportings).
- Patient-entered and device-collected data generated offsite between visits (see
  Section 2.1).

Data must be recorded directly into source at the time of the observation or
assessment. Recording data first on a scrap of paper or a sticky note and transcribing
it later is not acceptable practice and is treated as a documentation finding if
identified during monitoring or audit.

### 2.1 Patient-Entered and Device-Collected Source (eSource/ePRO)

Both active studies collect some source data outside of scheduled site visits, directly
from the subject's own app or device. This data is source in its original, electronic
form the moment the subject (not the site) enters or generates it — the site never
re-keys it, and the vendor platform's own record is the original, not a site copy of it.

- **RCRC-DIAB-104 (Glycomend):** subjects log daily blood glucose readings and a brief
  symptom diary through a sponsor-provided mobile app (ePRO). Entries sync to the
  sponsor's cloud platform, which the CRC reviews through a read-only site portal at
  least twice weekly (see POL-010 Section 3.2 for vendor qualification, since this app
  vendor is qualified against software/device-specific criteria, not the lab
  certification criteria in POL-010 Section 3.1).
- **RCRC-CARD-201 (Solenast):** subjects wear a continuous ECG patch between visits that
  streams data to the sponsor's monitoring platform. The PI or Sub-I reviews flagged
  rhythm events within 24 hours of the platform surfacing them, consistent with the
  cardiac monitoring plan referenced in POL-003 Section 7.1.

**How ALCOA+ applies to this data (see Section 3 for the full principles):**

- **Attributable / Original:** the subject's own entry, timestamped by the app or device
  at the moment of entry, is the source — not the CRC's later review of it, and not any
  PDF or export the CRC prints for the regulatory binder (those are certified copies at
  best, per Section 3's "Original" principle).
- **Contemporaneous:** this data is inherently contemporaneous to the subject's own
  activity, but is not necessarily contemporaneous to the CRC's *review* of it. The CRC's
  review (Section 2.1 above) must still happen on the stated cadence (twice weekly for
  RCRC-DIAB-104, within 24 hours of a flagged event for RCRC-CARD-201) and is itself
  logged as a separate, dated review entry — the review is not backdated to match when
  the subject's data arrived.
- **Corrections:** the site cannot apply the paper-source correction process in Section 4
  to a subject's own app entry — the site does not control that record. If a subject
  reports, or the CRC otherwise identifies (e.g., at a visit), that a value was
  mis-entered (e.g., a glucose reading in the wrong units), the CRC does not just record
  the correct value in the site's own progress notes and move on — that alone leaves the
  vendor's original record permanently wrong with nothing linking the two:
  1. The CRC documents the discrepancy in the site's progress notes, identifying the
     specific vendor entry being corrected (date, original value, and corrected value).
  2. The CRC notifies the vendor (via the support contact in the vendor agreement, see
     POL-010 Section 3.2) so the vendor's own audit-trailed correction process is
     actually triggered — the site cannot assume the vendor will notice on its own.
  3. Once the vendor applies its correction, that correction's audit trail entry must
     reference the site visit or note that identified the discrepancy (e.g., by date and
     CRC name), so a reviewer following either record — the site's progress note or the
     vendor's audit trail — can trace it back to the other. A vendor-side correction with
     no reference to how it was identified, or a site note with no reference to which
     vendor entry it corrects, both leave an unexplained discrepancy between two source
     records describing the same data point, which is a documentation finding if
     identified during monitoring or audit (see Section 7's parallel requirement that any
     discrepancy between source and the CRF be explainable and documented — the same
     standard applies here, between two source records).
  4. If the vendor cannot apply the correction (e.g., the entry window has closed in
     their system) or does not respond within 5 business days, the CRC escalates to the
     Regulatory Coordinator, who documents the unresolved discrepancy and the site's
     attempt to correct it; the original vendor entry is not treated as reliable for
     analysis purposes once a documented discrepancy exists, regardless of whether the
     vendor ultimately corrects its own record.
- **Availability:** site access to this data for monitors and auditors is arranged
  through the same vendor portal access used for routine CRC review, and is subject to
  the same 1-business-day availability standard as any other source (Section 3,
  "Available").

A gap in this data (e.g., a subject who does not log entries for several days) is not a
source documentation error by the site, but the CRC still documents the gap and any
outreach to the subject in the site's own progress notes, since an unexplained gap in
safety-relevant data (particularly RCRC-CARD-201's continuous ECG monitoring) may itself
need evaluation as a protocol deviation (see POL-002).

## 3. ALCOA+ Principles Applied at RCRC

- **Attributable:** every entry identifies who made it, by full signature or initials
  matched to the site's signature log, and when.
- **Legible:** entries are made in black or blue permanent ink (paper source) or typed
  (electronic source); no pencil.
- **Contemporaneous:** entries are made at the time of the observation, or as close to
  it as possible, and never more than 24 hours after the observation without a documented
  reason for the delay.
- **Original:** the first recording of the data is preserved; copies are marked
  "certified copy" with the date and signature of the person certifying it.
- **Accurate:** entries reflect what was actually observed or done, not what was
  expected or planned.
- **Plus — Complete:** all data relevant to the subject's participation is recorded, with
  no gaps.
- **Plus — Consistent:** entries align with other source for the same subject and visit
  (e.g., a vital sign recorded on a flowsheet matches the value transcribed to the case
  report form).
- **Plus — Enduring:** records are retained on durable media for the full retention
  period (see POL-006).
- **Plus — Available:** records can be retrieved and reviewed by monitors, auditors, and
  inspectors within 1 business day of request.

## 4. Correcting an Error (Paper Source)

1. Draw a single line through the incorrect entry so the original remains legible. Never
   use white-out, an eraser, or a marker to obscure an entry.
2. Write the correct value next to or above the strike-through.
3. Initial and date the correction at the point of the correction.
4. For a correction made more than 24 hours after the original entry, add a brief reason
   (e.g., "late correction: lab value transcribed incorrectly, corrected upon review").

## 5. Correcting an Error (Electronic Source)

Electronic source systems used at RCRC maintain an audit trail consistent with 21 CFR
Part 11, recording the original value, the corrected value, the user ID making the
change, a timestamp, and a reason for change. Staff may never edit an electronic record
in a way that overwrites the audit trail or hides the original entry. Shared logins are
prohibited; each staff member has a unique system account (see POL-007 Section 4).

## 6. Late Entries

A source entry made more than 24 hours after the observation must be clearly labeled
"late entry" with the actual date and time of writing, in addition to the date and time
of the original observation, and must include a brief explanation for the delay.
Backdating any entry to appear contemporaneous is considered data fabrication and is
grounds for immediate reporting to the sponsor and, where applicable, to the IRB as a
major protocol deviation (see POL-002).

## 7. Case Report Form (CRF) Transcription

Data entered into the sponsor's EDC system must match source exactly, or any
discrepancy must be explainable and documented (e.g., a unit conversion performed
during transcription, noted in a transcription note). The person entering CRF data
need not be the person who recorded the original source, but must have access to the
source document being transcribed and must never transcribe from memory or from a
value communicated verbally without a written source. Any EDC query raised by the
sponsor's data management team is resolved by comparing against source and corrected in
the EDC system within 5 business days, with the audit trail documenting the resolution
per Section 5.

## 8. Retaining Original Source When Source Moves Systems

If a site transitions from paper to electronic source partway through a study (not
currently planned for either active study at RCRC, but addressed here for completeness),
all paper source generated before the transition date remains the official record for
that period and is retained alongside the electronic record; data is never re-entered
into the new system in a way that creates a second, competing "original."

## 9. Frequently Encountered Questions

**Q: If a vital sign is recorded on a paper flowsheet and then also typed into a site
tracking spreadsheet for convenience, which one is source?**
A: The paper flowsheet, because it was the first point of recording at the time of
observation (Section 2). The spreadsheet is a convenience copy and must never be treated
as source for CRF transcription or monitor review.

**Q: Is it acceptable to pre-print a subject's visit date on a flowsheet before the
visit happens?**
A: No. Pre-printing or pre-filling any field before the corresponding observation
occurs undermines the contemporaneous principle in Section 3 and is treated as a
documentation finding if identified, even if the eventual value turns out to be
correct.

**Q: Can a nurse correct another staff member's source documentation error if they
notice it later?**
A: Only the original author may correct their own entry, following the process in
Section 4. If someone else notices a possible error, they flag it to the original
author or to the PI, who determines whether a correction is warranted and ensures the
correction is made and signed by the appropriate person.

## 10. Related Documents

- POL-001 (Informed Consent Procedure) — for correcting consent form errors
- POL-002 (Protocol Deviation and Reporting) — for fabrication or falsification findings
- POL-006 (Essential Document and Regulatory Binder Management) — for retention of
  source documents
- POL-007 (Subject Privacy and Data Security) — for access control on electronic source
  systems
