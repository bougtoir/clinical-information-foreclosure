TITLE
Who May Discard Clinical Information? Documented Retention Limits, Foreclosed Questions, and the Authority to Decide

RUNNING HEAD
Who May Discard Clinical Information?

AUTHOR
Tatsuki Onishi, MD, PhD
Shiga University, Data Science and AI Innovation Research Promotion Center
[corresponding-author postal address, email, telephone: to be inserted]  [ORCID: to be inserted]

ABSTRACT
Objective: To ask by what authority clinical systems irreversibly reduce captured, decodable information, using documented cases rather than hypotheticals. Approach: Analysis of manufacturer instructions, a regulatory summary, standards, and peer-reviewed reports on patient-monitor waveforms and unprocessed mammograms, with computed tomography (CT) raw data as a case in which deletion is recommended. Findings: One central station's instructions specify purging stored data seven days after discharge, and reports describe records that keep periodic values rather than waveforms; the authors of a national mammography audit state that unprocessed images are rarely stored long-term, leaving vendor-processed images. Where the source is not kept elsewhere in decodable form, each pattern forecloses specific later questions. I propose a foreclosure assessment and three tests: Necessity, Proportionality, and Authority with Accountability. Conclusion: The tests can support deletion; what they resist is irreversible reduction that no accountable owner has documented.

KEYWORDS
data retention; physiological monitoring; mammography; electronic health records; data governance

1. THE PROBLEM

Some clinical systems keep captured information only briefly or only in reduced form, and the public documents reviewed here do not say who decided. A bedside monitor digitizes a patient's electrocardiogram continuously. The instructions for one central station state that it stores seven days of data and purges it seven days after discharge [@philips]; other central stations bound full-disclosure storage at 120 or 144 hours [@nk; @ge]. Peer-reviewed reports describe electronic and anesthesia records that keep periodic values, not waveforms [@degeorgia; @vitaldb; @goodwin22]. A digital mammography unit produces an unprocessed image from which a vendor-specific processed image is computed; the authors of a national audit state that the unprocessed data are rarely stored long-term [@dicom; @mackenzie]. Where the source is not kept elsewhere with its metadata in decodable form, questions that depend on waveform shape or on the unprocessed image cannot later be answered: re-reading a disputed arrhythmia, validating a new algorithm, or testing whether an artificial intelligence (AI) tool depends on image processing. This Perspective asks who has the authority to foreclose such questions. I propose a documented foreclosure assessment and three tests (Necessity, Proportionality, and Authority with Accountability) that can justify deletion as readily as resist it.

2. WHAT COUNTS AS LOSS

Information can become unavailable in at least eight ways, only some of which are discarding. Let X be a declared digital reference object at a stated capture point (the waveform as stored by the central station, the unprocessed image as exported by the mammography unit) and R the representation that persists (charted values, the processed image). X may be (A) never captured, (B) captured but not persisted, (C) persisted and then deleted, or (D) persisted only as R. It may instead be (E) persisted but inaccessible, (F) persisted but undecodable, (G) displayed simply while retained, or (H) dispersed across custodians. The classes can co-occur: a waveform may be held briefly (C) while the record keeps values (D). Only B–D are irreversible losses that a retention decision can prevent; A lies upstream of any retention policy, and E and H are problems of access and interoperability. F is not deletion, although it can become permanent. Figure 1 shows the contrast that matters: the same X either leaves only R after a retention window closes, or is retained behind a concise display.

[Figure 1 about here]

Oncology staging illustrates G, not loss. A stage compresses tumor measurements into a category designed for grouping comparable cases [@tnm]. Pathology reports, specimens, imaging, and operative notes are generally retained, so the stage is a view over data that persist; a routine estimated glomerular filtration rate report similarly delivers a continuous value beside the category that guides decisions [@kdigo]. I make no claim that such source records are discarded.

3. TWO DOCUMENTED CASES

