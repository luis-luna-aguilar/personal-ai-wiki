---
title: "Bootstrapping the verified software stack"
type: article
publisher: Theorem
url: https://theorem.dev/blog/verified-software-stack/
published: 2026-09-29
---

Theorem

Research September 29, 2026

# Bootstrapping the verified software stack

Margaret von Ebers*Isabella Hampton*Harshikaa Agrawal*Luke Champine*Rajashree AgrawalJason Gross

*Equal contribution

AI systems are now capable enough at formal verification that we can seriously consider a future where all software is verified. How do we get there?

By verified we mean machine-checked proofs of general properties about the binaries that actually run. This post uses the nixpkgs bootstrapping chain as a blueprint for a verified software stack. Nix makes a good case study: it records the dependency chain behind every package, which can be followed from the bottom up, and it covers a significant share of the software running in production today, including critical infrastructure like glibc, OpenSSL, and curl. We estimate the cost and time needed to verify all of it. Over the last six months, verification speed has doubled about every two months. If it keeps doing so, and downstream packages reuse shared-library proofs, a budget of $100M a year would verify 95% of nixpkgs machine code by the end of 2027.1

1 For reference, global cybercrime damages are estimated at about $500B a year. Global Cybercrime Damages, GovAI, 2026, Kamile Lukosiute, John Halstead, and Luca Righetti.

## Why binaries

What does it mean to verify software? Our goal is to verify massive amounts of software, which means that (1) human review should scale with how complex the software’s intended behavior is, not with how much code there is; (2) bugs found during proving should be real bugs in the software, not artifacts of how we modeled it; and (3) we must handle real production systems, not simplified versions of them.

These requirements push us to verify programs at the binary level. Verifying binaries means that programs in any language, built with any toolchain, can be represented in the proof assistant. And because the binary is what actually runs, bugs found while proving it are real bugs, and we don’t have to trust a compiler or a model of the source language.

At the binary level, a short spec goes a long way. Abstractions are leaky; for example, optimized code strips out checks that are only unnecessary if the rest of the program is correct, so proving the binary memory safe means establishing complex invariants and the functional correctness of its components. As a result, a few universal statements (this binary is memory safe, never crashes, and never hangs) do most of the work. They are short enough for a human to review, even though proving them is not.

## Bootstrapping from shared libraries

Software is largely modular, so we can verify the whole Nix ecosystem iteratively and in parallel.2

2 The median dynamically linked binary is about 30 KB. The median package’s runtime dependencies total about 250× its own machine code, and about 85% of packages depend on packages that, in aggregate, are more than 5× their own size.
 In all, nixpkgs holds about 150 GB of machine code in more than 120,000 binaries. Just 9 MB of shared libraries is the complete dependency set for two thirds of that code.3

3 170 MB of shared libraries is the complete dependency set for 80% of the code, and 1.4 GB is the set for 90%.
 Prove those universal properties for these few libraries once, and most of the code can reuse the results.

Each binary’s verification job starts once its runtime dependencies are verified, and builds on
 their verified interfaces instead of reopening their implementations. Among the jobs ready to run, we prioritize libraries that block many programs.

Sharing is what makes this affordable. If every nixpkgs package verified its own runtime closure (itself plus everything it needs at run time), the closures would total 4.4 TB, 30× the distinct machine code, and would cost about $190B at today’s rates instead of about $6.4B. OpenSSL alone sits in the runtime closure of nearly 16,000 packages. Its proof would cost about $220K at today’s rates, but shared across those packages it comes to about $14 each.

Fig. 1 · Shared proofs

Prove a component once, and everything that runs on it reuses the proof.

## Modeling assumptions

Each binary is one verification job. We estimate each job’s cost in dollars and in time, and add these up for the totals. Total cost is C×V×HC \times V \times HC×V×H, where HHH is the total hours of verification work, VVV is the verification rate in KB per hour, and CCC is the cost of verification per KB. Total time depends on the order of dependencies, how fast model capability grows, and how many jobs run in parallel.

Both the rate and how fast it is improving come from our proof-efficiency eval, which asks a model to verify 36 small C programs, each 0.5 to 2.5 KB of machine code. Across twelve Anthropic and OpenAI models released between May and December 2026, verification speed doubled about every two months, from about 0.12 KB per hour for Opus 4.8 in May to about 5.3 KB per hour for GPT-6.3 Astra in December (Fig. 2).4

4 Speed is KB verified per wall-clock hour, counting passing attempts only. The hours leave out the time our checker takes, both when the model stops and for the final grade. Claude models ran in Claude Code with a 1M-token context; GPT-6 models ran in Codex. The fit is a least-squares line through log speed against release date, over the fastest model available at each date. GPT-6 Luna passed fewer than 8 of 108 attempts and is excluded.

Fig. 2 · Model performance on verification

 Verification speed doubles about every month. KB of machine code verified per hour on our proof-efficiency eval, by model release date, with 95% intervals. The dotted line is a log-linear fit to the fastest model available at each date (the solid points), with speed doubling every 1.4 months.

