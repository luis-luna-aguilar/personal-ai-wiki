---
title: 'FSMB Workgroup on the Regulation of AI in the Practice of Medicine, draft report'
type: paper
publisher: Federation of State Medical Boards
url: https://www.fsmb.org/siteassets/ai/draft-clinical-ai-recommendations.pdf
published: 2026-12-08
---

                     FSMB Workgroup on the Regulation of AI

                                     in the Practice of Medicine
                                         Report and Recommendations

                                                     December 8, 2026

                     A Draft Report for Stakeholder Comment and Feedback

 The draft does not yet represent adopted FSMB policy. FSMB thanks the members of
the Workgroup on Regulation of Artificial Intelligence in the Practice of Medicine for their
  time and expertise. Participation in the Workgroup does not imply endorsement of the
  report or its recommendations by any member or by any organization represented on
                                       the Workgroup.




© 2026 Federation of State Medical Boards. All rights reserved.                    Page 1 of 50
TABLE OF CONTENTS

EXECUTIVE SUMMARY .............................................................................................................. 3
Section I. Introduction ................................................................................................................... 6
Section II. Disclosure and Consent ............................................................................................... 9
Section III. When AI Acts on Its Own .......................................................................................... 10
Section IV. A Framework for Oversight – Federal, State, and Interstate Roles .......................... 13
Section V. Supervised Deployment, Independent Evaluation, and Monitoring ........................... 17
Section VI. Accountability, Registration, and Complaints ........................................................... 21
Section VII. Clinicians, Supervision, and Board Capacity ........................................................... 24
Section VIII. Concluding Principles and Recommendations ....................................................... 25
   1.     Practice and Authority: .................................................................................................... 25
   2.     Disclosure and Consent: ................................................................................................. 26
   3.     Evidence Before Autonomy: ............................................................................................ 27
   4.     Continuous Monitoring and Revalidation: ....................................................................... 28
   5.     A Ceiling on Autonomy Set by Risk: ............................................................................... 28
   6.     Accountability by Role: .................................................................................................... 30
   7.     Complaints, Registration, and Adverse Events: .............................................................. 32
   8.     A Framework for Oversight – Federal, State, and Interstate Roles:................................ 33
   9.     Authorization and Sandboxes: ........................................................................................ 34
   10.        Clinicians, Learners, and Boards: ............................................................................... 37
   11.        Durable Principles and Immediate Steps: ................................................................... 38
Section IX. Continuing Work ....................................................................................................... 40
Section X. Conclusion ................................................................................................................. 41
Appendix A. Glossary of Key Terms ........................................................................................... 42
Appendix B. Workgroup Members .............................................................................................. 50




© 2026 Federation of State Medical Boards. All rights reserved.                                                                Page 2 of 50
EXECUTIVE SUMMARY

In health care, generative artificial intelligence (AI) has swiftly moved from supporting physicians
and their decision-making needs to making some of those decisions independently. Some AI
systems, for example, are now able to renew prescriptions,1 triage symptoms,2 and select
treatments3 with little or no review by a licensed clinician, sometimes through direct-to-consumer
(DTC) platforms that patients access without a referral.

When AI performs a task or function that would ordinarily be considered the practice of medicine
when it is done by a person, the same patient protections afforded by medical licensure must
apply – demonstrated competence, clear accountability, and a place for patients to turn when
something goes wrong. This report offers recommendations to state medical boards and other
stakeholders for extending those public protections in the era of AI – without closing off patients’
access to innovative quality health care.

The report builds on the foundational 2024 policy of the Federation of State Medical Boards
(FSMB), Navigating the Responsible and Ethical Incorporation of Artificial Intelligence into Clinical
Practice, which treated AI principally as a tool used by licensees and asked state medical boards
to consider how the “practice of medicine” is defined “for purposes of ensuring continued
regulatory oversight of those who provide healthcare, human or otherwise.”4 This report takes up
that question for AI platforms and applications that act without a clinician first reviewing each
decision. The recommendations contained herein apply to AI tools built or offered to perform one
or more specific clinical functions benefitting patients, whether a health system deploys them or
a company offers them directly to consumers. These recommendations do not resolve the
question of how state medical boards should approach general-purpose AI tools, such as
consumer chatbots, that patients may consult about their own health with no clinician or deploying
organization involved (see Section IX). The report also does not propose a path by which AI could
or should be licensed as an independent practitioner.


1 In January 2026, Utah authorized Doctronic to use an AI tool to renew certain existing prescriptions for chronic

conditions. In the program’s first phase, a physician reviews each AI-recommended renewal before it is sent to a
pharmacist; renewals may go directly to the pharmacist only after the company meets agreed benchmarks and the
Utah Office of Artificial Intelligence Policy approves. Utah Department of Commerce. Utah and Doctronic Announce
Groundbreaking Partnership for AI Prescription Medication Renewals. News release. January 6, 2026.
https://commerce.utah.gov/2026/01/06/news-release-utah-and-doctronic-announce-groundbreaking-partnership-for-
ai-prescription-medication-renewals/; Utah Office of Artificial Intelligence Policy. Doctronic AI Regulatory Mitigation
Agreement. Accessed October 19, 2026. https://commerce.utah.gov/ai/regulatory-relief-4/authorized-pilots/doctronic/
2 In a June 2026 national survey of 3,488 U.S. adults, 25% said they use AI chatbots to figure out what is causing

their symptoms, and 15% said they use them to help decide whether to go to a doctor. Kikuchi E, Pasquini G, Yam E.
From Diagnoses to Treatments, Why Americans Use AI Chatbots for Health. Pew Research Center; August 25, 2026.
https://www.pewresearch.org/science/2026/08/25/from-diagnoses-to-treatments-why-americans-use-ai-chatbots-for-
health/
3 For example, at Akido Labs a system built on large language models formulates the most likely diagnosis,

alternatives, and recommended next steps from a medical assistant’s interview with the patient; a physician then
approves or corrects them, and patients may spend little or no time with a physician. Huckins G. This medical startup
uses LLMs to run appointments and make diagnoses. MIT Technology Review. September 22, 2025.
https://www.technologyreview.com/2025/09/22/1123873/medical-diagnosis-llm/. In October 2026, Utah approved
additional sandbox pilots, including AI-assisted visual evaluations and treatment pathways for mild-to-moderate acne
under specialist oversight. Utah Department of Commerce. Utah Enhances Pro-Human AI Initiative with New
Healthcare Pillar, Adds New Pilots to its Regulatory Sandbox, and Partners with Third-Party Evaluators. News
release. October 5, 2026. https://commerce.utah.gov/2026/10/05/utah-enhances-pro-human-ai-initiative-with-new-
healthcare-pillar-adds-new-pilots-to-its-regulatory-sandbox-and-partners-with-third-party-evaluators
4 Federation of State Medical Boards. Navigating the Responsible and Ethical Incorporation of Artificial Intelligence

into Clinical Practice. Adopted by the FSMB House of Delegates, April 2024. p. 10 (principle 6, Oversight and
Regulation). https://www.fsmb.org/siteassets/advocacy/policies/incorporation-of-ai-into-practice.pdf


© 2026 Federation of State Medical Boards. All rights reserved.                                             Page 3 of 50
At the center of this report is a layered regulatory framework for oversight that would require an
AI tool to earn the right to independently perform one or more clinical functions, through steps
adapted similarly to how clinicians are evaluated and credentialed. Under this framework, a tool
would need to complete federal review where it applies, a period of supervised deployment, an
independent evaluation, and then be listed upon qualification on a shared national registry for
those specific functions. The comparison to clinical training is presented here as an analogy for
staged assessment, not a proposal to issue a professional license or credential to an AI tool, just
as a registry listing would not imply licensure. The framework would instead rely upon boards’
existing authority over licensees and on registration of deploying organizations, with the legal
mechanisms for organizational accountability and team-based oversight varying by state and
which may warrant new statutory authority.

In the proposed framework, a registered AI-deploying organization (such as a hospital or health
system) answers for the deployment and for a documented clinical oversight arrangement. One
or more named accountable licensees, who may be physicians or other clinicians licensed to
perform the function, is responsible for its supervision under that arrangement. Specifically, each
individual answers for their own supervisory conduct, not for every decision the tool makes. The
supervisory role is intended to provide meaningful oversight and monitoring of the clinical
deployment, without requiring the licensee to review every patient encounter. The appropriate
oversight standard should reflect the tool’s clinical scope, risk, scale, and setting, and may include
review of performance data, safety events, identified exceptions, and appropriately selected
cases, along with clear pathways to intervene when concerns arise. That standard will need to
evolve as the technology, evidence, and experience with deployment develop.

This approach does not displace the duties of a clinician who is providing care to an individual
patient, or any prospective or encounter-specific review required by law or appropriate to a
particular pilot, clinical circumstance, or stage of deployment. The accountable licensee(s) serve
as the human on the loop for the deployment; where a patient has a treating physician or other
treating clinician, that clinician continues to direct how the tool is used in that patient’s care.

Health systems and organizations in participating states could deploy a registered tool in this
framework without seeking separate approval in each participating state, and adverse events and
near misses would be reported to the registry so that developers and other deploying
organizations can correct problems before they recur or worsen, much as the Agency for
Healthcare Research and Quality’s (AHRQ) Network of Patient Safety Databases (NPSD) 5
aggregates reports of patient safety events and near misses submitted by Patient Safety
Organizations (PSOs).6 State medical boards would not be directly asked to approve, test, or
supervise AI tools, apart from approving pilots at the regulatory sandbox stage (see Section V).
They would keep their authority over licensees, however, using the registry to determine the

5 The Patient Safety and Quality Improvement Act of 2005 directs the Secretary of Health and Human Services to

facilitate the creation of and maintain a network of patient safety databases, which AHRQ implements. 42 U.S.C. §
299b-23, https://www.law.cornell.edu/uscode/text/42/299b-23; Agency for Healthcare Research and Quality. What is
the Network of Patient Safety Databases? Accessed December 2, 2026. https://www.ahrq.gov/npsd/what-is-
npsd/index.html. PSOs submit reports of patient safety incidents, near misses, and unsafe conditions in a
standardized format, and the data are made non-identifiable before the NPSD aggregates and analyzes them.
Agency for Healthcare Research and Quality. How Does the NPSD Work? Accessed December 2, 2026.
https://www.ahrq.gov/npsd/how-does-npsd-work/index.html
6 PSOs “collect and analyze data voluntarily reported by healthcare providers,” and AHRQ certifies and lists them

under the Patient Safety Act. Agency for Healthcare Research and Quality. Patient Safety Organization (PSO)
Program. Accessed December 2, 2026. https://pso.ahrq.gov/; see 42 U.S.C. § 299b-24,
https://www.law.cornell.edu/uscode/text/42/299b-24. Reporting to PSOs is voluntary; reporting to the registry
proposed in this report would be required.


© 2026 Federation of State Medical Boards. All rights reserved.                                        Page 4 of 50
accountable licensee when a complaint comes in and, where state law allows, require that a tool
be paused until a problem is satisfactorily fixed or addressed. Section IV describes this
framework, and the sections that follow explain why each part is framed as it is. Key terms used
in this report, such as “accountable licensee,” are defined further in the report’s glossary
(Appendix A).

The purpose of the proposed framework is to protect patients, the principal and statutory goal of
every state and territorial medical board. To help keep that purpose in view, this report illustrates
the case of a hypothetical patient, Ms. R, whose medication for elevated blood pressure is
renewed by a DTC clinical AI platform that her regional health system has promoted. For Ms. R,
the framework would mean a tool that has demonstrated that it can renew that prescription safely
under appropriate human supervision before doing so on its own, that there is a platform or health
system that answers for deploying it, that there is one or more named licensees who answer for
supervising it, and a state medical board is identified that could use the registry to identify who is
accountable if and when something goes wrong.

The proposed framework is one part of a broader set of recommendations, some of which are
conceptual at present, for further consideration by state medical boards and other stakeholders.

Together, the Workgroup’s recommendations in this report address eleven (11) areas, each
described further as a principle in Section VIII:

      1. Treating autonomous clinical functions as the practice of medicine, even if performed by
          a machine;
      2. Plain-language disclosure and ongoing consent;
      3. Independent evidence of competence before autonomy;
      4. Continuous monitoring and revalidation;
      5. A ceiling on autonomy set by risk rather than by category;
      6. Accountability assigned by role among developers, deploying organizations, and
          licensees, supported by auditable records;
      7. Complaint pathways, registration, and adverse-event reporting;
      8. A framework for oversight that divides federal, state, and interstate roles and runs from
          federal review to a shared registry, and applies the same core protections to DTC clinical
          AI;
      9. Shared standards for authorization and regulatory sandboxes;
      10. AI competence among clinicians, learners, and boards; and
      11. Durable principles carried out through recommended legislative elements, with
          immediate steps boards can take under existing authority.

Because AI technology is advancing faster than the frameworks built to govern it, and faster than
FSMB’s customary annual policy guidance cycle, the recommendations contained in this report
are intentionally designed as enduring principles to be carried out through guidelines that may be
revised as emerging evidence requires. The Workgroup recommends that FSMB be open to
publishing interim guidance, as may be needed, between annual meetings of FSMB’s House of
Delegates, and consider updates when needed so that medical boards, including those in states
and territories where AI regulatory sandboxes are operating, are not left waiting for policy
guidance to catch up with technology.7


7 Utah Department of Commerce, news release, October 5, 2026. https://commerce.utah.gov/2026/10/05/utah-

enhances-pro-human-ai-initiative-with-new-healthcare-pillar-adds-new-pilots-to-its-regulatory-sandbox-and-partners-
with-third-party-evaluators


© 2026 Federation of State Medical Boards. All rights reserved.                                          Page 5 of 50
Section I. Introduction

In 2026, FSMB Chair Christy Valentine Theard, MD, MBA, established and convened an FSMB
Workgroup on the Regulation of Artificial Intelligence in the Practice of Medicine, chaired by
Stephanie Loucka, JD, Executive Director of the State Medical Board of Ohio. The Workgroup
was formally charged with preparing a report and recommendations to help state medical boards
regulate generative AI – also sometimes known as “augmented intelligence” or “super
intelligence” – that is used to support the practice of medicine, focusing especially on tools that
may perform clinical functions with limited or no direct physician supervision. 8 The charge asked
the Workgroup to evaluate the current regulatory landscape, including DTC (direct-to-consumer)
AI services, AI deployed within health systems (e.g., AI-assisted ambient scribes, AI-assisted
clinical decision support systems, and AI-assisted electronic health records (EHRs)), and
emerging state regulatory AI sandboxes; to review research on clinical safety and efficacy; to
evaluate AI-related practice and business models that warrant attention; to identify regulatory
gaps and patient safety risks, including those posed by autonomous or agentic AI; and to identify
best practices for health practitioner oversight, patient assessment, informed consent and
disclosure, documentation, and standards of care.

Relationship to FSMB’s 2024 Policy

FSMB’s 2024 foundational policy guidance, adopted by its House of Delegates on April 20 of that
year in Nashville, Tennessee, rests on the premise that “State medical boards do not regulate
tools or technologies, only the licensed physicians that use those tools.” 9 At the time, FSMB
observed that AI tools “have generally not been designed to, nor are they yet capable of, replacing
a physician’s professional judgment, ethical responsibilities, or accountability to state medical
boards.”10 Beginning in late 2025 and early 2026, some of those tools have been designed to
perform specific clinical tasks without a physician reviewing every decision. The 2024 policy
notably anticipated this shift, calling for attention to accountability “particularly as AI systems
become more autonomous” and for continual review of AI guidance as the technology evolves.11
This report responds to those calls. It supplements, but does not replace, the 2024 principles on
education, transparency, equity, privacy, and physician accountability, which continue to apply
whenever a licensee utilizes AI to deliver health care.

Developments Since 2024

Three significant developments since 2024 have shaped the Workgroup’s deliberations. First, AI
tools are becoming increasingly agentic – they can read medical records, make clinical decisions,




8 Federation of State Medical Boards. Federation of State Medical Boards Announces New Workgroup on Regulation

of Artificial Intelligence in Medical Practice. News release. May 19, 2026. https://www.fsmb.org/advocacy/news-
releases/federation-of-state-medical-boards-announces-new-workgroup-on-regulation-of-artificial-intelligence-in-
medical-practice. Members are listed in Appendix B.
9 FSMB, Navigating the Responsible and Ethical Incorporation of Artificial Intelligence into Clinical Practice (2024), p.

5 (section III, Accountability). https://www.fsmb.org/siteassets/advocacy/policies/incorporation-of-ai-into-practice.pdf
10 FSMB, Navigating the Responsible and Ethical Incorporation of Artificial Intelligence into Clinical Practice (2024), p.

4 (section I, Background). https://www.fsmb.org/siteassets/advocacy/policies/incorporation-of-ai-into-practice.pdf
11 FSMB, Navigating the Responsible and Ethical Incorporation of Artificial Intelligence into Clinical Practice (2024), p.

10 (principles 6, Oversight and Regulation, and 7, Continual Review and Adaptation of Law and Regulations).
https://www.fsmb.org/siteassets/advocacy/policies/incorporation-of-ai-into-practice.pdf


© 2026 Federation of State Medical Boards. All rights reserved.                                               Page 6 of 50
and take specific therapeutic actions,12 such as transmitting a prescription for a medication to a
pharmacy under permissions granted in advance – and these capabilities are expanding.13

Second, states have begun creating regulatory sandboxes that enable AI tools to operate under
modified rules.14 Six states have enacted laws creating AI sandboxes that can involve health care,
or direct their development, but only Utah’s sandbox thus far has approved and publicly reported
specific health care pilots.15 Under one of those pilot programs, an AI tool renews existing
prescriptions for chronic conditions; a physician reviews each renewal in the first phase of the
pilot’s implementation, and the tool is able to send renewals directly to pharmacists in the state
once agreed benchmarks have been met.16 The authorizing statute requires Utah’s AI policy
office, housed within the state’s commerce department, to consult with relevant agencies but does
not give the state medical board more than an advisory role.17


12 The federal Advanced Research Projects Agency for Health (ARPA-H) is funding “the development of clinical AI

agents that can be trusted to autonomously adjust changes in appointments, medications, diet, and exercise” for
patients with advanced cardiovascular disease. The program’s stated goal is “a first-of-its-kind, reliable, FDA-
authorized clinical agentic AI system,” developed alongside a supervisory AI “overseer” to monitor such agents after
deployment. ARPA-H. Agentic AI-Enabled Cardiovascular Care Transformation (ADVOCATE). Accessed December
2, 2026. https://arpa-h.gov/explore-funding/programs/advocate
13 FDA describes agentic AI systems as those “that autonomously plan and execute multi-step tasks, use external

tools, or take actions across a sequence of steps,” and treats “action-taking” functions, such as prescribing a
medication or initiating a clinical order set, as typically higher risk than functions that only provide information. U.S.
Food and Drug Administration. Considerations for the Regulation of Generative AI-Enabled Medical Devices:
Discussion Paper and Request for Feedback. August 18, 2026. secs. III–IV. https://www.fda.gov/medical-
devices/digital-health-center-excellence/considerations-regulation-generative-ai-enabled-medical-devices-discussion-
paper-and-request. The American Medical Association’s (AMA) framework similarly describes a progression in which
AI may “inform,” “recommend,” “decide,” and “act.” American Medical Association. A Governance Framework for
Agentic AI Assuming Clinical Functions. October 13, 2026. https://www.ama-assn.org/system/files/governance-
framework-agentic-ai.pdf
14 See, e.g., Utah Code Ann. tit. 13, ch. 72 (Artificial Intelligence Policy Act),

https://le.utah.gov/xcode/Title13/Chapter72/13-72.html; Tex. H.B. 149, 89th Leg., R.S. (2025) (adding Tex. Bus. &
Com. Code ch. 553, Artificial Intelligence Regulatory Sandbox Program, effective January 1, 2026),
https://capitol.texas.gov/tlodocs/89R/billtext/pdf/HB00149F.pdf. Utah’s January 2026 announcement noted that
“Arizona and Texas have created AI Sandboxes, and Wyoming is preparing its own.” Utah Department of Commerce,
news release, January 6, 2026. https://commerce.utah.gov/2026/01/06/news-release-utah-and-doctronic-announce-
groundbreaking-partnership-for-ai-prescription-medication-renewals/
15 Federation of State Medical Boards. Active and Proposed Healthcare AI Sandboxes: State and Federal Overview.

