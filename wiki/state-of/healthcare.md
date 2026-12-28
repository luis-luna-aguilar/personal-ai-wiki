---
title: State of Healthcare
type: state-of
domains: [healthcare]
tags: []
as_of: 2026-12-16
sources: [legacy-ai-tools-roadmap-xlsx, dragon-copilot-launch, hippocratic-ai-homepage, tempus-homepage, zocdoc-zo, open-evidence-homepage, konko-kora-homepage, elevenlabs-scribe, 2026-06-16-metalearn-mystery-fatigue-ai, midjourney-medical-scanner-2026-06, ai-healthcare-triage-doctronic-2026-05, mistral-document-ai, bfl-flux-3-2026-07-24, ainews-spacexai-grok-46-and-grok-bot-2026-08-13, lion-ai-meddecider-27b, maziyarpanahi-openmed, artificial-analysis-healthbench-2026-11, ainews-healthbench-leaderboards-2026-10-21, nolla-visual-medicine-benchmark, openai-chatgpt-for-healthcare-2026-11-16, openai-computer-use-healthcare-2026-11-16, medgemma-2-launch, ainews-mai-transcribe-medgemma-2026-12-04, 2026-10-22-building-medical-superintelligence-microsoft-ai, 2026-10-22-mustafasuleyman-2113332931423039945, 2026-11-02-hippocratic-polaris-6-ultra, 2026-12-03-openevidence-enterprise, 2026-10-22-microsoft-mai-dxo-verge, 2026-12-27-futureclinic-home, 2026-10-26-usamasyed-2114735275242832202, 2026-03-25-assemblyai-medical-mode, 2026-12-27-assemblyai-pricing]
---

# State of Healthcare

Current state of AI in healthcare — clinical documentation, medical knowledge tools, patient-access operations, and healthcare-specific agent products. Organized by subcategory.

**Maps:** [Evals and benchmarks map](../concepts/evals-and-benchmarks-map.md), [Trends map](../trends/trends-map.md), [Training map](../training/training-map.md).

## Subcategories

### Medical imaging infrastructure

- **Midjourney Medical Scanner** — prototype full-body ultrasonic CT / ultrasound system; source coverage reports 358,000 ultrasonic elements, large reconstruction workloads, planned spa-like San Francisco deployment, and explicit caveats around FDA path, clinical validation, privacy, and overdiagnosis *(as of 2026-06-18)*

### Healthcare triage and patient operations

- [AI-assisted healthcare triage](../use-cases/ai-assisted-healthcare-triage.md) — prescription-renewal and patient-side self-triage workflows where AI does first-pass recommendation or question generation while clinicians retain final judgment *(as of 2026-05-31)*
- **Google ResidencyRL** — RL-trained Gemini 3.5 Flash over 49,870 simulated telehealth encounters; diagnostic accuracy under adversarial conditions rose from 81% to 88%, missed red flags down 31%; known only via a secondary summary thread, no primary Google writeup yet *(as of 2026-08-13)*
- **Microsoft MAI-DxO** — Microsoft's own diagnostic system, published in Science: about 83% on complex NEJM cases against 36% for generalists with references (22% without), and 80% against 47% on emergency cases, at lower estimated test cost; Microsoft's own benchmark, past cases only, not a product *(as of 2026-10-22)*
- **FutureClinic**: US telehealth by text, also reachable from your own AI assistant; the AI only collects the history and a licensed doctor makes every medical decision. Doctors set prices, typically $25-100 a consultation; 39 states and DC; Y Combinator backed *(as of 2026-12-27)*

### Clinical agent benchmarks

- [ClinicianBench](../benchmarks/clinicianbench.md) — GPT-6.3 Astra leads at 47% with tools *(as of 2026-12-16)*

### Healthcare AI