Monitor waveforms. The Philips Patient Information Center iX instructions for use (Release C.03) state that "the system stores seven days of data and purges the stored data seven days after discharge," and that on readmission "the discharge data is overwritten by new monitoring data" [@philips]. The station's trend views spanning four hours or more display 5-minute medians [@philips]. A 510(k) summary for the GE CARESCAPE Central Station describes full disclosure of "up to 144 hours" of parameters and waveforms and notes that, before that release, full-disclosure data were unavailable after discharge [@ge]; a Nihon Kohden datasheet states 120 hours for up to six waveforms [@nk]. These are specifications and upper limits for named versions, not records of how often any hospital deletes data. Reported practice downstream makes them consequential. A review found that waveform signals were "not acquired or stored" by two enterprise critical care systems [@degeorgia]; the authors of a surgical vital-signs database report that waveforms "are not stored on most systems due to cost or technical limitations" [@vitaldb]; and a narrative review of timing errors in clinical databases notes that waveforms are "typically not stored permanently" in the record [@goodwin22]. These are descriptions, not measured frequencies. Where a hospital using such a configuration has no separate archive of the waveform and its sampling metadata, the waveform is available for days and the record keeps periodic values.

Unprocessed mammograms. DICOM defines "For Processing" and "For Presentation" mammography images as distinct objects and anticipates workstations that hold only the latter [@dicom]. I do not equate the For Processing object with every signal the detector produced. Processing may involve noise reduction, edge enhancement, frequency processing, and content-based adjustment, varies by vendor and software version, and, in the audit authors' judgment, likely loses or obscures some information [@mackenzie]. Their audit of 498 United Kingdom systems found multiple processing versions per model, and they state that unprocessed data "are rarely stored long-term" [@mackenzie]. Where the processed image is the only object kept, a later evaluator cannot rely on recovering the unprocessed image, because the processing is proprietary and version-dependent; testing whether an AI tool depends on that processing then requires data that were not retained. The loss documented here is non-retention of the source, not a proof that the processing is mathematically irreversible.

Retention is technically possible in at least some settings. One pediatric intensive care unit stored a year of full-resolution waveforms from 42 beds losslessly in under 300 GB [@goodwin20], and DICOM already defines the unprocessed object [@dicom]. Feasibility there does not show that every institution can bear the cost, integration, maintenance, security, and legal obligations; it shows that keeping X is, at least in part, a decision.

4. WHY THE SUMMARY CANNOT ANSWER

Let R = g(X), built for today's query, and let Q be the class of legitimate later queries. A query q is exactly answerable from R if and only if some h_q satisfies q(X) = h_q(R) for every admissible X, equivalently, when q is constant on every set of objects that g maps to the same R. A 5-minute median shows the failure. Heart-rate samples of 60, 60, 70, 90, and 90 beats per minute and five samples of 70 share the median 70, yet only the first exceeds 85; any query that separates them is foreclosed once only medians remain, and beat morphology is not represented at all. A retained source or auxiliary payload A restores answerability when some decoder satisfies D(R, A) = X, for example when A is the retained waveform or a lossless residual; this is why G is not loss. For mammograms I claim less: the source is reported not to be kept, and no public decoder from the processed image back to it is available. For approximate predictions the criterion is a task-dependent error tolerance, with calibration and external validity assessed separately, and Q cannot be exhaustively enumerated.

The intuition is classical: a garbling of an experiment cannot be more informative for every decision problem [@blackwell], and dichotomizing a continuous predictor discards information a specified task needs [@royston]. Archival science has long asked which records warrant preservation [@interpares]. What is distinctive in the clinical setting is who is foreclosed. The patient, a later clinician reviewing an adverse event, and an independent evaluator of an algorithm did not take part in choosing the retention window, and the custodian bears the cost of keeping X while others bear the cost of losing it. Standards do not settle this: FHIR SampledData [@fhir], IEEE 11073 and Integrating the Healthcare Enterprise profiles [@ieee; @ihe], and a ballot-stage Point-of-Care Device guide [@pocd] govern how device data move, not whether X is kept.

5. A FORECLOSURE ASSESSMENT AND THREE TESTS

Table 1 sets out the procedure. Before any irreversible reduction, Step 0 documents X and its capture point, what persists and what is lost, a non-exhaustive set of foreclosed question classes, who bears the loss, and whether reversible alternatives exist. Each test returns PASS, CONDITIONAL, or FAIL when evidence is available; where it is not, the procedure records UNVERIFIED and escalates to an accountable owner. UNVERIFIED is not FAIL.

[Table 1 about here]