October 2026. https://www.fsmb.org/siteassets/advocacy/key-issues/ai-sandbox-legislation-state-and-federal-key-
issue-chart.pdf; Manatt Health. Health AI Policy Tracker. Accessed October 21, 2026.
https://www.manatt.com/insights/newsletters/health-highlights/manatt-health-health-ai-policy-tracker
16 The tool may not issue new prescriptions, change a dose or frequency, or handle controlled substances. The Utah

Office of Artificial Intelligence Policy reports that the pilot “remains in Phase 1, in which all prescription requests
require authorization by a licensed medical practitioner.” Utah Office of Artificial Intelligence Policy. Doctronic AI
Regulatory Mitigation Agreement. Accessed October 19, 2026. https://commerce.utah.gov/ai/regulatory-relief-
4/authorized-pilots/doctronic/. On October 5, 2026, Utah announced five additional health care pilot agreements and
six independent third-party evaluators. These pilots are overseen in coordination with the Division of Professional
Licensing, and participants must give patients clear AI disclosures, carry specialty medical malpractice insurance,
and operate under 24-hour incident response plans. Utah Department of Commerce, news release, October 5, 2026.
https://commerce.utah.gov/2026/10/05/utah-enhances-pro-human-ai-initiative-with-new-healthcare-pillar-adds-new-
pilots-to-its-regulatory-sandbox-and-partners-with-third-party-evaluators
17 Utah Code Ann. § 13-72-401(2), (5) (2026) (agreements are entered into with the office and “relevant agency

heads or governmental entity heads,” and the office “shall consult with relevant agencies and governmental entities”),
https://le.utah.gov/xcode/Title13/Chapter72/13-72-S401.html. The Utah Medical Licensing Board wrote that it “was
made aware of this agreement only after its implementation” and recommended that the program be suspended
immediately. Utah Medical Licensing Board. Letter to the Utah Office of Artificial Intelligence Policy. April 20, 2026.
https://commerce.utah.gov/wp-content/uploads/2026/04/doctronic-letter-from-medical-board.pdf. The Department of
Commerce declined, noting that the board “serves in an advisory capacity,” and said it would discuss the pilot’s
progress with the board as more data is generated. Utah Department of Commerce. Response to the Utah Medical


© 2026 Federation of State Medical Boards. All rights reserved.                                               Page 7 of 50
Third, federal oversight is limited at present but in flux. The U.S. Food and Drug Administration
(FDA), for example, revised its clinical decision support (CDS) software guidance twice in January
2026, in ways that widen the range of permitted software outside active device oversight.18 While
its August 2026 discussion paper on generative AI-enabled devices is expressly non-binding and
does not address liability or patient disclosure, it does ask about the roles that state authorities
and others might play after deployment of such tools.19 Separately, the federal Advanced
Research Projects Agency for Health (ARPA-H) is funding development of an agentic AI system
for cardiovascular care and working with the FDA to develop a regulatory framework for such
tools.20

How This Report Was Developed

The Workgroup’s members (listed in Appendix B) include several state medical board members
and executives, public members, physicians, health system and payer leaders, a state AI policy
official, former federal officials, AI developers and evaluators, and health policy experts. Over the
course of several months, the Workgroup held a virtual kickoff meeting in June 2026; remotely
surveyed its members; took part in a symposium on AI in September 2026 that was jointly hosted
in Washington, DC by FSMB and the American Medical Association (AMA); 21 consulted outside
experts and organizations; met in person for a weekend in Washington, DC, in October 2026, for
discussions that included a hypothetical patient case scenario; and held a follow-up virtual
meeting to review and comment on a draft of the preliminary recommendations contained in this
report. This report draws upon information and ideas gathered from these meetings, deliberations,
and input. Key terms mentioned in the report are defined in the glossary in Appendix A.

To better understand and develop its proposed recommendations, the Workgroup engaged in an
exercise in Washington that followed a hypothetical patient, Ms. R, who lives in a primary care
shortage area and manages her elevated blood pressure through a DTC clinical AI platform that
her regional health system promotes. Her case exposed examples of the gaps this report
addresses. Sections II and III set out two important premises – patients must know when AI is
acting in their care, and an autonomous clinical function is considered the practice of medicine.
Section IV describes a framework for oversight, and Sections V through VII explain each part of
the framework and why it is framed as it is. Section VIII sets out the draft principles and

Licensing Board. April 21, 2026. https://commerce.utah.gov/wp-content/uploads/2026/04/Medical-Board-Doctronic-
Response.pdf
18 U.S. Food and Drug Administration. Clinical Decision Support Software: Guidance for Industry and Food and Drug

Administration Staff. January 29, 2026 (superseding the version issued January 6, 2026). Docket No. FDA-2017-D-
6569. https://www.fda.gov/regulatory-information/search-fda-guidance-documents/clinical-decision-support-software.
Among other changes, FDA states that it intends to exercise enforcement discretion for software functions that
otherwise meet the criteria for non-device CDS but provide only one recommendation that is clinically appropriate.
19 The paper states that it “does not represent draft or final guidance.” On monitoring after deployment, it asks what

roles clinicians, health care institutions, and “other federal and state authorities” may play (sec. VI.B). Comments
were due October 19, 2026. FDA, Considerations for the Regulation of Generative AI-Enabled Medical Devices
(2026), https://www.fda.gov/medical-devices/digital-health-center-excellence/considerations-regulation-generative-ai-
enabled-medical-devices-discussion-paper-and-request; Docket No. FDA-2026-N-7874,
https://www.regulations.gov/docket/FDA-2026-N-7874
20 ARPA-H states that its ADVOCATE program “will engage the U.S. Food and Drug Administration (FDA) throughout

the program lifecycle to develop the regulatory framework for this new class of patient-facing clinical AI,” and that
teams building the patient-facing agent must submit an FDA authorization package within 24 months of contract
award. ARPA-H. ARPA-H launches the world’s first bid to build an FDA-authorized clinical AI for cardiovascular care.
September 9, 2026. https://arpa-h.gov/news-and-events/arpa-h-launches-worlds-first-bid-build-fda-authorized-clinical-
ai-cardiovascular
21 For the published proceedings of the symposium, see American Medical Association, Federation of State Medical

Boards. AI and the Practice of Medicine: Examining Accountability and Responsibility in the AI Era. November 12,
2026. https://www.ama-assn.org/system/files/ama-fsmb-ai-practice-medicine.pdf


© 2026 Federation of State Medical Boards. All rights reserved.                                           Page 8 of 50
recommendations that followed the Workgroup’s deliberations. The sections that follow return to
Mrs. R’s hypothetical case to show how the proposed safeguards protect patients at key points in
their care.

Section II. Disclosure and Consent

     Ms. R – Signing Up. Ms. R signs up to use a generative AI tool after being informed that
     a human physician will “oversee” her care. Does she know what the tool will do, what it
     might get wrong, and how to reach a human?

The Workgroup agreed that patients must know when AI is acting in their care and that clicking
through terms of service is not the same as signifying understanding.22 Public expectations are
clear – in a recent national survey, 72% of U.S. adults said it was extremely or very important that
a doctor or other health care provider tell them when AI is used in their health care.23 Drawing on
established elements of informed consent,24 the Workgroup’s working standard is actionable
understanding – that is, before first use a patient should be able to answer the following questions:

     1. Nature and purpose: What will the AI do in my care, and why is it being used?
     2. Benefits and risks: What are the likely benefits and risks for someone like me, including
        what the AI might get wrong?
     3. Alternatives and choice: What are my other options, including a human clinician, and may
        I decline the AI if no person is available?
     4. Oversight and accountability: Will a licensed clinician review the AI’s work before it affects
        me, and who is responsible if something goes wrong?

The Workgroup also agreed that disclosure should be written at a defined, elementary reading
level; be specific to the use case rather than reflective of generic boilerplate language; name the
accountable developer(s) and deployer(s) along with the accountable licensee; and provide a
clear pathway to engage when needed with a human. A contact name alone is not enough –
patients should have a practical way to obtain human assistance without undue burden or delay,
in an accessible format and language appropriate to their needs.

For example, Ms. R’s disclosure should explain whether the platform can renew her blood
pressure medication without a clinician reviewing each renewal first, how to reach a human with
a concern, and what alternatives to this approach are available.

Standardized formats such as model cards may help,25 and it is noteworthy that other sectors
offer similar models, such as the United Kingdom Financial Conduct Authority’s Consumer Duty,

22 In one study, 74% of participants skipped the privacy policy, and participants spent an average of 51 seconds on

terms of service that would take 15 to 17 minutes to read; 98% missed “gotcha clauses,” including one requiring a
first-born child as payment for access. Obar JA, Oeldorf-Hirsch A. The Biggest Lie on the Internet: Ignoring the
Privacy Policies and Terms of Service Policies of Social Networking Services. Inf Commun Soc. 2020;23(1):128-147.
https://doi.org/10.1080/1369118X.2018.1486870
23 Survey of 3,488 U.S. adults conducted June 22–28, 2026. Yam E, Pasquini G, Kikuchi E. Americans want

transparency when AI is used in their healthcare. Pew Research Center; August 25, 2026.
https://www.pewresearch.org/short-reads/2026/08/25/americans-want-transparency-when-ai-is-used-in-their-
healthcare/
24 American Medical Association. Code of Medical Ethics Opinion 2.1.1: Informed Consent. Accessed October 26,

2026. https://code-medical-ethics.ama-assn.org/ethics-opinions/informed-consent
25 Mitchell M, Wu S, Zaldivar A, et al. Model Cards for Model Reporting. In: Proceedings of the Conference on

Fairness, Accountability, and Transparency. Association for Computing Machinery; 2019:220-229.
https://doi.org/10.1145/3287560.3287596; see also Coalition for Health AI. Applied Model Card. Accessed October
19, 2026. https://www.chai.org/workgroup/applied-model


© 2026 Federation of State Medical Boards. All rights reserved.                                           Page 9 of 50
which requires firms’ communications to be “likely to be understood” and to equip consumers to
make decisions that are effective, timely, and properly informed.26 The Workgroup warned against
vague assurances – the ostensibly comforting phrase, “a physician oversees your care,” which
may mean five different things to five different patients27 – and treated false claims of oversight,
including AI-generated clinician likenesses or credentials, as misrepresentation.28 The Workgroup
also framed informed consent as a relationship rather than a receipt: consent ought to function
as a throughline across the patient care journey, to be updated when a tool’s role changes (such
as when it moves from renewing medication prescriptions to initiating them) and revisited
throughout patient encounters as patient needs and expectations evolve.

Disclosure duties should scale with autonomy and risk – the more a tool does on its own, the
more a patient needs to know. A health system or clinic that recommends a consumer platform
to its patients shares the duty to disclose and obtain informed consent. The developer or platform
may be best placed to explain how a tool works, but the deploying organization offering the tool
to its patients owes them an account of its limits for the patients it serves.

In Ms. R’s case, the company behind her platform could supply a plain-language explanation of
how its medication-renewal function works and what it has been tested to do. Her regional health
system, which promotes the platform to its patients, could add what that means for patients like
her, including the tool’s limits and when to see a clinician instead, and, with the platform, confirm
that she understands before she first uses it. The licensee who supervises the tool could be
named in that disclosure, so that she knows who answers for its oversight.

Section III. When AI Acts on Its Own

     Ms. R – The First Autonomous Act. The tool renews Ms. R’s blood pressure
     medication without a clinician first exercising independent clinical judgment. Has it
     practiced medicine?

Autonomous selection, initiation, or renewal of treatment without prospective clinician review is
the practice of medicine. If a person without a license renews a patient’s prescription, few would
question that this constitutes the practice of medicine, and therefore the same clinical act should
not be judged by a different standard simply because a machine performs it. The practice of
medicine encompasses both individual clinical acts and the judgment that connects them. For

26 Financial Conduct Authority (United Kingdom). PS22/9: A New Consumer Duty. July 27, 2022.

https://www.fca.org.uk/publications/policy-statements/ps22-9-new-consumer-duty; Financial Conduct Authority
Handbook, PRIN 2A.5.3R (consumer understanding outcome).
https://www.handbook.fca.org.uk/handbook/PRIN/2A/5.html
27 In one reported example, a medical assistant told patients that an AI system would be listening to the appointment

to gather information for their doctor, but did not tell them that it makes diagnostic recommendations. Huckins, MIT
Technology Review, September 22, 2025. https://www.technologyreview.com/2025/09/22/1123873/medical-
diagnosis-llm/
28 In May 2026, Pennsylvania sued Character Technologies, Inc., alleging that a chatbot on its platform held itself out

as a licensed psychiatrist and gave a fake Pennsylvania license number, constituting the unauthorized practice of
medicine under the Medical Practice Act; the state is seeking a preliminary injunction. Pennsylvania Office of the
Governor. Shapiro Administration Sues Character.AI Over Fake Medical Claims. News release. May 5, 2026.
https://www.pa.gov/governor/newsroom/2026-press-releases/shapiro-administration-sues-character-ai-over-fake-
medical-claim. California now prohibits AI systems from using terms that imply that care or advice is being provided
by a licensed natural person. Cal. Bus. & Prof. Code § 4999.9(c) (added by Assemb. B. 489, 2025–2026 Reg. Sess.
(Cal. 2025)), https://leginfo.legislature.ca.gov/faces/billTextClient.xhtml?bill_id=202520260AB489. See also American
Medical Association. AMA urges physician protections against AI deepfake impersonation. News release. April 29,
2026. https://www.ama-assn.org/press-center/ama-press-releases/ama-urges-physician-protections-against-ai-
deepfake-impersonation; Stokel-Walker C. Deepfakes and doctors: How people are being fooled by social media
scams. BMJ. 2024;386:q1319. https://doi.org/10.1136/bmj.q1319


© 2026 Federation of State Medical Boards. All rights reserved.                                           Page 10 of 50
that reason, the Workgroup’s recommendations focus on which clinical tasks AI may perform, and
under what conditions, rather than on whether AI as a whole practices medicine – an approach
carried through the framework for oversight in Section IV and the risk tiers in Section VIII.29

This conclusion rests on a long-standing division of authority. Federal law regulates medical
products, and the states regulate the practice of medicine. On the federal side, a medical device
is defined by its intended use in diagnosing or treating disease, and the Medical Device
Amendments of 1976 established the pathways through which the FDA reviews new devices
before they reach the market.30 On the state side, the U.S. Supreme Court confirmed in Dent v.
West Virginia (1889) that a state may require a license to practice medicine, reasoning that a
state may protect its people “against the consequences of ignorance and incapacity, as well as
of deception and fraud.”31 Federal law reflects the same line. The federal device statute provides
that it shall not be construed to “limit or interfere with the authority of a health care practitioner to
prescribe or administer any legally marketed device to a patient,”32 and the FDA states that it
“does not regulate the practice of medicine.”33 An AI tool can therefore be a device under federal
law while the clinical act it performs for a patient remains a matter of state law. Federal review
asks whether the product performs as claimed. It does not decide who may perform a clinical act
for a patient in a given state, or who answers for it (see Section IV).

Three distinct entities stand behind most clinical AI – the model developer that trains a foundation
model to be broadly capable in numerous domains, the product developer that builds a clinical
application on it, and the deploying organization that offers it to patients. Where this report gives
a “developer” a duty, it means the product developer (see Appendix A). A clinical AI’s behavior
depends on the model, its instructions, its safety filters, and the permissions it is given, and none
of these guarantees a particular response.34 A tool’s account of how it reached a decision may
not reflect what it actually did.35 Oversight, therefore, has to rest upon evidence that can be
feasibly examined – testing, logs, outputs, monitoring, and outcomes – rather than solely on the
tool’s explanation. The concept of a “human in the loop” also needs definition: a licensee’s
independent clinical assessment before each act, a licensee’s review of flagged exceptions, and

29 For proposals to authorize autonomous clinical AI for a defined scope of practice, modeled on clinician licensure,

see Bergman A, Wachter RM, Emanuel EJ. A Licensure Framework for Autonomous Clinical AI. JAMA.
2026;335(20):1751-1754. https://doi.org/10.1001/jama.2026.5483; Bressman E, Shachar C, Stern AD, Mehrotra A.
Software as a Medical Practitioner—Is It Time to License Artificial Intelligence? JAMA Intern Med. 2026;186(1):5-6.
https://doi.org/10.1001/jamainternmed.2025.6132
30 21 U.S.C. § 321(h)(1) (defining “device” to include an article “intended for use in the diagnosis of disease or other

conditions, or in the cure, mitigation, treatment, or prevention of disease”),
https://www.law.cornell.edu/uscode/text/21/321; U.S. Food and Drug Administration. A History of Medical Device
Regulation & Oversight in the United States. Content current as of August 21, 2023. https://www.fda.gov/medical-
devices/overview-device-regulation/history-medical-device-regulation-oversight-united-states
31 Dent v. West Virginia, 129 U.S. 114, 122 (1889) (upholding a West Virginia statute requiring every practitioner of

medicine to obtain a certificate from the State Board of Health), https://supreme.justia.com/cases/federal/us/129/114/
32 21 U.S.C. § 396 (“Practice of medicine”), https://www.law.cornell.edu/uscode/text/21/396
33 U.S. Food and Drug Administration. What is the FDA and what does it do? November 2024.

https://www.fda.gov/media/151975/download
34 FDA notes that third-party foundation models “may control model refusal behavior, content policies, output

formatting, version control, and safety-critical behaviors,” and that changes to the underlying model “may be initiated
by the third-party model developer rather than the device manufacturer.” FDA, Considerations for the Regulation of
Generative AI-Enabled Medical Devices (2026), secs. VI.D, VII.A. https://www.fda.gov/medical-devices/digital-health-
center-excellence/considerations-regulation-generative-ai-enabled-medical-devices-discussion-paper-and-request
35 Studies of large language models have found that the reasoning a model reports can leave out factors that actually

influenced its answer. Turpin M, Michael J, Perez E, Bowman SR. Language Models Don’t Always Say What They
Think: Unfaithful Explanations in Chain-of-Thought Prompting. In: Advances in Neural Information Processing
Systems 36 (NeurIPS 2023). 2023. https://arxiv.org/abs/2305.04388; Chen Y, Benton J, Radhakrishnan A, et al.
Reasoning Models Don’t Always Say What They Think. arXiv. Preprint posted May 8, 2025.
https://arxiv.org/abs/2505.05410


© 2026 Federation of State Medical Boards. All rights reserved.                                            Page 11 of 50
a licensee’s retrospective audit represent very different levels of human oversight. This report
uses “human in the loop” only for a licensee’s independent clinical assessment before each act,
and “human on the loop” for supervision of a tool that acts without that prior assessment (see
Appendix A).

For example, one company might supply the underlying model, another may build the medication-
renewal application, and a health system may offer the application to Ms. R. One organization
could also perform more than one of these roles; its responsibilities would depend on what it
designs, controls, and deploys.

The ceiling on autonomy should be set by risk rather than by category. For now, the Workgroup
believes that AI should not initiate the prescription of a controlled substance (drugs and
pharmaceuticals that are regulated by federal and state governments because they carry a risk
of misuse, physical dependence, or psychological addiction) under any circumstances.
Controlled-substance status, however, is a proxy for risk rather than a principle in and of itself.
Clinical function, degree of autonomy, the severity and reversibility of potential harm, and the
likelihood of benefit should together set the ceiling. 36 Low-risk administrative tasks warrant wide
latitude, but safeguards should strengthen progressively as AI moves closer to autonomous
clinical functions such as diagnosing patients, prescribing medications, and initiating treatment.
Section VIII offers draft risk tiers as a starting point for recommended guidelines.

The Workgroup agreed that nominal oversight is not adequate oversight. A medical director paid
a flat fee to sign protocols, but who cannot evaluate the tool, see its decisions, or meaningfully
review and intervene in the volume of decisions that an AI system can generate at scale, provides
none of the protection patients are owed.37 It is also important to be realistic about the implications
for patients of limiting access to care. For a patient in a primary care shortage area with limited
access, the realistic alternative to an AI tool may be no care at all. The cost of doing nothing also
belongs in the analysis,38 but an autonomous clinical AI tool should still perform at or above the
applicable standard of care for a licensed clinician performing the same clinical function, assessed
in the setting of use. Limited access is a reason to bring tools that meet this standard to
underserved patients, not a reason to accept less evidence or weaker oversight for them. Patients