- [Dragon Copilot](../tools/dragon-copilot.md) — Microsoft's clinician-facing voice assistant for documentation, retrieval, and healthcare workflow automation *(as of 2026-04-22)*
- [Hippocratic AI](../tools/hippocratic-ai.md) — safety-checked voice agents for patient calls; Polaris 6 Ultra plans speech mid-sentence; Polaris 6.0 ships in four tiers, Ultra to Nano *(as of 2026-11-02)*
- [Tempus](../tools/tempus.md) — larger clinical-data and precision-medicine platform with AI workflow surfaces *(as of 2026-04-22)*
- [Zo](../tools/zo.md) — Zocdoc's patient-access and scheduling phone assistant *(as of 2026-04-22)*
- [OpenEvidence](../tools/open-evidence.md) — medical answers for doctors; free enterprise deployment with EHR integration for US practices, over 500 health systems and provider groups (company figure) *(as of 2026-12-03)*
- [Kora](../tools/kora.md) — healthcare operations assistant for scheduling and patient-service workflows *(as of 2026-04-22)*
- [OpenMed](../tools/openmed.md) — open-source, local-first SDK for clinical NER and PII de-identification on laptops, phones, browsers, and self-hosted services; Apache-2.0 *(as of 2026-10-19)*
- [ChatGPT for Healthcare](../tools/chatgpt-for-healthcare.md) — OpenAI's governed healthcare workspace and free ChatGPT for Clinicians tier: computer-use agents across EHRs and payer portals, cited clinical search, 20+ plugins, and a healthcare model configuration in the API; in production at CVS Health and Cigna *(as of 2026-11-16)*

### Domain-specialized models

- [MedDecider-27B](../models/meddecider-27b.md) — open-weight medical decision model returning calibrated probabilities for note checks, trial eligibility, and exam questions; passes every Polish medical licensing exam session 2008–2026; research use, CC BY-NC *(as of 2026-10-19)*
- **MedGemma 2** — Google; open medical models (26B with 4B active, and a small offline E4B) built on Gemma 4 that call health-record tools natively *(as of 2026-12-03)*

### Medical-knowledge benchmarks

- [HealthBench](../benchmarks/healthbench.md) — OpenAI's physician-graded medical-conversation benchmark, run by Artificial Analysis; length-adjusted leaders in a run that predates Claude 5.6: Sonnet 5.5 (general, 62.1%) and [Claude Fable 5.2](../models/claude-fable-5-2.md) (clinician, 68.1%); DeepSeek V4.1 Flash close on general at a sixteenth of the cost *(as of 2026-11-24)*
- [Nolla Visual Medicine Benchmark](../benchmarks/nolla-visual-medicine-benchmark.md) — diagnosis from clinical photos and simulated patient interviews, scored against physicians; Gemini 4 Argon led image-only (46.5%; since deprecated), Claude Fable 5.2 led interviews (86.4%); both beat a mostly out-of-specialty physician cohort *(as of 2026-11-25)*

### Document intelligence

AI products specialized for extracting, structuring, querying, or reasoning over documents, PDFs, forms, and tables — as distinct from general clinical or patient-facing tools.

- [Mistral Document AI](../tools/mistral-document-ai.md) — Mistral; document-intelligence product for extracting and structuring information from PDFs, forms, and enterprise document flows *(as of 2026-04-22)*

### Speech to text

- [ElevenLabs Scribe](../tools/elevenlabs-scribe.md) — enterprise-oriented transcription stack with relevance for medical and operational documentation workflows *(as of 2026-04-22)*
- **AssemblyAI Medical Mode**: transcription add-on that better catches drug names, procedures and clinical terms, in English, Spanish, German and French; $0.15 per audio hour on top of the base price *(as of 2026-03-25)*

### Patient-side AI

- Frontier models of June 2026 (Claude Opus 4.8, GPT-5.5) + a structured investigation process are documented to match or exceed PCP visits for ambiguous multi-system symptoms *(as of 2026-06-16)*
- See use case: [AI-Assisted Personal Health Investigation](../use-cases/ai-personal-health-investigation.md)
- **Health in ChatGPT** — OpenAI's U.S. rollout connecting Apple Health and supported medical records into ChatGPT; connected health data gets additional encryption, is excluded from foundation-model training and ad targeting, per OpenAI built on substantial physician review *(as of 2026-07-22)*

## Recent changes