Necessity (Table 1, row A) asks whether reduction is needed at all: the custodian names the true bottleneck and shows that alternatives (retained source with summary display, bounded retention, decodable export, access controls) were evaluated. For waveforms, a bounded window is itself such an alternative, so the result depends on whether export or archiving was considered. For unprocessed mammograms, a standard-defined object exists, and whether retaining it was evaluated cannot be determined from public documents.

Proportionality (row B) weighs storage, security, privacy, maintenance, environmental, and safety burdens against reasonably foreseeable uses, and acknowledges, without pricing it, the option value of uses no one can yet name [@howard]. Burdens are case-specific: the archive above was small [@goodwin20], whereas a high-dimensional source may be large.

Authority and accountability (row C) asks whether the actor may foreclose others' future queries and whether the decision can be contested. A retention window inherited from a product default, with no named policy owner, yields STOP and escalation rather than PASS; once a responsible owner documents the decision with review and expiry, the same window may pass.

The tests can also support deletion. A position paper from the CT subspecialty section of the Italian Society of Medical and Interventional Radiology recommends that raw data "may be deleted after a defined retention period once the final report has been validated, in accordance with institutional and legal requirements," on environmental and storage grounds [@cellina]. Reconstructed images may serve routine rereading, but deleting raw data forecloses later reconstruction with other kernels, slice thicknesses, or algorithms, for clinical as well as research questions. The recommendation is guidance, not an institutional decision: Necessity and Proportionality become CONDITIONAL on local storage burden and on which series are kept, and Authority remains UNVERIFIED until an institution names the owner it defers to; Table 2 applies the tests to all three cases. A documented local policy of that kind could pass all three tests. Statutory destruction of archived images after defined periods is likewise a decision with identifiable authority [@behnam].

[Table 2 about here]

In practice, procurement can ask which components retain X and for how long, and each retention window can carry a named owner and a review date.

6. LIMITS AND COUNTERARGUMENTS

The evidence documents specifications and reported practice, not prevalence. The manufacturer statements describe named versions, and the practice statements ("most," "typically," "rarely") are expert descriptions rather than audits of deletion; the 498 systems are audited mammography units, not a denominator of deleted images. No claim is made about any vendor's products in general or about particular institutions, some of which may run separate archives; where an archive keeps X with the needed fidelity, metadata, and decodability, a record holding only numbers is not evidence of loss. Non-transfer to the record, inaccessibility, non-retention, deletion, and undecodability remain distinct.

Data minimization and storage limitation are legal duties [@gdpr], and consent, re-identification, third-party capture, cybersecurity, cost, and environmental burden argue against blanket retention; any of them can justify deletion through the tests. Privacy can justify access controls or time-limited retention without proving that irrecoverable deletion is necessary. Preservation is not open sharing of the kind PhysioNet provides [@physionet]; retention is not indefinite; and retained data do not guarantee better decisions. The procedure itself has not been evaluated empirically.

This argument is distinct from information blocking, which concerns access to data that exist [@adlermilstein], and from interoperability, which concerns data dispersed across custodians. I assert no universal patient ownership and no new legal right. The claim is narrower: where legitimate interests in X exist, they should not be extinguished by an undocumented setting.

7. CONCLUSION

A station that purges after a week and a workflow that keeps only the processed image may each be defensible. The public documents reviewed here do not record who decided that later questions about the waveform or the unprocessed image did not need answering; that silence is not evidence that no internal decision exists. Custodians with legitimate authority may discard clinical information, provided they document the foreclosure assessment, necessity, proportionality, and accountability. The tests ask for that record in writing.

ACKNOWLEDGMENTS
{{AI_DISCLOSURE}}

COMPETING INTERESTS
[Author to confirm: The author declares no competing interests.]

FUNDING
[Author to confirm: This work received no specific funding.]

ETHICS
This Perspective analyzes published and publicly available documents. It involved no human participants, no patient data, and no new data collection, so ethics review was not required.

DATA AVAILABILITY
No new patient data were generated or analyzed. The public sources cited are listed with retrieval URLs, dates, file sizes, and SHA-256 checksums in an acquisition ledger, which, with the code that builds the manuscript, tables, and figure, is available at https://github.com/bougtoir/clinical-information-foreclosure. Manufacturer documents are not redistributed; the ledger gives their official URLs.