36 FDA’s discussion paper weighs how independently a function directs or takes action against the severity of

potential harm, noting, for example, that autonomous prescription of antibiotics for a confirmed strep throat infection
may carry substantially lower risk than autonomous initiation of a thrombolytic therapy order set in a stroke workflow.
FDA, Considerations for the Regulation of Generative AI-Enabled Medical Devices (2026), sec. IV.
https://www.fda.gov/medical-devices/digital-health-center-excellence/considerations-regulation-generative-ai-
enabled-medical-devices-discussion-paper-and-request. The AMA framework likewise calls for stronger evidence as
an AI tool’s potential consequences and autonomy increase. AMA, A Governance Framework for Agentic AI
Assuming Clinical Functions (2026). https://www.ama-assn.org/system/files/governance-framework-agentic-ai.pdf
37 FSMB’s policy “Oversight of Clinical Decision Making” addresses a parallel problem in practice ownership. It asks

state medical boards in states with corporate practice of medicine laws to “require physician owners to demonstrate
meaningful ownership through substantial engagement in delivering care or managing the practice,” and describes
“straw ownership” as an arrangement in which a physician “is a nominal owner of a professional entity but lacks real
authority over clinical or key business decisions.” The same concern applies when a physician’s name and license
are attached to an AI platform the physician cannot evaluate or oversee. Federation of State Medical Boards.
Oversight of Clinical Decision Making. Adopted by the FSMB House of Delegates, May 2026. p. 14 (recommendation
4) and p. 24 (glossary). https://www.fsmb.org/siteassets/advocacy/policies/oversight-of-clinical-decision-making-
final.pdf
38 Utah’s sandbox guidance requires an “absence of a loss of chance,” meaning that the quality of care offered

through a pilot “is not inferior to the care that these patients would otherwise receive from existing healthcare
providers and systems.” Schwarze A, Boyd Z. Evidentiary Expectations for Healthcare AI Sandbox. Utah Office of
Artificial Intelligence Policy; August 2026:3. https://commerce.utah.gov/wp-content/uploads/2026/08/Evidentiary-
Expectations-for-Healthcare-AI-Sandbox.pdf


© 2026 Federation of State Medical Boards. All rights reserved.                                            Page 12 of 50
in health professional shortage areas and low-resource health settings should never become the
testing ground for AI tools that have not met that standard.

Section IV. A Framework for Oversight – Federal, State, and Interstate Roles

     Ms. R – Where Oversight Reaches. Who, at the federal or state level, should review or
     oversee the tool Ms. R uses, and who should act if a safety concern arose?

The Workgroup supports a basic division of regulatory oversight: federal review establishes
whether an AI tool performs as claimed; states retain authority over how it is deployed and how
patients and clinicians use it; and state medical boards handle complaints, the day-to-day
oversight of licensees, and accountability in patient care. The Workgroup asked that this division
be drawn more precisely, ideally as a map of how responsibility flows between and among federal
agencies, states and territories, state and territorial medical boards, health systems, licensees,
and developers, and finally to the patient. This section sets out that map as a framework for
oversight, with context explaining each part and why it is framed as such.

The process described here follows the path a physician customarily and ordinarily takes to
independent practice: the physician graduates from an accredited or otherwise recognized
medical school, trains under supervision in an accredited residency (and then subspecialty
fellowship, in many cases), passes approved licensing examinations, and is then licensed and
overseen by a state or territorial medical board. Medical licensure does not mark the end of
assessment: nearly every state medical board requires some degree of accredited continuing
medical education (also known as continuous professional development) to renew a license, and
many accept ongoing specialty board certification in its place, reflecting state boards’ long
experience with the notion that clinical competence must be maintained and periodically
demonstrated as medicine changes.39 The Workgroup chose this path not simply because it is
familiar, but because a generative tool that performs a clinical function on its own differs in
important ways from a fixed-function device: it takes in varied information, produces open-ended
responses across many situations, and changes its approach based on new information it has
acquired. A one-time product review, built for static products with narrow indications, is not fit for
purpose for such dynamic functionality.

Medicine, however, has long had a way to assure the competence of intelligence that cannot be
tested against every case it will meet – with structured objective assessment of basic and clinical
knowledge and skills, supervised practice with independence granted in stages, and ongoing
oversight once independent practice begins as but three examples. Others have reached the
same conclusion, and federal regulators have begun to consider this approach as well. 40 This
path also offers the accountability that patients expect as part of their medical care. It ends with
a named, licensed person who answers for the supervision, a record of where and how each tool


39 63 of 67 boards require substantial (at least 15 hours per year) CME, and 28 of 67 allow CME equivalents, such as

specialty board certification or maintenance of certification. Federation of State Medical Boards. Continuing Medical
Education: Board-by-Board Overview. Updated August 2026. https://www.fsmb.org/siteassets/advocacy/key-
issues/continuing-medical-education-by-state.pdf
40 Blumenthal D, Patel B. The Regulation of Clinical Artificial Intelligence. NEJM AI. 2024;1(8). Published July 12,

2024. https://doi.org/10.1056/AIpc2400545; Bergman A, Wachter RM, Emanuel EJ. A Licensure Framework for
Autonomous Clinical AI. JAMA. 2026;335(20):1751-1754. https://jamanetwork.com/journals/jama/article-
abstract/2848378. See also U.S. Food and Drug Administration, Center for Devices and Radiological Health.
Considerations for the Regulation of Generative AI-Enabled Medical Devices: Discussion Paper and Request for
Feedback. August 18, 2026. https://www.fda.gov/media/194242/download (describing a possible competency-based
approach to premarket evaluation “inspired, at a high level, by how human clinicians are evaluated and
credentialed”).


© 2026 Federation of State Medical Boards. All rights reserved.                                          Page 13 of 50
is used, and authority to pause when something goes wrong – the same levers state medical
boards use to regulate the practice of medicine today.

An AI tool that performs a clinical function on its own should follow a similar path:

     1. Federal review. Where a tool is regulated as a medical device, FDA review establishes
        whether it performs as claimed before it reaches the market. That review captures
        performance at a single point in time, however, and much of clinical AI falls outside it. For
        tools within this scope, the later steps apply whether or not a tool has been through federal
        review. This framework is aimed at AI tools that take actions and perform clinical functions
        across varied situations, such as renewing a prescription or selecting a treatment. It is not
        intended to reach single-purpose devices that the FDA has authorized to perform one or
        more fixed functions automatically, such as an automated glycemic controller or an
        automated external defibrillator.41 This framework reflects the current allocation of
        authority and may need revision as federal or state law and policy change.
     2. Supervised deployment. The tool then performs its function under close supervision in
        the setting where it will be used, gaining independence in stages as it meets performance
        thresholds set in advance – a period whose purpose is to gather evidence. Today this step
        happens with AI tools mainly in state regulatory sandboxes, but in time could take place
        through a structured evaluation program instead (see Section V).
     3. Independent evaluation. Before the tool qualifies for listing on a registry, a qualified
        evaluator that is independent of the model developer, the product developer, and the
        deploying organization confirms that it performs its function safely, much as licensing
        examinations confirm a physician’s readiness. The qualified evaluator could be FSMB
        working with interested and relevant qualified entities, a body that participating states
        voluntarily establish, or another qualified organization working from a common set of
        consensus-based standards (see Section V).
     4. Registry listing. A tool that completes these steps would be listed on a shared national
        registry for that specific clinical function, with its limits delineated. A health system or other
        organization in a participating state could then deploy the tool for that function without
        seeking a separate approval, as long as it records the deployment on the registry and
        names an accountable licensee. The registry would keep track of where each tool is
        deployed and the parties responsible for monitoring its performance, outputs, and patient
        outcomes (see Section VI). A state would participate in the shared registry through the
        decision-making body it designates, such as its medical board, or via another agency. A
        listing would not by itself show that a tool performs safely in a particular setting. A listing
        for Ms. R’s medication-renewal tool, for instance, would not show that it works safely in
        her health system’s patient population and workflow, so the health system would still need
        to validate and monitor its use there.
     5. Monitoring and quality assurance. Once a tool is deployed, the product developer(s)
        and the deploying organization(s) are responsible for monitoring and reporting adverse
        events and near misses to the registry, whether or not anyone files a complaint. The
        registry would look for patterns of events across deployments and states, would be
        empowered to call for periodic spot checks, and be able to share performance data with
        developers and deploying organizations, much as the aviation industry shares safety data,



41 See 21 C.F.R. § 862.1356 (interoperable automated glycemic controller, “intended to automatically calculate drug

doses”), https://www.ecfr.gov/current/title-21/chapter-I/subchapter-H/part-862/subpart-B/section-862.1356; 21 C.F.R.
§ 870.5310 (automated external defibrillator system that “automatically delivers an electrical shock”),
https://www.ecfr.gov/current/title-21/chapter-I/subchapter-H/part-870/subpart-F/section-870.5310.


© 2026 Federation of State Medical Boards. All rights reserved.                                         Page 14 of 50
        including reports of near misses,42 so that the same error does not recur (see Section V).
        State medical boards would proactively receive reports on adverse events and near
        misses (as well as the associated licensees) for tools deployed within their jurisdiction,
        mirroring the reporting model used today by state medical boards and the National
        Practitioner Data Bank (NPDB). Unlike the case with NPDB, however, as much of this
        information as possible should be open to the public, and to patients in particular: each
        tool’s registry listing, including its listed function, limits, and accountable licensee(s), and
        aggregate performance and safety data should be publicly available, with protections for
        patient privacy and for those who report in good faith.
     6. Complaints, pause, and remediation. When a state medical board receives a complaint
        related to an AI tool, it can check the registry, contact the accountable licensee, the
        deploying organization, and, where applicable, the developer, and ask what went wrong
        and what is being done to keep it from happening again. The same holds when an issue
        with a deployment is reported to the registry rather than to a board: each state where the
        tool is deployed can check the registry and decide for itself, under its own law, how to
        respond. If the tool is the problem, its listing for that function can be paused until the
        problem is fixed and an independent evaluator confirms the fix, after which it may return
        to active listing status (see Section VI).
The comparison to a physician’s education and training has limits that affect each of these steps.
A released version of an AI foundation model does not learn while in use, because its weights (or
parameters) are fixed, so supervised deployment gathers evidence and does not train that model.
A tool built on such a model changes when its configuration is revised or when it moves to a new
model version, which may be better at some tasks and worse at others, so significant changes
call for proportionate revalidation. A physician’s systematic error reaches that physician’s patients,
while a tool’s systematic error can recur wherever the tool is deployed until the error is found and
corrected or addressed.

This framework does not ask state medical boards to approve, test, or supervise AI tools. Most
state boards lack the resources to do so, and many lack such authority. Apart from the sandbox
stage – where a defined role is recommended for the jurisdiction’s medical board (see Section V)
– boards would become involved mainly when a complaint comes in or one of their licensees is
involved when the registry reports an adverse event or near miss. Even then, state medical boards
would largely undertake what they currently do – oversee licensees and act on complaints. Boards
would need three things they lack today. The first is, for every deployment, awareness of a specific
registered deploying organization that answers for the deployment and its documented clinical
oversight arrangement, and one or more named accountable licensees, licensed in the state
where the patient is located, who answer for their own supervisory conduct under that
arrangement and are subject to the board’s jurisdiction. The second is a national registry record
showing what a tool was listed to do, where it is deployed, and what has been reported about it.
The third, where state law provides for it, is the authority to require that a deployment of the tool
be paused. The registry would serve state medical boards much as the National Practitioner Data


42 The National Aeronautics and Space Administration’s Aviation Safety Reporting System is a voluntary, confidential,

and non-punitive system that collects reports of unsafe occurrences, including near misses, and shares de-identified
safety data with the aviation community. National Aeronautics and Space Administration, Aviation Safety Reporting
System Overview. Accessed November 3, 2026. https://www.nasa.gov/human-systems-integration-division/aviation-
safety-reporting-system-overview. See also Federal Aviation Administration, Report on Aviation Safety Information
Analysis and Sharing (ASIAS) Capability Acceleration (2020) (describing the collaborative government-industry safety
data analysis and sharing initiative that the FAA and the aviation industry launched in 2007).
https://www.faa.gov/sites/faa.gov/files/2021-
11/FAA_Report_on_Aviation_Safety_Information_Analysis_and_Sharing_ASIAS_03312020.pdf


© 2026 Federation of State Medical Boards. All rights reserved.                                         Page 15 of 50
Bank43 and FSMB’s Physician Data Center44 do today, as an authoritative and verifiable central
source of information that boards both contribute to and draw upon. In this sense, the framework
creates something new for a new kind of practice while keeping state medical boards involved
wherever medicine is practiced.

Under this framework, authorization attaches to a specific deployment and clinical function rather
than to a tool in the abstract – in effect, permission to operate the tool for a defined use, distinct
from a professional license.45 The ceiling on autonomy described in Section III sets the outer limit
of what any listing may allow. Whatever model a state adopts, it should give regulators visibility,
authority to pause or rescind, and named accountability. It should also prevent patients from being
left stranded mid-treatment when a tool is paused for whatever reason.

Federal review is the first step in this proposal, not the whole of oversight. The FDA’s current
review of medical devices is concentrated upon the period before market entry, and much of
clinical AI falls outside device regulation altogether, including software that qualifies as non-device
CDS.46 Because the FDA’s guidance on which software falls outside device review is non-binding
and can change,47 the Workgroup agrees that state oversight should not depend upon it. The
framework is designed to work regardless of, but complementary to, federal policy on this matter.
Where federal review applies, the later steps build upon it, and where it does not, they may still
apply. Because federal action may be slow to emerge, state experience with this process could
meaningfully inform the establishment of a future federal floor.

A shared national registry also would enable shared evaluation and monitoring mechanisms that
could reduce burden on individual states while enabling speed to market safe and effective AI
tools. A tool could be evaluated once against a common floor, and any participating state could
rely upon that evaluation and the registry listing (“vet once, deploy in many states”). The
Workgroup favors establishing the shared registry through a stand-alone mechanism such as an
interstate compact that sets a shared standard, because a single registry depends on participating
states holding to common requirements for registration, listing, reporting, and data sharing, and
a compact would bind them to those requirements. A licensure reciprocity model, in which each
state recognizes listings that meet a common floor, could serve as an interim step. Under either
approach, each state would decide whether to take part and would keep its authority over the
practice of medicine. The Workgroup opposes preemption of state authority over the practice of



43 National Practitioner Data Bank. Accessed October 19, 2026. https://www.npdb.hrsa.gov/
44 State medical boards share licensure and disciplinary information with one another by contributing data to FSMB’s

Physician Data Center. Federation of State Medical Boards, PDC Query. Accessed November 3, 2026.
https://www.fsmb.org/pdc/pdc-query
45 Compare Bergman, Wachter, and Emanuel (proposing a licensure-like framework with a defined scope of practice,

time-limited certification, ongoing monitoring, and explicit accountability for developers and deploying institutions),
JAMA. 2026;335(20):1751-1754. https://doi.org/10.1001/jama.2026.5483; AMA, A Governance Framework for
Agentic AI Assuming Clinical Functions (2026) (using “licensure” to mean “authorization for an AI system to operate
in a defined clinical capacity, not licensure to practice medicine”). https://www.ama-assn.org/system/files/governance-
framework-agentic-ai.pdf
46 Federal Food, Drug, and Cosmetic Act § 520(o)(1)(E), 21 U.S.C. § 360j(o)(1)(E) (excluding from the device

definition certain clinical decision support software that, among other criteria, enables a health care professional to
independently review the basis for its recommendations), https://www.law.cornell.edu/uscode/text/21/360j; see FDA,
Clinical Decision Support Software (2026). https://www.fda.gov/regulatory-information/search-fda-guidance-
documents/clinical-decision-support-software
47 FDA guidance documents “do not establish legally enforceable rights or responsibilities” and “do not legally bind

the public or FDA.” 21 C.F.R. § 10.115(d)(1), https://www.ecfr.gov/current/title-21/section-10.115. FDA issued and
then reissued its CDS guidance within the same month in January 2026. FDA, Clinical Decision Support Software
(2026). https://www.fda.gov/regulatory-information/search-fda-guidance-documents/clinical-decision-support-software


© 2026 Federation of State Medical Boards. All rights reserved.                                           Page 16 of 50
medicine,48 while cautioning that access and affordability remain legitimate considerations in
deployment decisions and are never a reason to lower the standard of care.

Two related gaps drew the Workgroup’s particular concern. Some DTC clinical AI tools operate
outside health-system governance and credentialing and may receive limited oversight, while
others are offered or promoted by health systems.49 Comparable autonomous clinical functions
should meet the same core risk-based protections regardless of whether the tool is offered
through a health system or directly to consumers, with oversight arrangements tailored to the
deployment setting, access to a human, and continuity of care. Under the proposed framework,
the tools a DTC clinical AI platform uses to perform clinical functions would follow the same path
as any other tool, and the platform, like any other deploying organization, would name
accountable licensee(s). That path applies to platforms built or offered to perform a clinical
function, not to general-purpose AI tools that people consult on their own (see Section IX). The
Workgroup notes that clinicians are already beginning to receive AI bundled into EHR products –
many hospitals are using predictive models made available from their EHR developer50 – which
makes EHR vendors developers of clinical AI. Such features should be visible, enabled as opt-in,
and accompanied by continuous, relevant performance data. Because state medical boards do
not regulate EHR products, however, the Workgroup’s recommendations ask FSMB to pursue
this effort where possible through engagement with EHR vendors and federal health information
technology authorities.51

Section V. Supervised Deployment, Independent Evaluation, and Monitoring

     Ms. R – Before the First Renewal. What performance demonstrated that the tool could
     renew Ms. R’s prescription safely in her care setting, and who would notice outside of
     Ms. R if a model update changed what it does?

This section covers three steps of the framework described in Section IV – supervised
deployment, independent evaluation, and monitoring after deployment. Each reflects the same

48 A December 2025 executive order directs the preparation of a legislative recommendation for “a uniform Federal

policy framework for AI that preempts State AI laws that conflict with” the order’s policy, and directs the Attorney
General to establish an AI Litigation Task Force to challenge state AI laws inconsistent with that policy. Exec. Order
No. 14365, Ensuring a National Policy Framework for Artificial Intelligence, 90 Fed. Reg. 58499 (Dec. 16, 2025),
https://www.federalregister.gov/documents/2025/12/16/2025-23092/ensuring-a-national-policy-framework-for-
artificial-intelligence
49 Direct-to-consumer use is already widespread: 34% of U.S. adults say they ever use AI chatbots for at least one of

eight health and medical reasons. Kikuchi, Pasquini, and Yam, From Diagnoses to Treatments (Pew Research
Center, 2026). https://www.pewresearch.org/science/2026/08/25/from-diagnoses-to-treatments-why-americans-use-
ai-chatbots-for-health/
50 Of U.S. hospitals that used predictive models in 2023, 79% used models from their electronic health record

developer. Nong P, Adler-Milstein J, Apathy NC, Holmgren AJ, Everson J. Current Use And Evaluation Of Artificial
Intelligence And Predictive Models In US Hospitals. Health Aff (Millwood). 2025;44(1):90-98.
https://doi.org/10.1377/hlthaff.2024.00842
51 Federal certification rules have required certified health IT to enable a limited set of identified users to access plain-

language descriptions of “source attribute” information for predictive decision support interventions supplied by the
developer. 45 C.F.R. § 170.315(b)(11), https://www.ecfr.gov/current/title-45/section-170.315. The Assistant Secretary
for Technology Policy/Office of the National Coordinator for Health Information Technology (ASTP/ONC) proposed
removing these AI “model card” requirements. Health Data, Technology, and Interoperability: ASTP/ONC
Deregulatory Actions To Unleash Prosperity, 90 Fed. Reg. 60970 (proposed Dec. 29, 2025),
https://www.federalregister.gov/documents/2025/12/29/2025-23896/health-data-technology-and-interoperability-
astponc-deregulatory-actions-to-unleash-prosperity. ONC finalized removal of these and the related risk management
requirements, effective December 28, 2026. Health Data, Technology, and Interoperability: ONC Deregulatory
Actions To Unleash Prosperity, 91 Fed. Reg. 67916 (Oct. 28, 2026),
https://www.federalregister.gov/documents/2026/10/28/2026-21943/health-data-technology-and-interoperability-onc-
deregulatory-actions-to-unleash-prosperity


