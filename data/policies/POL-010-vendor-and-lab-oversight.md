# POL-010: Laboratory, Imaging, and Patient-Facing Software/Device Vendor Oversight

**Document ID:** POL-010
**Site:** Riverbend Clinical Research Center (RCRC)
**Applies to:** RCRC-CARD-201 (Solenast) and RCRC-DIAB-104 (Glycomend)
**Effective date:** March 3, 2025
**Owner:** Priya Nair, RN, CCRC, Lead Clinical Research Coordinator
**Review cycle:** Annually, or upon protocol amendment

## 1. Purpose

This procedure describes how RCRC qualifies, oversees, and exchanges data with the
central and local laboratories, imaging vendor, and patient-facing software/device
vendors supporting RCRC-CARD-201 and RCRC-DIAB-104, consistent with ICH E6(R2)
Section 5. See POL-005 Section 2.1 for how patient-entered and device-collected data
from the vendors in this document is treated as source.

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

## 2. Vendors in Use

- **Northfield Central Laboratory**: Central lab testing (HbA1c, lipid panel, safety labs). Study: Both studies.
- **Ashgrove Medical Imaging**: Cardiac imaging (echocardiograms). Study: RCRC-CARD-201 only.
- **Site-affiliated hospital lab (Riverbend Community Hospital)**: Local stat labs (e.g., unscheduled safety labs). Study: Both studies.
- **VitalTrack Health**: Patient-facing ePRO app: daily glucose readings and symptom diary (see POL-005 Section 2.1). Study: RCRC-DIAB-104 only.
- **CardioStream Monitoring**: Continuous ECG patch and cloud monitoring platform (see POL-005 Section 2.1 and POL-003 Section 7.1). Study: RCRC-CARD-201 only.

## 3. Qualification Before Use

What must be confirmed before a vendor is used differs depending on whether the vendor
is a laboratory/imaging vendor or a software/device vendor — the two categories carry
different risks and are qualified against different criteria.

### 3.1 Laboratory and Imaging Vendors

Before a laboratory or imaging vendor (Northfield Central Laboratory, Ashgrove Medical
Imaging, or the site-affiliated hospital lab) is used for a study, the Regulatory
Coordinator confirms and files in the regulatory binder (see POL-006 Section 2, item 8):

- The vendor's current laboratory certification (e.g., CLIA certificate for US labs, or
  equivalent accreditation).
- The vendor's normal reference ranges, which must be reviewed and signed off by the PI
  before the vendor's results can be used for eligibility or safety determinations.
- A fully executed vendor agreement or lab manual acknowledgment, specifying sample
  handling, shipment, and turnaround expectations.

A vendor whose certification has lapsed may not be used until a current certification is
on file; any sample processed during a lapse is flagged for the PI's review of whether
results remain usable or must be classified as a protocol deviation (see POL-002).

### 3.2 Software and Device Vendors (VitalTrack Health, CardioStream Monitoring)

Before a patient-facing software or device vendor is used for a study, the Regulatory
Coordinator confirms and files in the regulatory binder:

- A current 21 CFR Part 11 compliance statement or validation summary from the vendor,
  covering the system's audit trail, electronic signature (if applicable), and data
  integrity controls — this is the software/device equivalent of a lab's CLIA
  certificate, and serves the same gatekeeping purpose.
- A data security and privacy assessment confirming the vendor's handling of subject
  data meets RCRC's requirements under POL-007 (e.g., data encryption in transit and at
  rest, and that the vendor does not store or transmit direct subject identifiers — only
  the coded study ID per POL-007 Section 3).
- For a physical device (e.g., the CardioStream ECG patch), a current calibration or
  accuracy certification from the manufacturer, confirming the device model in use meets
  the accuracy specification required by the protocol.
- A fully executed vendor agreement specifying data sync frequency, uptime expectations,
  and the process for the site to be notified of a platform outage or data gap.

A vendor whose Part 11 compliance statement or device calibration certification has
lapsed may not be used for new enrollments until a current one is on file; data already
collected before a lapse is flagged for the PI's review of whether it remains usable,
the same way a lab vendor's lapsed certification is handled in Section 3.1.

## 4. Sample Handling and Chain of Custody

1. Samples are labeled at the time of collection with the subject's coded study ID (see
   POL-007 Section 3), visit, and collection date/time — never the subject's name.
2. The CRC logs each sample in the Sample Shipment Log: collection time, processing
   requirements (e.g., centrifuge within 30 minutes, freeze at -20°C), and shipment
   method.
3. Central lab samples are shipped same-day, using the vendor's provided shipment kit
   and courier, with a copy of the requisition form filed in the subject's source file.
4. Any sample that misses its processing window (e.g., not centrifuged within the
   required time) is documented, and the CRC contacts the central lab to determine
   whether the sample remains valid or must be redrawn. A redraw due to a missed
   processing window is **always logged** in the Protocol Deviation Log as a protocol
   deviation (see POL-002), whether or not the redraw stays within the visit window. It
   is then classified as minor or major under POL-002 Section 4.

