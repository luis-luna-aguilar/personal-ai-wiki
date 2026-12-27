---
title: "Building Medical Superintelligence | Microsoft AI"
type: source
source_type: article
publisher: microsoft.ai
url: https://microsoft.ai/news/building-medical-superintelligence/
published: 2026-10-22
---

Source 

 Signal magazine
 AI in Action
 Official Microsoft Blog
 Command Line
 Microsoft On The Issues
 Asia
 Canada
 Europe, Middle East and Africa
 Latin America
 The Code of Us

 What's new

 AI

 Innovation

 Digital Transformation

 Sustainability

 Security

 Work & Life

 Diversity & Inclusion

 Unlocked

 Microsoft Responds

 Microsoft 365
 Azure
 Copilot
 Windows
 Surface
 XBOX
 Deals
 Small Business
 Support

 Windows Apps
 Outlook
 OneDrive
 Microsoft Teams
 OneNote
 Microsoft Edge
 Moving from Skype to Teams

 Computers
 Shop XBOX
 Accessories
 VR & mixed reality
 Certified Refurbished
 Trade-in for cash

 XBOX Game Pass Ultimate
 PC Game Pass
 XBOX games
 PC games

 Microsoft AI
 Microsoft Security
 Dynamics 365
 Microsoft 365 for business
 Microsoft Power Platform
 Windows 365
 Small Business
 Digital Sovereignty

 Azure
 Microsoft Developer
 Microsoft Learn
 Support for AI marketplace apps
 Microsoft Tech Community
 Microsoft Marketplace
 Software companies
 Visual Studio

 Microsoft Rewards
 Free downloads & security
 Education
 Gift cards
 Licensing
 Unlocked stories

 View Sitemap

- 

- 
- 
- 
- 
- 
- 
- 
- 
- 

- 

- 

- 

 Log in

- 
- 
- 
- 

- 
- 
- 

 Off

 Accessibility Mode

 Log in

## 
 Building Medical Superintelligence

 Oct 22, 2026
 ·Health
 ·MAI Health Team

 Back to news 

 Share 

## 
 Share this article 
 ×

- 
 LinkedIn (opens in a new tab)

- 
 X (opens in a new tab)

- 
 Facebook (opens in a new tab)

 Article link 

 Copy link 

 Share

What if AI could help clinicians work through a complex medical diagnosis, step by step, and achieve higher accuracy, at lower cost, with fewer medical tests? 

That future is now coming into view. On common presentations to a US emergency department, MAI-DxO – our AI diagnostic system – is 1.7 times more accurate than physicians when evaluated using cases from MIMIC-IV-ED. 

And on medicine’s most complex cases, published in The New England Journal of Medicine, MAI-DxO is more than twice as accurate as physicians using textbooks and the internet – and nearly four times as accurate when they diagnose without those resources. It also manages to do this at half or even one third of the cost, getting to the right diagnosis with fewer tests and procedures. 

Our work is published today in Science.

Read more about our vision for medical superintelligence also published this week in BMJ Digital Health and AI.

## Rethinking How AI is Built and Tested 

AI has the potential to transform health and healthcare, and progress is accelerating rapidly. The challenge now is to build and rigorously evaluate AI systems that translate advances in their clinical reasoning capabilities into meaningful impact. 

Today’s paper, building on earlier work, introduces two foundations for that shift: the Sequential Diagnosis Benchmark (SDBench), which tests step-by-step diagnostic reasoning, and the Microsoft AI Diagnostic Orchestrator (MAI-DxO), our leading AI system on the benchmark. 

Medical licensing exams such as the United States Medical Licensing Exams (USMLEs) are designed to assess physicians’ knowledge – not the realities of making a clinical diagnosis. In these tests, all information is presented upfront and a single answer is selected; in practice, clinicians must build the picture step by step, deciding what to ask, which tests to order and how each new finding changes the likely diagnosis. Such exams have become the common benchmarks for evaluating the performance of health AI.

That’s why we developed SDBench, which evaluates performance across two complementary sets of cases: 304 complex cases taken from The New England Journal of Medicine (NEJM) case proceedings and a set of more typical emergency-department presentations from MIMIC-IV-ED. Each becomes an interactive case in which AI models and/or physicians start with limited information and choose what to request next. The benchmark measures diagnostic accuracy, evidence requested and estimated test costs – assessing both the answer and the path taken. 

We built MAI-DxO and tested it within SDBench. Rather than relying on one model for an immediate answer, it operates like a panel of virtual physicians: each proposing diagnoses, selecting useful questions or tests, and challenging the emerging view. MAI-DxO coordinates this exchange over several rounds of debate, updating its assessment as evidence arrives and weighing each test’s likely value against its cost. 

What we found: 

- On complex NEJM cases, MAI-DxO achieved 83% diagnostic accuracy. Physicians achieved 22% without external reference resources and 36% with them, making MAI-DxO about 3.7 and 2.3 times more accurate, respectively. 

- On more typical emergency-department cases from MIMIC-IV-ED, MAI-DxO achieved 80% accuracy versus 47% for physicians – more than 1.7 times higher. 

- When optimised more heavily for cost, MAI-DxO performance remained strong while choosing more cost-effective workups. On NEJM cases, one configuration achieved 81% accuracy at less than half the cost of comparative systems. 

- Across both datasets, no other human or AI approach was both more accurate and less costly than MAI-DxO. 

- These gains persisted – and improved – when we repeated the evaluation with newer models, including GPT-5.5, without changing the orchestration method, suggesting the approach is not tied to one model generation. 