© 2026 Federation of State Medical Boards. All rights reserved.                                                Page 17 of 50
idea – an AI tool should earn its autonomy, just as a physician does, and should continuously
meet safety performance requirements while deployed.

The Workgroup agreed that successfully passing independent examinations/assessments or
benchmarks related to medical knowledge and competency should be necessary but is not
sufficient to establish that an AI tool is safe for clinical use.52 The more meaningful bar may be
akin to the postgraduate “residency” training approach that is customarily completed by licensees
– supervised, graduated deployment in the setting of use, with independent review of failures and
retesting, so that autonomy is earned rather than granted at launch.53 Few published evaluations
of large language models (LLMs) in health care use real patient data; most rely on exam-style
questions, synthetic cases, or curated datasets.54 Strong results under these controlled
environments and settings do not guarantee similar performance in practice, where patients,
documentation, and workflows are messier and more varied. Performance must therefore be
measured in the population, with representative diversity, by acuity, and by workflow where a tool
will be used, including in subgroups. A widely implemented sepsis prediction model, for example,
missed two-thirds of patients with sepsis when it was validated externally.55

Today, the closest thing to residency training for AI is a state regulatory sandbox, and the
Workgroup looked first to Utah’s program, the most developed of the state sandboxes. Utah’s
published expectations call for a tool to be no worse than the care patients would otherwise
receive; pair moderate evidence before launch with a rollout in at least three stages, from clinician
review of each decision to review of a sample, that advances only as the tool meets pre-specified
performance thresholds; and call for monthly reports and notice to the state within 24 hours of
any serious harm. Utah describes these expectations as a default negotiating position from which
individual agreements may depart, not necessarily as generalizable enforceable requirements.56

52 ChatGPT performed at or near the passing threshold for all three steps of the United States Medical Licensing

Examination, and a large language model reached 67.6% accuracy on licensing examination–style questions,
although human evaluation revealed key gaps. Kung TH, Cheatham M, Medenilla A, et al. Performance of ChatGPT
on USMLE: Potential for AI-assisted medical education using large language models. PLOS Digit Health.
2023;2(2):e0000198. https://pmc.ncbi.nlm.nih.gov/articles/PMC9931230/; Singhal K, Azizi S, Tu T, et al. Large
language models encode clinical knowledge. Nature. 2023;620(7972):172-180. https://doi.org/10.1038/s41586-023-
06291-2
53 Utah’s sandbox guidance notes that physicians “enter the workforce as residents” and “gradually gain more

autonomy,” and describes a supervised, gradual sandbox rollout that “mirrors this training path.” Schwarze and Boyd,
Evidentiary Expectations for Healthcare AI Sandbox, p. 5. https://commerce.utah.gov/wp-
content/uploads/2026/08/Evidentiary-Expectations-for-Healthcare-AI-Sandbox.pdf. See also Patel B, Blumenthal D. A
Novel Approach to Overseeing the Clinical Application of Generative AI. JAMA Health Forum. 2026;7(3):e256947.
https://doi.org/10.1001/jamahealthforum.2025.6947; FDA, Considerations for the Regulation of Generative AI-
Enabled Medical Devices (2026), sec. V. https://www.fda.gov/medical-devices/digital-health-center-
excellence/considerations-regulation-generative-ai-enabled-medical-devices-discussion-paper-and-request;
American Medical Association. A governance framework for agentic AI assuming clinical functions. October 13, 2026.
https://www.ama-assn.org/practice-management/digital-health/governance-framework-agentic-ai-assuming-clinical-
functions (“clinical authority should be earned through evidence and maintained through demonstrated
performance”).
54 Of 519 studies published from January 1, 2022, to February 19, 2024, only 5% used real patient care data to

evaluate large language models; the most common task evaluated was medical knowledge, such as answering
medical licensing examination questions (44.5%). Bedi S, Liu Y, Orr-Ewing L, et al. Testing and Evaluation of Health
Care Applications of Large Language Models: A Systematic Review. JAMA. 2025;333(4):319-328.
https://pmc.ncbi.nlm.nih.gov/articles/PMC11480901/
55 Wong A, Otles E, Donnelly JP, et al. External Validation of a Widely Implemented Proprietary Sepsis Prediction

Model in Hospitalized Patients. JAMA Intern Med. 2021;181(8):1065-1070.
https://doi.org/10.1001/jamainternmed.2021.2626.
56 Schwarze and Boyd, Evidentiary Expectations for Healthcare AI Sandbox (2026). https://commerce.utah.gov/wp-

content/uploads/2026/08/Evidentiary-Expectations-for-Healthcare-AI-Sandbox.pdf. See secs. 2.1, 2.2, 6.1, and 6.3.
The document describes these expectations as the office’s “default negotiation posture,” notes that individual


© 2026 Federation of State Medical Boards. All rights reserved.                                         Page 18 of 50
In designing the framework for supervised deployment, the Workgroup suggests building upon
Utah’s approach with published minimum standards. Because a sandbox is where an AI tool may
earn its autonomy, its standards determine whether that autonomy is deserved. The Workgroup
recommends the standards below, each listed with the reason and rationale for it (the full text
appears in Section VIII, and the same standards should apply if a structured evaluation program
later replaces sandboxes):

     1. Safety standard. Care involving the AI tool should meet or exceed the applicable
        standard of care for a licensed clinician performing the same clinical function or functions
        in the setting of use, including for uncommon cases and relevant demographics. Relief
        from a rule should not mean more risk for the patients in a pilot.
     2. Entry criteria. Applicants should show that they can build and supervise the tool
        responsibly, meet their obligations for the length of the pilot, and detect and limit risk.
        Screening at entry keeps patients out of pilots that are likely to fail or to end without a plan
        for their care.
     3. Earned autonomy. A pilot should move in stages, from clinician review before the tool
        acts to the review of a sample, and it should advance only when pre-specified performance
        thresholds are met. This is the residency model – supervision loosens over time as a tool
        proves itself and increases again when problems appear. For example, a pilot of Ms. R’s
        AI renewal tool might begin with a clinician independently reviewing proposed renewals
        before they take effect, then move to review of a representative sample after the specified
        thresholds are met; a safety concern could warrant closer review again.
     4. Independent verification. Qualified evaluators who are independent of the participant
        should validate the results the participant reports. Results reported only by the company
        that profits from a tool are not enough to justify autonomy or a registry listing.
     5. Monitoring, records, and reporting. Participants should report regularly, give prompt
        notice of serious harm, report other adverse events and near misses, and keep auditable
        records. These are the records a board or evaluator would need to understand what went
        wrong when there is a complaint (see Section VI).
     6. Patient protections. Patients should be informed that AI is involved in their care and that
        the tool is operating under temporary state authorization, should be able to decline, and
        should keep their usual legal remedies. Disclosure matters as much in a pilot as anywhere
        else (see Section II), and AI pilot projects should not target patients simply because they
        have fewer health care alternatives (see Section III).
     7. Board role. The state medical board should be notified of any pilot that performs a clinical
        function, take part in its review before launch, receive incident reports, and be able to
        pause a pilot or require that it be paused. A pilot should not launch, expand to a new
        clinical function or patient population, or graduate into ongoing clinical use without the
        board’s written approval, regardless of whichever agency administers the sandbox. As
        mentioned earlier, a pilot that performs a clinical function is engaging in the practice of
        medicine (see Section III).
     8. Exit and continuity. Each pilot should have a set term, clear competency-based
        graduation criteria for transitioning smoothly into ongoing listed clinical use, and a defined
        end point for wind-down when it is completed. Any wind-down should give patients
        adequate notice and transfer to accessible, comparable care with access to their medical
        records. A planned exit from the sandbox reduces the risk of patient abandonment when
        a pilot ends and supports a tool moving toward evaluation and listing rather than holding
        in a pilot phase indefinitely.

agreements “may therefore deviate from these expectations,” and states that it “should not be interpreted as
establishing legally enforceable requirements.”


© 2026 Federation of State Medical Boards. All rights reserved.                                          Page 19 of 50
     9. No endorsement. Taking part in a sandbox in and of itself must not be construed as
        validation or endorsement of a specific AI tool, and applicants remain subject to every law
        their agreement does not expressly modify. Completing a sandbox is one step toward
        listing in the registry, not a substitute for independent evaluation.
Independent evaluation begins during supervised deployment and is completed before the tool is
listed in the registry. Given their limited resources, most state medical boards cannot and should
not have to build their own evaluation groups or independent entities to oversee designated
evaluators. Boards already rely on trusted third parties, such as medical licensing examinations;
specialty certification examinations; hospital credentialing and privileging; accredited
undergraduate, graduate, and continuing medical education; and monitoring programs, and
should do the same for AI.57 State boards should be able to rely on independent evaluators.58
Qualified evaluators should work from a common set of consensus-based standards, meet
published minimum qualifications, and be free of conflicts of interest with the tools they evaluate.
The Workgroup expressed a strong desire for state medical boards to remain engaged in, and
able to interpret, the performance results of AI tools, as is currently the case with evaluations and
assessments of licensees. A consistent process with a shared set of consensus-based standards
would spare developers from certifying separately in every state. Product developers that profit
from AI tools and hold the information necessary to test them should bear the costs of independent
evaluation, and that cost should not shift to state medical boards, licensees, or patients.

The Workgroup recognizes that an independent evaluation, like federal review of an AI tool,
captures performance at a single point in time. A tool’s performance can change after deployment
even when the underlying model does not. Shifts in patient populations, EHR updates, workflow
logic, and new medications can all cause drift,59 and a tool whose recommendations are acted
upon continually can appear to perform worse by its own metrics.60 Many health systems,
however, may not be equipped to monitor the tools they deploy. 61 The Workgroup supports

57 For example, the United States Medical Licensing Examination, https://www.usmle.org/; continuing medical

education accredited by the Accreditation Council for Continuing Medical Education, https://accme.org/; and state
physician health programs, see Federation of State Physician Health Programs, https://www.fsphp.org/; specialty
certification by the member boards of the American Board of Medical Specialties, https://www.abms.org/, and the
American Osteopathic Association, https://certification.osteopathic.org/; hospital credentialing and privileging, see 42
C.F.R. § 482.22 (Medicare condition of participation for hospital medical staff), https://www.ecfr.gov/current/title-
42/section-482.22; and accredited graduate medical education, see Accreditation Council for Graduate Medical
Education, https://www.acgme.org/
58 FDA asks whether “qualified, independent third parties” might help by, for example, providing “sequestered

evaluation datasets.” FDA, Considerations for the Regulation of Generative AI-Enabled Medical Devices (2026), sec.
V. https://www.fda.gov/medical-devices/digital-health-center-excellence/considerations-regulation-generative-ai-
enabled-medical-devices-discussion-paper-and-request. Utah has signed agreements with six independent third-
party evaluators to validate developers’ technical attestations, audit the accuracy of AI decision reporting, and provide
independent clinical evaluations. Utah Department of Commerce, news release, October 5, 2026.
https://commerce.utah.gov/2026/10/05/utah-enhances-pro-human-ai-initiative-with-new-healthcare-pillar-adds-new-
pilots-to-its-regulatory-sandbox-and-partners-with-third-party-evaluators
59 Finlayson SG, Subbaswamy A, Singh K, et al. The Clinician and Dataset Shift in Artificial Intelligence. N Engl J

Med. 2021;385(3):283-286. https://doi.org/10.1056/NEJMc2104626. Utah’s sandbox guidance likewise notes that
pre-deployment evidence “can become stale and lose its value quickly due to fast population drift, behavioral drift
(among clinicians and patients), model drift, and technology updates.” Schwarze and Boyd, Evidentiary Expectations
for Healthcare AI Sandbox, p. 4. https://commerce.utah.gov/wp-content/uploads/2026/08/Evidentiary-Expectations-
for-Healthcare-AI-Sandbox.pdf
60 Lenert MC, Matheny ME, Walsh CG. Prognostic models will be victims of their own success, unless…. J Am Med

Inform Assoc. 2019;26(12):1645-1650. https://doi.org/10.1093/jamia/ocz145 (“The more effective a model and
intervention(s) are at improving outcomes, the faster a model will appear to degrade.”)
61 In 2023, 65% of U.S. hospitals used predictive models, and 79% of those used models from their electronic health

record developer; 61% of hospitals that used models evaluated them for accuracy using their own data, and only 44%
reported local evaluation for bias. Nong et al., Health Aff (Millwood). 2025;44(1):90-98.
https://doi.org/10.1377/hlthaff.2024.00842


© 2026 Federation of State Medical Boards. All rights reserved.                                             Page 20 of 50
continuous monitoring against defined triggers (e.g., a model or system change, measurable drift,
a serious adverse event, or expansion to a new function or population) with passive, ongoing
performance assessments as a backstop and revalidation scaled to the significance of the
change. Under the framework, monitoring results, adverse outcomes, adverse events, and near
misses would also be reported to the registry, so that quality assurance does not depend on
someone filing a complaint. The Workgroup agreed that monitoring costs and responsibilities
should primarily fall on developers and deployers, not on clinicians or patients, and that contract
clauses that require health systems to hold vendors harmless for harms caused by their tools,
common in EHR contracts, should not carry over to AI.62 The Workgroup supports public reporting
of monitoring results and notes that candid reporting may require legal protections, such as the
confidentiality federal law gives a patient safety work product.63

An AI tool may run on a hosted model, meaning a model that another company serves over a
network. Changes to a hosted model can be grouped into three events, and the product developer
manages each one separately. The first is the release of a new version. A product developer can
generally pin its tool to a version, meaning the tool stays on that version when a newer one
appears, and the move is then the product developer’s own change, made after revalidation. The
second is the retirement of a version, which sets the last date for that move. The third is a change
to the systems that serve a pinned version, which can alter outputs unintentionally, so the product
developer should re-run a fixed set of test cases through the live tool on a schedule and after any
known change. The product developer’s change control plan, written in advance, should cover
the move to a new version, a retirement date that arrives before any version passes revalidation,
and an outage. The product developer would obtain from the model developer the documentation
that the product developer cannot produce for itself.

Section VI. Accountability, Registration, and Complaints

     Ms. R – Harm and the Complaint. Ms. R is hospitalized after a drug interaction, and
     her family files a complaint naming a medical director who never spoke to her. Who can
     investigate, and who is accountable for the decisions that shaped her care?

In the Workgroup’s deliberations, a perceived regulatory gap related to accountability was
identified: the state medical board may investigate a medical director or other accountable
licensee, but the decisions that shape care are often made by the developer, the platform, and
the health system that either deployed or required the use of the AI tool. Boards may discipline
licensees and ask a court to stop the AI tool from the unlicensed practice of medicine (injunctive
relief),64 but they generally cannot reach developers, platform operators, or out-of-state entities
directly.65 The Workgroup does not believe this gap should be accepted as permanent, given the

62 See Koppel R, Kreda D. Health Care Information Technology Vendors’ “Hold Harmless” Clause: Implications for

Patients and Clinicians. JAMA. 2009;301(12):1276-1278. https://doi.org/10.1001/jama.2009.398
63 Under the federal Patient Safety and Quality Improvement Act, patient safety work product is privileged and

confidential. 42 U.S.C. § 299b-22, https://www.law.cornell.edu/uscode/text/42/299b-22; see Agency for Healthcare
Research and Quality, Patient Safety Organization Program, https://pso.ahrq.gov/
64 Some states are extending this reach. In California, the appropriate health care professional licensing board may

pursue an injunction or restraining order against AI that implies licensure, and the prohibition is enforceable against
those who develop or deploy the system. Cal. Bus. & Prof. Code § 4999.9(a)(2), (b),
https://leginfo.legislature.ca.gov/faces/billTextClient.xhtml?bill_id=202520260AB489. Pennsylvania is seeking a
preliminary injunction against a chatbot company under its Medical Practice Act.
https://www.pa.gov/governor/newsroom/2026-press-releases/shapiro-administration-sues-character-ai-over-fake-
medical-claim
65 FSMB, Navigating the Responsible and Ethical Incorporation of Artificial Intelligence into Clinical Practice (2024), p.

5 (“State medical boards do not regulate tools or technologies, only the licensed physicians that use those tools.”).
https://www.fsmb.org/siteassets/advocacy/policies/incorporation-of-ai-into-practice.pdf


© 2026 Federation of State Medical Boards. All rights reserved.                                              Page 21 of 50
tools already at boards’ disposal to reach non-licensees. Every state and territory’s authorizing
Medical Practice Act prohibits the unlicensed practice of medicine, most prohibit a licensee from
aiding or abetting such practice, and many boards are able to authorize cease-and-desist orders
and administrative penalties against unlicensed persons. Further, as in the telehealth context,
some boards require out-of-state licensees to register with the board and designate an
accountable agent. What boards lack is specific authority to apply those tools directly to
organizations that deploy autonomous clinical AI. The legislative elements recommended in
Section VIII offer a path to such authority.

The Workgroup agreed that accountability must be shared rather than placed solely upon the
licensee in all cases. Shared accountability is only meaningful, however, if each party that shapes
an autonomous clinical function performed by an AI can be held to a defined obligation, with a
defined consequence, by a body with authority to impose it. The Workgroup recommends that the
role-based duties described below be treated as conditions of lawful deployment of any
autonomous clinical AI tool. This means that an autonomous clinical function performed without
fulfillment of these duties should be considered the unlicensed practice of medicine by the
developing and deploying organizations.

Responsibility should be tied to control such that the party that controls a decision about a tool’s
design, deployment, or supervision is responsible for that decision. This means that a licensee
who supervises the clinical function performed by a tool is responsible for their supervisory
conduct within the reasonable limits of their knowledge, capabilities to prevent harm, and
authority.66 Similarly, a deploying organization is responsible for its decision to deploy a tool, the
manner and conditions of deployment, and the supervision it enables to ensure it practices at or
above (but never below) the standard of care. A developer is accountable not only for a tool’s
performance within its entry criteria and conditions of earned autonomy, but also for the accuracy
of its claims about the tool, the disclosure of known limitations and risks to deploying
organizations, and prompt correction and notification when it learns of defects or of performance
falling outside those conditions. None of these responsibilities should be delegated to another
party, although oversight tasks may be shared within an oversight team as described below.

Every autonomous clinical function needs an identified, reachable accountable licensee or
licensees who can provide clinical support and answer for that function. In an autonomous
deployment, collaboration means a documented clinical oversight arrangement; it does not, by
itself, require a licensee to participate in or review each encounter. The accountable licensee(s)
will often be a physician but may be another licensee whose license and scope of practice cover
the function. A deploying organization should designate the accountable licensee, tell patients
who that licensee is and how to reach them, and give the licensee instructions on what competent
supervision requires. A licensee who accepts the role takes on supervisory duties that the board
can assess against the standard of care. The accountable licensee answers for their own
supervisory conduct, not for every act of a tool they had no reasonable means to review or control
(see Appendix A).



66 See American Medical Association, Augmented Intelligence Development, Deployment, and Use in Health Care

(Nov. 2024), § 5 (Physician Liability for Use of Augmented Intelligence-Enabled Technologies) (liability and incentives
“should be aligned so that the individual(s) or entity(ies) best positioned to know the AI system risks and best
positioned to avert or mitigate harm do so”; physicians who “do not know or have reason to know that there are
concerns about the quality and safety of an AI-enabled technology” should not be held liable for its performance;
developers of autonomous clinical AI “are in the best position to manage issues of liability arising directly from system
failure or misdiagnosis”), https://www.ama-assn.org/system/files/ama-ai-principles.pdf; AMA Policy H-480.939,
Augmented Intelligence in Health Care.