## 5. Result Reporting and Review Timelines

- Routine central lab results are returned within 5 business days and are reviewed by
  the PI or Sub-I within 2 business days of receipt for any clinically significant
  finding requiring action.
- Any result flagged by the central lab as a "critical value" is called directly to the
  site within 1 hour of the lab identifying it, and the PI or Sub-I must document review
  and any resulting action (e.g., contacting the subject, initiating an AE assessment
  per POL-003) within 24 hours of notification.
- Imaging results from Ashgrove Medical Imaging are returned within 3 business days for
  routine reads; the PI reviews all echocardiogram reports for protocol-relevant
  findings (e.g., ejection fraction changes) before the subject's next dosing decision.

## 6. Data Reconciliation

Monthly, the Regulatory Coordinator reconciles the Sample Shipment Log against the
central lab's results portal to confirm every shipped sample has a corresponding
result, or an explanation if not (e.g., sample lost in transit, insufficient quantity).
Any sample with no result after 10 business days from expected turnaround is escalated
to the vendor and logged as an open item until resolved.

## 7. Vendor Changes Mid-Study

If a vendor must be changed mid-study (e.g., a central lab contract ends), the PI and
Regulatory Coordinator ensure the new vendor's reference ranges are reviewed and
approved before any subject sample is processed by the new vendor, and the transition
date is documented so historical results can be correctly attributed to the applicable
reference ranges for eligibility and safety review.

## 8. Software and Device Vendor Data Oversight

This section covers ongoing oversight of VitalTrack Health (RCRC-DIAB-104) and
CardioStream Monitoring (RCRC-CARD-201) specifically, parallel to Sections 4–6 for
laboratory vendors.

- **Review cadence:** the CRC reviews the VitalTrack portal at least twice weekly, and
  the PI or Sub-I reviews any CardioStream-flagged rhythm event within 24 hours, per
  POL-005 Section 2.1.
- **Outage handling:** if a vendor platform is unreachable or reports no new data for
  longer than 24 hours, the CRC contacts the vendor's support line to confirm whether
  this is a platform-side outage or a subject-side connectivity gap, and documents which
  it was once known. A platform-side outage affecting multiple subjects is reported to
  the sponsor within 2 business days as a vendor data-availability issue; a single
  subject's connectivity gap is handled per POL-005 Section 2.1's guidance on gaps (CRC
  outreach to the subject, documented in source, evaluated under POL-002 if the gap
  affects safety-relevant monitoring).
- **Data reconciliation:** monthly, the Regulatory Coordinator confirms that the
  subject-level data visible in each vendor's portal matches the count of expected entries
  (e.g., expected daily glucose logs for RCRC-DIAB-104 subjects), the same way Section 6
  reconciles lab samples, and logs any unexplained gap as an open item until resolved.
- **Data export for the regulatory binder:** a dated export of each vendor's compliance
  statement, data security assessment, and (for CardioStream) device calibration
  certification is filed in the regulatory binder at qualification (Section 3.2) and
  re-filed whenever the vendor issues an updated version, following the same 5-business-day
  filing standard as any other regulatory binder document (see POL-006 Section 3).

## 9. Frequently Encountered Questions

**Q: Can the site use the local hospital lab instead of the central lab if a subject is
unable to travel for a scheduled central lab draw?**
A: Only if the protocol explicitly permits a local lab substitute for that assessment.
Where substitution is not permitted by protocol, the visit's lab component is
rescheduled within the allowed visit window (see POL-008 Section 6) rather than
substituting an unapproved lab.

**Q: What happens if the central lab sends results for the wrong subject due to a
labeling error on their end?**
A: The CRC immediately notifies the Regulatory Coordinator and the lab, quarantines the
erroneous result from use, and documents the error and correction in the Sample
Shipment Log. This is evaluated for reportability as a data integrity issue, and if it
affected an eligibility or safety determination already made, it is evaluated under
POL-002 for deviation classification.

**Q: If VitalTrack Health's app is down for a full day and several RCRC-DIAB-104
subjects miss logging their glucose readings, is that one deviation or several?**
A: It is logged as a single vendor data-availability issue under Section 8, not a
separate protocol deviation per affected subject, unless a specific subject's missed
data is later found to have affected a safety or dosing decision for that subject — in
which case that subject's instance is additionally evaluated under POL-002.

## 10. Related Documents

- POL-002 (Protocol Deviation and Reporting) — for sample handling or result delays that
  affect visit windows, and for vendor data gaps affecting safety monitoring
- POL-003 (Adverse Event and Serious Adverse Event Reporting) — for critical lab values
  or flagged CardioStream rhythm events triggering an AE assessment
- POL-005 (Source Documentation and ALCOA+ Standards) — for how patient-entered and
  device-collected data from these vendors is treated as source
- POL-006 (Essential Document and Regulatory Binder Management) — for filing vendor
  certifications
- POL-007 (Subject Privacy and Data Security) — for coded sample and device data
  labeling
