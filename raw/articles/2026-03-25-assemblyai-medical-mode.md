---
title: "Introducing Medical Mode"
type: article
publisher: AssemblyAI
url: https://www.assemblyai.com/blog/introducing-medical-mode
published: 2026-03-25
---

META [('description', "Today we're releasing Medical Mode, built to deliver significantly better accuracy on medical terminology."), ('og:description', "Today we're releasing Medical Mode, built to deliver significantly better accuracy on medical terminology."), ('twitter:description', "Today we're releasing Medical Mode, built to deliver significantly better accuracy on medical terminology.")] []
 Introducing Medical Mode: Purpose-built accuracy for medical terminology | AssemblyAI   
 New AssemblyAI-STT-3.7: Next-generation transcription models. 
Learn more about AssemblyAI-STT-3.7 →  
 New AssemblyAI-TTS-1.1: Natural, watermarked text-to-speech in 25 languages. 
Learn more about AssemblyAI-TTS-1.1 →  
 Partner Run AssemblyAI in your own AWS account with SageMaker. 
Learn more about AssemblyAI on Amazon SageMaker AI →    
           x    
     Close menu      
  Products     
platform 
Platform overview 
Models, APIs, and infrastructure in one place. Build voice into any product, on any stack.   
transcribe 
  Pre-recorded Speech-to-Text API   Realtime Speech-to-Text API   Sync Speech-to-Text API    
understand 
  Speech Understanding API   Guardrails and Safety   LLM Gateway    
interact 
  Dictation API   Text-to-Speech API new   
apps 
  Blurt      
inference 
  Self Hosted  Voice AI Cloud          
  Solutions     
use cases 
  Voice Agents   AI Notetakers   Call Analytics   Healthcare   Dictation   Agent Assist    
segments 
  Enterprise The Voice AI platform enterprises trust at scale  Startups Start building with $50 in free credits  Partners Integrate, resell, or build on AssemblyAI   
languages 
  All 99 languages →             
  Customers     
customers 
All customer stories 
Top Voice AI companies are building with Assembly.   
customers 
  All Stories  Zoom  Siro           
  Developers     
benchmark 
Voice Standard Bench 
Pick the right LLM for your transcripts. Every LLM Gateway model, scored on real voice tasks for performance, cost and speed.   
resources 
  Documentation  API Reference  Cookbooks  Support  Changelog  Status           
  Resources     
Latest Release 
Text-to-Speech API 
AssemblyAI-TTS-1.1 is built for voice agents, on live calls. It sounds natural, speaks 25 languages, and keeps callers on the line.   
resources 
  Blog  Partners  Research  Benchmarks  Security            Playground  Pricing  
Contact us
 Get started Log in          
  Products  Solutions  Customers  Developers  Resources  Playground  Pricing     
Contact us
 Log in Get started    
Get started
platform 
Platform overview  
Models, APIs, and infrastructure in one place. Build voice into any product, on any stack.     
transcribe 
  Pre-recorded Speech-to-Text API   Realtime Speech-to-Text API   Sync Speech-to-Text API    
understand 
  Speech Understanding API   Guardrails and Safety   LLM Gateway         
interact 
  Dictation API   Text-to-Speech API new   
apps 
  Blurt     
inference 
  Self Hosted  Voice AI Cloud         
use cases 
   Voice Agents     AI Notetakers     Call Analytics     Healthcare     Dictation     Agent Assist     
segments 
   Enterprise  The Voice AI platform enterprises trust at scale   Startups  Start building with $50 in free credits   Partners  Integrate, resell, or build on AssemblyAI   
languages 
   All 99 languages →        
customers 
All customer stories 
Top Voice AI companies are building with Assembly.   See all stories    
Zoom leverages AssemblyAI to help advance its AI research and development.  Read the story  
Siro achieves a 90% reduction in customer complaints and support tickets.  Watch the video     
benchmark 
Voice Standard Bench  
Pick the right LLM for your transcripts. Every LLM Gateway model, scored on real voice tasks for performance, cost and speed.       
resources 
  Documentation  API Reference  Cookbooks  Support  Changelog  Status            
Latest Release 
Text-to-Speech API  
AssemblyAI-TTS-1.1 is built for voice agents, on live calls. It sounds natural, speaks 25 languages, and keeps callers on the line.   Learn more      
resources 
  Blog  Partners  Research  Benchmarks  Security              
    Releases & Updates    
 Introducing Medical Mode: Purpose-built accuracy for medical terminology  