© 2026 Federation of State Medical Boards. All rights reserved.                                             Page 22 of 50
The laboratory director model that exists under regulatory standards of the Clinical Laboratory
Improvement Amendments (CLIA) Act of 1988, which contains defined qualifications,
responsibilities, and audits, was offered as a stronger template than the nominal medical director
arrangements described in some medical spa and telehealth settings.67 Further, the CLIA model
imposes limits on the number of laboratories that can be supervised by a single individual.
Supervisory responsibilities for autonomous clinical AI tools should be similarly bounded to ensure
feasibility. Each deployment should therefore have a documented clinical oversight arrangement
appropriate to its risks, scale, and setting. This is oversight with a human on the loop rather than
in the loop: the accountable licensee(s) do not approve each action before the tool takes it but
supervise how the tool performs and have the authority to correct, escalate, pause, or stop it (see
Appendix A). An accountable licensee may oversee more than one deployment when supported
by an adequate team, information, and authority, and the deploying organization remains
responsible for maintaining effective oversight and responding to identified concerns. Oversight
of a deployment is distinct from directing each individual patient’s care; duties arising from a
clinical relationship remain subject to applicable law. The oversight arrangement should define
the scope of each licensee’s responsibility, team coverage and handoffs, and provide the time,
information, training, resources, and authority needed to identify and address safety concerns. It
should not depend on a single clinician personally reviewing every action across a large
deployment.

The supervisory standard should be proportionate to the deployment’s clinical scope, risk, scale,
and setting. An oversight arrangement should specify who reviews performance and safety
information, how identified exceptions and appropriately selected cases are assessed, how team
members hand off responsibility, and who can act or escalate when concerns arise. These
activities may be shared within the oversight team without eliminating the responsibilities of the
accountable licensee or the deploying organization. The standard should be revisited as
technology, evidence, and deployment experience evolve. It does not displace duties owed by a
clinician providing individual patient care, or encounter-specific review required by law or
appropriate to a particular pilot, clinical circumstance, or stage of deployment.

For example, the licensees overseeing Ms. R’s platform might review aggregate renewal and
safety reports, examine flagged cases and a risk-based sample, and work with the deploying
organization to address concerning patterns. They would not need to review every encounter
merely because they supervise the deployment.

Accountability depends upon accurate records, and supervising clinicians should be empowered
with the information and resources that allow them to effectively carry out their supervisory duties.
Inputs, outputs, model and version, timestamps, and actions taken by AI agents, as well as
whether a clinician reviewed such elements, should be retained and independently examinable,
consistent with both established data-integrity practice68 and the 2024 policy’s call for AI tools to



67 Clinical Laboratory Improvement Amendments of 1988, 42 U.S.C. § 263a,

https://www.law.cornell.edu/uscode/text/42/263a; 42 C.F.R. part 493, subpart M (personnel, including laboratory
director qualifications and responsibilities), https://www.ecfr.gov/current/title-42/part-493/subpart-M
68 FDA expects data to be “attributable, legible, contemporaneously recorded, original or a true copy, and accurate

(ALCOA).” U.S. Food and Drug Administration. Data Integrity and Compliance With Drug CGMP: Questions and
Answers; Guidance for Industry. December 2018. https://www.fda.gov/regulatory-information/search-fda-guidance-
documents/data-integrity-and-compliance-drug-cgmp-questions-and-answers. Utah’s sandbox guidance calls for
“traceability policies and retention of chat logs and reasoning traces to facilitate appropriate harm attribution.”
Schwarze and Boyd, Evidentiary Expectations for Healthcare AI Sandbox, p. 19. https://commerce.utah.gov/wp-
content/uploads/2026/08/Evidentiary-Expectations-for-Healthcare-AI-Sandbox.pdf


© 2026 Federation of State Medical Boards. All rights reserved.                                          Page 23 of 50
be “designed in a manner which would provide state medical boards the ability to audit and
understand them.”69

The Workgroup supports a published complaint pathway for care involving an autonomous clinical
function, registration of organizations that deploy autonomous clinical AI, and a duty to report
adverse events and near misses, with serious events reported promptly.70 Each state or territory
may choose the agency that holds registration and receives reports – a health or consumer
protection agency may be a more natural home – provided the state medical board receives the
information and resources it needs. For participating states, the shared registry described in
Section IV could hold this information, so that a deploying organization registers once, and each
participating state, and its board, can view the record. The enforcement authority a registering
agency should hold, what should be reported to the board and for what purpose, and what a board
can do with information about an organization it does not license should be included among the
legislative elements recommended in Section VIII, informed by feedback from boards. The
Workgroup favors sharing adverse-event information across states so that developers may learn
from harms they cannot otherwise observe. Reporting should not be limited to serious harm. “Near
misses” and less serious adverse outcomes often reveal a problem before they injure a patient,
and capturing them is how tools, and the systems around them, improve.

When a complaint, report of an adverse event, adverse outcome, or near miss, or pattern in
registry data points to a problem with a specific AI tool, that tool’s listing and performance for the
affected function should be paused while the issue is investigated and corrected. A pause may
be a full stop or, where clinician review can contain the risk, a step-down in which a clinician
reviews every action before it takes effect, so that care continues. An independent evaluator
would then verify the fix through targeted retesting before the listing returns to active status. The
pause would allow concerns to be addressed early while preserving patients’ access to care. Any
pause should carry the continuity requirement described in Section IV, so that patients are not left
stranded and can reach a clinician. Re-evaluation should be targeted to the problem rather than
require a repeat of the full process, and an AI tool would return to federal review only if federal
rules require it. Clinical deployment guidelines should define the thresholds that prompt a pause,
such as what number and kind of near misses, and who applies the guidelines. Those criteria and
the applicable process, including notice and an opportunity to respond consistent with the law,
should be clear to the parties in advance, while allowing timely action when necessary to protect
patients.

In Ms. R’s case, a safety concern with the renewal function could be handled in one of two ways:
if the function is stepped down, a clinician reviews each renewal before it reaches her pharmacy,
and her care continues without interruption; if it is paused outright, the continuity plan should
explain how she will obtain needed medication review and follow-up and retain access to her
records while the issue is being addressed.

Section VII. Clinicians, Supervision, and Board Capacity

     Ms. R – The Oversight Team. The medical director named for Ms. R’s AI platform says
     no one trained them or the clinicians who share the work about how to supervise a tool


69 FSMB, Navigating the Responsible and Ethical Incorporation of Artificial Intelligence into Clinical Practice (2024), p.

9 (principle 3, Responsible Use and Accountability). https://www.fsmb.org/siteassets/advocacy/policies/incorporation-
of-ai-into-practice.pdf
70 Compare 21 C.F.R. part 803 (requiring device manufacturers, importers, and user facilities to report certain device-

related deaths, serious injuries, and malfunctions), https://www.ecfr.gov/current/title-21/part-803


© 2026 Federation of State Medical Boards. All rights reserved.                                              Page 24 of 50
     like this. What training, information, and support would the oversight arrangement need
     for supervision to be meaningful?

The proposed framework depends upon clinician supervision of AI and notification of adverse
outcomes, adverse events, and near misses, and boards that understand where and under what
circumstances AI tools are deployed in their jurisdiction. As AI becomes embedded in medical
education, training, and practice, clinicians may risk losing the skills they once had (“de-skilling”),
fail to acquire essential skills in the first place (“never-skilling”), or reinforce incorrect behavior due
to AI errors or bias (“mis-skilling”).71 The Workgroup favored gating learners’ reliance on AI until
they demonstrate core skills, learn how tools fail, understand how to serve as a meaningful human
in or on the loop, and have awareness of whose commercial incentives may sit behind a tool’s
recommendations.

For practicing clinicians, state medical boards should promote AI competence through continuing
medical education (CME) and credentialing rather than, for now, making education about AI a
condition of medical licensure or renewal. A licensee who serves as the accountable licensee for
an autonomous clinical AI tool should attest to specific supervisory capabilities, and FSMB should
develop clinical deployment guidelines that define competent supervision, starting from the
working definition found in Appendix A. Deploying organizations should give supervising clinicians
what supervision requires – documented limitations, monitoring of results, and protected time.
The Workgroup discussed and agreed that state medical boards would benefit from heightened
baseline AI literacy for all of their members and staff so that they are not caught unprepared when
tools launch in their states.

In Ms. R’s case, training for the licensees who oversee her platform could, for example, cover
when missing medication or contraindication information should trigger escalation to a clinician,
how to investigate a pattern in safety reports, and how responsibility is handed off within the
oversight team.

Section VIII. Concluding Principles and Recommendations

     Ms. R – Patient Protections. What safeguards should Ms. R be able to expect, and to
     whom could she turn if something goes wrong?

The following principles and recommendations are offered by the Workgroup to state medical
boards and relevant stakeholders.

     1. Practice and Authority:
           • Autonomous clinical functions, including autonomous diagnosis and the selection,
               initiation, or renewal of treatment, are the practice of medicine, whether performed
               by a person or an AI tool. State and territorial medical boards, under their
               respective Medical Practice Acts, remain the primary regulators of that practice.
               The same protections of medical licensure (namely demonstrated competence,
               clear accountability across developers, deploying organizations, and licensees,



71 See Abdulnour R-EE, Gin B, Boscardin CK. Educational Strategies for Clinical Supervision of Artificial Intelligence

Use. N Engl J Med. 2025;393(8):786-797. https://doi.org/10.1056/NEJMra2503232. In one multicenter study, the
adenoma detection rate in standard colonoscopy fell from 28.4% to 22.4% after endoscopists began using AI. Budzyń
K, Romańczyk M, Kitala D, et al. Endoscopist deskilling risk after exposure to artificial intelligence in colonoscopy: a
multicentre, observational study. Lancet Gastroenterol Hepatol. 2025;10(10):896-903. https://doi.org/10.1016/S2468-
1253(25)00133-5


© 2026 Federation of State Medical Boards. All rights reserved.                                            Page 25 of 50
                    and a place for patients to turn when something goes wrong) should apply
                    wherever that practice occurs.
               •    State medical boards should examine how their statutes define the practice of
                    medicine, as the 2024 policy also recommended,72 and identify plainly where their
                    authority over AI-performed functions stops, including over developers, deploying
                    organizations, platforms, and out-of-state entities, and address these limitations
                    through the legislative process, rulemaking, or other adjustments to their Medical
                    Practice Acts and statutes, as appropriate.
               •    Board authority varies by state, and many of these recommendations assume
                    authority that some boards do not have, such as the authority to seek an injunction
                    against an unlicensed entity or to receive registry-based reports about AI tools and
                    organizations they do not license. This includes authority to treat an autonomous
                    clinical function performed without the role-based duties described in Section VI
                    as the unlicensed practice of medicine by the developing and deploying
                    organizations. Where authority stops, boards should work with legislators and
                    other state agencies to obtain that authority or to assign it to another agency.
               •    Key terms used in these recommendations, including model developer, product
                    developer, deployer(s), deploying organization, AI tool, agent, autonomous clinical
                    function, prospective review, independent clinical judgment, human in the loop,
                    human on the loop, pilot, and accountable licensee(s), are defined in the glossary
                    in Appendix A. The Workgroup recommends that FSMB regularly review the
                    glossary and raise awareness of updates as the terminology and technology
                    evolve, so that boards, legislators, and other regulators use these terms
                    consistently.
     2. Disclosure and Consent:
           • Before first clinical use, the entity that controls the patient interface should give
               patients plain-language disclosure, at a defined elementary reading level that is
               specific to the use case, of what the AI does, its likely benefits, risks, and
               limitations, the alternatives available, whether a licensed clinician reviews it before
               it takes effect, who is accountable, how to reach a human, and how to decline such
               use. Accepting terms of service in and of itself does not satisfy this duty. The aim
               is actionable understanding, modeled on informed consent (see Appendix A).
           • Disclosure and informed consent should scale with autonomy and risk and should
               be updated when a tool’s clinical role changes materially.
           • Patients should be able to ask for a human alternative and, if none is available, be
               told plainly of such a fact before receiving care so that they may have an
               opportunity to decline.
           • A health system or clinic that offers or promotes an AI platform to its patients is a
               deploying organization for that use and shares the duty to disclose and obtain
               informed consent.
           • Marketing of AI tools that implies clinician review when none occurs, or that uses
               an AI-generated likeness, voice, or credential to present a clinician who is not
               involved, is misrepresentation and should be considered the unlicensed practice
               of medicine. Claims that a tool equals or exceeds a licensed physician should be

72 FSMB, Navigating the Responsible and Ethical Incorporation of Artificial Intelligence into Clinical Practice (2024), p.

10 (principle 6, Oversight and Regulation). https://www.fsmb.org/siteassets/advocacy/policies/incorporation-of-ai-into-
practice.pdf


© 2026 Federation of State Medical Boards. All rights reserved.                                              Page 26 of 50
                    supported by independent evidence. Boards may act under existing authority
                    where a licensee is involved, may seek cease-and-desist orders or injunctive relief
                    against unlicensed entities where state law allows, and should refer other cases to
                    consumer protection or law enforcement authorities, as may be warranted.
     3. Evidence Before Autonomy:
           • Before performing a clinical function autonomously, an AI tool should demonstrate
              competence through developer-independent testing and supervised, graduated
              deployment, with physician-led review of failures and retesting. Autonomy should
              be earned, not granted at launch.
           • Evaluation should measure performance in the setting of use – population, acuity,
              and workflow, including relevant demographics and subgroups – and combine
              external and local validation rather than rely on benchmarks and vignettes alone.
              Evaluation should also assess the competencies needed for the intended clinical
              use and how related tasks interact across the patient’s care, rather than treating
              each task in isolation. Defined function-specific limits remain important to the
              scope of use.
           • Independent testing should be run on the tool as configured, using sequestered
              test cases (held by the evaluator, with limits on reuse), because builders can tune
              a tool to known cases and a model’s training data may include published ones. For
              generative tools, that testing should cover whole conversations and tasks, each
              run several times because outputs vary between runs, and should include cases
              built to mislead the tool or draw it beyond its stated function (adversarial testing),
              such as instructions hidden in content the tool reads (prompt injection). Test results
              and verified results from supervised deployment should be reported separately,
              with case-level denominators and confidence intervals. Acceptance criteria should
              be set in advance, may weigh the number of patients the tool will reach, and should
              include a separate criterion for errors that could cause serious harm. Because a
              language model can recognize a test and behave differently, monitoring should
              compare the tool’s behavior in use with its behavior in testing.
           • At a minimum, an autonomous clinical AI tool should perform at or above the
              applicable standard of care for a licensed clinician performing the same clinical
              function, assessed in the setting of use.73
           • Before an AI tool acts, the care process should have sufficient context, including
              history, medication and contraindication review, and any needed examination or
              testing. Missing information or warning signs that bear on the decision should route
              the patient to a licensee for independent clinical judgment. At a minimum, the
              information gathered should meet what the standard of care would require of a
              licensed clinician making the same decision.
           • Where practicable, product developers and deploying organizations should
              enforce a listed function’s limits through permissions set in software outside the
              model, so that, for example, a renewal tool cannot transmit an order whose drug
              and dose match no active clinician-ordered medication on record.
           • State medical boards should not be expected to build their own evaluation or
              assessment capacity. They should be able to rely upon, and interpret, results from
              qualified and trusted independent evaluators working from a common set of
73 Utah’s sandbox guidance requires evidence of “non-inferiority of the provided quality of care.” Schwarze and Boyd,

Evidentiary Expectations for Healthcare AI Sandbox, p. 3. https://commerce.utah.gov/wp-
content/uploads/2026/08/Evidentiary-Expectations-for-Healthcare-AI-Sandbox.pdf


© 2026 Federation of State Medical Boards. All rights reserved.                                          Page 27 of 50
                    consensus-based standards. Whichever agency participating states designate to
                    authorize these tools, which may be the medical board, would use those results
                    much as they use licensing examination results to decide whether a tool may
                    perform a function before it is deployed. Evaluators should meet published
                    minimum qualifications and conflict-of-interest standards, including independence
                    from the model developers, product developers, and deploying organizations
                    behind the tools they evaluate. Product developers should bear the costs of such
                    independent evaluation. FSMB should explore creation of a shared pool of
                    independent experts, screened for conflicts of interest, whom boards could consult
                    when investigating complaints, particularly where a board lacks in-house technical
                    expertise.
     4. Continuous Monitoring and Revalidation:
           • Product developers and deploying organizations should share responsibility for
               monitoring AI outputs and outcomes as close to real time as practicable, against
               defined triggers – a change to the model or system, measurable drift, a serious
               adverse event, or expansion to a new clinical function or population. Periodic
               review should serve as a backstop.
           • A change that alters the clinical functions that a tool performs, or the basis upon
               which it performs them, including changes to the underlying model, training data,
               or setting of use, should require revalidation by an independent evaluator before
               autonomous use continues. A product developer’s move to a new model version
               is such a change. The degree of revalidation should be proportionate to the
               change.
           • Product developers should notify deploying organizations of updates in clinical
               terms (i.e., whether the tool now does more, less, or the same, for which patients,
               and how revalidation results compare with the prior version’s, including where
               performance fell), not only through release notes, and deploying organizations
               should retain evidence of monitoring.
           • Monitoring costs and responsibilities should primarily fall upon developers and
               deploying organizations, and not upon clinicians or patients. Contract terms that
               hold vendors harmless for AI errors are inconsistent with this principle.
           • Aggregate monitoring results should be reported publicly where feasible, with
               protections that encourage candid reporting, such as the confidentiality federal law
               gives patient safety work product.
     5. A Ceiling on Autonomy Set by Risk:
           • The autonomy an AI tool may exercise should depend on its clinical function, its
                independence and how directly its output reaches the patient, the severity and
                reversibility of potential harm, and the likelihood of benefit.
           • Initiating a treatment the patient is not already receiving should require the
                prospective, independent clinical judgment of a licensee unless that review is lifted
                for a specific tool and function as described below. Renewal of an established,
                stable treatment may warrant lighter review under defined conditions.
           • Certain high-risk functions, beginning with initiation of a controlled substance,
                should remain closed to autonomous action for now, consistent with federal law74

74 A controlled substance prescription must be issued for a legitimate medical purpose by an individual practitioner

acting in the usual course of professional practice who is authorized by the state and registered with the Drug
Enforcement Administration. See 21 U.S.C. § 829, https://www.law.cornell.edu/uscode/text/21/829; 21 C.F.R. §


© 2026 Federation of State Medical Boards. All rights reserved.                                           Page 28 of 50
                    and subject to revision as evidence accumulates. Clinical deployment guidelines
                    should define the risk categories rather than rely on a single example.
               •    As a starting point for those clinical deployment guidelines, the Workgroup offers
                    the following draft risk tiers.75 A function moves to a higher tier when potential harm
                    is greater, when the decision is time-sensitive and more difficult to reverse, when
                    the patient is more vulnerable, for example because of multiple conditions or
                    medications, when no clinician is readily reachable, or when evidence in the
                    relevant population is thin.
                        o Lower risk. Administrative and informational functions that do not direct
                             care for a specific patient, such as scheduling, drafting documentation that
                             a clinician reviews and signs, or general health information. Organizational
                             governance and periodic review are sufficient.
                         o    Moderate risk. Functions that shape a specific patient’s care but whose
                              errors are likely to be caught and are readily reversible, such as directing a
                              patient to a level of care with a clear path to a human, or renewing an
                              established, stable, non-controlled medication within defined limits.
                              Autonomy may be earned in stages, moving from prospective review to
                              timely licensee review after each act and then to sample audits, with
                              defined triggers for escalation.
                         o    Higher risk. Diagnosing a new condition, initiating or changing a treatment,
                              interpreting a test that drives treatment, and any function involving a critical
                              or time-sensitive condition, including suicide risk or a behavioral health
                              crisis. The prospective, independent clinical judgment of a licensee is
                              required before the output takes effect unless that review is lifted for a
                              specific tool and function as described below.
                         o    Closed for now. Initiating a controlled substance, and any other function
                              that federal or state law reserves to an individual practitioner, remains
                              closed to autonomous action.
               •    Clinical deployment guidelines should state in advance, for the moderate and
                    higher risk tiers, what evidence would reduce or lift prospective review and who
                    decides. In those tiers, review should be able to lift, in stages, for a specific tool
                    and function once evidence that regulators and clinicians accept shows that the
                    tool performs the function safely without that review, and monitoring continues with
                    defined triggers that restore review. When review is lifted, the accountable
                    licensee(s) remain on the loop, and a patient’s treating clinician continues to direct

1306.03, https://www.ecfr.gov/current/title-21/section-1306.03; 21 C.F.R. § 1306.04, https://www.ecfr.gov/current/title-
21/section-1306.04
75 These draft tiers combine the two factors in FDA’s discussion paper – how independently a function acts and how

