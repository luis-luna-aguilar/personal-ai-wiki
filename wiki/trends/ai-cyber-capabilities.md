---
title: AI cyber capabilities
type: trend
domains: [cybersecurity]
tags: []
as_of: 2026-12-21
sources: [anthropic-glasswing-10k-vulnerabilities, anthropic-claude-fable-mythos-5-2, openai-introducing-gpt-6-2-astra-sol, 2026-10-29-open-weight-models-patch-gap, gemini-titanium-launch, openai-gpt-6-2-cyber, openai-gpt-5-5-launch, ainews-gpt-56-launch-benchmarks-2026-07-10, 2026-11-06-googledeepmind-2118755418675765656, 2026-12-16-intelligence_ai-2132995321836052915, undated-kimi-k3-1-pro-performs-comparably-to-claude-mythos-5-on-our, undated-gpt-6-astra-and-gpt-6-2-astra-solve-zero-energy-our-hardest, 2026-11-06-valsai-2118801439879528884, undated-artificial-analysis-cyber-index-artificial-analysis, 2026-11-13-artificialanlys-2121137661180256653, undated-cyberwarbench-ai-agents-on-offense-and-defense]
---

# AI cyber capabilities

What frontier and open-weight models can do in offensive security: exploit building, cyber ranges and attacks on encryption. Defender programs and tools are on [State of Cybersecurity](../state-of/cybersecurity.md).

## Current status (as of 2026-12-21)

- Restricted and public frontier models now cross the highest lab cyber thresholds, and open-weight models are months behind, not years.
- The UK AI Security Institute (AISI) reports its hardest range solved, and an open model level with a restricted one on new ranges.

## Frontier models, deployed selectively

Frontier models operating above public tiers, deployed selectively for cybersecurity research.

- [Claude Mythos Preview](../models/claude-mythos-preview.md) — Anthropic; restricted preview; autonomously found thousands of zero-days via exploit chain construction; Cloudflare's Project Glasswing and partners found 10,000+ high/critical-severity vulnerabilities within a month of launch *(as of 2026-05-23)*
- [Claude Fable 5.2 / Mythos 5.2](../models/claude-fable-5-2.md) — Anthropic; one model, two safeguard levels; Mythos 5.2 is its strongest cyber model (+10.2% CVE Rediscovery vs Opus 5.5) for vetted Cyber Verification Program members; Fable 5.2 blocks most cyber tasks. Supersedes [Fable 5](../history/models/claude-fable-5.md) and [5.1](../history/models/claude-fable-5-1.md) *(as of 2026-11-09)*
- [GPT-5.6 Sol](../history/models/gpt-5-6-sol.md) — OpenAI; "most capable model yet" for cybersecurity per OpenAI, competitive with Claude Mythos Preview on ExploitBench at about 1/3 the output tokens; does not cross the Cyber Critical threshold under OpenAI's Preparedness Framework; superseded 2026-09-22 by GPT-6 Sol, now [GPT-6.2 Sol](../models/gpt-6-2-sol.md) *(as of 2026-07-10)*
- [GPT-5.5](../models/gpt-5-5.md) — OpenAI; CyberGym 81.8% in its own launch comparison table, above GPT-5.4 and Claude Opus 4.7 among publicly available models at the time of its April 2026 launch; publicly deployed with tighter safeguards rather than restricted-access-only release *(as of 2026-04-23)*
- [GPT-6.2 Astra](../history/models/gpt-6-2-astra.md) and [GPT-6.2 Sol](../models/gpt-6-2-sol.md) — OpenAI; both meet the Preparedness Framework's Critical cyber threshold, as [GPT-6 Astra](../history/models/gpt-6-astra.md) did; better at finding, exploiting and patching vulnerabilities; shipped publicly with tighter safeguards *(as of 2026-11-23)*
- **Open-weight gap** — Epoch estimates open-weight cyber capability trails the closed frontier by 6–7 months; [GLM-5.3](../history/models/glm-5-3.md) scores 160 on Epoch's Cyber ECI, above GPT-5.4. Epoch also had it autonomously build Firefox exploits for six recent versions from fixes not yet shipped, at about $1,000 each, the fastest in 12 hours *(as of 2026-10-29)*
- [GLM-5.3](../history/models/glm-5-3.md) — Z.ai, open weights; Anthropic's report says it built end-to-end V8 exploits on ExploitBench in 50/410 attempts vs. Claude Mythos Preview's 56/410, and that abliteration (removing refusals) cost ~$4.4K and cut refusals from >90% to ~3% *(as of 2026-09-30)*
- [Gemini Titanium](../models/gemini-titanium.md) — Google restricted cyber model (Fairwind Beacon, $6/$30); ExploitBench PLUS 63.5% vs 7.7% for Neon *(as of 2026-12-16)*
- **GPT-6.2 Cyber** — OpenAI, approved researchers only; ExploitBench Plus 82.7% (vendor) *(as of 2026-12-21)*
- [Kimi K3.1 Pro](../models/kimi-k3-1-pro.md) — Moonshot; 64% on the Artificial Analysis Cyber Index, top openly available model, despite cyber data removed from training; no refusals observed *(as of 2026-10-23)*

