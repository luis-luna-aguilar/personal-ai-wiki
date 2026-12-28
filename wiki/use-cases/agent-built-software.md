---
title: Software built by coding agents
type: use-case
domains: [coding, agents]
tags: [agentic]
as_of: 2026-12-25
sources: [2026-12-10-email-what-happens-when-power-users-build-their-own-software, 2026-11-13-artcraft-open-source-apps, 2026-11-13-photocraft-target-app-parity, 2026-11-13-latent-p-artcraft, 2026-11-06-danluu-ambitious-software, 2026-11-01-karpathy-2116957135661945283, 2026-11-26-karpathy-2125779541952246039, thecode-p-karpathy-turns-us-public-data-into-a-civ-game-2026-11-26, 2026-10-31-tabstationtoo-ps2-browser, latent-space-ainews-october-31-2026-10-31, 2026-11-10-rea-reverse-engineering-tool, latent-space-ainews-november-10-2026-11-10, 2026-10-27-github-deibler-openskycam, latent-ainews-anthropic-ends-coding-interviews-hunger-beats-2026-10-28, 2026-12-07-wharton-pre-obsoleted-report-games, 2026-09-17-emollick-bsky-eco-library, emollick-eco-library]
---

# Software built by coding agents

Concrete projects that show what one person or a small team now builds with coding agents. Figures are the builders' own and most results are early or unaudited.

## Hours to days

- **HackerTube** (Andrej Karpathy, 2026-11-01): Claude Code with Opus 5.5 filtered 43 million Hacker News comments to 6,454 recommended videos and built, hardened and deployed the site in about two hours.
- **US data map** (Karpathy, 2026-11-26): a Civilization-style game map from 31 public data sources; Opus 5.5 took 7 hours and 45,000 lines of code, using half his weekly quota.
- **Ambient Town** (Kieran Klaassen, Every, 2026-12-10): an ambient-music production app built with Fable 5.2 in five days. He estimates his tokens through 19 October would have cost $38,000 to $47,000 at API prices; Anthropic gave him free access.
- **openskycam** (2026-10-27): an open-source sky camera that Claude Code runs end to end. A detector retrained by Claude cut star false positives from about 50% to 7% while finding about 90% of meteors (author's own figures).

## Ports, emulators and reverse engineering

- **PlayStation 2 in the browser:** TabStationToo compiles the PCSX2 emulator to WebAssembly, whose authors say Claude Opus 5.5 generated much of the code.
- **Reverse engineering for cents:** a run with the open-source `rea` tool and DeepSeek V4.1 Flash reverse-engineered the game Sopwith for $0.68 (as reported).

## Large rewrites and clones

- **ArtCraft** (2026-11-13) released open-source Rust clones of creative software built with AI: 17 at announcement, 18 listed on its site, several early alpha or still in development. Its PhotoCraft project rates its own feature breadth at about 79% of Photoshop 2026.
- **A Rust interpreter** (Dan Luu, 2026-11-06): an agent built one with roughly a 50x speedup on cold compiles and 2x on cached builds, by his informal estimate.

## Research and archive reconstruction

- **Umberto Eco's library in 3D** (Ethan Mollick, 2026-09-17): he asked [Claude Code Projects](../tools/claude-code-projects.md), in early access, to go through the images, videos and records and rebuild the library with book locations; he called the result impressive but not perfect. A version redone with Opus 5.6 (2026-12-25) draws 27,471 books and names 5,461 from two library catalogues, photographs and films, marking how certain each place is. Room measures are estimates and unnamed books fill the other shelves ([published repository](https://github.com/emollick/eco-library)).

## Games

- **Wharton's game pipeline** (2026-12-07, open-sourced): phased skills with build-and-playtest loops in Unity and Blender; a human playtester was needed to get the first fun game. Newer models now build familiar genres from a prompt, but games often look far better than they play (see [Harness](../concepts/harness.md)).

## Recent changes

- [2026-12-25] Added the Umberto Eco library reconstruction (announced 2026-09-17, redone 2026-12-25).
- [2026-12-12] Page created.
- [2026-12-07] Added Wharton's game-building pipeline.
- [2026-10-27] Added openskycam.

## Related

- [Software factory deployments](../workflows/software-factory-deployments.md) - company-scale results
- [Employee-built apps](../trends/employee-built-apps.md)
- [Claude Code](../tools/claude-code.md)

## Sources

- [Every: What Happens When Power Users Build Their Own Software?](../sources/newsletters/2026-12-10-email-what-happens-when-power-users-build-their-own-software.md)
- [ArtCraft - Capable open source tools](../sources/articles/2026-11-13-artcraft-open-source-apps.md)
- [storytold/photocraft: target-app parity](../sources/repos/2026-11-13-photocraft-target-app-parity.md)
- [AI Ambition: ArtCraft Cloned Photoshop and Now Wants to "Rebuild Everything"](../sources/newsletters/2026-11-13-latent-p-artcraft.md)
- [“We should be more ambitious with the software we build”](../sources/articles/2026-11-06-danluu-ambitious-software.md)
- [Andrej Karpathy: HackerTube](../sources/tweets/2026-11-01-karpathy-2116957135661945283.md)
- [Andrej Karpathy: Civilization-style US data map](../sources/tweets/2026-11-26-karpathy-2125779541952246039.md)
- [Karpathy turns US public data into a Civ game](../sources/newsletters/thecode-p-karpathy-turns-us-public-data-into-a-civ-game-2026-11-26.md)
- [TabStationToo/TabStationToo (GitHub)](../sources/repos/2026-10-31-tabstationtoo-ps2-browser.md)
- [(AINews) Google admits AI Mode hurts Search revenue; -15% $500B drop worst since 2004 IPO. AI Bear Market coming?](../sources/newsletters/latent-space-ainews-october-31-2026-10-31.md)
- [morluto/rea (GitHub)](../sources/repos/2026-11-10-rea-reverse-engineering-tool.md)
- [(AINews) Fable 5.2 retakes World #1 LLM spot as $ANT IPO roadshow begins](../sources/newsletters/latent-space-ainews-november-10-2026-11-10.md)
- [openskycam repository](../sources/articles/2026-10-27-github-deibler-openskycam.md)
- [Latent Space AINews — CFSG formalization and FrontierCode 2.0](../sources/newsletters/latent-ainews-anthropic-ends-coding-interviews-hunger-beats-2026-10-28.md)
- [Wharton GAIL — Building Games with AI](../sources/articles/2026-12-07-wharton-pre-obsoleted-report-games.md)
- [Ethan Mollick: Claude Projects reconstructs Eco's library](../sources/articles/2026-09-17-emollick-bsky-eco-library.md)
- [emollick/eco-library repository](../sources/repos/emollick-eco-library.md)