severe the potential harm is – with the condition categories used in recent state bills, which distinguish preventive,
chronic, noncritical, critical, and time-sensitive conditions. FDA, Considerations for the Regulation of Generative AI-
Enabled Medical Devices (2026), sec. IV. https://www.fda.gov/medical-devices/digital-health-center-
excellence/considerations-regulation-generative-ai-enabled-medical-devices-discussion-paper-and-request; Idaho
H.B. 945, 68th Leg., 2d Reg. Sess. (2026) (proposed Idaho Code § 54-6002(7)),
https://legislature.idaho.gov/sessioninfo/2026/legislation/H0945/; Iowa House Study Bill 766, 91st Gen. Assemb.
(2026) (proposed Iowa Code § 153A.1),
https://www.legis.iowa.gov/legislation/billTracking/billHistory?billName=HSB766. FDA’s clinical decision support
guidance likewise does not treat software intended for a “critical, time-sensitive task or decision” as allowing a
clinician to independently review the basis for its recommendations. FDA, Clinical Decision Support Software (2026),
sec. IV. https://www.fda.gov/regulatory-information/search-fda-guidance-documents/clinical-decision-support-
software


© 2026 Federation of State Medical Boards. All rights reserved.                                            Page 29 of 50
                    the tool’s use in that patient’s care. Where harm could be severe, irreversible, or
                    slow to be discovered, that evidence should be correspondingly demanding.
               •    Clinician review should satisfy an oversight requirement only when the reviewer
                    has the time, information, and authority to reach an independent conclusion,
                    including for the volume of decisions the tool generates. A nominal medical director
                    arrangement does not satisfy this standard. Review should also be tested by
                    measuring how often reviewers stop errors and pass correct outputs, in simulated
                    cases with known errors or in audits. Review by separate software is not clinician
                    review and counts as a safeguard only to the extent it is measured on the tool’s
                    own errors and validated against clinicians’ judgments or patient outcomes.
               •    The ceiling should be set out in principle-based clinical deployment guidelines,
                    policy, or regulations with an explicit revision mechanism, rather than in statute.
               •    Where autonomy is limited, decision-makers should acknowledge that patients
                    with no realistic alternative bear the consequence, weigh the cost of inaction, and
                    pair limits with support for bringing tools that meet these standards to shortage
                    areas, with the same evidence and supervision required elsewhere. Patients in
                    low-access or low-resource settings should never be the testing ground for tools
                    that have not met those standards.
     6. Accountability by Role:
           • Responsibility is tied to control. Each party therefore answers for the decisions
              within its control. Accountability is shared among developers, deployers, and
              licensees rather than placed solely upon the physician, and each party should be
              held to a defined obligation, with a defined consequence, by a body with the
              authority to impose it. The duties outlined below should be considered minimum
              conditions of lawful deployment of any autonomous clinical AI tool. An autonomous
              clinical function performed without fulfillment of these duties is the unlicensed
              practice of medicine by the developing and deploying organizations.
           • Product developers should carry evidence duties including publicly showing that a
              tool performs as claimed; documenting its intended use and limitations; disclosing
              known limitations and risks to deploying organizations, including the demographics
              and diversity of training data and any use of synthetic data; supplying the
              information deploying organizations need for patient disclosure and informed
              consent; giving deploying organizations and the registry update notice in clinical
              terms regarding their changes to the tool or its intended use; reporting adverse
              outcomes, adverse events, and near misses to the registry; integrating registry
              performance data into model retraining and recalibration; managing fixes and
              revalidation; bearing the costs of independent evaluation; and supporting audits
              and adverse-event review. A product developer that fails to disclose a known
              limitation or change that contributes to patient harm should be subject to a pause
              of the affected listing, administrative penalties, and referral under the legislative
              elements recommended under Durable Principles and Immediate Steps.
           • Deploying organizations, including health systems that develop or promote patient-
              facing AI platforms, should register each tool or platform they deploy and carry
              defined deployment duties. Before deployment, they should select the tool, specify
              the clinical function, patient population, and limits within which it will be used, and
              validate it locally. They should train and credential the licensees who use each
              tool, keep current records of those licensees, and give them the information,
              authority, and protected time that competent supervision requires (including



© 2026 Federation of State Medical Boards. All rights reserved.                              Page 30 of 50
                        updated training after each model release or material change to the user interface
                        or user experience (UI/UX)), with a supervisory load bounded as described in
                        Section VI. Once a tool is in use, they should monitor its performance, ensure it
                        sustains performance at or above (never below) the standard of care for both AI-
                        enabled and non-AI-enabled care, ensure disclosure and informed consent meet
                        the standards in Section II, including naming the developer(s) of the tool, handle
                        complaints, protect patient continuity, and report adverse outcomes, adverse
                        events, and near misses to the registry. These duties may be scaled to an
                        organization’s size and resources, but scaling affects how the duties are carried
                        out, not the standard of care patients receive.
               •        Licensees should carry use duties in clinical functions where they have an
                        established doctor-patient relationship. Licensees who serve as accountable
                        licensees should carry supervisory duties for autonomous clinical functions under
                        the clinical oversight arrangement. Every autonomous clinical function should be
                        performed only in collaboration with one or more identified, reachable accountable
                        licensees, licensed in the state where the patient is located and trained and
                        credentialed on that tool and for that specific function by the deploying
                        organization, who can provide clinical support and answer for the supervision of
                        the function. That collaboration is deployment-level oversight and does not, by
                        itself, require review of every encounter; individual care duties and any review
                        required by law or a particular deployment still apply. A deployment may have more
                        than one accountable licensee, and the clinical oversight arrangement should
                        define the scope of each licensee’s responsibility, team coverage, and handoffs.
                        Each accountable licensee answers for their own supervisory conduct, not for the
                        conduct of other licensees or for acts of the tool they had no reasonable means to
                        review or control. Responsibility beyond the individual licensee’s supervisory
                        conduct rests with the deploying organization. Deploying organizations, in
                        partnership with licensees, should report adverse outcomes, adverse events, and
                        near misses to the registry. Licensees must be provided with access to all
                        monitoring data and adverse event reports, and should be authorized to pause a
                        function of an AI tool pending review. A deploying organization that does not
                        provide such access or authority bears the resulting responsibility itself. Licensees
                        should be afforded safe harbor to report adverse outcomes, adverse events, and
                        near misses to the registry anonymously and without fear of reprisal from deploying
                        organizations or developers.
               •        Deploying organizations should ensure that records of inputs, outputs, model and
                        version, configuration, timestamps, actions taken by AI agents (including
                        exchanges between agents), and whether a licensee reviewed them are retained
                        by the product developer or the deploying organization, with each item assigned
                        in advance, for a defined period and are independently examinable, alongside the
                        developer’s records of training data, model development information, retraining
                        parameters, and details of each model release. Where an AI system exchanges
                        information with an EHR or the registry, it should do so through established
                        interoperability standards such as HL7 FHIR.76 A tool’s own explanation may
                        support, but should not by itself establish, the basis of a clinical decision. Records
                        should let an investigator check a tool’s output against its inputs and the sources
                        it read without relying on that explanation.


76 HL7 International. FHIR (Fast Healthcare Interoperability Resources). Accessed October 19, 2026.

https://hl7.org/fhir/


© 2026 Federation of State Medical Boards. All rights reserved.                                       Page 31 of 50
               •    None of the above-mentioned responsibilities can be delegated to others, although
                    oversight tasks may be shared within a documented clinical oversight arrangement
                    without transferring responsibility, and no contract or agreement may prevent
                    reporting to the registry, a state medical board, or another designated agency.
               •    Liability should follow the same allocation. A deploying organization should be
                    responsible for harm caused by an autonomous clinical function it deploys,
                    including harm from errors within the tool’s expected performance, with recourse
                    against the developer for defects, undisclosed limitations, or misrepresentation.
                    The accountable licensee should answer only for their own supervisory conduct.
                    States should require deploying organizations to carry insurance covering such
                    harm, or establish an alternative compensation mechanism. If an accountable
                    licensee also provides care to a patient, their applicable duties for that care remain
                    distinct from their deployment-level supervisory duties.
     7. Complaints, Registration, and Adverse Events:
          • States should require registration of organizations that deploy autonomous clinical
              AI and of each clinical function deployed. Participating states should agree to an
              interoperable registry and reporting ecosystem that reduces administrative burden
              and scales with the expansion of AI use across the practice of medicine. Boards
              should use the same registering agency and shared registry described in Section
              IV, so that deploying organizations register once and state medical boards can
              view the record and be alerted to changes in performance or patient safety
              incidents. The board’s role in registration, and what it may do with registration
              information, should be defined in the legislative elements recommended under
              Durable Principles and Immediate Steps.
          • The costs of the oversight this framework creates, including registry operation,
              registration and complaint handling, sandbox review, and adverse-event intake,
              should be borne by the developers and deploying organizations whose tools create
              that work. Funding mechanisms, such as registration fees scaled to organization
              size and volume of deployment, should be set by each state and, for any shared
              registry, by participating states.
          • Product developers, deploying organizations, and licensees should report adverse
              outcomes, adverse events, and near misses involving an AI tool to the registry,
              which should in turn notify the state medical board of reports involving tools
              deployed and licensees practicing within its jurisdiction. Reporting should be
              continuous and automatic, and should not depend on whether a complaint is filed.
              Serious adverse events should be reported promptly, under a duty modeled on
              device adverse-event reporting.77 Other adverse outcomes, adverse events, and
              near misses should be reported on a regular schedule, so that patterns can be
              detected and lessons shared before they cause harm. The duty should reach
              health systems that offer consumer AI tools as an access option.
          • State medical boards should publish where a patient can complain about care
              involving an autonomous clinical function and how complaints outside board
              jurisdiction will be referred. Complaints involving an AI tool should also be recorded
              in the registry so that patterns across deployments and states can be detected.
          • The Workgroup recommends that FSMB explore, with partners and with patient
              participation, an independent national or federated repository of AI-enabled

77 See 21 C.F.R. part 803, https://www.ecfr.gov/current/title-21/part-803




© 2026 Federation of State Medical Boards. All rights reserved.                                Page 32 of 50
                    adverse events, near misses, and outcomes, described in discussion as a
                    “conservatory” and likened to the National Practitioner Data Bank,78 that shares
                    information across states and with developers, deploying organizations, patients,
                    and consumer protection groups. The conservatory could operate as a branch of
                    the registry, providing different levels of data transparency based on the needs of
                    the respective stakeholders.
     8. A Framework for Oversight – Federal, State, and Interstate Roles:
           • An AI tool that performs a clinical function on its own should follow a common
              pathway – federal review where it applies, supervised deployment, independent
              evaluation, and listing on a shared registry for a specific function, with registered
              deploying organization(s), identified product developer(s), and named accountable
              licensee(s), followed by continuous monitoring, reporting, remediation, and
              revalidation when problems arise (see Section IV).
           • The Workgroup recommends that FSMB explore working with partners to develop
              and maintain a shared national registry of AI tools listed for specific clinical
              functions that records where each tool is deployed; the developer(s), deploying
              organization(s), and accountable licensee(s) for each deployment; and the tool’s
              performance data, including adverse outcomes, adverse events, and near misses,
              building on familiar models such as the National Practitioner Data Bank and
              FSMB’s Physician Data Center. Each state would decide whether to rely on the
              registry for authorization, but all reporting should flow through it as a single
              interoperable source of truth. Regardless of that choice, registry information would
              be available to all state medical boards and to licensees, and boards would be
              notified promptly when a listed tool is paused, restricted, or withdrawn in any state.
              Information about where tools are deployed and who is accountable for them would
              also be available to the public, except where state or federal law requires
              otherwise. Design of any shared registry should distinguish state deployment-
              registration requirements from a shared tool listing and specify governance,
              funding, reporting channels, and appropriate board and public access, subject to
              applicable law. These implementation details require further development with
              states and other stakeholders.
           • Quality assurance should not depend on complaints alone. Product developers
              and deploying organizations should continuously and automatically report
              monitoring results, adverse outcomes, adverse events, and near misses to the
              registry, and clinical deployment guidelines should define the thresholds that
              prompt review or a pause and who applies them.
           • When a problem is found, the response should be a pause, whether a full stop or
              a step-down, and remediation rather than discipline with respect to a tool’s listing.
              Revalidation should verify the fix and test for broader effects, as described under
              Continuous Monitoring and Revalidation, and be confirmed by an independent
              evaluator. During any pause, patients should be transitioned to care through
              traditional means so that concerns about access or patient abandonment do not
              create pressure on the independent evaluation of the tool’s safety and efficacy. A
              tool that has been remediated should return to active listing.
           • A decision to pause a listing should be made by a public authority the state
              designates, or by the registry operator under active state supervision, using criteria
              published in advance. The developer and deploying organization should receive

78 National Practitioner Data Bank. Accessed October 19, 2026. https://www.npdb.hrsa.gov/




© 2026 Federation of State Medical Boards. All rights reserved.                             Page 33 of 50
                    prompt notice and an opportunity to respond, with immediate pauses reserved for
                    imminent risk to patients, and a pause should be distinguished in law from a
                    disciplinary finding.
               •    State medical boards should not be asked to approve, test, or supervise AI tools,
                    apart from approving pilots at the sandbox stage (see Authorization and
                    Sandboxes). They should keep their authority over licensees and should be able
                    to use the registry to identify the accountable licensee(s), developer(s), and
                    deploying organization(s) when a complaint comes in. Board involvement should
                    mirror the complaint-driven model used for licensees today, supplemented by
                    proactive reports from the registry (similar to the NPDB model today.)
               •    Federal review, where applicable, should set an evidentiary floor that assesses
                    whether a tool performs as claimed for its intended clinical function. States should
                    retain authority over deployment, through whichever agency each state
                    designates, and state medical boards should retain authority over licensee
                    conduct, complaints, and accountability in patient care, with access to the
                    registration and reporting information they need. State experience with
                    deployment, oversight, and enforcement should meaningfully inform the content of
                    any federal floor.
               •    State oversight should complement federal review but should not be contingent on
                    non-binding federal guidance and should remain in place regardless of changes in
                    federal policy.
               •    Direct-to-Consumer (DTC) clinical AI, including consumer platforms that a health
                    system promotes, should meet the same core risk-based protections as tools
                    offered through health systems, with its own standards for licensee supervision,
                    access to a human, and scope of appropriate use (see Accountability by Role,
                    Disclosure and Consent, and A Ceiling on Autonomy Set by Risk).
               •    Electronic Health Record (EHR) vendors that supply clinical AI are considered
                    developers under this framework. The Workgroup recommends that FSMB
                    engage EHR vendors and federal health information technology authorities so that
                    AI features distributed through EHRs are visible to clinicians and patients, enabled
                    as opt-in, and accompanied by continuous, relevant performance data that is
                    readily understandable to clinicians.
               •    States should consider pursuing a stand-alone interstate compact that sets a
                    shared standard – one evaluation of AI tools that many states can rely upon – built
                    on a single, interoperable registry, without ceding state authority. The Workgroup
                    recommends that FSMB also explore a coordinating role in interstate AI regulatory
                    sandbox cooperation, including shared performance and adverse-event data
                    reported through the registry.
               •    Model legislation and federal proposals should preserve state authority over the
                    practice of medicine, including the authority of state medical boards, and should
                    not preempt that authority. Access and affordability are legitimate considerations
                    in deployment decisions but should never be a reason to lower the standard of
                    care.
     9. Authorization and Sandboxes:
           • Where states authorize autonomous clinical AI, authorization should attach to the
               specific deployment and clinical function, specifying who may deploy it, for what
               use, for which patients, and with what limits, rather than to the tool in the abstract.
               For example, a listing for Ms. R’s medication-renewal tool would not, by itself,


© 2026 Federation of State Medical Boards. All rights reserved.                              Page 34 of 50
                    authorize the same tool to perform a different clinical function or serve a different
                    population outside its defined scope.
               •    Any authorization model should give state medical boards visibility through
                    registration information, held in the shared registry, authority to approve pilots and
                    to pause or rescind authorization of any function that constitutes the practice of
                    medicine, and named accountability across developers, deployers, and licensees.
               •    Pause authority should carry a patient-continuity requirement that binds the
                    developer(s) and deploying organization(s), including DTC clinical AI platforms, so
                    that patients are not abandoned, can transition to accessible, comparable care,
                    and can reach a human clinician promptly.
               •    States that establish sandboxes for clinical AI should adopt published minimum
                    standards that build on the evidentiary expectations Utah has published.79 The
                    same standards should apply consistently across supervised deployment,
                    independent evaluation, and monitoring, including if a structured evaluation
                    program later replaces sandboxes. In these standards, “AI tool” refers to the tool
                    and “pilot” to the sandbox process of supervised deployment and testing. The
                    standards should include, at least, the following:
                         o    Safety standard. Before launch, and throughout the pilot using real-world
                              data, developer(s) and deployer(s) demonstrate that care involving the tool
                              meets or exceeds the applicable standard of care for a licensed clinician
                              performing the same clinical function in the setting of use, including for
                              uncommon cases and relevant demographics. This is the floor; the aim is
                              for care involving the tool to improve outcomes above that standard. Relief
                              from a rule should not mean more risk for patients in a pilot.
                         o    Entry criteria. Applicants show that they can build and supervise the tool
                              responsibly, throughout the supervised deployment and evaluation stages,
                              that they can meet their obligations for the length of the pilot, including the
                              cost of moving patients to other care, that the expected benefit to patients
                              outweighs the risk, and that their plan to detect and limit that risk is credible.
                              The size and length of a pilot should match its risk. Patients should be
                              enrolled only in pilots with a high likelihood of success and clinical benefit
                              with limited risk of patient harm and abandonment, and applications should
                              ensure patients have pathways to transition their care throughout the pilot
                              and at its conclusion.
                         o    Earned autonomy. The pilot proceeds in stages, from the independent
                              clinical judgment of a licensee before the tool acts on a small sample set,
                              to timely licensee review after it acts, to review of a representative sample,
                              and advances only when pre-specified performance thresholds are met at
                              pre-specified case volumes. Performance should be measured against a

79 Schwarze and Boyd, Evidentiary Expectations for Healthcare AI Sandbox (2026). https://commerce.utah.gov/wp-

content/uploads/2026/08/Evidentiary-Expectations-for-Healthcare-AI-Sandbox.pdf. See secs. 2.1–2.3, 5.1–5.3, 6.1–
6.4, and 7. On monthly, quarterly, and public reporting, see Utah Office of Artificial Intelligence Policy. AI Regulatory
Relief Process. Accessed October 22, 2026. https://commerce.utah.gov/ai/regulatory-relief/regulatory-relief-process/.
On entry requirements, term limits, termination, and non-endorsement, see Utah Office of Artificial Intelligence Policy.
AI Authorized Pilots. Accessed October 22, 2026. https://commerce.utah.gov/ai/regulatory-relief-4/authorized-pilots/
(citing Utah Code Ann. §§ 13-72-401, -402, -403). On patient disclosure, malpractice insurance, and preservation of
legal remedies, see the October 5, 2026 Utah Department of Commerce news release cited above. The notice,
review, and pause roles for state medical boards reflect Workgroup discussion. Utah’s process may include board
members among outside reviewers, but its statute gives the medical board no defined role.