Today we're releasing Medical Mode, built to deliver significantly better accuracy on medical terminology.      
Written by 
Madison Bernstein  
Published on 
25 March 2026    
 TWITTER LINKEDIN       
  Why general-purpose ASR falls short in clinical settings  
  How it works  
  Measuring What Matters  
  Available in 4 languages  
  Uplift from Medical Mode  
  Clinical-grade accuracy, enterprise-grade compliance&nbsp;  
  Built for how healthcare teams work  
  Get started       
Update, November 17, 2026: Universal-3 Pro was deprecated on November 17, 2026, and AssemblyAI-STT-3.7 replaces it as our flagship pre-recorded model. Medical Mode can be used with all of our pre-recorded STT models. Universal-3 Pro Streaming has been retired, and requests to it are routed to Universal-3.6 Pro Realtime. See the AssemblyAI-STT-3.7 migration guide and model versions and deprecations.
Today we're releasing Medical Mode, built to deliver significantly better accuracy on medical terminology.
Why general-purpose ASR falls short in clinical settings
Speech recognition has become remarkably accurate. On most audio, the best models produce transcripts that are essentially correct. But "essentially correct" has a specific failure mode in medicine: the errors concentrate on the words that matter most – medicine names, dosage and clinical diagnosis.
A general-purpose model will transcribe a 30-minute clinical consult at 95%+ accuracy overall while getting "hydrochlorothiazide" wrong every time. This is a worse problem than it appears. Most healthcare AI products — AI scribes, ambient documentation, clinical summarizers — feed transcripts into an LLM to produce structured output: SOAP notes, discharge summaries, referral letters. If the transcript says the wrong drug name, the LLM faithfully structures the wrong drug name. Errors don't attenuate through the pipeline. They propagate.
Medical Mode breaks the chain by catching the errors before they get the chance to propagate.
How it works
Medical Mode enhances the recognition of medical entities, boosting accuracy for drug names, procedures, and clinical terminology. It maintains consistent terminology and formatting throughout the transcript by automatically understanding the conversation context. Medical Mode maintains Universal-3 Pro's core characteristics, including noise handling, accent robustness, and multilingual recognition.
Drug name and concentration
Drug name and concentration:
        Play
        1x
        0:00
      0:00
The correct spelling is Humalog, a specific brand of rapid-acting insulin where the concentration designation U-100 is critical for safe insulin administration.
Drug nomenclature
Drug nomenclature:
        Play
        1x
        0:00
      0:00
"Lispro Humalog" is phonetically correct, but it overlooks a small yet important medical writing convention: the generic name should come first, with the brand name following in parentheses, written as Lispro (Humalog).
Medical Mode pushes transcription accuracy even further across medical entities, building on Universal-3 Pro's already strong handling of dates, times, drug names, and dosages.
Medical time formatting
Medical time formatting:
        Play
        1x
        0:00
      0:00
