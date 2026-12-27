---
title: 'MoE cache (RAM + disk) — llama.app'
type: source
source_type: article
source_file: raw/articles/2026-12-05-llama-app-moe-cache.md
url: https://llama.app/docs/moe-cache
published: 2026-12-05
ingested: 2026-12-27
domains: [models]
---

# MoE cache (RAM + disk) — llama.app

llama.cpp keeps hot MoE experts in a GPU cache and streams experts that do not fit in RAM from disk, switching on automatically with the MoE cache.

## Influenced pages
- [Local and server inference](../../concepts/local-and-server-inference.md) — MoE disk streaming

## Key claims extracted
- llama.cpp keeps hot MoE experts in a GPU cache and streams experts that do not fit in RAM from disk, switching on automatically with the MoE cache.
