---
title: "Claude Fable 5.2 on Max and Ultra: how much do you get? We measured it"
type: article
publisher: "MulletIQ"
url: https://mulletiq.com/blog/claude-fable-5-2-usage-limits
published: 2026-11-14
---

Blog

# Claude Fable 5.2 on Max and Ultra: how much do you get? We measured it

On Claude Ultra, the weekly Fable 5.2 limit held about $640 of API-equivalent usage: around 17 hours of Claude Code. A week on Opus 5.5 holds $2,494.

November 14, 2026 / Merijn / Updated November 27, 2026

- claude-fable

- claude-max

- claude-code

- ai-agent-cost

Anthropic released Claude Fable 5.2 on November 9, 2026. On the Max and Ultra plans it doesn’t share the weekly limit freely with the other models. It has a weekly limit of its own, and Anthropic doesn’t say how big that limit is in usage.

So we measured it on our own two Claude Ultra accounts. We read the Fable limit every 30 minutes and matched the readings to Claude Code’s token logs.

Updated November 27, 2026: we kept reading the Fable limit on both accounts through November 27. The limit came out at about $640, close to the first reading of $630. A Fable limit reset also gives back the Fable part of the weekly limit; see What the launch resets are worth.

The short answer: a full Fable 5.2 limit on Ultra held about $640 of usage at API list prices per week. At this account’s pace that’s about 17 hours of Claude Code. A week on Opus 5.5 holds about $2,494.

| | Max ($100/month) | Ultra ($200/month)

| Weekly limit, all on Opus 5.5 | $1,248 | $2,494

| Fable 5.2 limit per week | about $320 (estimate) | about $640 (range $560 to $760)

| Fable usage per $1 of plan price, per month | about $14 | about $14

| Typical Claude Code hours of Fable per week | about 8 | about 17

| 5-hour limit | Yes | None on verified accounts

We planned to measure a full Fable week, November 19 to 26, but that week used only 19% of the Fable limit on the main account. So the number comes from 33 percentage points of the Fable meter, read on two accounts, not from one full limit.

## How does the Fable limit work?

Anthropic’s help page says you can use “up to 50% of your weekly usage limits on Fable models at no extra cost”. Fable counts toward the normal weekly limit too, and it uses it “faster than other Claude models”.

In practice that gives you two meters. The usage page and /usage in Claude Code show the normal weekly limit plus a separate Fable limit. Only Fable usage moves the Fable meter. When it reaches 100%, Claude Code says “You’re out of usage credits” and offers two ways forward: buy usage credits, which are “billed at standard API rates”, or switch to another model.

One detail is easy to miss. The 50% is a ceiling on the Fable share, not an addition: you “can never use more than your weekly limit”. A full Fable limit uses half your week. Opus 5.5 and the other models get the other half.

## How much Fable fits in a week?

On Ultra, about $640 of Fable 5.2 usage at Anthropic’s API list prices ($8 per million input tokens, $40 output, $0.20 cache reads). That’s the measured value. The two accounts agree: $645 per full limit on the main account, over 26 percentage points, and $636 on the second, over 7. Because the meter shows whole percentages, the range is $560 to $760.

A full Fable limit holds about a quarter of what a whole week on Opus 5.5 holds, at list prices.

A second method gives a similar answer. In the days when this account used Fable and Opus side by side, each dollar of Fable moved the normal weekly meter about 2.3 times as far as a dollar of Opus 5.5 (95% interval: 1.3x to 2.7x). Half a week on Ultra is $1,247 of Opus usage. Divided by 2.3, that is about $550 of Fable.

“API-equivalent” means what the same tokens would cost on the Anthropic API at list price. It measures usage, not money you pay. It is also the price you’d pay for Fable after the limit, because usage credits are billed at API rates.

### And on Max?

We measured Ultra only. Anthropic says Ultra gets “10 times the Pro plan’s usage every week” and Max five times, and in our earlier measurement the Ultra week was 2.00x the Max week. If the 50% rule works the same way on both plans, a Max Fable limit holds about $320 a week. That’s a calculation, not a measurement.

## Fable fills the week about 4.5 times faster per hour

Per dollar, Fable moves the weekly meter about 2.3 times as fast as Opus 5.5. Per hour of work the gap is bigger, because a Fable hour also costs more at list price. At this account’s pace, a typical active hour in Claude Code cost $38 on Fable 5.2 and $16.50 on Opus 5.5.

On Ultra, a typical Fable hour uses 3.0% of the week. A typical Opus 5.5 hour uses 0.7%.

- Opus 5.5: a typical hour uses 0.7% of the Ultra week, a heavy hour 2.0%. A full week holds about 150 typical hours.

- Fable 5.2: a typical hour uses 3.0%, a heavy hour 8.4%. The Fable limit (50% of the week) is gone after about 17 typical hours, or 6 heavy ones.

On Max every number doubles: about 6% of the week per typical Fable hour, and a Fable limit of about 8 hours.

## What the launch resets are worth

Anthropic gives existing subscribers free Fable limit resets. On Max and Ultra you get one, two or three, depending on how long you’ve paid: under six months, six to twelve months, or longer. They expire on March 8, 2027, and only accounts with paid billing before November 9, 2026 get them. You use one under Settings > Usage > Limit resets.

