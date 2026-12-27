---
title: "Anthropic confirms new Claude Code limits to prevent game cloning — users report Opus 5.5 is also actively blocking reverse engineering tasks"
type: article
publisher: "Tom's Hardware"
url: https://www.tomshardware.com/tech-industry/artificial-intelligence/anthropic-confirms-new-claude-code-limits-to-prevent-game-cloning-users-report-opus-5-5-is-also-actively-blocking-reverse-engineering-tasks
published: 2026-11-02
---

# Anthropic confirms new Claude Code limits to prevent game cloning — users report Opus 5.5 is also actively blocking reverse engineering tasks

News

By
Bruno Ferreira

Published

2 November 2026

Meanwhile, we now have direct reports of reverse engineering efforts being blocked, while online complaints grow.

(Image credit: Getty Images)

-

-

Facebook

-

X

-

Whatsapp

-

Reddit

-

Pinterest

-

Flipboard

-

Email

-

Instagram

Share this article

7

Join the conversation

Follow us

Add us as a preferred source on Google

Subscribe to our newsletter

Anthropic's recent move to have Claude Code deny video game cloning and possibly reverse engineering efforts has come under heavy fire from the software development community. Hot on the heels of Friday's report on the matter, an Anthropic employee responded to the tweet with the purported rule update with a direct statement confirming that the firm added guardrails to Claude Code to prevent game recreation.

In the full tweet, which you can read below, Addy Osmani says that "[Anthropic] added two sentences to Claude Code's prompt on Opus 5.5 to steer it away from recreating someone else's specific game because using Claude to infringe IP is against [its] usage policy." He goes on to state that work on original games is meant to continue working, and that Anthropic is iterating on the rules to try and "strike the right balance."

We added two sentences to Claude Code's prompt on Opus 5.5 to steer it away from recreating someone else's specific game because using Claude to infringe IP is against our usage policy.
Original games, genre games, and games built from your own designs and assets are meant to keep working.
We'll continue to iterate to ensure we're striking the right balance. In the meantime, if Claude turns down something that's yours, send it my way.October 30, 2026

There's no telling what those sentences might be, though given Osmani's choice of words, it's possible that said sentences are indeed what X user Chasm posted a screenshot of: "Do build original games, games in a genre, and games from the user’s own designs and assets. Don’t build a recreation of a specific existing game, even if it is renamed or called original."

Latest Videos FromTom's Hardware

Watch full video here:

In our previous report, we had already linked to recent issues raised at Claude Code's own GitHub repository, comprised of users complaining that the AI assistant was refusing to work on their games or on reverse-engineering tasks. As far as we can ascertain, it appears the game-related blocking is limited to the combination of using Claude Code and the Opus 5.5 model. Should that prove true, then users should be able to sidestep the limitation by calling upon Opus using another harness like Ollama or forwarding specific requests through a wrapper of some sort.

Regarding the blocking of reverse engineering, we have received direct confirmations. The first comes from our own alumnus Jarred Walton, who was trying to run checks on the software he's developing. He notes that such work had been performed with no issue until yesterday, October 31, and that switching to Opus 4.8 let him continue his work.

Walton theorizes that Anthropic may have added a new rule to Code specifically for reverse-engineering. Considering that timing, plus the fact that other reports of refusals all popped up around the last week, may indicate that the company could be fiddling with cybersecurity-related rules in the same manner as they are for video game-related content.

We also received screenshots from a staffer's direct acquaintance, who asked Opus 5.5 (via Code) to try and reverse engineer a product activation, a request that likewise triggered safeguards. Meanwhile, notices that Claude Code appears to block reverse-engineering continue to mount, now with a Redditor allegedly having their account suspended, and then reinstated, over using Opus 5.5 and Reverse Engineer Anything. The company has an ongoing Cyber Verification Program, in which only approved entities get access to the full set of frontier models' cybersecurity capabilities.

Stay On the Cutting Edge: Get the Tom's Hardware Newsletter

Get Tom's Hardware's best news and in-depth reviews, straight to your inbox.

TOPICS

Bruno Ferreira

Contributor

Bruno Ferreira is a contributing writer for Tom's Hardware. He has decades of experience with PC hardware and assorted sundries, alongside a career as a developer. He's obsessed with detail and has a tendency to ramble on the topics he loves. When not doing that, he's usually playing games, or at live music shows and festivals.

7 Comments

Comment from the forums

-

S58_is_the_goat

Time to find a new replacement, simple.

Reply

-

ThatMouse

OpenCode doesn't have this issue.

Reply

-

hotaru251

and this works for a finite time frame as chinese models will allow it and overtake current claude soon enoguh anyway.

Reply

-

jkoehler

ThatMouse said:
OpenCode doesn't have this issue.
Yup, and I have been using deepseek-v4.1-flash for a few weeks now and it hasn't had any issues with decompiling games.

Reply

-

Deukish

Don't know if you all didn't realize this, but IP violation/theft is only okay and good when they're the ones doing it.

Reply

-

raggamuffin69

there's dozens of competitor LLM companies nipping at the heels of anthropic just waiting to take their market share who have absolutely no qualms about it, this is one of the stupidest things they could do to themselves to shoot themselves in the foot

Reply

-

Conradb

hotaru251 said:
and this works for a finite time frame as chinese models will allow it and overtake current claude soon enoguh anyway.
Hard agree, as they say, if yoh ars the last one still dancing when the music stops, you win the prize. A temporary reprieve at best, one we should have known we needed ever since Assimov warned about this in the story "Roundabout" roughly 1942, about 80 years too early perhaps for some of us.

Reply

-

Show more comments