We start from V=0.5 KB/hourV = 0.5\text{ KB/hour}V=0.5 KB/hour, slightly below the September models, and C=$40 per KBC = \text{\textdollar}40\text{ per KB}C=$40 per KB.5

5 Time and cost scale linearly with binary size. This holds on the small binaries we tested, and more than 90% of binaries are under 2 MB, not counting dependencies.
 Assuming the measured trend holds and verification speed keeps doubling every two months (four times faster than Epoch AI’s previous eight-month estimate for general language-model progress6

6 Algorithmic progress in language models, Epoch AI, 2024, Anson Ho et al.: the compute needed for a fixed level of performance halves every eight months (95% interval: 5 to 14 months).
), higher VVV lowers CCC by the same factor, shrinking both HHH and total cost.

A budget of BBB dollars a year pays for N=B/(8,760×C×V)N = B / (8{,}760 \times C \times V)N=B/(8,760×C×V)7

7 8,760 is the number of hours in a year.
 jobs running in parallel on binaries that don’t depend on one another.

## Cost and timing

At $100M a year, about 570 proof jobs run at once. With verification capability doubling every two months and downstream packages reusing shared-library proofs, 95% of the machine code is verified by the end of 2027. The final package finishes about 1.6 years in, and the whole run costs about $134M. Early on, progress is paced by the foundational libraries at the bottom of the graph. Once those proofs land, thousands of downstream packages unlock in parallel. Fig. 3 shows the schedule and order across packages.

Fig. 3 · Explore the Nix roadmap

Loading interactive figure…

### 
Reset this chart

 When each package would be proved. Each tile is one package, grouped by how many packages depend on it. Hover for details, or click a package to see what it runs on and when it would be proved. Assumes model capability doubles every two months.

## Getting to work

Getting there takes contributions from across the ecosystem. If you build software, tell us what you want to prove: bring us the end-to-end properties you care about, and we’ll help turn them into theorems about the software that actually runs. If you build frontier models, work with us to make them better at formal verification. If you build chips or proprietary platforms, publish complete specifications of the behavior software relies on. If you work on systems or formal verification, come work with us.

If you want to help build a verified software stack, reach out.

## Appendix: Data and modeling details

The data comes from a single nixpkgs snapshot of the nixos-26.05 channel, taken on September 16, 2026, with machine code read from the binary cache. After deduplicating and keeping only x86 binaries, the snapshot holds 123,471 binaries in 28,650 packages: 153.7 GB of machine code. A binary’s size is the size of its .text section. Edges in the package graph are runtime references only.

In the schedule, a package is finished once its whole runtime closure is verified, and its value is discounted exponentially with a half-life of six months. A binary’s priority is the discounted value of every package whose closure contains it, per KB of those closures still unproved. Every package in nixpkgs carries the same value, so priority is roughly the number of packages a binary unblocks per KB left to prove.

Capability at time ttt, in years from September 2026, is 2t/τ2^{t/\tau}2t/τ times the starting rate, where τ\tauτ is the doubling time: two months, as measured in Fig. 2. Work that would take uuu years at the starting rate then takes
τ log⁡2 ⁣(1+uln⁡2τ)\tau\,\log_2\!\left(1 + \frac{u \ln 2}{\tau}\right)τlog2​(1+τuln2​)
years, with τ\tauτ in years.

Edit: On October 19, we added a proof-efficiency eval showing model performance on software verification doubled every two months between May and September. On November 12, we added Fable 5.2, released November 9. On November 18, we added GPT-6.2 Sol and GPT-6.2 Astra, released November 17, fitted the line to the fastest model available at each date, and took the Fable 5.2 and GPT-6 Astra points from later, complete runs. On November 25, we took the Opus 5.5 and Fable 5.2 points from our effort study, which ran both models the same way. On December 12, we added GPT-6.3 Astra, released December 11. On December 21, we added Opus 5.6, released that day. On December 26, we updated every point: the hours no longer include the time our checker takes, neither when the model stops nor for the final grade. The checker also gives a proof four hours now instead of one, and three more proofs by GPT-6 Astra and GPT-6.1 Sol pass.

Margaret von Ebers, Isabella Hampton, Harshikaa Agrawal, Luke Champine, Rajashree Agrawal, and Jason Gross. “Bootstrapping the verified software stack.” Theorem Blog, September 2026. https://theorem.dev/blog/verified-software-stack/
@misc{theorem2026verifiedsoftwarestack,
 title = {Bootstrapping the verified software stack},
 author = {Margaret von Ebers and Isabella Hampton and Harshikaa Agrawal and Luke Champine and Rajashree Agrawal and Jason Gross},
 year = {2026},
 month = {september},
 howpublished = {Theorem Blog},
 url = {https://theorem.dev/blog/verified-software-stack/}
}

 All posts