A reset gives back the Fable usage you have spent. On Ultra that’s one more Fable limit: about $640 of usage per reset. This account had two, and used both in the first week.

It gives that usage back on the normal weekly limit too, and leaves the usage of other models where it is. Anthropic’s example: at 80% of the week, 50% of it Fable, a reset leaves you at 30%. Our second account showed the same. It used a reset on November 17, with its week full: the Fable meter went from 94% to 0%, and the weekly meter from 100% to 54%. A full Fable limit is half the week, so 94% of it is about 47% of the week, and that’s what came back. With a full week, a reset lets you work again on every model, not only on Fable. On Max, a reset also refills the whole 5-hour window, other models included.

On this account the weekly reset day stayed the same after both resets. To get the most Fable back, use a reset when the Fable meter is full, not before: a reset at 30% gives back only 30%.

## Is Fable on a subscription worth it?

At full use, the Fable limit holds about $14 of usage per $1 of plan price per month, on Max and on Ultra. For Opus 5.5 that figure is $54. Per dollar, a subscription gives you much less Fable than Opus. It still beats the API: the same Fable usage costs about $2,800 a month on the API, and on Ultra it fits inside $200, with half of every week left for other models.

| How you use Fable | Max | Ultra

| A few hard tasks a week | Fits, about 8 hours | Fits, about 17 hours

| Fable as your default model all day | Limit gone in one day | Limit gone in two or three days

| More Fable than the limit | Usage credits at API rates | Usage credits at API rates

To see where you are, open the usage page in Claude settings or run /usage in Claude Code. The Fable limit has its own meter there.

## What else changed on Max and Ultra

On October 30, 2026, Anthropic renamed its plans. Max 20x is now Ultra, at the same $200 a month. Max 5x is now Max, at $100. Ultra has “no five-hour limit for verified accounts”; Anthropic verifies accounts automatically. Our account lost its 5-hour limit with the rename.

Anthropic now also publishes the weekly ratio: Ultra is 10x Pro per week, Max 5x. That’s the 2.00x we measured in October.

## How we measured

- The Fable limit: Anthropic’s usage endpoint, the source of the usage page and /usage, reports the Fable limit as its own percentage. We read it every 30 minutes for both accounts, from November 14 to 27. Fable sessions from either config directory on this machine can bill to either account, so the logs alone can’t say whose limit a dollar used. The meters can: each time one account’s Fable meter stepped up, the Fable usage since the step before went to that account. Steps on both accounts at once, and polls that failed, are left out. In all, 33 percentage points took $212.31 of Fable, so 100% is about $640. The first reading, on November 14, was 8 points for $50.28, or about $630.

- Usage: every Fable 5.2 request in Claude Code’s local logs, priced at $8 per million input tokens, $40 output, $0.20 cache reads, and 1.25x or 2x the input price for 5-minute or 1-hour cache writes.

- Cross-check: a regression of the normal weekly meter on Fable usage, other Claude Code usage and scripted runs, per meter interval, October 23 to November 13 (370 intervals, $368 of them Fable). Scripted runs get their own term because some of their calls leave no cost behind. The meter readings are CodexBar’s hourly ones. The Opus 5.5 weekly limit of $2,494 comes from our September and October measurement.

- Pace: API-equivalent usage per clock hour with more than $5 of usage, October 19 to November 14: 37 Fable hours and 155 hours on other models. A typical hour is the median, a heavy hour the 90th percentile. Scripted runs without a transcript are left out of the pace.

Limits of this measurement:

- The direct reading spans 33 percentage points in five stretches, not one full limit. Each stretch can be off by up to a point, so the range is wide.

- Two accounts for the Fable limit, but one person’s coding work. The pace figures come from the main account only. Your hours depend on your pace.

- Max isn’t measured. Its numbers assume the 50% rule and the 2x weekly ratio hold.

- On November 13, after a login error, some Fable sessions on this machine billed to a second account. That day is left out.

- Anthropic can change limits at any time. These numbers describe November 2026.

## FAQ

### How much Fable 5.2 do you get on Claude Ultra?

About $640 of usage at API list prices per week, measured on two accounts in November 2026, with a range of $560 to $760. That’s half the weekly limit, and about 17 hours of typical Claude Code use.

### How much Fable 5.2 do you get on Claude Max?

We estimate about $320 a week, half of Ultra, or about 8 hours of Claude Code. We didn’t measure Max directly.

### Does Fable 5.2 use the limit faster than Opus 5.5?

Yes. Per dollar at list price, it moves the weekly meter about 2.3 times as far. Per hour of work it’s about 4.5 times: 3.0% of the Ultra week in a typical Fable hour against 0.7% on Opus 5.5.

### What happens when you hit the Fable limit?

Claude Code stops Fable requests. You can buy usage credits, billed at API rates, or switch to another model. The rest of your weekly limit stays available for the other models.

### What is a Fable limit reset?

A launch offer that gives back the Fable usage you’ve spent. Max and Ultra subscribers get one to three, depending on how long they’ve paid, to use before March 8, 2027. On Ultra one reset is worth about $640 of Fable usage, and it also gives that share of the weekly limit back.

### Does Claude Ultra still have a 5-hour limit?

Not on verified accounts. Since October 30, 2026, Ultra has only weekly limits once Anthropic has verified the account. Max still has a 5-hour limit.