The correct format is 0800, with a numeric zero, following the universal healthcare convention of using 24-hour time notation to eliminate AM/PM confusion and prevent medication timing errors.
Medical Mode works across both Universal-3 Pro and Universal-3 Pro Streaming. Activation is a single parameter:
Pre-recorded:
base_url = "https://api.assemblyai.com"
headers = {"authorization": "<YOUR_API_KEY>"}
data = {
   "audio_url": "https://assembly.ai/lispro",
   "language_detection": True,
   "speech_models": ["universal-3-pro", "universal-2"],
   "domain": "medical-v1"
}
Streaming: 
YOUR_API_KEY = "YOUR-API-KEY"  # Replace with your actual API key
CONNECTION_PARAMS = {
   "sample_rate": 16000,
   "speech_model": "u3-rt-pro",
   "domain": "medical-v1"
}
Measuring What Matters
Word Error Rate (WER) is the standard metric for speech recognition, but it has a fundamental limitation: it treats all words equally. A missed filler word like “um” carries the same penalty as transcribing “hydrochlorothiazide” as “hydrocortisone.” A model can achieve excellent WER while getting every drug name wrong.
We evaluate Medical Mode with two methods designed for clinical transcription:
1. Side-by-side quality comparison using LLM judge
Side-by-side comparison by human transcriptionists is the gold standard for quality assessment, and we scale this by using a powerful LLM (Anthropic’s Claude Sonnet 4.6 with extended thinking). The LLM is presented with two unlabeled transcripts of the same audio — one from Medical Mode, one from a competing medical transcription model — in random order, alongside the ground-truth reference. The LLM judges which transcript is of higher quality as a medical transcript, or declares a tie. We then calculate Medical Mode’s win rate across all samples.
2. Missed Entity Rate (MER) on medical terms
MER measures accuracy specifically on medical entities — drug names, conditions, procedures — not overall word accuracy. A transcript can have excellent WER and still be unusable for clinical workflows if it gets the medications wrong. MER captures exactly that.
Available in 4 languages
Medical Mode is available in English, Spanish, German, and French for both pre-recorded and streaming STT, with enhanced medical recognition accuracy in each. When you know the spoken language, specify it via the language_code parameter to ensure the best possible accuracy. Otherwise, let the model detect the language automatically. 
Uplift from Medical Mode
Medical Mode reduces the Missed Entity Rate across the board — pre-recorded and streaming, English and multilingual.
Clinical-grade accuracy, enterprise-grade compliance 
The compliance stack is included: HIPAA BAA for any customer who needs it, SOC 2 Type 2, ISO 27001:2022, and PCI DSS v4.0. Pay for what you use, nothing more.
Medical Mode is $0.15/hr as an add-on. With total costs a fraction of what Amazon Transcribe Medical ($4.50/hr) and AWS HealthScribe ($6.00/hr) charge, and better MER accuracy than Deepgram, you get clinical-grade transcription without tradeoffs.
Built for how healthcare teams work
Ambient clinical documentation: Medical Mode on our streaming model means terminology arrives correct in real time — not patched after the fact. For any ambient scribing workflow where a clinician needs an accurate transcript during or immediately after a consult, this is the difference between a tool they trust and one they don't.
AI-powered clinical notes and summaries: Pre-recorded workflows generating SOAP notes, discharge summaries, and referral letters need clean input. Medical Mode reduces the error rate on the terminology that downstream LLMs use to structure clinical output.
Front-office automation: Scheduling calls, insurance verification, front-desk voice agents — these all encounter drug names, provider names, and clinic-specific terminology. Medical Mode handles it without custom keyterm lists.
Multi-speaker clinical conversations: Combine with speaker diarization for provider/patient separation. Telehealth, therapy documentation, any setting where who said what matters as much as what was said.
Get started
Medical Mode is available now.
Playground: Verify accuracy on your own clinical audio before writing a line of code.
Documentation: See the Medical Mode integration guide and add-on reference.
API: Add "domain": "medical-v1" to your existing config. No new API key needed.
For HIPAA BAA setup or enterprise pricing, contact our sales team.   
Topics  
  stroke_full Medical          
Related articles
On-device vs cloud vs self-hosted speech recognition for ambient scribes LEARN MORE    
Best speech-to-text API for AI medical ambient scribes (2026) LEARN MORE    
Healthcare voice agents: how to build one with a signed BAA LEARN MORE         
Unlock the power of
Voice AI  
  Get started    Contact us         
 Platform    Product overview   Pre-recorded Speech-to-Text API   Realtime Speech-to-Text API   Sync Speech-to-Text API   Speech Understanding API   Dictation API   Text-to-Speech API   Guardrails   LLM Gateway   Features   Playground Try it out!  Pricing    
 Solutions    Enterprise   Startups   Conversation Intelligence   Healthcare   Contact Centers   Voice Agents   AI Notetakers   Languages    
 Use Cases    Brand & Media Monitoring   Captioning   Content Repurposing   Compliance Monitoring   Dictation   EdTech   Sales + Revenue Intelligence   Transcription Services    
 Developers    Documentation   API Reference   Cookbooks   Support   Status   Changelog   Reddit   Twitter   Discord    
 Company    About   Security   Careers   Newsroom   Media kit   Customers   Blog   Contact Sales    
 Research    Overview   Universal   Universal-Streaming   Benchmark    
 Robots    pricing.md   models.md    
 Articles    Best speech-to-text APIs & AI models   AI-powered audio/video summaries   What is Automatic Speech Recognition?   Using AI to summarize meeting transcripts   What is speech-to-text?   What are AI voice agents?   What is conversation intelligence?       
© 2026 AssemblyAI Inc.  Terms of Service Privacy Policy Trust Center Subprocessors Do not sell my Personal Information                  