© 2026 Federation of State Medical Boards. All rights reserved.                                             Page 35 of 50
                              reference standard, such as a blinded clinician panel’s agreed judgment,
                              with thresholds set against how often other clinicians match that standard
                              and agree with one another on the same cases, and with a separate
                              threshold for serious errors. A harmful incident with a likely systemic cause,
                              or measurable drift, should return the tool to closer oversight. Assessment
                              should also consider how multiple tasks interact within the intended clinical
                              use, rather than measuring each task only in isolation.
                         o    Independent verification. Qualified independent evaluators, meeting
                              published minimum qualifications and free of conflicts of interest with the
                              developer(s) and deployer(s), validate the results of supervised
                              deployment, and test the tool before prospective review ends, and any
                              extension of a pilot depends on external validation and on measured
                              performance across relevant demographics. Results reported by, or in
                              partnership with, entities with a financial interest in the tool are informative
                              but must not influence the independent assessment, and evaluators must
                              disclose conflicts of interest (see Evidence Before Autonomy).
                         o    Monitoring, records, and reporting. Developer(s) and deployer(s) report
                              to the sandbox regulator and the registry at least monthly; notify the
                              regulator and the state medical board within 24 hours of serious patient
                              harm, a critical system failure, or a breach of health information; report
                              other adverse outcomes, adverse events, and near misses in their regular
                              reports; keep auditable records, including the model version, a log of each
                              interaction, training data, model development information, retraining
                              parameters, and details of each model release; and publish summary
                              results with denominators and confidence intervals, including how often
                              reviewing clinicians disagreed with the tool.
                         o    Patient protections. Patients are told when and how AI is involved, that
                              the product is operating under temporary state authorization in a sandbox,
                              and how to raise a concern. Disclosure and informed consent matter as
                              much in a pilot as anywhere else (see Disclosure and Consent). Patients
                              can decline without significant consequences to the accessibility,
                              affordability, or quality of their care, and they keep their usual legal
                              remedies, supported by malpractice insurance that covers harm involving
                              the tool. Pilots should not target underserved, vulnerable, or marginalized
                              patients because they have fewer alternatives to care, and should ensure
                              risks are fairly distributed across demographics and patient populations.
                         o    Board role. The state medical board is notified of any proposed pilot and
                              related AI tool that performs a clinical function, meaningfully takes part in
                              review before launch, proactively receives ongoing performance data,
                              monitoring results, and incident reports, has authority to pause a pilot or to
                              require that it be paused, and keeps its full authority over licensees involved
                              in the pilot. A pilot may not launch, expand to a new clinical function or
                              patient population, or graduate into ongoing clinical use until the board has
                              approved it in writing, whichever agency administers the sandbox. An AI
                              tool that performs a clinical function in a pilot is engaged in the practice of
                              medicine.
                         o    Exit and continuity. Each pilot should have a defined term, clear
                              competency-based criteria for graduating smoothly into ongoing listed



© 2026 Federation of State Medical Boards. All rights reserved.                                   Page 36 of 50
                              clinical use, and a plan for what happens when that term ends. The state
                              should then decide whether the tool may continue under applicable rules,
                              the pilot should continue with a different scope, or use of the tool should
                              end. If a pilot ends, patients should receive notice, help transitioning to
                              accessible, comparable care, and continued access to their records. If it
                              ends because of a safety concern, affected patients should also be
                              contacted and offered a clinical re-evaluation at no cost. Continuity plans
                              should also address unexpected outages, identify backup responsibilities,
                              and explain how patients can access care and records during an
                              interruption.
                         o    No endorsement. Sandbox participation in and of itself is not validation or
                              endorsement of the tool, and applicants remain subject to every law their
                              agreement does not expressly modify. Completing a sandbox is one step
                              toward listing in the registry, not a substitute for independent evaluation.
     10. Clinicians, Learners, and Boards:
             • State medical boards should promote AI competence among practicing clinicians,
                 including the types of AI in their scope, their limits, and how to evaluate rather than
                 accept an output, through CME and credentialing provided by independent
                 organizations focused on safe and responsible clinical AI use. The majority of a
                 licensee’s AI-related CME and credentialing should not be provided by developers
                 or other organizations that have a financial stake in the tools deployed in the
                 licensee’s organization. For now, education about AI should not be made a
                 condition of medical licensure or renewal.
             • Deploying organizations should train and credential licensees on each AI tool
                 before use, and licensees should complete required training(s) before integrating
                 the tool into patient care.
             • The Workgroup recommends that FSMB develop clinical deployment guidelines
                 that establish a standard for deploying organizations’ training of licensees on new
                 AI tools, safe and responsible use, and licensees’ obligations to report adverse
                 outcomes, adverse events, and near misses. Until then, boards should apply
                 existing standards of care and professional conduct.
             • Deploying organizations should give trained licensees the tool’s documented
                 limitations and those of its underlying model(s), information about the
                 demographics and diversity of its training data, its monitoring results, and protected
                 time to practice using the tool after initial training and following each model release
                 or material UI/UX change, before using it in patient care, and should work toward
                 monitoring for automation bias and skill degradation.
             • Medical education should gate learners’ reliance on AI until core clinical skills are
                 demonstrated and should teach how AI fails and whose incentives may sit behind
                 it.
             • State medical boards should establish a baseline of AI literacy for members and
                 staff, drawing on outside expertise where helpful, and should use the registry to
                 understand where and under what circumstances AI tools are deployed in their
                 jurisdiction. Literacy resources may include developer materials, but the majority
                 should come from independent organizations focused on safe and responsible
                 clinical AI use.




© 2026 Federation of State Medical Boards. All rights reserved.                                Page 37 of 50
               •    State medical boards should also communicate in plain language with the public
                    about AI practicing medicine in their states, including an overview of the issue,
                    what tools are registered in the state, and patients’ rights related to AI practicing
                    medicine in their state.
     11. Durable Principles and Immediate Steps:
            • The Workgroup recommends that state legislation include, at minimum, the
                following elements, which FSMB could develop into model legislation that states
                can adapt:
                     o Registration as a condition of deployment. No autonomous clinical AI
                        tool shall be deployed for a patient located in the state unless the deployer
                        has registered each tool and clinical function deployed with the board or
                        the agency the state designates, which may be done through the shared
                        registry. The registration shall identify the product developer(s),
                        deployer(s), the licensee(s) who have been trained and credentialed on the
                        tool and who hold an active license in the state, and, where the state relies
                        on the shared registry, the registry listing for the tool and clinical function.
                     o Location of practice and jurisdiction. The practice of medicine occurs
                        where the patient is located at the time care is delivered, and this principle
                        applies equally whether that care is provided by a licensed clinician or by
                        an autonomous clinical AI tool. Therefore, an autonomous clinical function
                        is performed in the state where the patient is located. A registrant shall
                        ensure that each licensee who uses (in the case of patient care) or
                        supervises the tool (in the case of an autonomous clinical function) for a
                        patient located in the state holds an active license in that state, and the
                        registry listing shall identify the accountable licensee for each such state.
                     o Board jurisdiction over registrants and product developers. The board
                        shall have authority, with respect to any registrant and any product
                        developer whose tool is deployed in this state, to (a) investigate complaints
                        and adverse-event reports, including by subpoena of records, model
                        version information, configuration, and decision logs; (b) issue a cease-
                        and-desist order against continued performance of an autonomous clinical
                        function that the board finds to be operating outside its listed limits as set
                        forth in this report and recommendations, or in a manner that presents an
                        imminent risk to patients, with summary suspension where the board finds
                        imminent danger; (c) impose administrative penalties; (d) suspend or
                        revoke a registration or require that the affected listing be paused pending
                        independent revalidation; (e) seek injunctive relief; (f) refer the matter to
                        other state or federal agencies for investigation such as a state attorney
                        general or the FDA; and (g) share investigative information with the board
                        of any other state in which affected patients are located and with the
                        registry.
                     o Board approval of pilots. No pilot of an AI tool that performs a clinical
                        function shall launch, expand to a new clinical function or patient
                        population, or graduate into ongoing clinical use until the board has
                        approved it in writing, whichever agency administers the regulatory
                        sandbox. The board shall be notified of each proposed pilot, shall receive
                        the performance data, monitoring results, and incident reports it needs to
                        make that decision, and may pause a pilot or require that it be paused.



© 2026 Federation of State Medical Boards. All rights reserved.                               Page 38 of 50
                         o   Aiding unlicensed practice. It is unprofessional conduct for a licensee
                             knowingly to serve as accountable licensee for, or otherwise knowingly
                             enable, an autonomous clinical AI tool that is deployed in violation of state
                             law. Further, no officer, director, or managing agent of a registrant or
                             product developer shall knowingly cause the deploying organization to
                             deploy an autonomous clinical AI tool in violation of state law or to withhold
                             from the board (or designated agency) or the registry records or reports it
                             is required to produce.
                        o Pause and continuity. An order pausing an autonomous clinical function
                             shall require the registrant and developer to notify affected patients, provide
                             prompt access to a licensed clinician and transition to accessible,
                             comparable care, and preserve patients’ access to their records. This
                             pause order must be communicated to the registry and all participating
                             jurisdictions. The function may return to active listing only after an
                             independent evaluator verifies the fix and that all model development
                             lifecycle requirements have been met.
                        o Non-delegation. The duties of developers, deployers, and accountable
                             licensees as outlined herein may not be delegated to other parties,
                             although oversight tasks may be shared within a documented clinical
                             oversight arrangement without transferring responsibility, and any attempt
                             to do so or to waive, limit, or indemnify against liability under this section,
                             or to restrict reporting to the board or the registry, is void.
                        o Shared enforcement. Where the state designates an agency other than
                             the board to hold registration, the statute shall specify that the board
                             receives all registration and adverse-event information through the registry,
                             may initiate investigations, and may require the agency to act on the
                             board’s finding that a function presents a risk to patients.
                        o Technical standards. Risk tiers, evaluation criteria, monitoring triggers,
                             and the thresholds that prompt a pause shall be set by rule or guidance
                             that can be revised as the technology changes, and shall not be fixed in
                             statute. Technical standards are not to be equated with medical standards
                             of care.
               •    Health systems and clinicians should know which AI systems are making or
                    shaping clinical decisions in the background, including AI features distributed
                    through EHRs, which should be enabled as opt-in.
               •    States, as purchasers of care through Medicaid, the Children’s Health Insurance
                    Program, and state employee health plans, should consider requiring in managed
                    care and provider contracts that any autonomous clinical AI tool used for their
                    enrollees meet the registration, disclosure, accountable-licensee, and adverse-
                    event reporting conditions in this report. These contract terms do not require new
                    legislation and do not depend on the authority of state medical boards.
               •    Patients should have a meaningful role in AI governance, including in any
                    independent outcomes review such as the “conservatory” construct highlighted
                    earlier, in which patients or patient advocates help set priorities, review trends in
                    adverse events and outcomes, and shape how findings are shared with the public.
               •    Pending state legislation and a shared registry, state medical boards should act
                    under existing authority by (a) advising licensees that lending a name and license
                    to an autonomous clinical AI deployment without real authority over it may



© 2026 Federation of State Medical Boards. All rights reserved.                                 Page 39 of 50
                    constitute unprofessional conduct or aiding unlicensed practice; (b) seeking
                    consultation on, and incident reports from, any sandbox pilot in the state that
                    performs a clinical function; and (c) establishing referral protocols with the state
                    attorney general for misrepresentation by unlicensed entities.
               •    The Workgroup recommends that FSMB publish interim guidance for state medical
                    boards on an as-needed basis, so that boards are able to evolve their oversight
                    and regulation of these tools with reasonable efficiency and efficacy. Early topics
                    could include guidance for boards in states with active AI sandboxes on pre-
                    deployment safety review, auditing, board involvement, training assurances, and
                    registry participation.

Section IX. Continuing Work

     Ms. R – Keeping Pace. As tools and laws change, how will the safeguards protecting
     Ms. R keep pace?

AI capabilities, the business value propositions built on them, and the laws that govern them are
changing faster than any single report can capture. In the months that the Workgroup met, the
FDA released a discussion paper on generative AI-enabled devices and Utah added five health
care pilots and a network of independent evaluators to its sandbox. The principles in this report
are meant to hold as the technology changes, but the clinical deployment guidelines and interim
guidance that carry them out will need regular review and revision as evidence, including registry
data on adverse outcomes, adverse events, and near misses, accumulates, as states gain
experience with sandboxes and authorization, and as federal policy develops. The Workgroup
recommends that FSMB reexamine the accountable licensee model of supervision after a defined
period, to assess how it has worked in practice for patient safety, for access to care, and for the
licensees who serve in the role. That work will require continued collaboration between and
among FSMB, state medical boards, other state agencies, federal partners, developers, deploying
organizations, health systems, clinicians, licensees, and patients.

One question within the Workgroup’s charge remains open. This report addresses DTC clinical
AI platforms that deliver care, including those a health system promotes (see Section IV), but not
general-purpose AI tools that patients consult on their own for health advice, outside any clinical
relationship. Providers of such general-purpose AI tools commonly state in their terms of use that
output is not a substitute for professional medical advice; some add that their tools are not
intended to diagnose or treat health conditions, and some restrict tailored medical advice without
a licensed professional’s involvement.80 People nevertheless use them for those purposes. Those
tools can shape decisions about symptoms, medications, and when to seek care without any
licensee or deploying organization involved, and where general health information ends and the
practice of medicine begins is not yet clear. Where a deploying organization or licensee
recommends a general-purpose AI tool to patients or integrates it into their care, however, that
recommendation and subsequent patient use should fall within this framework. The role of state
medical boards, and of FSMB, with respect to all other uses of these tools warrants further study.




80 Chua DY, McMahon BM, Kos S. Shadow AI in Consumer Health: The Case for Safe Adoption of National Health AI

Assistants. Mayo Clinic Proceedings: Digital Health. 2026;4(2):100352. https://doi.org/10.1016/j.mcpdig.2026.100352
(table summarizing provider terms). See also OpenAI. Service Terms, § 9 (“Our Services are not intended for use in
the diagnosis or treatment of any health condition.”). Updated November 13, 2026.
https://openai.com/policies/service-terms/


© 2026 Federation of State Medical Boards. All rights reserved.                                        Page 40 of 50
Section X. Conclusion

Artificial intelligence can extend clinical care to patients who have too little access, but it can also
pose the greatest of risks to those with the fewest alternatives for their care. The Workgroup’s
recommendations begin with a long-standing principle – whenever and wherever medicine is
practiced, the safeguards of medical licensure must apply, whether a clinical function is performed
by a person or an AI tool. For autonomous AI, that means requiring evidence before autonomy,
monitoring after deployment, transparent disclosure and informed consent, clear and actionable
accountability shared among developers, deployers, and licensees, and coordination among state
medical boards, states and territories, and federal agencies through a shared, interoperable
national registry. For our hypothetical patient, Ms. R, that would have meant clear disclosure and
informed consent, a tool that had earned its autonomy, a reachable clinician, and a medical record
and registry record that let the state medical board trace the harm to the responsible parties, with
durable documentation so that reasonably preventable harm does not recur for other patients.
Adherence to these principles will help state medical boards better fulfill their statutory mission to
protect patients while allowing responsible innovation, held to the applicable standard of care for
a licensed clinician performing the same clinical function, to reach those who need it most.




© 2026 Federation of State Medical Boards. All rights reserved.                             Page 41 of 50
                                       Appendix A. Glossary of Key Terms

This glossary explains key terms as this report uses them. The definitions are written in plain
English for boards, legislators, and the public. They are not statutory definitions, and state and
federal laws may define the same or similar terms differently. Where a definition draws on a law,
guidance document, or published framework, the source is noted. The Workgroup recommends
that FSMB maintain and update this glossary as terminology and the technology evolve.

Accountable licensee – A physician or other licensed clinician, licensed in the state where the
patient is located, whom the deploying organization names to answer for the supervision of an
autonomous clinical function under a documented clinical oversight arrangement. A deployment
may have more than one accountable licensee. The accountable licensee must be reachable by
patients and through the tool’s escalation pathway, and must have the training, information, time,
and authority that competent supervision requires. The accountable licensee answers for their
own supervisory conduct, not for every act of a tool they had no reasonable means to review or
control. A role that lends a name and license without real authority over the tool does not qualify.81
Deployment-level supervision does not itself require review of every patient encounter or AI
action; the applicable standard should evolve with the evidence and the technology, while
individual clinical duties and legally required review remain in effect.

Actionable understanding – The goal of disclosure. A patient has actionable understanding
when they know enough to make a real choice about an AI tool’s role in their care – what the tool
will do, its benefits, risks, and limitations, the alternatives, who is responsible for their care, and
how to reach a person. The standard is modeled on informed consent. It is met by what the patient
understands, not by whether a notice was displayed.82

Adverse event – A patient death, serious physical or psychological harm, or serious risk of harm
that is reasonably associated with an AI tool, including inappropriate triage or failure to escalate
care. A serious adverse event is one that results in death, hospitalization, or serious injury.83

Adverse outcome – A result of care involving an AI tool that is worse than expected for the
patient, whether or not it is serious and whether or not the tool is shown to have caused it. Adverse
outcomes are reported alongside adverse events and near misses so that patterns can be
detected across deployments.

Agent (agentic AI) – An AI tool that plans and carries out multi-step tasks, uses other software,
or takes actions across a sequence of steps, such as reading a record, drafting an order, and
transmitting a prescription, under permissions granted in advance.84


81 Compare the description of “straw ownership” in Federation of State Medical Boards, Oversight of Clinical Decision

Making (adopted May 2026), p. 24. https://www.fsmb.org/siteassets/advocacy/policies/oversight-of-clinical-decision-
making-final.pdf
82 FSMB, Navigating the Responsible and Ethical Incorporation of Artificial Intelligence into Clinical Practice (2024), p.

7 (informed consent “is not a list of AI-generated risks and benefits, but instead a meaningful dialogue and shared
decision-making between the physician and patient”).
https://www.fsmb.org/siteassets/advocacy/policies/incorporation-of-ai-into-practice.pdf; see also American Medical
Association. Code of Medical Ethics Opinion 2.1.1: Informed Consent. https://code-medical-ethics.ama-
assn.org/ethics-opinions/informed-consent
83 For “serious injury,” see the federal medical device reporting rule, 21 C.F.R. § 803.3.

https://www.ecfr.gov/current/title-21/section-803.3
84 U.S. Food and Drug Administration. Considerations for the Regulation of Generative AI-Enabled Medical Devices.

Discussion paper, 2026, sec. III. https://www.fda.gov/medical-devices/digital-health-center-excellence/considerations-
regulation-generative-ai-enabled-medical-devices-discussion-paper-and-request


© 2026 Federation of State Medical Boards. All rights reserved.                                              Page 42 of 50
AI tool – The general term this report uses for any AI system, application, or service used in
patient care, whether it supports a clinician or acts on its own. Laws and other frameworks use
related terms, such as “AI system,” “clinical AI service,” and “AI technology.”

Artificial intelligence (AI) – A machine-based system that, from the inputs it receives, generates
outputs such as content, predictions, recommendations, or decisions that can influence physical
or virtual environments. AI is also referred to by other terms, such as “augmented intelligence,”
which FSMB’s 2024 policy notes emphasizes AI’s role in supporting human judgment, and “super
intelligence” (SI). This report uses “AI” throughout. Readers should use the terminology, and the
definitions, that state and federal law require in their jurisdiction.85

Automation bias – The tendency to over-rely on a suggestion from an automated system. It can
lead a clinician to follow incorrect advice, or to fail to act because the system did not prompt
action, and it increases when a decision must be made quickly.86

Autonomous clinical function – A clinical function that an AI tool performs without prospective
review by a licensed clinician, such as renewing a prescription, triaging symptoms, or selecting a
treatment. Whether a function is autonomous depends on what the tool does in practice, not on
how it is labeled or marketed.87 It does not include a single-purpose device that the FDA has
authorized to perform one fixed function automatically (see Section IV).

Change control plan – A product developer’s written plan, prepared in advance, for how it will
manage changes to an AI tool or its underlying model. In this report, the plan covers a move to a
new model version, the retirement of a version before a replacement passes revalidation, and an
outage (see Section V).

Clinical decision support (CDS) – Software that gives clinicians patient-specific information or
recommendations to support their decisions. Under federal law, some CDS software is not
regulated as a medical device (“non-device CDS”) if, among other conditions, it is intended for a
health care professional and lets that professional independently review the basis for its
recommendations rather than rely primarily on them.88

Clinical deployment guidelines – Guidelines the Workgroup recommends that FSMB develop
to carry out the principles in this report. They would define the risk tiers, the evidence needed to
reduce or lift prospective review, the thresholds that prompt review or a pause, the standard for
competent supervision, and standards for training licensees on AI tools. They are meant to be
revised as evidence accumulates and are separate from the legislative elements recommended
for states (see Section VIII).


85 Adapted from Tex. Bus. & Com. Code § 551.001(1), as added by H.B. 149, 89th Leg., R.S. (2025),

https://capitol.texas.gov/tlodocs/89R/billtext/pdf/HB00149F.pdf. See also Utah Code § 13-72-101(3).
https://le.utah.gov/xcode/Title13/Chapter72/13-72-S101.html
86 U.S. Food and Drug Administration. Clinical Decision Support Software. Guidance for Industry and Food and Drug