We are open-sourcing SDBench for select NEJM cases – including the benchmark, Gatekeeper, Judge and cost-estimation code – so researchers can reproduce the evaluation, test other models, and challenge or extend the findings.

Explore SDBench

## From Better Diagnosis to Better Care 

Diagnosis is only one part of the care journey. Better care also requires keeping pace with medical knowledge, selecting the right treatment, understanding change over time, and supporting choices that reflect a person’s values and access to care. The opportunity is to unite these capabilities into a standard of care not widely available today. In Medical superintelligence: foundations and aspirations, published in BMJ Digital Health and AI, we explore what it would take for AI to support this broader vision – and ultimately exceed the capabilities of today’s strongest clinical teams and health systems. 

Sequential diagnosis offers an early example: AI physicians collaborating, challenging assumptions and refining their clinical reasoning as evidence emerges. Our ambition is to build AI that connects knowledge, context and decisions across the care journey – not simply excels at one clinical task. Through our collaboration with Mayo Clinic, we aim to combine frontier AI, clinical expertise and longitudinal multimodal data to build systems for the complexity and diversity of real-world care. 

## Testing in the Real World 

Benchmarks matter, but the true test is performance in real clinical environments. Through a new partnership with Beth Israel Deaconess Medical Center in Boston, we will evaluate clinical reasoning capabilities across different hospital settings. In a prospective study, patients will interact with the system directly, with performance measured against physicians’ independent assessments. Working alongside clinical teams will show where the technology succeeds, where it falls short and how it can fit into busy workflows. 

## Health at Microsoft 

Rapid advances in medical AI are opening new possibilities for patients and clinicians. To turn this progress into practical impact, we are bringing together health teams from across Microsoft – including scientists from Microsoft Research and the teams behind products like Dragon Copilot and PowerScribe – into an integrated effort at Microsoft AI. Working together, we will accelerate the delivery of trusted AI systems that drive better clinical outcomes and care experiences. 

## Related stories

## 
 Health Check: How People Use Copilot for Health 

 Mar 10, 2026

## 
 Our values in operation: Health 

 Jun 2, 2026

## 
 Introducing Copilot Health 

 Mar 12, 2026

The video could not be played. Use the play button to retry.

## 
- 
- 
- 
- 
- 
## 
- 
- 
- 
- 
- 
- 
- 
- 
- 
## 
- 
- 
- 
- 

- 
- 
- 

## Data & privacy

Manage your Microsoft AI model-service data.

 Export your data
 Download a JSON copy of your conversations, messages, media references, and feedback.

 Delete all your data
 Permanently remove your conversations, media, and service account data.

This permanently deletes your shared model-service conversations, messages, generated images and audio, shared links, feedback, and service account information. This action cannot be undone. Your Microsoft account and data in other Microsoft products will not be deleted.

We recommend exporting your data first.

 Cancel
 Delete everything

Your stored service data has been removed. Select Reload page to explicitly start a fresh service account and continue using Microsoft AI. Your Microsoft sign-in is unchanged.

 Reload page

 Data & privacy
 Delete all your data?
 Data deleted
 Export your data
 Exporting...
 Model activity is paused for data deletion. Open Data & privacy from your profile menu to continue.
 Preparing your data export.
 Data exported. Your download is ready.
 Deleting your data. Please wait. Closing the page does not cancel a deletion already received by the service.
 Starting a fresh service account.
 Deletion has not been confirmed. Retry to continue the same deletion request. Do not start a new one.
 Retry deletion
 Delete everything
 Close
 Cancel
 The data service did not respond in time. An accepted deletion may still be running. Use Retry deletion to continue the same request.
 The data service is currently unavailable. Please try again later.
 Your data could not be exported. Please try again later.
 A fresh service account could not be confirmed. Select Reload page to try again.
 Deletion recovery could not be saved or read in this browser. Check browser storage permissions and reopen this dialog. No new deletion will be started without a saved retry identifier.
 A data operation is running in another tab. Continue there, then reopen this dialog.
 This browser cannot safely coordinate deletion across tabs. Please use a current browser.
 Your sign-in needs attention. Close this dialog and sign in again before retrying.

 Surface Laptop Ultra 
 Surface Pro 
 Surface Laptop 
 Surface RTX Spark Dev Box 
 Explore Copilot 
 Explore Microsoft products 
 Windows 11 apps 

 Account profile 
 Download Center 
 Microsoft Store support 
 Returns 
 Order tracking 
 Certified Refurbished 
 Why buy from Microsoft Store 
 Flexible Payments 

 Microsoft in education 
 Devices for education 
 Microsoft Teams for Education 
 Microsoft 365 Education 
 How to buy for your school 
 Educator training and development 
 Deals for students and parents 
 AI for education 

 Microsoft AI 
 Microsoft Security 
 Dynamics 365 
 Microsoft 365 
 Microsoft Power Platform 
 Microsoft Teams 
 Microsoft Copilot 
 Small Business 

 Azure 
 Microsoft Developer 
 Microsoft Learn 
 Support for AI marketplace apps 
 Microsoft Tech Community 
 Microsoft Marketplace 
 Software companies 
 Visual Studio 

 Careers 
 About Microsoft 
 Company news 
 Privacy at Microsoft 
 Investors 
 Diversity and inclusion 
 Accessibility 
 Sustainability 

 English (United States)

 Your Privacy Choices

 Consumer Health Privacy

 Sitemap
 Contact Microsoft
 Privacy 
 Manage cookies
 Terms of use
 Trademarks
 Safety & eco
 Recycling
 About our ads
