---
title: "Inco AI post introducing Splash"
type: tweet
publisher: Inco AI
url: https://x.com/inco_ai/status/2101100749623341513
published: 2026-09-19
---

### 1/6

Qwen3.8-27B at 144 tok/s on an M5 Max MacBook Pro ⚡

Meet Inco Splash: our open-source inference engine, built around the model and around Apple silicon.

Up to 3× the decode speed of Ollama, 2× oMLX, and almost 4× when an agent fans out into sub-agents.

[video, 26s, not transcribed]

### 2/6

Get started today:

brew install incoai/tap/splash
splash serve --model incoai/Qwen3.8-27B-Splash

That is the whole setup. Point your agent at it: Claude Code, OpenCode, Codex, or Hermes.

M3 or newer, macOS 26.4+, 36 GB. Blog: https://inco.ai/blog/splash

### 3/6

Prefer an app? Our friends at @lmstudio have day 0 support.

Get the latest LM Studio Bionic: https://lmstudio.ai

Settings > Runtime, download Splash, then download the model. The same engine, inside the app, for local agent work on your Mac.

### 4/6

Most engines are built to run any model. Splash is built around the model.

Two models today. For each:
• fused Metal kernels compiled for its exact shapes
• an 8-bit KV cache the decode kernels read directly
• a DFlash 2 draft trained for it

No config file. Nothing to tune.

### 5/6

Same Mac. Same model. 2×.

Qwen3.8-27B decode on a 48 GB M5 Pro, short prompts:
Splash 74 tok/s · oMLX 38 · Ollama 24 · uzu 19

The lead holds to 32K, where Splash still does 54 tok/s, above every other engine's short-prompt best.

Four agents at once: 3.9×.

### 6/6

Splash is fully open source under Apache-2.0: https://github.com/incoai/splash

The same design runs our data-center stack, the fastest on Artificial Analysis for five frontier open models.

Got an M3 or newer? Run it and reply with your Mac and tok/s.
Questions? ➡️ contact@inco.ai

## Links in the thread

- https://inco.ai/blog/splash
- https://lmstudio.ai
- https://github.com/incoai/splash
