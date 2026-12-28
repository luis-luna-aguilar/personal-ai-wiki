---
title: 'Supabase'
type: tool
domains: [coding, agents]
subcategory: agent-sandbox-infra
tags: [open-source]
as_of: 2026-10-28
sources: [supabase-is-acquiring-turso-2026-10-02, latent-space-why-agents-love-supabase-2026-10-28, 2026-10-02-supabase-build-anything, 2026-10-13-supabase-declarative-schemas-2]
---

# Supabase

Open-source Postgres backend platform that coding agents commonly reach for when an app needs a database, auth and storage.

## Current status (as of 2026-10-28)

- Acquiring Turso (announced 2026-10-02).
- Official figure: more than 1 million database launches a week. The founders say about five million databases a month.
- Valued at $10 billion after an all-remote, open-source start (YC S20).
- **Built for agents (October 2026):** local development can run without Docker, with a separate stack per directory (alpha, off by default); schema and project config live in the repo; apps can deploy their own MCP server.
- **Declarative Schemas 2.0:** edit SQL files and the CLI generates the migration with pg-delta, now covering RLS policies and grants; the default for new projects.

## Why it matters

Database launches are driven increasingly by agents, so the platform's defaults shape what agent-built apps look like.

## Recent changes

- [2026-10-28] Page created.

## Sources
- [Supabase is acquiring Turso](../sources/articles/supabase-is-acquiring-turso-2026-10-02.md)
- [Latent Space: why agents love Supabase](../sources/newsletters/latent-space-why-agents-love-supabase-2026-10-28.md)
- [Build anything: Supabase from code, and an MCP server for your app](../sources/articles/2026-10-02-supabase-build-anything.md)
- [Declarative Schemas 2.0 with pg-delta](../sources/articles/2026-10-13-supabase-declarative-schemas-2.md)