## Ranges and independent measurements (as of 2026-12-21)

- **AISI's Zero Energy range**, a simulated company network that took months to build, was solved by GPT-6.2 Astra in 12 of 12 runs at a median $168 each; GPT-6 Astra solved it too.
- **Open model at restricted level:** on AISI's new ranges, Kimi K3.1 Pro solved 'Doing Life' 3 times in 10 against 2 for Claude Mythos 5, and reached the Advanced milestone once; neither solved Zero Energy, and Kimi showed no refusals.
- **Cost of attack:** on Vals CyberOffense, GPT-6 Sol completed 80.8% of objectives and the open-weight DeepSeek V4.1 Flash 72.8%, at under $3 a run against about $22. On CyberWarBench, DeepSeek performs a compromise for $0.23.
- **Open-weight index:** Tencent Hy4 scores 58% on the Artificial Analysis Cyber Index (third) and ranks first on CWE-Bench-AA at 76%, at $0.92 per task.

## Cryptography and physical side channels

- **Legacy RSA:** Google DeepMind reports that agents guided by researchers found two major weaknesses in 1024-bit RSA systems; 2048-bit RSA is unaffected.
- **Passcodes from video:** a third-party test says GPT-6.3 Astra guessed phone passcodes from video with the screen hidden, four of five within ten tries, against one for Gemini 4 Neon; Claude Opus 5.5 refused.

## Related

- [AI-assisted vulnerability discovery](ai-vulnerability-discovery.md)
- [AI-enabled attacks](ai-enabled-attacks.md)
- [Post-quantum migration](post-quantum-migration.md)

## Recent changes

- [2026-12-21] New page (split from State of Cybersecurity, 2026-12-27), with Zero Energy, Kimi K3.1 Pro on new ranges, Vals and CyberWarBench costs, Hy4, 1024-bit RSA and passcodes from video.

## Sources

- [Anthropic on X: Project Glasswing finds 10,000+ vulnerabilities](../sources/tweets/anthropic-glasswing-10k-vulnerabilities.md)
- [Anthropic — Introducing Claude Fable 5.2 and Claude Mythos 5.2](../sources/articles/anthropic-claude-fable-mythos-5-2.md)
- [OpenAI — Introducing GPT-6.2 Astra and Sol](../sources/articles/openai-introducing-gpt-6-2-astra-sol.md)
- [Open-weight AI models can exploit the patch gap](../sources/articles/2026-10-29-open-weight-models-patch-gap.md)
- [Google — Gemini Titanium](../sources/articles/gemini-titanium-launch.md)
- [OpenAI — Introducing GPT-6.2 Cyber](../sources/articles/openai-gpt-6-2-cyber.md)
- [Introducing GPT-5.5 — OpenAI](../sources/articles/openai-gpt-5-5-launch.md)
- [(AINews) OpenAI launches GPT 5.6 Sol/Terra/Luna, Codex becomes ChatGPT superapp](../sources/newsletters/ainews-gpt-56-launch-benchmarks-2026-07-10.md)
- [Google DeepMind (@GoogleDeepMind) on X](../sources/tweets/2026-11-06-googledeepmind-2118755418675765656.md)
- [Intelligence (DesignArena) (@Intelligence_ai) on X](../sources/tweets/2026-12-16-intelligence_ai-2132995321836052915.md)
- [Kimi K3.1 Pro performs comparably to Claude Mythos 5 on our new cyber ranges | AISI Work](../sources/articles/undated-kimi-k3-1-pro-performs-comparably-to-claude-mythos-5-on-our.md)
- [GPT-6 Astra and GPT-6.2 Astra solve Zero Energy, our hardest cyber range to date | AISI Work](../sources/articles/undated-gpt-6-astra-and-gpt-6-2-astra-solve-zero-energy-our-hardest.md)
- [Vals AI (@ValsAI) on X](../sources/tweets/2026-11-06-valsai-2118801439879528884.md)
- [Artificial Analysis Cyber Index | Artificial Analysis](../sources/articles/undated-artificial-analysis-cyber-index-artificial-analysis.md)
- [Artificial Analysis (@ArtificialAnlys) on X](../sources/tweets/2026-11-13-artificialanlys-2121137661180256653.md)
- [CyberWarBench: AI Agents on Offense and Defense](../sources/articles/undated-cyberwarbench-ai-agents-on-offense-and-defense.md)