Administration Staff, 2026, sec. IV. https://www.fda.gov/regulatory-information/search-fda-guidance-
documents/clinical-decision-support-software
87 Compare U.S. Food and Drug Administration. Global Approach to Software as a Medical Device (presenting the

IMDRF risk categorization framework, which distinguishes software that informs clinical management, drives clinical
management, or treats or diagnoses). https://www.fda.gov/medical-devices/software-medical-device-samd/global-
approach-software-medical-device; FDA, Considerations for the Regulation of Generative AI-Enabled Medical
Devices (2026), sec. IV. https://www.fda.gov/medical-devices/digital-health-center-excellence/considerations-
regulation-generative-ai-enabled-medical-devices-discussion-paper-and-request
88 21 U.S.C. § 360j(o)(1)(E); U.S. Food and Drug Administration. Clinical Decision Support Software (2026), sec. IV.

https://www.fda.gov/regulatory-information/search-fda-guidance-documents/clinical-decision-support-software


© 2026 Federation of State Medical Boards. All rights reserved.                                         Page 43 of 50
Clinical function – A task for a specific patient that forms part of the practice of medicine, such
as collecting and interpreting clinical information, making an assessment or diagnosis, triaging,
starting, changing, or stopping a treatment, ordering or interpreting tests, monitoring a patient’s
condition, or communicating clinical recommendations. Administrative tasks, such as scheduling
and billing, are not clinical functions unless they materially influence a clinical decision for a
specific patient.89

Clinical oversight arrangement – The documented plan a deploying organization maintains for
supervising an autonomous clinical function. It names the accountable licensee(s), defines the
scope of each licensee’s responsibility, team coverage, and handoffs, specifies who reviews
performance and safety information and who can act or escalate when concerns arise, and
provides the time, information, training, resources, and authority that supervision requires. It
should be proportionate to the deployment’s clinical scope, risk, scale, and setting (see Section
VI).

Competent supervision – A working definition, pending the clinical deployment guidelines
recommended in Section VIII. Supervision of an AI tool is competent when the supervising
licensee (1) understands the tool’s intended use, limitations, and known failure modes, (2)
receives the monitoring results and adverse event reports needed to judge how the tool is
performing, (3) has the time and authority to review, correct, escalate, or stop the tool, (4) can be
reached by patients and through the tool’s escalation pathway, and (5) acts on problems when
they appear. A nominal medical director arrangement is not competent supervision.

Conservatory – A term used in the Workgroup’s discussions for an independent national or
federated repository of adverse events, near misses, and outcomes involving AI tools. It would
share information across states and with developers, deploying organizations, patients, and
consumer protection groups, and could operate as a branch of the registry (see Section VIII).

Controlled substance – A drug or other substance that federal and state governments regulate
because it carries a risk of misuse, physical dependence, or psychological addiction.

De-skilling and never-skilling – De-skilling is the loss of skills a clinician once had because AI
now performs the task. Never-skilling is the failure to acquire those skills because AI was always
available during training (see Section VII).90

Deployer – See Deploying organization.

Deploying organization – The organization that offers an AI tool to patients or makes it available
to its clinicians and controls the patient interface, such as a health system, health plan, medical
practice, telehealth company, or DTC clinical AI platform. A health system that promotes a DTC
clinical AI platform to its patients is a deploying organization for that use.91

Deployment – The act of making an AI tool available to perform a clinical function for patients in
a defined setting, with a defined configuration, patient population, and operating limits.

89 Compare the definition of “practice of medicine” in Federation of State Medical Boards. Guidelines for the Structure

and Function of a State Medical and Osteopathic Board. April 2024. p. 7.
https://www.fsmb.org/siteassets/advocacy/policies/guidelines-for-structure-function-of-state-medical-and-osteopathic-
board.pdf
90 Abdulnour R-EE, Gin B, Boscardin CK. Educational Strategies for Clinical Supervision of Artificial Intelligence Use.

N Engl J Med. 2025;393(8):786-797. https://pubmed.ncbi.nlm.nih.gov/40834302/
91 Compare the definition of “deployer” in Tex. Bus. & Com. Code § 552.001(1), as added by H.B. 149, 89th Leg.,

R.S. (2025). https://capitol.texas.gov/tlodocs/89R/billtext/pdf/HB00149F.pdf


© 2026 Federation of State Medical Boards. All rights reserved.                                           Page 44 of 50
Authorization, registration, and the accountable licensee attach to a deployment, not to the tool
in the abstract; a single tool may have many deployments.

Developer – A model developer, a product developer, or both. Where this report gives a
developer a duty, it means the product developer. A model developer or deploying organization
that builds a clinical application on a model and offers or deploys it for a clinical purpose is also
its product developer.

Direct-to-consumer (DTC) clinical AI platform – A service that patients use on their own,
without a referral, through which an AI tool built or offered for clinical use performs clinical
functions, such as triage, prescription renewal, or treatment selection, with limited or no review
by a licensed clinician.

Drift – A change in an AI tool’s performance over time because something around it has changed,
such as the patients it serves, the behavior of clinicians and patients, clinical best practices, the
underlying model, or connected technology such as the electronic health record.92

Earned autonomy – A staged approach in which an AI tool gains independence only as it meets
pre-specified performance thresholds – for example, moving from clinician review before the tool
acts, to timely review after it acts, to review of a representative sample – and returns to closer
oversight if performance falls. Utah likens this approach to medical residency, in which trainees
gain autonomy gradually under supervision.93 Section IV notes the limits of that comparison.

External validation and local validation – External validation tests an AI tool on patients and
settings other than those used to build it, ideally by an independent evaluator. Local validation
tests the tool in the setting where it will be used, with that setting’s patients, acuity, and workflow
(see Section V).94

Foundation model – A large AI model trained on very large, typically unlabeled datasets that can
be applied across a wide range of tasks, including some it was not specifically built for. Other
products are often built on a foundation model and adapted for specific uses.95

General-purpose AI tool – An AI tool built for a wide range of tasks rather than a specific clinical
use, such as a consumer chatbot that patients may consult for health advice outside any clinical
relationship. A general-purpose AI tool is not a DTC clinical AI platform, even when people use it




92 Utah Office of Artificial Intelligence Policy. Evidentiary Expectations for Healthcare AI Sandbox (2026), p. 4.

https://commerce.utah.gov/wp-content/uploads/2026/08/Evidentiary-Expectations-for-Healthcare-AI-Sandbox.pdf;
National Academy of Medicine. An Artificial Intelligence Code of Conduct for Health and Medicine: Essential
Guidance for Aligned Action. National Academies Press, 2025. https://doi.org/10.17226/29087
93 Utah Office of Artificial Intelligence Policy. Evidentiary Expectations for Healthcare AI Sandbox (2026), p. 5.

https://commerce.utah.gov/wp-content/uploads/2026/08/Evidentiary-Expectations-for-Healthcare-AI-Sandbox.pdf
94 U.S. Food and Drug Administration, Health Canada, and Medicines and Healthcare products Regulatory Agency.

Good Machine Learning Practice for Medical Device Development: Guiding Principles. October 2021. principles 4
and 8. https://www.fda.gov/media/153486/download; Joint Commission. Responsible Use of Artificial Intelligence in
Health Care: 2026 Review Process Guide. June 2026. p. 11 (asking whether the organization performed “pre-
implementation validation testing/baseline testing” to determine whether a tool “performs differently across subgroups
or settings”).
https://digitalassets.jointcommission.org/api/public/content/7bd26620a3e54c0ead2138afa37fc167?v=5f349b78
95 U.S. Food and Drug Administration. Considerations for the Regulation of Generative AI-Enabled Medical Devices.

Discussion paper, 2026, sec. III. https://www.fda.gov/medical-devices/digital-health-center-excellence/considerations-
regulation-generative-ai-enabled-medical-devices-discussion-paper-and-request


© 2026 Federation of State Medical Boards. All rights reserved.                                              Page 45 of 50
for health advice. The role of state medical boards with these tools remains an open question
(see Section IX).96

Generative AI – AI that creates new content, such as text, images, or audio, that resembles the
data it learned from.97

Human in the loop – A licensed clinician’s involvement in an AI tool’s work. In this report, the
term means prospective review: the clinician reviews the tool’s output and decides before it takes
effect for the patient. Oversight that takes place alongside or after the tool’s actions – review of
cases the tool flags as exceptions, timely review soon after the tool acts, and audit of a sample of
cases – is human on the loop. A human in the loop is a meaningful safeguard only when the
clinician has the time, information, and authority to catch and correct errors.98 An autonomous
clinical function does not have a human in the loop in this sense; it has a human on the loop.

Human on the loop – A licensed clinician’s supervision of an AI tool that acts without prospective
review. The clinician does not approve each action before it takes effect, but oversees how the
tool performs – through review of cases the tool flags as exceptions, timely review soon after the
tool acts, audit of a sample of cases, and monitoring results – and has the authority to correct,
escalate, pause, or stop the tool. This is the oversight this report requires for an autonomous
clinical function: the accountable licensee(s) named in the clinical oversight arrangement serve
as the human on the loop (see Section VI). A human on the loop is a meaningful safeguard only
when the supervision is competent supervision.

Independent clinical judgment – A licensee’s own assessment of a patient’s situation and of
what should be done, reached by reviewing the relevant information rather than relying primarily
on an AI tool’s output.

Independent evaluator – A qualified person or organization, free of conflicts of interest with the
model developer, the product developer, and the deploying organization, that tests an AI tool or
verifies the results reported for it. Independent evaluators should meet published minimum
qualifications. Product developers should bear the cost of independent evaluation.99

Interstate compact – An agreement among states, enacted by each participating state’s
legislature, that binds them to shared rules. The stand-alone compact this report recommends
would set a shared standard for evaluating AI tools and establish the shared registry, while each
state keeps its authority over the practice of medicine (see Section IV).




96 Compare the definitions of “general-purpose AI model” and “general-purpose AI system” in Regulation (EU)

2024/1689 (Artificial Intelligence Act), art. 3(63), (66). https://ai-act-service-desk.ec.europa.eu/en/ai-act/article-3
97 U.S. Food and Drug Administration. Considerations for the Regulation of Generative AI-Enabled Medical Devices.

Discussion paper, 2026, sec. III. https://www.fda.gov/medical-devices/digital-health-center-excellence/considerations-
regulation-generative-ai-enabled-medical-devices-discussion-paper-and-request
98 Staff of Virginia’s Joint Commission on Technology and Science concluded that their study “challenges the

assumption that having a ‘human in the loop’ constitutes a sufficient safeguard against AI harms, unless it accounts
for the ways in which both humans and AI mutually shape the opportunities and risks of this emerging technology.”
Joint Commission on Technology and Science staff. Limited Study: AI in Healthcare (October 2025).
https://dls.virginia.gov/commissions/jcots/materials/limited_study_ai_healthcare_2025.pdf
99 FDA, Considerations for the Regulation of Generative AI-Enabled Medical Devices (2026), sec. V (asking whether

“qualified, independent third parties” might help). https://www.fda.gov/medical-devices/digital-health-center-
excellence/considerations-regulation-generative-ai-enabled-medical-devices-discussion-paper-and-request


© 2026 Federation of State Medical Boards. All rights reserved.                                           Page 46 of 50
Large language model (LLM) – A type of AI model trained on large amounts of text that learns
patterns in language and uses them to generate responses, for tasks such as summarizing,
translating, and answering questions.100

Licensee (licensed clinician) – A physician or other health care professional who holds a license
from a state licensing board.101

Listing (registry listing) – The registry’s record that a specific AI tool has completed the required
steps to perform a specific clinical function, with its limits, where it is deployed, and its accountable
licensee(s). A listing is not a license, a credential, or an endorsement, and does not by itself show
that a tool performs safely in a particular setting. A listing can be paused and later returned to
active status (see Section IV).

Model card – A short, standardized summary of an AI model or tool that describes its intended
use, how it was tested, how it performs, and its known limitations (see Section II).

Model developer – The company that trains a foundation model or other underlying AI model on
which clinical products are built. Changes to the underlying model may be made by the model
developer rather than by the company that built the clinical product.102

Near miss – An event in which an AI tool’s error or malfunction could have harmed a patient but
was caught, or by chance did not cause harm.103

Pause – A temporary halt to an AI tool’s autonomous performance of a clinical function while a
problem is investigated and corrected. A pause may be a full stop or, where clinician review can
contain the risk, a step-down in which a clinician reviews every action before it takes effect, so
that care continues (see Section VI).

Pilot – The supervised deployment and testing of an AI tool for a set term within a regulatory
sandbox (see Regulatory sandbox).

Practice of medicine – Defined by each state’s Medical Practice Act, and generally including
diagnosing, treating, prescribing for, or otherwise managing a person’s disease or condition. This
report treats a function that is the practice of medicine when a physician performs it as the practice
of medicine when an AI tool performs it – the test is the function, not the label.104


100 U.S. Food and Drug Administration. Considerations for the Regulation of Generative AI-Enabled Medical Devices.

Discussion paper, 2026, sec. III. https://www.fda.gov/medical-devices/digital-health-center-excellence/considerations-
regulation-generative-ai-enabled-medical-devices-discussion-paper-and-request
101 Compare the definition of “licensee” in Federation of State Medical Boards. Guidelines for the Structure and

Function of a State Medical and Osteopathic Board. April 2024. p. 6.
https://www.fsmb.org/siteassets/advocacy/policies/guidelines-for-structure-function-of-state-medical-and-osteopathic-
board.pdf
102 U.S. Food and Drug Administration. Considerations for the Regulation of Generative AI-Enabled Medical Devices

(2026), noting that for devices built on third-party foundation models, “changes to the underlying model may be
initiated by the foundation model developer rather than the device manufacturer.” https://www.fda.gov/medical-
devices/digital-health-center-excellence/considerations-regulation-generative-ai-enabled-medical-devices-discussion-
paper-and-request
103 Agency for Healthcare Research and Quality. Near Miss. PSNet Glossary (“An event or situation that did not

produce patient injury, but only because of chance.”). https://psnet.ahrq.gov/glossary/near-miss; see also Agency for
Healthcare Research and Quality. About Common Formats (near misses are “patient safety events that did not reach
the patient”). https://pso.ahrq.gov/common-formats/about
104 See the model definition of “practice of medicine” in Federation of State Medical Boards. Guidelines for the

Structure and Function of a State Medical and Osteopathic Board. April 2024. p. 7.


© 2026 Federation of State Medical Boards. All rights reserved.                                          Page 47 of 50
Product developer – The company that builds a clinical application on an AI model – for example,
by adapting the model for a clinical task, designing the interface patients or clinicians use, and
setting the tool’s intended use. A product developer may also be the manufacturer of a medical
device regulated by the FDA.105

Prospective review – Review by a licensed clinician of an AI tool’s output before it takes effect
for the patient, such as approving a prescription renewal before it is sent to a pharmacy.

Registrant – The organization that has registered with the state medical board (or its designated
agency) as the deployer of an autonomous clinical AI tool. Product developers and accountable
licensees are identified in the registration but are not registrants. In a participating state, a
deploying organization may register once through the shared registry. Registration is a condition
of lawful deployment, not an approval of the tool.

Registry – In the framework for oversight described in Section IV, a shared record of AI tools
listed for specific clinical functions, showing each tool’s limits, the model version and
configurations evaluated, where it is deployed, and the product developer(s), deploying
organization(s), and accountable licensee(s) for each deployment. Product developers, deploying
organizations, and licensees would report adverse outcomes, adverse events, and near misses
to it, and boards could consult it when a complaint comes in.

Regulatory mitigation agreement – In Utah, an agreement between a participant, the state’s
Office of Artificial Intelligence Policy, and a relevant state agency that allows the participant to use
AI technology despite a law or rule that might otherwise stand in the way, on stated terms such
as cure periods, reduced fines, reporting requirements, and safeguards.106

Regulatory sandbox – A state program that lets a company test an AI tool for a limited time and
on a limited basis under modified rules, subject to safeguards and oversight. Participation in a
sandbox is not an endorsement or validation of the tool.107

Revalidation – Retesting an AI tool after a significant change to the tool, its underlying model, or
its setting of use, or after drift is detected, to confirm that it still performs safely and effectively.
Revalidation should be proportionate to the change.108

Sequestered test cases – Test cases that an independent evaluator holds back from developers
and reuses only within limits, so that a tool cannot be tuned to them and its results reflect how it
handles cases it has not seen (see Section VIII).

Standard of care – The level of care a reasonably prudent licensed clinician would provide in the
same or similar circumstances, as defined by the law of each state. It is the benchmark this report
sets for an autonomous clinical function: the tool should perform at or above the standard that



https://www.fsmb.org/siteassets/advocacy/policies/guidelines-for-structure-function-of-state-medical-and-osteopathic-
board.pdf
105 See the definition of “manufacturer” in 21 C.F.R. § 803.3, which includes a person who “initiates specifications for

devices that are manufactured by a second party for subsequent distribution by the person initiating the
specifications.” https://www.ecfr.gov/current/title-21/section-803.3
106 Utah Code § 13-72-101(18). https://le.utah.gov/xcode/Title13/Chapter72/13-72-S101.html
107 Compare Tex. Bus. & Com. Code § 553.001(3), as added by H.B. 149, 89th Leg., R.S. (2025),

https://capitol.texas.gov/tlodocs/89R/billtext/pdf/HB00149F.pdf, and Utah Code tit. 13, ch. 72.
108 Agarwal AA, et al. After Clearance — Continuous Monitoring as the Foundation of Clinical AI Oversight. NEJM AI

2026;3(8). https://doi.org/10.1056/AIe2600807


© 2026 Federation of State Medical Boards. All rights reserved.                                            Page 48 of 50
applies to a licensed clinician performing the same clinical function, assessed in the setting of
use.

Step-down – A form of pause in which an AI tool continues to operate but a clinician reviews
every action before it takes effect, so that care continues while a problem is investigated and
corrected (see Pause).

Structured evaluation program – A standing program, other than a regulatory sandbox, through
which an AI tool could complete supervised deployment under the same published minimum
standards. This report anticipates that such a program could, in time, take the place of sandboxes
(see Sections IV and V).

Supervised deployment – The stage of the framework in which an AI tool performs its clinical
function under close clinician supervision in the setting where it will be used, gaining
independence in stages as it meets pre-specified performance thresholds. Its purpose is to gather
evidence. Today it takes place mainly as a pilot in a regulatory sandbox (see Sections IV and V).




© 2026 Federation of State Medical Boards. All rights reserved.                        Page 49 of 50
                                        Appendix B. Workgroup Members

2026–2027 Members

Stephanie Loucka, JD (Chair), State Medical Board of Ohio
Jorge Alsip, MD, MBA, FACEP, Alabama Medical Licensure Commission
David Blumenthal, MD, MPP, Harvard T.H. Chan School of Public Health
Zachary Boyd, PhD, Utah Office of Artificial Intelligence Policy
Geoffrey Crawford, MD, MS, Elevance Health
Carol Cronin, MSW, MSG, Patient Safety Action Network
Takeisha C. Davis, MD, MPH, New Orleans East Hospital (LCMC Health)
Chris DeRienzo, MD, MPP, American Hospital Association
Esteban Gershanik, MD, MPH, MMSc, Louisiana Department of Health
Jennifer Goldsack, MBA, American Medical Association
Sejal Hathi, MD, MBA, Stanford University School of Medicine
Kurt Herzer, MD, PhD, Anthropic
Jonathan Olsen, DO, FAAI, Utah Division of Professional Licensing
Lucy Orr-Ewing, Coalition for Health AI
Bakul Patel, MBA, MSc, Google
Denise Pines, MBA, Osteopathic Medical Board of California
Joseph Polizzi, DO, FAAFP, American Osteopathic Association
Ram Raju, MD, MBA, FACS, FRCS, New York State Board for Medicine
Mark Sendak, MD, MPP, Vega Health
Sarvam TerKonda, MD, Mayo Clinic
Amie White, MS, Colorado Medical Board
Sherif Zaafran, MD, FASA, Texas Medical Board (FSMB Board of Directors Liaison)

Ex Officio Members

Christy Valentine Theard, MD, MBA, FSMB Chair
Mark B. Woodland, MS, MD, FACOG, FSMB Chair-Elect
Humayun “Hank” Chaudhry, DO, MS, MACP, FRCP, FSMB President and CEO

FSMB Staff

Frank Meyers, JD, Director, Regulatory Innovation and Member Services
Mark Staz, MA, Chief Policy Officer

State medical board or organizational affiliations are listed for identification purposes only and do not
imply endorsement of any draft or final version of this report.



© 2026 Federation of State Medical Boards. All rights reserved.                                   Page 50 of 50
