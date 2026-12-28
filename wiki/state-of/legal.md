---
title: State of Legal
type: state-of
domains: [legal]
tags: []
as_of: 2026-12-22
sources: [harvey-legal-is-next, wilson-homepage, legacy-ai-tools-roadmap-xlsx, microsoft-word-legal-agent, openai-astra-for-law-2026-09-17, harvey-astra-for-law-plugin-2026-09-17, openai-introducing-gpt-6-2-astra-sol, openai-astra-for-law-6-2-2026-11-17, amiruci-2125267897606099436-2026-11-24, claude-for-legal-artifacts-2026-10-28, superhuman-claude-for-legal-workflows-2026-10-29, 2026-12-11-superhuman-p-anthropic-s-proactive-agent-gets-a-broader-rollout, undated-astra-for-law-benchmarks-cost-and-capabilities-vals-ai, 2026-12-17-valsai-2133666118128783638, 2026-12-17-gregkamradt-2133610197042266264, 2026-12-22-kimmonismus-2135494961789600117]
---

# State of Legal

Current state of AI tools, models, and adoption inside legal practice — law firms, in-house teams, litigation, transactional work. Organized by subcategory.

**Maps:** [Trends map](../trends/trends-map.md), [Training map](../training/training-map.md).

## Subcategories

### Legal AI

End-to-end AI products built specifically for legal workflows (matters, contracts, research, drafting).

- [Harvey](../tools/harvey.md) — legal AI platform; since 2026-09-17 also a ChatGPT Enterprise plugin, building on Astra for Law *(as of 2026-09-17)*
- [Astra for Law](../tools/astra-for-law.md) — OpenAI; legal configuration of GPT-6.2 Astra (since superseded by 6.3; no source says the product has moved) with a legal search index and firm controls; open to any ChatGPT Enterprise customer on request *(as of 2026-11-23)*
- [Wilson](../tools/wilson.md) — legal AI for in-house teams, centered on contract review, redlines, and workflow support rather than a broad all-of-legal platform story *(as of 2026-04-22)*
- [Microsoft Word Legal Agent](../tools/microsoft-word-legal-agent.md) — Microsoft; contract review and redlining agent inside Word, with playbook review, cited changes, tracked changes, version comparison, and deterministic document-edit resolution *(as of 2026-05-01)*
- **Claude for Legal** — pre-built legal workflows, 60+ connectors since launch, and artifacts for legal work *(as of 2026-10-28)*
- **Lexifina** — converted US federal law into code and reported surfacing 65,000 bugs (a viral post, second-hand) *(as of 2026-12-11)*
- **mike-realtime-1** (Index Law, experimental) — real-time agent that listens to a client and lawyer talking and does legal work in parallel; its maker calls it an experiment *(as of 2026-12-22)*

## Benchmark leaders

- [Harvey LAB](../benchmarks/harvey-lab.md): post-trained open-weight Muse Spark Open has the top all-pass rate, 30.3% (research preview); on LAB-AA, Astra for Law led at 20.8% *(as of 2026-11-24)*
- **Vals:** Astra for Law leads the Vals Legal Index at 81.1% and Legal Research Bench v2 at 66.8%; Harvey's LAB 2.0 still shows under a quarter of outputs as lawyer-usable *(as of 2026-12-17)*

## Recent changes

- [2026-12-22] Added Index Law's experimental mike-realtime-1: a relayed demo says it drafts patent drawings and incorporation paperwork during the call.
- [2026-12-17] Added Astra for Law's Vals results and the LAB 2.0 usability figure.
- [2026-11-24] Post-trained Muse Spark Open tops Harvey LAB all-pass
- [2026-11-23] Astra for Law moved to GPT-6.2 Astra; OpenAI reports it above the base model on Harvey LAB-AA.
- [2026-11-17] Astra for Law leader line: first on Harvey LAB-AA (20.8%) with the fewest material hallucinations, and open to every ChatGPT Enterprise customer on request; replaces "selected firms first, API coming".
- [2026-10-28] Claude for Legal gains artifacts.
- [2026-09-17] Added [Astra for Law](../tools/astra-for-law.md) under `Legal AI`: OpenAI's legal configuration of GPT-6 Astra, offered to firms directly and as a foundation for Harvey and Legora; Harvey line notes its new ChatGPT Enterprise plugin.
- [2026-06-04] Updated the Harvey line with its June hybrid-routing benchmark result (18% all-pass at ~60% lower cost); removed the page's stale "very sparse" framing now that three tools are tracked; added a `## Sources` section
- [2026-05-01] Added [Microsoft Word Legal Agent](../tools/microsoft-word-legal-agent.md) under `Legal AI`; first native-Word contract-redlining agent with a deterministic edit resolution layer
- [2026-04-22] Added [Wilson](../tools/wilson.md) under `Legal AI`; sharper in-house contract-operations signal than the earlier Harvey-only snapshot

## Sources

- [Autonomous agents are transforming engineering. Legal is next. (Pereyra / Harvey)](../sources/articles/harvey-legal-is-next.md)
- [Wilson — homepage](../sources/articles/wilson-homepage.md)
- [AI Tools & Roadmap legacy workbook](../sources/notes/legacy-ai-tools-roadmap-xlsx.md)
- [Microsoft Word Legal Agent](../sources/articles/microsoft-word-legal-agent.md)
- [Introducing Astra for Law (OpenAI)](../sources/articles/openai-astra-for-law-2026-09-17.md)
- [Harvey (@harvey) — Harvey plugin for Astra for Law in ChatGPT Enterprise](../sources/tweets/harvey-astra-for-law-plugin-2026-09-17.md)
- [Astra for Law leads in legal intelligence (OpenAI)](../sources/articles/openai-astra-for-law-6-2-2026-11-17.md)
- [amiruci thread on post-training open models with Harvey](../sources/tweets/amiruci-2125267897606099436-2026-11-24.md)
- [Claude for Legal: artifacts](../sources/articles/claude-for-legal-artifacts-2026-10-28.md)
- [Superhuman: Claude for Legal workflows](../sources/newsletters/superhuman-claude-for-legal-workflows-2026-10-29.md)
- [Anthropic's proactive agent gets a broader rollout](../sources/newsletters/2026-12-11-superhuman-p-anthropic-s-proactive-agent-gets-a-broader-rollout.md)
- [Astra for Law Benchmarks, Cost and Capabilities | Vals AI](../sources/articles/undated-astra-for-law-benchmarks-cost-and-capabilities-vals-ai.md)
- [Vals AI (@ValsAI) on X](../sources/tweets/2026-12-17-valsai-2133666118128783638.md)
- [Greg Kamradt (@GregKamradt) on X](../sources/tweets/2026-12-17-gregkamradt-2133610197042266264.md)
- [Chubby on Index Law's real-time legal agent](../sources/tweets/2026-12-22-kimmonismus-2135494961789600117.md)