- [2026-12-16] Added ClinicianBench.
- [2026-12-03] OpenEvidence opened free EHR-integrated deployment to every US health system and practice.
- [2026-12-03] Added MedGemma 2 open medical models.
- [2026-11-25] Added the Nolla Visual Medicine Benchmark, the first image-diagnosis benchmark and the first with a physician comparison: Gemini 4 Argon leads photos, Claude Fable 5.2 leads simulated interviews, and specialists inside their own field reportedly still win.
- [2026-11-24] Added HealthBench, the first medical-knowledge benchmark on the dashboard: Sonnet 5.5 leads the general set and Fable 5.2 the clinician set on Artificial Analysis' length-adjusted scores, and the length adjustment alone moves Opus 5.5 from first to mid-table.
- [2026-11-16] Added [ChatGPT for Healthcare](../tools/chatgpt-for-healthcare.md): OpenAI brings computer-use agents, cited clinical search and 20+ plugins to healthcare teams; its API healthcare configuration of GPT-6.2 Astra reports 74.4% on HealthBench Professional with search.
- [2026-11-02] Hippocratic AI releases Polaris 6 Ultra for its patient-facing voice agents.
- [2026-10-26] Added FutureClinic.
- [2026-10-22] Added MAI-DxO's results on complex NEJM cases.
- [2026-10-22] Added MAI-DxO's emergency-department results.

## Sources

- [AI Tools & Roadmap legacy workbook](../sources/notes/legacy-ai-tools-roadmap-xlsx.md)
- [Microsoft Dragon Copilot launch](../sources/articles/dragon-copilot-launch.md)
- [Hippocratic AI official page](../sources/articles/hippocratic-ai-homepage.md)
- [Tempus official page](../sources/articles/tempus-homepage.md)
- [Zocdoc Zo launch](../sources/articles/zocdoc-zo.md)
- [OpenEvidence official page](../sources/articles/open-evidence-homepage.md)
- [Konko Kora official page](../sources/articles/konko-kora-homepage.md)
- [ElevenLabs Scribe speech-to-text page](../sources/articles/elevenlabs-scribe.md)
- [AINews — SpaceXAI Grok 4.6 and Grok Bot (Google ResidencyRL)](../sources/newsletters/ainews-spacexai-grok-46-and-grok-bot-2026-08-13.md)
- [MedDecider-27B model card](../sources/repos/lion-ai-meddecider-27b.md)
- [OpenMed GitHub repository](../sources/repos/maziyarpanahi-openmed.md)
- [Artificial Analysis — HealthBench leaderboards](../sources/articles/artificial-analysis-healthbench-2026-11.md)
- [AINews — HealthBench leaderboards launch (Oct 21)](../sources/newsletters/ainews-healthbench-leaderboards-2026-10-21.md)
- [Nolla Health — Introducing the Visual Medicine Benchmark](../sources/articles/nolla-visual-medicine-benchmark.md)
- [OpenAI — More ways to move care forward with ChatGPT for Healthcare](../sources/articles/openai-chatgpt-for-healthcare-2026-11-16.md)
- [OpenAI — Advancing computer-use agents for healthcare teams](../sources/articles/openai-computer-use-healthcare-2026-11-16.md)
- [Google — MedGemma 2](../sources/articles/medgemma-2-launch.md)
- [AINews — MAI-Transcribe-2.5, MedGemma 2](../sources/newsletters/ainews-mai-transcribe-medgemma-2026-12-04.md)
- [Building Medical Superintelligence | Microsoft AI](../sources/articles/2026-10-22-building-medical-superintelligence-microsoft-ai.md)
- [Mustafa Suleyman (@mustafasuleyman) on X](../sources/tweets/2026-10-22-mustafasuleyman-2113332931423039945.md)
- [Hippocratic AI — Polaris 6 Ultra](../sources/articles/2026-11-02-hippocratic-polaris-6-ultra.md)
- [OpenEvidence Enterprise announcement](../sources/articles/2026-12-03-openevidence-enterprise.md)
- [The Verge — Microsoft on medical superintelligence](../sources/articles/2026-10-22-microsoft-mai-dxo-verge.md)
- [FutureClinic](../sources/articles/2026-12-27-futureclinic-home.md)
- [FutureClinic launch (@usamasyed)](../sources/tweets/2026-10-26-usamasyed-2114735275242832202.md)
- [Introducing Medical Mode (AssemblyAI)](../sources/articles/2026-03-25-assemblyai-medical-mode.md)
- [AssemblyAI pricing](../sources/articles/2026-12-27-assemblyai-pricing.md)
