---
title: "Decentralized Serving of 1T+ Models on Consumer Hardware"
type: source
publisher: "Pluralis"
url: https://pluralis.ai/blog/decentralized-serving-of-1t-models/
published: 2026-12-16
---

research

# Decentralized Serving of 1T+ Models on Consumer Hardware

DeepSeek V4 Pro, a 1.6T-parameter model, served on 11 RTX PRO 6000s across Europe over the public internet at 17.8 tokens per second per sequence.

We just served DeepSeek V4 Pro, a 1.6T-parameter model, on 11 RTX PRO 6000s spread across seven countries in Europe at a median of 17.8 tok/s per sequence. We did the same with MiMo-V2.6-Pro, a 1.02T model, with 8 GPUs across four countries and a median of 26.6 tok/s. Serving is pipelined; each GPU holds a slice of the model's layers and sends its activations to the next one. As far as we can tell, this is the first time anyone has shown this approach can work at 1T+ scale and deliver usable speeds. For comparison, the largest model we found pipelined over the internet in a research paper is BLOOM-176B, which Petals \[1\] served across Europe and North America in 2023 at 0.83 tok/s per sequence, without speculative decoding.

This demonstrates that serving 1T+ parameter models is not restricted to datacenter compute, and that individuals across the world can combine retail GPUs to run these models together at usable speeds. Achieving this was complex, and required speculative decoding, GPU kernel optimization, network-aware placement, chunked prefill, and the development of a novel activation compression algorithm.

It also brings us one step closer to our broader vision of protocol learning \[2\], where models are trained and owned by the collective. Since asynchronous reinforcement learning (RL) post-training can spend about three quarters of its compute generating rollouts \[3\], efficient decentralized inference is crucial.

# 1 · Pipelined inference and its bottlenecks#

Serving a large language model over the public internet comes with a different set of challenges from serving it in a datacenter. In a conventional setup, datacenter GPUs like B200s are connected through high-bandwidth, low-latency NVLink interconnects. Communication between GPUs is relatively cheap, and most of the decoding time is spent reading model weights from GPU memory. In our setting, the GPUs can be thousands of kilometres apart, connected by networks with orders of magnitude higher latency and lower bandwidth. On top of this, many of the fastest inference kernels are designed for datacenter GPUs rather than the RTX PRO 6000s we use.

To serve models in this setting, we connect the machines in a ring as shown in Figure 1. We partition the model's layers across the GPUs, with each GPU responsible for a subset of consecutive layers, which we call a stage. Neighbouring stages exchange activations over the public internet, and we call each connection a hop. The first stage, the head, converts token IDs into activations, while the last stage, the tail, holds the drafter and verifier.

A request then moves around the ring in two phases: prefill and decoding. During prefill, the model processes the input tokens, such as a prompt or tool call results, filling each stage's KV cache and producing the first output token. During decoding, the tail uses a small drafter to propose `K` tokens at a time, which the full model then verifies in a single pass through the ring. In each decoding round, the head sends a frame containing 1 + `K` rows of activations, one for the current token and `K` for the drafted tokens. The tail verifies the drafts and sends the committed tokens back to the head to start the next round. Each round therefore requires a full trip around the ring, accumulating computation time at every stage and communication time at every hop.

| A ring of six stages and one round, a schematic |  |  | 
|---|---|---|
| part | what it does in a round | term | 
|---|---|---|
| head | turns token IDs into activations and runs its layers | compute | 
| stages 2 to 5 | each runs its slice of the layers | compute | 
| tail | runs the last layers, verifies the drafts and drafts the next `K` | compute | 
| each hop's start | TCP and TLS add their time | overhead | 
| each forward hop | half the hop's RTT, then the frame of 1 + `K` rows (here `K` = 5) over the link's bandwidth | latency, then transfer | 
| the return hop | carries token IDs back to the head | latency | 
| the tail's output | the tokens the round commits | E\[ `C`\] | 

**Each round, one frame goes once around the ring, and the tail checks its drafts and commits the accepted tokens.**Schematic, with six stages where V4 Pro's ring has 11.

In this post, we focus on time to first token (TTFT) and the decoding rate in tokens per second (tok/s) per sequence, for one request at a time. To estimate TTFT and the decoding rate on a given network, we use an analytical performance model. It combines the compute time at each stage, which we get by timing the GPU kernels on individual machines, with the communication time at each hop, which depends on the network's latency and bandwidth.

We estimate the decoding rate per sequence from the number of tokens committed per round and the time each round takes:

where E\[`C`\] is the expected number of tokens committed per round, also called acceptance length, and `T`<sub>round</sub> is the time a typical round takes. `δ` accounts for rounds that take longer than typical, and we set it to 4.9% based on our earlier experiments.

On average, the verifier accepts a fraction `α` of the drafter's `K` tokens per round, and the full model adds one token of its own:

A round's time is the stages' compute time plus three communication costs, each summed over the ring's hops:

where `T`<sub>compute</sub> is the total time spent running the full model across all stages on the current token and the `K` drafted tokens, plus drafting and sampling at the tail. `T`<sub>latency</sub> is the sum of the one-way delays across all hops, each estimated as half the hop's round-trip time (RTT). `T`<sub>transfer</sub> is the total time spent transferring frames, calculated at each hop as the frame size divided by the link's bandwidth. `T`<sub>overhead</sub> is the total transport overhead across all hops, 2.74 ms per hop based on our experiments, plus TLS encryption.

We estimate TTFT as `T`<sub>prefill</sub>, the time to process a prompt sent in `n` chunks:

where `T`<sub>first</sub> is the time the first chunk takes to go around the ring, and `T`<sub>next</sub> is the average time between one chunk finishing and the next. `T`<sub>first</sub> has the same four costs as a decoding round, but for a chunk of the prompt instead of a decoding frame. The other chunks follow right behind it, so each one adds only `T`<sub>next</sub>, which is roughly the time the slowest stage or hop needs for one chunk. Both grow with the chunk size. If the prompt is sent whole, `n` = 1 and `T`<sub>prefill</sub> is just `T`<sub>first</sub>. Appendix A gives the full details.

As a baseline, we take a ring whose machines are chosen without regard to where they are, so a hop can even cross an ocean. We assume an RTT of 80 ms on every hop, typical between two continents \[4\], and a bandwidth of 100 Mbit/s, close to the median home upload in North America \[5\]. Table 1 lists the other assumptions. We use V4 Pro as our running example and report TTFT for a 1,024-token prompt.

After each improvement, we give the new decoding rate and TTFT, and a "How we got these numbers" drop-down shows where each number comes from. Both are modelled unless we say we measured them. Section 4 then tests the model on real machines, and Appendix C lists the runs behind our measurements.

**Sections 2 and 3 improve on this baseline one step at a time.**

| Parameter | Baseline | 
|---|---|
| Model | DeepSeek V4 Pro (1.6T parameters) | 
| Hardware | 11 RTX PRO 6000 GPUs | 
| Network latency | 80 ms RTT per hop | 
| Bandwidth | 100 Mbit/s per hop | 
| Kernels | Initial kernels: DeepSeek's reference kernels with our first tuning for the RTX PRO 6000 | 
| Speculative decoding | Disabled, E\[ `C`\] = 1 | 
| Prefill | Whole 1,024-token prompt ( `n` = 1), one frame per hop | 

With these assumptions, the model predicts a baseline decoding rate of **1.5 tok/s per sequence** and a TTFT of **57.5 s** for a 1,024-token prompt sent whole. Network latency accounts for most of each decoding round, and sending the prompt's activations from stage to stage accounts for most of TTFT.

## How we got these numbers

**113 ms**

**440 ms**

**47 ms**

**30 ms**

**630 ms**

**1.5 tok/s per sequence**

`T`

<sub>first</sub>10 hops × 58.7 MB ÷ 100 Mbit/s + 10.10 s compute + 0.47 s latency and overhead =

**57.5 s**

`n`= 1, so

`T`

<sub>prefill</sub>=

`T`

<sub>first</sub>=

**57.5 s**

In the coming sections, we tackle these bottlenecks one by one, keeping the other assumptions fixed. We start in Section 2 with speculative decoding, which commits more tokens per round, so the same answer takes fewer trips around the ring. Each round then processes more tokens, so we optimize the kernels to keep `T`<sub>compute</sub> nearly flat as the number of drafted tokens grows. That leaves communication, the largest part of the baseline round, which we cut in Section 3. We choose nearby machines to lower `T`<sub>latency</sub>, then use chunked prefill and activation compression to lower `T`<sub>prefill</sub>. In Section 4, we test our predictions on real rings serving V4 Pro, MiMo and V4 Flash. Finally, in Section 5, we discuss what it would take to scale this to home networks and many users, and how large a model rings of different GPUs can hold.

# 2 · Drafting and kernels#

At 1.5 tok/s per sequence, the baseline ring is too slow to be useful. Every token needs a full trip around the ring, and each trip is slow, so we want to get more tokens out of each one. Speculative decoding \[6\] does exactly that. A small drafter proposes the next few tokens, and the full model checks them all in a single trip, keeping the drafts it accepts and adding one token of its own. The more drafts it accepts, the more tokens we get from the same trip. We use DSpark \[7\] to draft `K` = 5 tokens per round, and assume that each round commits E\[`C`\] = 3.8 tokens on average, about the median we later measured on V4 Pro over the 120 prompts of Section 4.

With the initial kernels, though, our model predicts that drafting raises the decoding rate only from 1.5 to **2.6 tok/s per sequence**, even though each round commits 3.8 times as many tokens. Each frame now carries six tokens instead of one, so it takes longer to send, but the bigger problem is compute. On our first V4 Pro ring, a middle stage took almost six times as long to process six tokens as it did for one. This came down to how the initial kernels read the model's weights. Most of a GPU's decoding time goes to reading them from memory, and all six tokens use the same weights, but the kernels handled the tokens largely one at a time, so they read the weights again for each one.

## How we got these numbers

**631 ms**

**276 ms**

**32 ms**

**1,379 ms**

**2.6 tok/s per sequence**

`T`

<sub>first</sub>10 hops × 58.7 MB ÷ 100 Mbit/s + 10.14 s compute + 0.47 s latency and overhead =

**57.6 s**

`n`= 1, so

`T`

<sub>prefill</sub>=

`T`

<sub>first</sub>=

**57.6 s**

So we needed kernels that process all six tokens together and read the weights only once. We couldn't just switch to the fastest existing kernels, because many are built for datacenter GPUs. DeepSeek's FlashMLA, for example, needs matrix instructions the RTX PRO 6000 doesn't have. Instead, we benchmarked the available kernels on our own GPUs and kept the ones that were accurate and faster. Of the 15 kernel families V4 Pro now runs, 8 come from libraries, and we wrote the other 7 for the RTX PRO 6000 ourselves, 2 of them from scratch. In our tests, each extra token now adds about a tenth of the time it used to, or less. Figure 2 shows which kernels we picked, and Appendix B has the details.

| How a kernel came to serve V4 Pro on the RTX PRO 6000 |  |  | 
|---|---|---|
| gate | what it stopped | what we did | 
|---|---|---|
| Runs on the RTX PRO 6000 | FlashMLA, DeepSeek's attention | timed FlashInfer's attention against the incumbent | 
| Matches DeepSeek's reference | FlashInfer's attention and MegaMoE | patched both for DeepSeek's precision | 
| Fastest | DeepGEMM's experts | deployed the routed experts we wrote in CUDA | 
| Served on V4 Pro | 15 kernel families | 2 written from scratch, 5 our operators on others' kernels, 8 from DeepSeek, vLLM, SGLang, FlashInfer and cuBLAS | 

**A library kernel replaced the one we had only if it ran on the RTX PRO 6000, matched DeepSeek's reference and saved at least 1% of a decoding round.**We checked each kernel against fp64 at 1, 4, 6 and 32 rows, and the drafter's head by its acceptance. Read from the kernel records.

With the final kernels, drafting pays off, and our model predicts **4.4 tok/s per sequence**, up from 2.6, as Figure 3 shows. TTFT also falls, from 57.6 to **50.3 s**, because each stage computes the prompt faster. Compute is now only about a tenth of each decoding round. Communication between the GPUs takes up the rest, so we turn to it next.

## How we got these numbers

**81 ms**

**829 ms**

**4.4 tok/s per sequence**

`T`

<sub>first</sub>10 hops × 58.7 MB ÷ 100 Mbit/s + 2.83 s compute + 0.47 s latency and overhead =

**50.3 s**

`n`= 1, so

`T`

<sub>prefill</sub>=

`T`

<sub>first</sub>=

**50.3 s**

| Decoding rate with plain decoding and with drafting, by kernel set, in tok/s per sequence |  |  | 
|---|---|---|
|  | Initial kernels | Final kernels | 
|---|---|---|
| Plain decoding | 1.5 | 1.7 | 
| Drafting | 2.6 | 4.4 | 
| Drafting over plain decoding | 1.7× | 2.6× | 

**Drafting pays off most when an extra row adds little compute time.**V4 Pro on the baseline ring, with E\[

`C`\] = 3.8 and

`K`= 5 when drafting. Modelled.

# 3 · Overcoming the communication bottleneck#

With the final kernels, our model puts the baseline ring at 4.4 tok/s per sequence with a TTFT of 50.3 s. Network latency and frame transfer account for most of each decoding round, and sending the prompt's activations accounts for most of TTFT. We first lower RTT through network-aware placement, choosing the machines and their order, then use chunked prefill to overlap communication with computation, and finally compress the prefill activations each hop sends.

## Network-aware placement#

Placement is the most effective way to cut network latency in our setting. A faster networking stack can trim the overhead, but most of the latency between distant machines comes from how far apart they are and the paths their traffic takes. So we choose which machines join the ring and their order around it, which cuts the latency of every decoding round.

As Figure 4 shows, the path a network provider picks for the traffic can matter more for RTT than distance. While placing MiMo's ring, we measured a median RTT of 15.2 ms between two machines in Czechia on different networks and 6.1 ms between Czechia and Germany. RTTs also changed over the day. For one pair of machines in Czechia, the median rose from 3.2 ms to 25.3 ms during the evening peak and returned to 3.2 ms later that night.

| RTT against distance for the 45 pairs measured while placing MiMo's ring |  |  |  | 
|---|---|---|---|
| pair | approximate distance, km | RTT, ms | light in fibre's floor, ms | 
|---|---|---|---|
| two machines in Czechia | same site | 1.32 | 0.00 | 
| two machines in Czechia | same site | 1.83 | 0.00 | 
| two machines in Czechia | same site | 2.33 | 0.00 | 
| two machines in Czechia | same site | 2.47 | 0.00 | 
| two machines in Czechia | same site | 2.54 | 0.00 | 
| two machines in Czechia | same site | 3.17 | 0.00 | 
| two machines in Czechia | same site | 3.37 | 0.00 | 
| two machines in Czechia | same site | 4.39 | 0.00 | 
| two machines in Czechia | same site | 4.84 | 0.00 | 
| two machines in Czechia | same site | 15.17 | 0.00 | 
| Czechia to Germany | 153 | 6.10 | 1.53 | 
| Czechia to Germany | 153 | 10.81 | 1.53 | 
| Czechia to Germany | 153 | 11.63 | 1.53 | 
| Czechia to Germany | 153 | 12.86 | 1.53 | 
| Czechia to Germany | 153 | 15.21 | 1.53 | 
| two machines in Germany | 238 | 16.92 | 2.38 | 
| Czechia to Germany | 280 | 18.81 | 2.80 | 
| Czechia to Germany | 280 | 18.91 | 2.80 | 
| Czechia to Germany | 280 | 19.98 | 2.80 | 
| Czechia to Germany | 280 | 20.35 | 2.80 | 
| Czechia to Germany | 280 | 21.28 | 2.80 | 
| Czechia to Hungary | 444 | 22.46 | 4.44 | 
| Czechia to Hungary | 444 | 24.91 | 4.44 | 
| Czechia to Hungary | 444 | 25.04 | 4.44 | 
| Czechia to Hungary | 444 | 25.12 | 4.44 | 
| Czechia to Hungary | 444 | 26.01 | 4.44 | 
| Germany to Switzerland | 444 | 11.17 | 4.44 | 
| Germany to Poland | 517 | 23.21 | 5.17 | 
| Czechia to Poland | 518 | 16.87 | 5.18 | 
| Czechia to Poland | 518 | 18.88 | 5.18 | 
| Czechia to Poland | 518 | 25.90 | 5.18 | 
| Czechia to Poland | 518 | 28.99 | 5.18 | 
| Czechia to Poland | 518 | 32.64 | 5.18 | 
| Czechia to Switzerland | 526 | 13.42 | 5.26 | 
| Czechia to Switzerland | 526 | 13.79 | 5.26 | 
| Czechia to Switzerland | 526 | 15.13 | 5.26 | 
| Czechia to Switzerland | 526 | 15.82 | 5.26 | 
| Czechia to Switzerland | 526 | 23.23 | 5.26 | 
| Hungary to Poland | 544 | 44.34 | 5.45 | 
| Germany to Hungary | 589 | 26.57 | 5.89 | 
| Germany to Poland | 631 | 18.32 | 6.31 | 
| Germany to Switzerland | 670 | 17.40 | 6.70 | 
| Germany to Hungary | 688 | 36.08 | 6.88 | 
| Hungary to Switzerland | 789 | 28.50 | 7.89 | 
| Poland to Switzerland | 1,043 | 34.88 | 10.43 | 

**Distance sets a floor on RTT, and the network path decides the rest.**Each dot is one of the 45 machine pairs measured for MiMo's ring. Measured.

We automate placement in four steps:

1. **Plan.** Estimate the RTT between available machines from where they are, and find the regions likely to hold a ring with short hops.
2. **Measure.** Rent more machines than the ring needs and measure the RTT and bandwidth between every pair.
3. **Optimize.** Choose the machines and their order around the ring to minimize communication time, counting both latency and transfer time. This is a travelling salesman problem in which we also choose which machines to visit, and we solve it exactly with integer programming.
4. **Validate.** Measure the chosen ring's links with the frames it will actually send. If a link is slower than expected, choose again before releasing the unused machines.

| Machines rented for MiMo's placement and what became of each, measured |  |  | 
|---|---|---|
| machine | drawn in | outcome | 
|---|---|---|
| 1 | Berlin | ring, stage 1 | 
| 2 | Germany | ring, stage 2 | 
| 3 | Switzerland | ring, stage 3 | 
| 4 | Czechia | ring, stage 4 | 
| 5 | Czechia | ring, stage 5 | 
| 6 | Czechia | ring, stage 6 | 
| 7 | Czechia | ring, stage 7 | 
| 8 | Poland | ring, stage 8 | 
| 9 | no place read | no answer | 
| 10 | no place read | no answer | 
| 11 | no place read | no answer | 
| 12 | no place read | no answer | 
| 13 | Czechia | released | 
| 14 | Hungary | released | 

| Hops around MiMo's ring in order from the Berlin head, measured |  |  |  | 
|---|---|---|---|
| hop | from | to | RTT, ms | 
|---|---|---|---|
| 1 | Berlin | Germany | 16.8 | 
| 2 | Germany | Switzerland | 11.2 | 
| 3 | Switzerland | Czechia | 13.8 | 
| 4 | Czechia | Czechia | 1.8 | 
| 5 | Czechia | Czechia | 2.6 | 
| 6 | Czechia | Czechia | 2.6 | 
| 7 | Czechia | Poland | 16.9 | 
| 8 | Poland | Berlin | 23.2 | 

| Machine pairs by median TCP connect RTT, measured |  | 
|---|---|
| RTT, ms | pairs | 
|---|---|
| under 5 | 9 | 
| 5 to 15 | 7 | 
| 15 to 25 | 18 | 
| over 25, barred | 11 | 

**Of 14 rented machines, 10 responded and 8 formed MiMo's ring, with a mean hop RTT of 11.1 ms.**Machine locations are approximate within each country. Measured.

Figure 5 shows the search that chose MiMo's ring. Averaged over random orders, its 8 GPUs come to 15.6 ms per hop, and the order our search chose averaged 11.1 ms. For V4 Pro, if placement cuts the RTT from 80 to 15 ms per hop, our model predicts that the decoding rate rises from 4.4 to **7.7 tok/s per sequence**. TTFT only falls from 50.3 to **49.9 s**, because a prompt sent whole goes around the ring once and latency is a small part of `T`<sub>first</sub>. At this RTT, drafting on the initial kernels would gain almost nothing over plain decoding, 3.5 tok/s per sequence either way, so we fixed the kernels first.

## How we got these numbers

**82.5 ms**

**471.4 ms**

**7.7 tok/s per sequence**

**272.7 ms**

**3.5 tok/s per sequence**

**1,021.6 ms**

**3.5 tok/s per sequence**

`T`

<sub>first</sub>10 hops × 58.7 MB ÷ 100 Mbit/s + 2.83 s compute + 0.11 s latency and overhead =

**49.9 s**

`n`= 1, so

`T`

<sub>prefill</sub>=

`T`

<sub>first</sub>=

**49.9 s**

In a network where many people contribute GPUs to serve the same model, placement would get better, because a bigger pool gives more ways to build a ring with short hops, and RTTs could go much lower. The shortest hop on our rings, between two machines on different networks in Prague, had an RTT of 1.8 ms. There, each participant would already hold a given set of the model's layers, so placement would become a simpler shortest-path problem. We also plan to have placement follow changing network conditions and replace a machine when its connection gets worse or it goes offline. If a denser network cut the average RTT from 15 to 5 ms per hop, our model predicts that V4 Pro's decoding rate would rise from 7.7 to 8.7 tok/s per sequence.

## How we got these numbers

**27.5 ms**

**416.4 ms**

**8.7 tok/s per sequence**

## Chunked prefill#

Even on a low-latency ring, activations still have to cross every hop, and how long that takes depends on their size and each link's bandwidth. V4 Pro's hyper-connections carry four residual streams between layers instead of one, so with speculative decoding at `K` = 5, each frame carries 345 KB of activations across every forward hop, while the hop back to the head carries only the token IDs for the next round. Prefill sends far more, since it carries the activations of every uncached input token, 58.7 MB per forward hop for a 1,024-token prompt. In agentic workloads, a single tool call can return thousands of tokens that the model must process before it can continue generating.

If we sent a 1,024-token prompt whole, each stage would finish it before sending its 58.7 MB on, so the transfers would run one after another and `T`<sub>first</sub> alone would take 49.9 s. Chunked prefill splits the prompt into 32 chunks of 32 tokens, so a stage computes one chunk while the previous one crosses the next hop, as Figure 6 shows. The first chunk is 32 times smaller, which cuts `T`<sub>first</sub> to 1.73 s, and each of the other 31 chunks adds only `T`<sub>next</sub>, the 0.147 s a link takes to send one. Our model predicts that chunked prefill cuts TTFT from 49.9 to **6.3 s**, while the decoding rate stays at 7.7 tok/s per sequence.

## How we got these numbers

**471.4 ms**

**7.7 tok/s per sequence**

`T`

<sub>first</sub>10 hops × 1.84 MB ÷ 100 Mbit/s + 0.15 s compute + 0.11 s latency and overhead =

**1.73 s**

`T`

<sub>next</sub>1.84 MB ÷ 100 Mbit/s =

**0.147 s**

**6.3 s**

| Prefill of a 1,024-token prompt on 11 GPUs at 15 ms RTT and 100 Mbit/s per hop, sent whole and in 32-token chunks, by stage and hop |  |  |  |  |  |  | 
|---|---|---|---|---|---|---|
| prompt | TTFT, s | sending on the first token's path, s | compute, s | latency and overhead, s | the first chunk's trip, s | each later chunk, s | 
|---|---|---|---|---|---|---|
| sent whole | 49.9 | 46.98 | 2.83 | 0.11 | 49.91 | none | 
| in 32-token chunks | 6.3 | 6.02 | 0.18 | 0.11 | 1.73 | 0.147 | 

**Chunked prefill overlaps communication with computation, cutting TTFT from 49.9 to 6.3 s.**V4 Pro at 15 ms RTT and 100 Mbit/s per hop. Modelled.

Datacenter engines chunk prefill mainly to batch prompts alongside other requests' decoding and to bound memory use, and their pipelines use chunks of thousands of tokens. Over the internet, chunking matters far more, because communication takes up most of prefill. Bandwidth still matters, since every chunk after the first adds `T`<sub>next</sub> and a single slow hop can set it, so our placement algorithm weighs both latency and bandwidth.

Even with chunked prefill, sending the prompt's activations between stages dominates TTFT for long prompts at home upload speeds. An 8,000-token prompt has 250 chunks, so `T`<sub>next</sub>, the 0.147 s a 100 Mbit/s link takes to send one, is paid 249 times. At 100 Mbit/s per hop, transfer time is also the largest part of a decoding round. Requiring faster uploads would rule out most machines, so we focused on sending fewer bytes per frame. Figure 7 models TTFT for an 8,000-token V4 Pro prompt using the 13.8× compression ratio we measured. At 100 Mbit/s, the predicted TTFT falls from 38.4 to **8.7 s**, a 4.4× speedup. It's less than 13.8× because we keep at most 12 chunks in flight, and that limit now sets `T`<sub>next</sub>, at about 0.033 s, instead of the links. The slowest links gain the most, with a 7.0× speedup at 50 Mbit/s. To send frames that small, we needed a way to encode the activations without retraining the model.

## How we got these numbers

**276.2 ms**

**471.4 ms**

**38.4 s**

`T`

<sub>first</sub>, compressed10 hops × 0.133 MB ÷ 100 Mbit/s + 0.18 s compute and coding + 0.11 s latency and overhead =

**0.40 s**

`T`

<sub>next</sub>, compressed0.40 s ÷ 12 =

**0.033 s**

**8.7 s**

| TTFT for an 8,000-token V4 Pro prompt against the bandwidth per hop, its activations sent as they are and compressed by the ratio the slider sets |  |  |  |  |  |  | 
|---|---|---|---|---|---|---|
| bandwidth per hop, Mbit/s | TTFT uncompressed, s | TTFT compressed 2×, s | TTFT compressed 4×, s | TTFT compressed 8×, s | TTFT compressed 13.8×, s | TTFT compressed 16×, s | 
|---|---|---|---|---|---|---|
| 25 | 152.5 | 76.4 | 38.5 | 22.3 | 15.6 | 14.3 | 
| 35 | 109.0 | 54.7 | 29.2 | 17.7 | 12.9 | 12.0 | 
| 50 | 76.4 | 38.5 | 22.3 | 14.3 | 10.9 | 10.3 | 
| 70 | 54.7 | 29.2 | 17.7 | 12.0 | 9.6 | 9.2 | 
| 100 | 38.4 | 22.3 | 14.3 | 10.3 | 8.7 | 8.3 | 
| 150 | 27.2 | 17.0 | 11.6 | 9.0 | 7.9 | 7.7 | 
| 200 | 21.8 | 14.3 | 10.3 | 8.3 | 7.5 | 7.4 | 
| 300 | 16.4 | 11.6 | 9.0 | 7.7 | 7.2 | 7.1 | 
| 500 | 12.2 | 9.5 | 8.0 | 7.2 | 6.9 | 6.8 | 
| 700 | 10.3 | 8.6 | 7.5 | 7.0 | 6.7 | 6.7 | 
| 1,000 | 8.9 | 8.0 | 7.2 | 6.8 | 6.6 | 6.6 | 
| 1,500 | 7.9 | 7.4 | 6.9 | 6.7 | 6.6 | 6.5 | 
| 2,000 | 7.4 | 7.2 | 6.8 | 6.6 | 6.5 | 6.5 | 
| 3,000 | 6.9 | 6.9 | 6.7 | 6.5 | 6.5 | 6.5 | 
| 5,000 | 6.5 | 6.7 | 6.6 | 6.5 | 6.5 | 6.5 | 
| 10,000 | 6.2 | 6.6 | 6.5 | 6.5 | 6.4 | 6.4 | 

**Compression cuts TTFT most on slower links.**V4 Pro at 15 ms RTT per hop, with the codec's encode and decode time on every hop. Modelled.

## Activation compression#

Prefill is where activation compression pays off most. A decoding frame carries only 1 + `K` rows, one per token, while a prefill sends the activations of many tokens at once. Agents prefill after every tool call, as Figure 8 shows, and our SWE-Bench-Pro Hard agents took about 75 turns per task. We therefore compress only prefill activations in this post. V4 Pro and MiMo weren't trained to communicate through low-dimensional representations, so sending fewer bytes without pre-training either model from scratch means compressing the activations they already produce. To this end, we developed Anchor Reference Coding (ARC), a new method that rotates the activations into a basis that concentrates their energy in a few directions and handles the outliers with a custom entropy-coding kernel.

| One agent turn on a ring of stages connected by internet hops |  | 
|---|---|
| part | what it does | 
|---|---|
| Tool result | prefill into the head | 
| Head | a GPU server running its layers | 
| Stage 2 | a GPU server running its layers | 
| Tail | a GPU server running its layers | 
| each hop | the prefill, compressed by ARC, and decoding's 1 + `K` tokens a round | 
| Tool call | decoded by the tail | 
| Tool runs | repeats every turn, about 75 turns per SWE-Bench-Pro Hard task | 

**Each agent turn starts with a prefill that must cross every hop.**ARC compresses that prefill at each hop.

### ARC in four steps#

After a one-time calibration, the sending stage uses ARC to compress each token's activation `x` in four steps, and the receiving stage undoes them in reverse order, as Figure 9 shows. Only the third step is lossy, and only the encoded bitstream crosses the hop.

| How ARC sends activations from one stage to the next |  |  |  |  |  | 
|---|---|---|---|---|---|
| step | sending stage | sends | held by both stages | receiving stage | rebuilds | 
|---|---|---|---|---|---|
| 1 | Subtract anchor | r = x − a | W | Add anchor | a + V(gΔq) | 
| 2 | Rotate | c = Vᵀr | V, Λ | Rotate back | V(gΔq) | 
| 3 | Quantize | q = round(c/(gΔ)) | Δ | Dequantize | gΔq | 
| 4 | Encode | q, g → bits | ANS kernel | Decode | bits → q, g | 

**The sending stage compresses activations in four steps, and the receiving stage undoes them.**Each card pairs a step with its inverse and the parameter both stages share.

#### Calibration#

Before serving, we fit an anchor predictor and a rotation for each hop on about 200,000 tokens of public DeepSeek V4 Pro coding-agent traces on SWE-bench Verified. One forward pass gives two real-valued matrices, the `T` × `d` activation matrix `X` and the `T` × `k` token embedding matrix `E`. We centre each by its mean, `μ`<sub>`x`</sub> for `X` and `μ`<sub>`e`</sub> for `E`, and fit the anchor predictor and the rotation from the centred matrices:

The anchor predictor `W` is a ridge regression from embeddings to activations, with a small penalty `ρ`. We obtain the rotation `V` from the eigendecomposition of the covariance matrix of the predictor's residuals. The columns of `V` are its eigenvectors, and `Λ` is diagonal, with each entry `λ`<sub>`i`</sub> giving the residual variance along the corresponding eigenvector.

#### Step 1 · Subtract the anchor#

We subtract the anchor `a`, the estimated average activation for this token. Both stages hold the anchor, so only the residual `r` has to be sent.

#### Step 2 · Rotate#

We rotate the residual into its eigenbasis, where its energy concentrates in a few directions and the other coordinates are close to zero.

#### Step 3 · Quantize#

We round the rotated values to integers. This is the only lossy step, and most coordinates round to exactly zero.

The gain `g` puts every token on the same scale and is sent with `q`. The relative step size `s` controls the tradeoff between payload size and rounding error. It can be tuned per hop, but we use `s` = 1 everywhere.

#### Step 4 · Encode#

We entropy-code the integers losslessly with asymmetric numeral systems (ANS), using a custom GPU kernel that codes in parallel. It splits the feature dimensions into 64 groups, each with its own frequency table built per prefill chunk, and sends rare large values through a separate escape path. Compared with NVIDIA's nvCOMP library, it encodes and decodes more efficiently and handles outliers better.

#### Reconstruction#

The receiving stage undoes the steps in reverse order to reconstruct the activation:

The only error comes from rounding, and it stays small because only low-energy directions round to zero.

### Results#

We evaluated V4 Pro with ARC on every prefill, untuned at `s` = 1, against the uncompressed model and against TAH-Quant, our baseline. Compression only helps if results stay on par, so we checked accuracy first and then the effect on TTFT, using three sets of data:

- **Fit.** The SWE-bench Verified agent traces used for calibration, which contain no evaluation task.
- **Accuracy.** SWE-Bench-Pro Hard, our main target, with 51 multi-turn agentic tasks, alongside GPQA Diamond with 198 questions, and AIME 2025 and AIME 2026 with 30 problems each. On SWE-Bench-Pro Hard, we count tasks whose patch passes the repository's tests and exclude runs whose patch could not be captured. On the question sets, we count answers finished before a length limit.
- **TTFT.** 40 prompts cut from V4 Pro's own SWE-Bench-Pro Hard agent sessions, 10 each at 1,024, 2,048, 4,096 and 8,000 tokens.

ARC made prefill payloads 13.8× smaller on the wire and stayed on par with the uncompressed model on all four benchmarks, as Figure 10 shows. The differences were within a point, smaller than the spread between runs. TAH-Quant broke down near that rate. At 7.8×, the highest rate at which it kept the model usable, it landed at or a few points below the uncompressed model. At 12.7×, set slightly below ARC's rate in TAH-Quant's favour, most of its values got a single bit and it scored zero on every benchmark. We stopped its SWE-Bench-Pro Hard run at that rate after 20 tasks with none solved. MXFP8 and NVFP4, the other quantizers we tried, preserved accuracy, but their bit widths cap them at about 2× and 4×. Every rate here is prefill compression against 16-bit activations, and ARC's was measured on SWE-Bench-Pro Hard.

## Table

| Setting | SWE-Bench‑Pro Hard51 tasks | GPQA Diamond198 questions | AIME 202530 problems | AIME 202630 problems | 
|---|---|---|---|---|
| Uncompressed | 78% | 96% | 100% | 100% | 
| ARC at 13.8× | 77% | 96% | 100% | 100% | 
| TAH-Quant at 7.8× | 75% | 93% | 100% | 100% | 
| TAH-Quant at 12.7× | 0% | 0% | 0% | 0% | 

**ARC kept V4 Pro's accuracy where TAH-Quant dropped to zero.**Uncompressed and ARC bars pool three runs, and each TAH-Quant bar is one run.

We measured TTFT on a controlled ring with V4 Pro's 11 stages on 11 rented machines, each with one RTX PRO 6000. We emulated the links in software by capping each sender's upload at 100 Mbit/s and setting each hop's RTT to 15 ms. On that ring, the smaller payloads cut median TTFT by 4.6×, from 40.4 s to **8.8 s** for an 8,000-token prompt, as Figure 11 shows. The speedup grew with prompt length and reached 5.7× with 64-token prefill chunks. Each median covers 10 agent prompts per length.

## Table

| Chunk, tokens | Prompt, tokens | Uncompressed, s | ARC on prefill, s | Speed‑up | 
|---|---|---|---|---|
| 32 | 1,024 | 6.8 | 1.6 | 4.1× | 
| 32 | 2,048 | 11.7 | 2.7 | 4.3× | 
| 32 | 4,096 | 21.6 | 4.8 | 4.5× | 
| 32 | 8,000 | 40.4 | 8.8 | 4.6× | 
| 64 | 1,024 | 8.4 | 1.7 | 5.0× | 
| 64 | 2,048 | 13.3 | 2.5 | 5.4× | 
| 64 | 4,096 | 23.1 | 4.2 | 5.5× | 
| 64 | 8,000 | 41.9 | 7.3 | 5.7× | 

**ARC cut median TTFT by 4.1× to 5.7×.**The panels differ in how many tokens each prefill chunk carries.

ARC is our early method, and a paper with the full details is coming. So far we've applied it only to prefill, and we plan to extend it to decoding next. At 100 Mbit/s per hop, sending V4 Pro's decoding frame takes more than half of each round. If decoding frames compress as well as prefill's and each hop spends as long coding them as it does a prefill chunk, our model predicts that V4 Pro's decoding rate rises from 7.7 to **14.9 tok/s per sequence**.

## How we got these numbers

**110.6 ms**

**20.0 ms**

**30.3 ms**

**243.4 ms**

**14.9 tok/s per sequence**

# 4 · Testing our predictions on real machines#

In the previous two sections, our optimizations raised V4 Pro's predicted decoding rate from 1.5 to 7.7 tok/s per sequence, or 14.9 with decoding compression, and cut its TTFT for a 1,024-token prompt from 57.5 to 6.3 s. Here, we test that performance model on three real rings, where each GPU ran on its own host and every hop crossed the public internet between two different networks. Table 2 reports each ring's median decoding rate and its median TTFT for a 1,024-token prompt. Appendix C has the details behind those numbers, including each ring's setup, the prompts we sent and the results by workload and prompt length.

The real links were faster than the model's 100 Mbit/s setting, but by far more during decoding than during prefill. Decoding frames crossed every hop above the 100 Mbit/s we assumed, so the rounds were closer to the compressed case at the end of Section 3 than to the 100 Mbit/s one, which favours decoding. During prefill, though, the slowest hop delivered only about 110 Mbit/s on V4 Pro's ring and 150 Mbit/s on MiMo's.

**Experimental setup.** Every ring served the same prompts, one request at a time, uncached, at temperature 1.0.

- **Machines.** Every GPU was an RTX PRO 6000, rented on its own host, and no link was capped or emulated. Table C1 lists each hop's measured RTT and how fast decoding frames crossed the hops during placement.
- **Decoding rate.** 120 prompts, 30 drawn at random from each of four workloads: chat (Arena-Hard-v2's creative-writing prompts), maths (MATH-500), code (LiveCodeBench) and coding-agent turns (OpenHands episodes from SWE-rebench, each ending in real tool output). The workloads accept drafts at very different rates, with V4 Pro's median E\[`C`\] ranging from 2.8 on chat to 5.3 on agent turns, so the median over all 120 doesn't rest on one easy workload. Each answer is up to 256 tokens.
- **TTFT.** 59 prompts at each of 1,024, 2,048, 4,096 and 8,000 tokens, cut from SWE-rebench tool output, which is what an agent sends the model after each tool call. Table 2 reports the medians at 1,024 tokens, and Table C5 in Appendix C those at every length.

**V4 Flash decoded fastest and had the shortest TTFT, on the fewest GPUs.**Measured medians over 120 prompts in four workloads, and over 59 uncached 1,024-token prompts for TTFT. V4 Pro's results were rebuilt from the machines' records, as Appendix C explains.

| Model | GPUs | Countries | Median decoding rate (tok/s per sequence) | Median TTFT at 1,024 tokens (s) | 
|---|---|---|---|---|
| V4 Pro | 11 | 7 | 17.8 | 5.42 | 
| MiMo | 8 | 4 | 26.6 | 1.95 | 
| V4 Flash | 3 | 1 | 76.4 | 0.72 | 

We computed each ring's round time from the links we measured before its benchmark. Our model doesn't predict acceptance, so we gave it each prompt's measured E\[`C`\]. This makes the comparison a test of the round time rather than of acceptance. As Figure 12 shows, our model predicted 11 of the 12 workloads 7 to 15% low, outside our ±5% band, mainly because the median rounds on V4 Pro, MiMo and V4 Flash ran 7%, 7% and 14% shorter than modelled.

| (a) Measured against predicted median decoding rate, one point a ring and workload, in tok/s per sequence |  |  |  |  |  | 
|---|---|---|---|---|---|
| model | workload | prompts | predicted | measured | predicted against measured | 
|---|---|---|---|---|---|
| V4 Pro | chat | 30 | 11.48 | 13.49 | 14.9% low | 
| V4 Pro | maths | 30 | 18.27 | 20.29 | 10.0% low | 
| V4 Pro | code | 30 | 13.89 | 15.70 | 11.5% low | 
| V4 Pro | coding-agent turn | 30 | 21.52 | 23.26 | 7.5% low | 
| MiMo | chat | 30 | 15.61 | 17.92 | 12.9% low | 
| MiMo | maths | 30 | 24.55 | 26.83 | 8.5% low | 
| MiMo | code | 30 | 23.26 | 26.31 | 11.6% low | 
| MiMo | coding-agent turn | 30 | 33.52 | 36.41 | 7.9% low | 
| V4 Flash | chat | 30 | 46.66 | 54.48 | 14.4% low | 
| V4 Flash | maths | 30 | 76.90 | 85.17 | 9.7% low | 
| V4 Flash | code | 30 | 60.87 | 67.13 | 9.3% low | 
| V4 Flash | coding-agent turn | 30 | 98.09 | 98.62 | 0.5% low | 

| (b) TTFT in seconds by prompt length, predicted and measured |  |  |  |  |  |  |  |  | 
|---|---|---|---|---|---|---|---|---|
| model | prompt, tokens | prompts | predicted, warm | first chunk, measured | predicted | predicted, hop rates during the run | measured median | measured p95 | 
|---|---|---|---|---|---|---|---|---|
| V4 Pro | 1,024 | 59 | 1.80 | 0.52 | 2.32 | 5.40 | 5.42 | 7.30 | 
| V4 Pro | 2,048 | 59 | 3.20 | 0.52 | 3.72 | 9.68 | 9.73 | 12.44 | 
| V4 Pro | 4,096 | 59 | 5.94 | 0.52 | 6.46 | 18.25 | 18.26 | 23.75 | 
| V4 Pro | 8,000 | 59 | 11.21 | 0.52 | 11.73 | 34.59 | 34.57 | 42.64 | 
| MiMo | 1,024 | 59 | 2.04 | 0.26 | 2.30 | – | 1.95 | 2.50 | 
| MiMo | 2,048 | 59 | 3.80 | 0.26 | 4.06 | – | 3.40 | 4.80 | 
| MiMo | 4,096 | 59 | 7.34 | 0.26 | 7.60 | – | 5.97 | 8.31 | 
| MiMo | 8,000 | 59 | 14.07 | 0.26 | 14.33 | – | 11.27 | 15.61 | 
| V4 Flash | 1,024 | 59 | 0.67 | 0.03 | 0.69 | – | 0.72 | 1.02 | 
| V4 Flash | 2,048 | 59 | 1.25 | 0.03 | 1.28 | – | 1.39 | 2.26 | 
| V4 Flash | 4,096 | 59 | 2.48 | 0.03 | 2.50 | – | 2.44 | 3.92 | 
| V4 Flash | 8,000 | 59 | 4.81 | 0.03 | 4.84 | – | 4.63 | 6.12 | 

**Each point compares a ring's measured median with the model's prediction, by workload for the decoding rate and by prompt length for TTFT. The dashed line reruns V4 Pro's model with the hop rates its run delivered.**

The model's TTFT came within 9% of V4 Flash's medians and ran 18 to 27% above MiMo's. V4 Pro's medians were 2.3 to 2.9 times the model's, mainly because one hop delivered only about 110 Mbit/s during prefill, against at least 528 Mbit/s in our tests before the benchmark, and that hop set `T`<sub>next</sub>. Between 1,024 and 8,000 tokens, V4 Pro's measured median TTFT rose by 0.134 s for each extra chunk, which is how long that hop takes to send one, and with the hop at 110 Mbit/s, the model comes within 3% at all four prompt lengths. Slow links like this one are why activation compression matters. If prefill had been compressed 13.8×, our model predicts that V4 Pro's median TTFT on this ring would have dropped from 5.4 to **1.6 s** for a 1,024-token prompt, even with that hop still at 110 Mbit/s. Our TTFT measurements also include the cost of slow-start restart, which lengthens `T`<sub>first</sub> as Appendix A explains, so our model adds each ring's measured cost to its prediction.

V4 Flash, the smallest model, fits on 3 GPUs, so each decoding round computes 3 stages and crosses 3 hops, where V4 Pro's has 11 of each. A stage takes about the same time on all three models, so it's the smaller number of stages, not less compute per stage, that gives V4 Flash its rate. As far as we can tell, our median of 76.4 tok/s per sequence is the fastest decoding rate published for V4 Flash pipelined across the public internet. Fewer stages also make prefill faster, and V4 Flash's smaller chunks crossed faster links, so each extra chunk added far less to its TTFT than on V4 Pro. That suits agentic workloads, where each turn waits on a long tool output before a short answer. The same 30 coding-agent turns, sent uncached, took a median of 6.1 s on V4 Flash against 36.4 s on V4 Pro.

# 5 · Scaling this system#

So far, we've shown that a ring of GPUs can serve these models over the public internet, one request at a time, on rented machines with good connections. Scaling this up means running rings over home connections, serving many users at once, and fitting large models on the GPUs people own. Home uploads are slower than most of the links we tested, which is where compression comes in. On an emulated ring with 100 Mbit/s links, it already cut the measured median TTFT for long prompts by more than 4×.

On such links, though, bandwidth is still the main limit, because decoding frames are sent uncompressed and take up more than half of V4 Pro's predicted round. The next step is to extend the compression from prefill to decoding, which would raise the decoding rate on low-bandwidth links like the ones most people have at home. And since ARC is lossy, each hop could be compressed only as much as its own link needs, so fast hops send raw activations and a slow link stops setting the pace for the whole ring.

In the longer term, the models themselves can send less. We used our subspace networks architecture \[8\], which learns to communicate through low-dimensional representations between stages, to pre-train Pluralis-8B over the public internet with 100× activation compression \[9\]. With more models trained this way, and that much compression during decoding, bandwidth would no longer be the bottleneck, even on home links.

Home machines are also harder to reach. Their routers use network address translation (NAT), which shares one public address among a home's devices and drops connections that start from outside \[10\]. Two machines behind NAT can usually still connect by hole punching, where both send packets to each other's public address at about the same time. This works about 70% of the time \[11\], and when it fails, a relay carries the traffic \[10\]. The network would choose each hop's transport from the two machines it connects, as Table B1 in Appendix B shows. QUIC, a newer transport protocol, suits home machines because it can keep a connection alive when a public address changes \[12\]. But on fast links, TCP is usually the better choice, since QUIC's throughput depends on how each implementation is tuned \[13\] and can fall below TCP's \[14\].

Home machines come and go, so the network has to find a fast ring among whoever is online, and replace a machine that leaves without losing the conversation. The more people are online, the easier that gets, because there are more nearby machines to choose from. If every hop of V4 Pro's ring were as short as the 1.8 ms Prague hop from Section 3, with decoding compressed and links still at 100 Mbit/s, our model predicts 21.2 tok/s per sequence, against 14.9 at 15 ms.

## How we got these numbers

**9.9 ms**

**170.8 ms**

**21.2 tok/s per sequence**

A shared ring also has to serve many people at once, which our engine doesn't do yet. With one request at a time, every GPU and link sits idle for most of each round. Datacenter engines fill that time with batching, which computes several users' tokens in the same pass. On our rings, though, a bigger batch means a bigger frame on every hop, so everyone's round gets longer. Instead, we'd keep the frames small and send many of them around the ring at once, so a GPU can work on one user's frame while another's is still on its way. A new user's prompt would then move through the idle gaps in small chunks, as Figure 13 shows.

## Table

| The schematic's assumptions |  |  | 
|---|---|---|
| Part | Time | Note | 
|---|---|---|
| a stage | 1 unit | for a decoding frame or a prompt chunk | 
| a link | 2 units for a decoding frame, 1 for a chunk | a chunk's activations are compressed | 
| a round | 12 units | room for 4 frames, one every 3 units | 
| users | 3 decoding, then a new one | its prompt in 5 chunks | 
| who goes first | decoding frames | a chunk waits until a stage or link is idle | 

**While the ring has idle time, a new user's prompt moves through the gaps in small chunks, and the people already decoding barely slow down.**Schematic of a ring of four stages.

Our model predicts that adding users this way slows the others down very little until a link or a GPU has no idle time left. After that, it's better to let new requests wait in a queue. Agents fill slow links sooner, since each turn can send the activations of a long prompt, and compressing them would let more agents share a ring. Appendix A gives our model's estimate of how many users fit, and Figure A1 shows the tradeoff between total throughput and each user's decoding rate.

Smaller models leave more room for batching, because they need fewer GPUs and so fewer stages. V4 Flash needs only three GPUs, so its rounds are short and mostly compute, and its frames are small enough that batching would add little transfer time on fast links. That would let us choose the batch size to fit the workload. Chat and agents need small batches, so that each user gets a high decoding rate. RL rollouts and batch generation care more about total throughput, so they can use large batches and accept a lower rate per sequence.

With larger models, the limit is memory. A 1T+ model needs about a terabyte of GPU memory just for its weights, far more than one person's GPUs hold. A ring combines the memory of every GPU in it, but one GPU limits how far that goes. In V4 Pro's ring, the tail holds the drafter, the verifier that checks its drafts, and the model's last two layers. Once those no longer fit on one GPU, adding more GPUs doesn't help.

Figure 14 shows where that limit falls for models built like V4 Pro, with 15 ms RTT and 100 Mbit/s on every hop and our benchmark's median acceptance. Its rates assume decoding frames compress by the same 13.8× we measured on prefill. A ring of RTX PRO 6000s, with 96 GB each, holds up to about 2.0T parameters. With 32 GB RTX 5090s it holds about 450B, and with 16 GB RTX 5080s about 50B.

Larger models also run slower, because they need more GPUs and each one adds a hop to every decoding round. Our model predicts about 18 tok/s per sequence or more for rings of up to 8 GPUs, which is enough for a 1.2T model on RTX PRO 6000s, and about 13 tok/s for the slowest rings in the figure, with 13 GPUs. With decoding frames sent whole, as our engine sends them today, those rings would run at about 6.6 tok/s, a little faster than people read \[15\].

## Table

| Largest model by GPU, for models built like V4 Pro with the drafter and the verifier on the last GPU, every hop over the internet at 15 ms RTT and 100 Mbit/s per hop, with decoding frames compressed 13.8× |  |  |  |  |  | 
|---|---|---|---|---|---|
| GPU | Memory | One GPU | Up to 8 GPUs | Largest ring, GPUs | tok/s per sequence on it, modelled | 
|---|---|---|---|---|---|
| RTX 5080 | 16 GB | none | none | 53.6B on 9 | 15 | 
| RTX 5090 | 32 GB | none | 279B | 445B on 13 | 13 | 
| RTX PRO 6000 | 96 GB | 126B | 1.24T | 2.02T on 13 | 13 | 
| B200 | 180 GB | 287B | 2.53T | 4.08T on 13 | capacity only | 
| B300 | 288 GB | 493B | 4.19T | 6.73T on 13 | capacity only | 

| Step by step: the largest model each ring size holds, at 15 ms RTT and 100 Mbit/s per hop, with decoding frames compressed 13.8× |  |  |  | 
|---|---|---|---|
| GPU | GPUs | Largest model | tok/s per sequence, modelled | 
|---|---|---|---|
| RTX 5080 | 9 | 53.6B | 15 | 
| RTX 5090 | 3 | 81.9B | 34 | 
| RTX 5090 | 4 | 122B | 29 | 
| RTX 5090 | 5 | 162B | 26 | 
| RTX 5090 | 6 | 199B | 23 | 
| RTX 5090 | 7 | 231B | 21 | 
| RTX 5090 | 8 | 279B | 19 | 
| RTX 5090 | 9 | 308B | 18 | 
| RTX 5090 | 10 | 336B | 16 | 
| RTX 5090 | 11 | 400B | 15 | 
| RTX 5090 | 13 | 445B | 13 | 
| RTX PRO 6000 | 1 | 126B | 51 | 
| RTX PRO 6000 | 2 | 287B | 36 | 
| RTX PRO 6000 | 3 | 449B | 31 | 
| RTX PRO 6000 | 4 | 602B | 27 | 
| RTX PRO 6000 | 5 | 767B | 24 | 
| RTX PRO 6000 | 6 | 916B | 22 | 
| RTX PRO 6000 | 7 | 1.04T | 20 | 
| RTX PRO 6000 | 8 | 1.24T | 18 | 
| RTX PRO 6000 | 9 | 1.3T | 17 | 
| RTX PRO 6000 | 10 | 1.46T | 16 | 
| RTX PRO 6000 | 11 | 1.71T | 15 | 
| RTX PRO 6000 | 13 | 2.02T | 13 | 

| The dashed lines: with a separate 1B-parameter drafter and 4-bit weights, the largest model at 5.3 tok/s per sequence or more, at 15 ms RTT and 100 Mbit/s per hop, with decoding frames compressed 13.8×, modelled |  |  | 
|---|---|---|
| GPU | At 3.8 tokens a round, GPUs | At 2.77, GPUs | 
|---|---|---|
| RTX 5080 | 324B on 31 | 211B on 21 | 
| RTX 5090 | 1.3T on 31 | 864B on 21 | 
| RTX PRO 6000 | 5.23T on 32 | 3.48T on 21 | 

| Our rings on RTX PRO 6000s, measured |  |  |  | 
|---|---|---|---|
| Model | Parameters | GPUs | tok/s per sequence | 
|---|---|---|---|
| V4 Flash | 284B | 3 | 76.4 | 
| MiMo | 1.02T | 8 | 26.6 | 
| V4 Pro | 1.6T | 11 | 17.8 | 

**For models built like V4 Pro, with the drafter and the verifier on the tail, the tail's memory limits a ring to about 450B parameters on RTX 5090s and 2.0T on RTX PRO 6000s, each on 13 GPUs.**The bands' rates are predicted for the three RTX GPUs at 15 ms RTT and 100 Mbit/s per hop, with decoding frames compressed 13.8× like prefill's. Dashed lines show how far a separate 1B-parameter drafter and 4-bit weights could go, depending on the model. Gold dots mark our measured rings, on faster internet links, and grey lines two datacenter GPUs.

We could raise these limits by pipelining the drafter too. Its three blocks are each about as big as one of the model's layers, and today all three sit on the tail. If they had GPUs of their own, our model predicts that a ring could hold about 5.1T parameters on RTX PRO 6000s, 1.2T on RTX 5090s and 180B on RTX 5080s. The cost is speed. Those rings would need 22 to 33 GPUs and run at about 6 to 7 tok/s per sequence with decoding frames compressed, or about 3 to 4 with frames sent whole. We haven't built this yet, and our kernels are tuned for the RTX PRO 6000, so other GPUs would need their own tuning. Appendix A shows where these limits come from.

# 6 · Safety#

This release shows it's possible for individuals to serve existing open-weight models on already purchased hardware that can be obtained through standard retail channels. Such hardware would be very difficult to track and control, potentially facilitating a "grey market" for inference that could exist without KYC or similar measures. However, we do not believe this release alters the safety profile of open-weight inference due to the fact that there is no guarantee of privacy on the ring; paradoxically it may be easier to detect and identify misuse in these settings without additional privacy guarantees, which are not present in this release. For malicious use of powerful open-weight models, the rational venues remain datacenter compute (either via anonymized rental or access via stolen credentials), private inference providers, or locally networked home clusters.

# 7 · Conclusion#

This release shows that trillion-parameter models can be served at usable decoding speeds by pipelining inference across GPUs connected only over the public internet. It expands the set of hardware that is capable of serving models this size when not present together locally. But a ring can only run models that someone chose to release. If labs stop releasing weights, a distributed community will need to form to train new ones. That's our broader vision for protocol learning, where participants can use their own hardware to collaboratively train models together over the public internet. We view this system as a step towards that goal.

The code is open source at github.com/PluralisResearch/lampas.

If you'd like to be connected with other GPU owners to coordinate inference pools, register at pluralis.ai/pool-inference-compute.

# References#

1. Alexander Borzunov, Max Ryabinin, Artem Chumachenko et al. Distributed Inference and Fine-tuning of Large Language Models Over The Internet. NeurIPS 2023, arXiv:2312.08361. arxiv.org
2. Alexander Long. A Third Path: Protocol Learning. Pluralis Research, March 2025. pluralis.ai
3. Wei Fu, Jiaxuan Gao, Xujie Shen et al. AReaL: A Large-Scale Asynchronous Reinforcement Learning System for Language Reasoning. NeurIPS 2025. arXiv:2505.24298. arxiv.org
4. Microsoft. Azure network round-trip latency statistics. Microsoft Learn. learn.microsoft.com
5. Ookla. Speedtest Global Index: median fixed-broadband upload of 81.02 Mbit/s in the United States and 101.30 Mbit/s in Canada, October 2026. speedtest.net
6. Yaniv Leviathan, Matan Kalman, Yossi Matias. Fast Inference from Transformers via Speculative Decoding. ICML 2023, arXiv:2211.17192. arxiv.org
7. Xin Cheng, Xingkai Yu, Chenze Shao et al. DSpark: Confidence-Scheduled Speculative Decoding with Semi-Autoregressive Generation. arXiv:2607.05147, July 2026. arxiv.org
8. Sameera Ramasinghe et al. Subspace Networks: Scaling Decentralized Training with Communication-Efficient Model Parallelism. arXiv:2506.01260, 2 June 2025, first titled Protocol Models. Updated 9 July 2026. arxiv.org
9. Gil Avraham et al. Agora: Collective and Permissionless Internet-Scale Pretraining of Large Language Models. arXiv:2607.13332, 14 July 2026. arxiv.org
10. Bryan Ford, Pyda Srisuresh, Dan Kegel. Peer-to-Peer Communication Across Network Address Translators. USENIX Annual Technical Conference 2005. arxiv.org
11. Dennis Trautwein, Cornelius Ihle, Moritz Schubotz, Corinna Breitinger, Bela Gipp. Large-Scale Measurement of NAT Traversal for the Decentralized Web: A Case Study of DCUtR in IPFS. ACM IMC 2026. arxiv.org
12. Jana Iyengar, Martin Thomson, editors. QUIC: A UDP-Based Multiplexed and Secure Transport. RFC 9000, IETF, May 2021. rfc-editor.org
13. Arash Molavi Kakhki, Samuel Jero, David Choffnes, Cristina Nita-Rotaru, Alan Mislove. Taking a Long Look at QUIC: An Approach for Rigorous Evaluation of Rapidly Evolving Transport Protocols. ACM IMC 2017. doi.org
14. Xumiao Zhang, Shuowei Jin, Yi He, Ahmad Hassan, Z. Morley Mao, Feng Qian, Zhi-Li Zhang. QUIC is not Quick Enough over Fast Internet. ACM Web Conference 2024. arxiv.org
15. Marc Brysbaert. How many words do we read per minute? A review and meta-analysis of reading rate. Journal of Memory and Language 109, 2019. doi.org

# Citation#

Please cite this post using the BibTeX citation:

Appendix

# Appendix A · The model#

Section 1 gives the formulas for the decoding rate and TTFT. Here we explain where their numbers come from, and how we extend them to several users at once and to the rings in Figure 14.

## Decoding rate#

A decoding round's time is the sum of four terms. Each frame carries one row per token, so one row with plain decoding and six with five drafts. For V4 Pro's ring, we get each term as follows:

- `T`<sub>compute</sub>: we time the stages one machine at a time, add them up, and add drafting, commit and sampling at the tail. With the final kernels and 1,024 tokens of context, a fit to those timings gives 70.95 ms for six rows across the 11 stages, and the tail adds 9.62 ms, for 80.6 ms in all. For one row, the stages take 42.1 ms, which we get by timing the head, one middle stage and the tail, and counting the middle stage nine times. With the initial kernels, the stages' median times on our first V4 Pro ring added up to 112.9 ms for one row and 630.8 ms for six, drafting included.
- `T`<sub>latency</sub>: we add up half the RTT of each of the 11 hops.
- `T`<sub>transfer</sub>: we divide the frame's size by the link's bandwidth on each of the 10 hops that carry activations. A frame holds 58.5 KB at one row and 345 KB at six. The last hop, from the tail back to the head, carries only token IDs.
- `T`<sub>overhead</sub>: we use 2.74 ms on every hop, plus TLS encryption and decryption, each at 3.5 GB/s, on the 10 hops that carry activations. The 2.74 ms comes from an earlier V4 Flash ring. From each round we subtracted its compute, took the median of what remained, removed latency and transfer, and split the rest over the ring's three hops.

`T`<sub>round</sub> describes a typical round, but some rounds take longer, so a real answer decodes a little slower than E\[`C`\] ÷ `T`<sub>round</sub>. On four earlier rings, which served V4 Pro, MiMo and V4 Flash, E\[`C`\] over the median round came out 4.9% above the measured median rate on average, so we set `δ` = 4.9%. Both `δ` and the 2.74 ms came from earlier rings, so Section 4 tests them on new ones.

For the running example, we take E\[`C`\] = 3.8 with five drafts per round from V4 Pro's median of 3.81 over the 120 prompts in Section 4, which Table C4 gives by workload. DSpark's own paper reports 3.49 with seven drafts on open-ended chat \[7\]. Every drafted rate from our model scales in proportion to E\[`C`\]. At chat's median of 2.77, Section 3's 7.7 tok/s per sequence becomes 5.6, and at the coding-agent turns' 5.28 it becomes 10.7.

Measured rounds split in much the same way. On an earlier V4 Pro ring with three drafts per round, the median round took 234 ms. Compute took 129 ms of that and reading frames off the network took 23 ms. The rest of each round took a median of 77 ms, which we attribute mostly to network latency. The three parts add up to 5 ms less than the round, because each is a separate median. The ring committed 2.62 tokens per round on average, and 2.62 tokens every 234 ms is 11.2 tok/s per sequence, the median rate we measured on the same 153 prompts.

## TTFT#

With chunked prefill, we estimate TTFT by simulating the prompt as it moves through the ring in 32-token chunks, with each stage and each hop handling one chunk at a time. Section 1's formula comes within 2% of this simulation for V4 Pro's TTFTs in Sections 1 to 3. Its two terms work as follows:

- `T`<sub>first</sub> adds up the 11 stages' compute time for one chunk, half the RTT and 2.74 ms of overhead on each of the 11 hops, and the time to send the chunk, 1.84 MB uncompressed, over each of the 10 hops that carry activations.
- `T`<sub>next</sub> is usually the time the slowest stage or hop needs for one chunk. But V4 Pro's ring keeps at most 12 chunks in flight, one more than it has stages. Once 12 are on their way, a new chunk can enter only when an earlier one has gone all the way around. Over a long prompt, `T`<sub>next</sub> is therefore at least about `T`<sub>first</sub> ÷ 12. This limit sets `T`<sub>next</sub> on Figure 7's compressed curve, at about 33 ms at 100 Mbit/s, where the slowest stage needs only 18 ms per chunk and a link 11 ms.

With drafting on, the tail also spends 37 ms preparing the drafter on the prompt's last 128 tokens.

When a 1,024-token prompt is sent whole, each stage computes all of it before sending its 58.7 MB of activations over the next hop. We estimate that compute time by scaling one stage's measured prefill time to each stage's number of layers.

## Idle connections#

The model assumes every TCP connection is warm, meaning its congestion window, which limits how much data the sender can have in flight, is already open. After a connection sits idle, TCP's slow-start restart shrinks that window and regrows it gradually as traffic resumes.

Our benchmarks paid this cost during prefill. Each hop uses separate connections for prefill chunks and decoding frames, and we kept only the decoding connection warm, by sending padding frames when it would otherwise sit idle. Because we ran one request at a time, each prefill connection sat idle while the previous answer decoded, for a median of 3.36 s on V4 Pro and 1.65 s on MiMo. That's far longer than TCP's retransmission timeout of about 0.2 s. With slow-start restart on by default, Linux halves the congestion window for each timeout that passes without traffic, down to as few as 10 segments. The first chunk then took longer to send, which lengthened `T`<sub>first</sub> by a median of 0.52 s on V4 Pro's ring and 0.26 s on MiMo's. V4 Flash's connections sat idle for less time, so more than half of its prompts started warm, as Table C2 shows.

Under steady load, a ring avoids this cost, because new requests keep the prefill connections in use. A deployment can also send padding frames on them, or turn off slow-start restart where the host allows it.

## Several users at once#

To estimate how many users can share a ring as described in Section 5, we extend the model to several frames in flight. With `G` frames in flight, we take the longer of `T`<sub>round</sub> and `G` × `τ` as the time for one frame to go around the ring, where `τ` is the longest time any one link spends sending a frame or any one stage spends computing on it. At 100 Mbit/s per hop, the links set `τ`, at 27.6 ms. At 1 Gbit/s, the tail does, with 15.0 ms of compute, 9.6 ms of which goes to drafting, commit and sampling.

At 15 ms RTT and 100 Mbit/s per hop, with decoding frames uncompressed, our model predicts that V4 Pro's links fill once about 17 users are decoding at the same time, each at 7.7 tok/s per sequence, or 131 tok/s in total. That leaves out the prompts they send, which cross the same links. Once the links are full, each new user slows everyone else down without raising the ring's total throughput, so it's better to let new requests wait in a queue.

As Figure A1 shows, once a ring is full, batching helps only if it's a GPU that filled up, because every user's activations still have to cross a full link. Batching B sequences into one frame multiplies its size by B, while compute grows more slowly. The 11 stages take 42.1 ms for one row and 70.95 ms for six, as above. For 32 rows we use the 153.1 ms of a 32-token prefill chunk, and we interpolate between the three values.

## Table

| Points from our model of V4 Pro at 15 ms RTT per hop, which the schematic follows |  |  |  |  |  | 
|---|---|---|---|---|---|
| Links, per hop | Users | Per frame | Each user's rate, of one alone | tok/s each | Total, tok/s | 
|---|---|---|---|---|---|
| slow, 100 Mbit/s | 1 | 1 | 100% | 7.7 | 7.7 | 
| slow, 100 Mbit/s | 17 | 1 | 100% | 7.7 | 131 | 
| slow, 100 Mbit/s | 32 | 1 | 53% | 4.1 | 131 | 
| fast, 1 Gbit/s | 1 | 1 | 100% | 16.3 | 16.3 | 
| fast, 1 Gbit/s | 15 | 1 | 99% | 16.1 | 242 | 
| fast, 1 Gbit/s | 32 | 1 | 47% | 7.6 | 242 | 
| fast, 1 Gbit/s | 32 | 2 | 76% | 12.3 | 395 | 
| fast, 1 Gbit/s | 48 | 3 | 65% | 10.5 | 506 | 
| fast, 1 Gbit/s | 64 | 4 | 57% | 9.3 | 594 | 
| fast, 1 Gbit/s | 80 | 5 | 51% | 8.4 | 668 | 

**Each user decodes about as fast as they would alone on the ring until a link or GPU is full, and after that batching helps only if it's a GPU.**Schematic, from our model of V4 Pro on slow and fast links.

We haven't measured a ring with several sequences in flight, so we checked this estimate against a discrete-event simulation in which each stage and link serves one frame at a time, with the RTT variation we measured and a small assumed variation in compute time. The two agree within 0.4% for one sequence, and again once a link or GPU is full. As a link or GPU gets close to full, the estimate is up to 11% too high, because frames arrive unevenly and have to queue.

The estimate also assumes that links carry back-to-back frames at their full rate, that the 2.74 ms of overhead per hop doesn't occupy the link, and that `δ` stays at 4.9% under load. With pessimistic values for all three, the total falls from 131 to about 70 tok/s, mostly because of the first. And even if no round ran long, a full 100 Mbit/s link couldn't carry more than about 138 tok/s. So we read the model's total as a range of 70 to 140 tok/s, and its 17 users as about 10 to 17.

## How Figure 14 sizes its rings#

Figure 14 uses one architecture, V4 Pro's. Each of its 61 mixture-of-experts layers holds 384 routed experts, feed-forward networks of 66.1M parameters each, and each token uses 6 per layer. DSpark, its drafter, has three blocks built like those layers. We vary only `e`, the routed experts per layer and drafter block, keeping V4 Pro's other 25.4B parameters. Leaving out the drafter, a model has 25.4B + `e` × 4.03B parameters, from 49.6B at 6 experts to V4 Pro's 1.57T at 384, which the post rounds to 1.6T.

**Memory per GPU.** Each GPU holds consecutive whole layers and the KV caches for two sessions of up to 262,144 tokens each. On rings of 2 or more GPUs, ARC's rotation and anchor predictor take another 2.06 GB for each hop a GPU compresses or decompresses.

Usable memory is what PyTorch reports minus 4.66 GB for working memory, V4 Pro's measured headroom plus a margin. We measured the RTX PRO 6000's. For the RTX 5080 and RTX 5090 we use their listed memory and the same headroom, so their limits are estimates. For the B200 and B300 we estimate usable memory from their listed 180 and 288 GB and give no rates.

**The tail's limit.** DSpark reads the last three layers' outputs, while a frame carries only layer 58's, so the tail holds layers 59 and 60 beside DSpark's three blocks. The output head, a copy of the token embedding table, ARC's matrices for one hop, DSpark's other weights and the stage's buffers take a fixed 8.24 GB. Outside their routed experts, the five layer-sized pieces take 2.39 GB for weights and caches, and each expert adds 35.1 MB to each piece, so the tail needs 10.63 GB + `e` × 175.54 MB. As Table A1 shows, the largest `e` that fits one GPU's usable memory sets the edge of the hatched region, which adding GPUs can't move.

**At each GPU's limit, the tail fills its usable memory.**A GB here is a billion bytes, while the GB in a GPU's name is a GiB of 1,073,741,824 bytes, so the 96 GB RTX PRO 6000 holds 103 GB, of which PyTorch reports 102.07.

| At each GPU's limit | RTX 5080 | RTX 5090 | RTX PRO 6000 | 
|---|---|---|---|
| Routed experts per layer | 7 | 104 | 494 | 
| Model size | 53.6B | 445B | 2.02T | 
| Layers 59 and 60 (GB) | 1.57 | 8.38 | 35.76 | 
| DSpark's three blocks (GB) | 2.05 | 12.27 | 53.35 | 
| Output head and other fixed parts (GB) | 8.24 | 8.24 | 8.24 | 
| The tail in all (GB) | 11.86 | 28.89 | 97.35 | 
| Usable memory (GB) | 11.86 | 28.96 | 97.41 | 
| Memory PyTorch reports (GB) | 16.52 | 33.62 | 102.07 | 
| GPUs in the ring | 9 | 13 | 13 | 

One more routed expert per layer brings the tails to 12.03, 29.06 and 97.52 GB, so none fits. The same sum gives 78 GB for V4 Pro's tail and 53.1 GB for a 1T model with 242 experts per layer, which fits a GPU sold as about 55 GB. V4 Flash follows the same design, and its tail needs at least 22.3 GB, against 21.9 GB for the figure's model of its size.

MiMo isn't built this way. Its drafter, DFlash, is five small dense layers, and its frames carry what DFlash reads, so its tail has to hold only one of the model's layers and needs about 20 GB. Our engine's memory accounting puts MiMo on about 27 RTX 5090s, a ring we haven't run.

**GPUs per ring.** Left of the limit, packing layers onto the fewest GPUs gives the figure its bands. At the limit, the tail's five layer-sized pieces fill its GPU, and every other GPU has room for five layers too, so the first 59 layers need 12 GPUs and the ring has 13. RTX 5080s stop at 9. The fixed 8.24 GB takes most of their tail's memory, and the other GPUs don't hold it, so each fits 7 to 10 of the 0.78 GB layers.

**Decoding rates.** Memory alone sets the bands and the limit, while rates follow the decoding-rate model above with 15 ms RTT and 100 Mbit/s per hop and an E\[`C`\] of 3.8. We assume decoding frames compress by the same 13.8× we measured on prefill. Coding them adds about 3 ms per hop on an RTX PRO 6000, as it does for a prefill chunk, and we scale that time with memory bandwidth on the other GPUs.

The three rings we ran, the figure's gold dots, decoded faster than it predicts. Their hops averaged 7.6 to 12.6 ms RTT, shorter than the 15 ms it assumes, but for V4 Pro that explains only about a third of the gap. The rest is our model's own underestimate, since even on the links we measured it predicted V4 Pro's workloads 7 to 15% low, as Section 4 shows.

**Compute.** We start from V4 Pro's 80.6 ms per round, which we measured with our kernels on an RTX PRO 6000 for its 11 stages at six rows a frame, including the tail's drafting and sampling. We estimate that about 51 ms of that goes to reading weights, and we scale it with the experts each frame reads and with each GPU's memory bandwidth. Six rows of real text read about 17 distinct experts per layer, because neighbouring tokens share experts. The other 29 ms goes to smaller kernels and the gaps between them, which depend little on memory bandwidth. We keep it the same on the RTX 5090 and make it 25% longer on the RTX 5080, which has less than half the RTX PRO 6000's cores. We haven't run either GPU, so their rates are estimates.

**What could raise the limits.** Two changes could fit larger models. We haven't built or measured either.

The first is to give DSpark's blocks GPUs of their own. The tail would then hold only layers 59 and 60 and the parts around them. The largest models would be 179B on 22 RTX 5080s, 1.16T on 33 RTX 5090s and 5.09T on 33 RTX PRO 6000s, counting one or two GPUs for the drafter.

The second, which the dashed lines show, combines 4-bit weights with a smaller drafter. V4 Pro's experts, about 97% of its layers' bytes, already ship in 4 bits, so we convert its other large weights to NVFP4, which takes 4.5 bits per weight with its scales, and store the output head in bf16 instead of fp32. A model that ships in 8 or 16 bits would gain more from this. We also swap DSpark for a separate 1B-parameter drafter. It reads only tokens, so the tail needs just one of the model's layers beside the output head. In 4 bits the drafter takes 0.6 GB, plus 0.5 GB of cache for two 8,000-token chats, and in longer chats it would have to keep only recent text. It drafts one token per pass, which we estimate at 10 to 20 ms per round, against 9 ms for DSpark.

The tail's memory then stops being the limit, and the decoding rate takes over, so the dashed lines end at the largest model that still decodes about as fast as people read. Adults silently read English non-fiction at 238 words per minute \[15\], and V4 Pro's answers to our English chat prompts averaged 1.34 tokens per word, which makes that about 5.3 tok/s. If the new drafter's drafts are accepted as often as DSpark's, for 3.8 committed tokens per round, the largest models are roughly 320B parameters on 31 RTX 5080s, 1.3T on 31 RTX 5090s and 5.2T on 32 RTX PRO 6000s. At 2.77, DSpark's median on chat, they fall to about 210B, 860B and 3.5T. How far this goes depends on the model, and on how often its drafts are accepted.

# Appendix B · Choosing kernels and transport#

## Kernels#

V4 Pro runs 15 kernel families, each covering one kind of operation. To choose them, we timed released kernels against the ones our engine already ran, on the same RTX PRO 6000 and at the model's shapes. The candidates came from vLLM, SGLang, FlashInfer, CUTLASS, DeepSeek and vLLM's port of DeepGEMM. We couldn't time a released candidate for the fused attention compressor, which pools each window of keys and values into one compressed entry. SGLang's version keeps state in its own per-request buffers, which our engine doesn't use.

Accuracy came first and speed second. We judged each of the full model's kernels against an fp64 computation of DeepSeek's reference code, and didn't allow any to store or compute a value in a narrower format than the reference does. Both of FlashInfer's kernels needed patches to follow the reference. Its sparse attention rounded queries and attention probabilities to fp8, so we patched it to do that maths in bf16. We also patched its MegaMoE kernel to keep the two bf16 roundings the reference makes.

In the end, we implemented 7 of the 15 families for the RTX PRO 6000. We wrote 2 from scratch, the routed experts in CUDA and the compressor in Triton. The other 5 are our own operators built on cuBLAS and PyTorch kernels, with DeepSeek's and Tri Dao's kernels in the indexer, which picks the compressed entries each token attends to. The remaining 8 families come from libraries, 1 from cuBLAS and 7 from FlashInfer, SGLang, vLLM and DeepSeek.

## Transport#

Every machine in our benchmark rings was a rented server with a public address that other machines could connect to directly, so we used TCP with TLS on every hop. Before deciding, we tested a QUIC library against TCP, using our engine's settings and the library's stock pacer, which controls how fast it sends packets. We sent V4 Pro's decoding frame, 345 KB at `K` = 5, over fast links, one every 222 ms. The library's median frame time averaged 38.5 ms longer per hop. The pacer's median rate was about 68 Mbit/s, which spread each frame's arrival over about 40 ms from first byte to last, while TCP delivered a frame in 0.36 ms.

We also tested how links recover after sitting idle, sending 4 frames per transport after each gap of 1, 5, 15, 30 and 60 s. The QUIC library's median frame arrived sooner than TCP's for gaps of up to 15 s. But one of its four frames after a 15 s gap, three of four after 30 s and two of four after 60 s took longer than the test's 5 s limit to arrive, though no connection reported an error. No TCP frame took that long. These results describe one library with its stock pacer on these links, not QUIC in general.

Unlike our rented servers, two home machines behind NAT can't be reached directly, so they connect by hole punching. A third machine that both can reach tells each one the other's public address, and both send packets to that address at about the same time. Each router sees its own machine's packet go out, so it lets the other machine's packets in. When that fails, for instance because a router uses a different public port for every destination, the traffic has to go through a relay machine instead \[10\]. In a study of 4.4 million attempts, hole punching worked about 70% of the time \[11\].

Once two machines can connect, the best transport depends on the link between them. Hole punching works about as often over TCP as over QUIC \[11\], so connectivity doesn't decide between them. QUIC's connection migration can keep a connection alive when a machine's public address changes, which breaks a TCP connection \[10, 12\]. But QUIC runs inside the application, so how fast it moves data depends on each implementation and its tuning \[13\], and on fast links one study measured its throughput up to 45% below TCP's \[14\]. So the network would choose each hop's transport from the two machines it connects, as Table B1 shows.

**Fast links favour TCP, while changing addresses and packet loss favour QUIC.**Tendencies from the cited studies and RFC 9000, not measurements on our rings.

| Favours TCP | Favours QUIC | 
|---|---|
| Fast link, above about 500 Mbit/s | Behind NAT, where an address can change | 
| A network that blocks QUIC, where TCP is the only option | Packet loss with several frames in flight on separate streams, where a loss delays only the frames it hits | 

# Appendix C · What we measured#

Everything in this appendix comes from our own runs, except the model's columns in Tables C3 and C5. We start with the setup, then give the results, and end with the runs and the values we took from them.

## The workloads#

Each ring served the same 419 requests, with the TTFT prompts cut to length on each model's own tokenizer. This table gives each choice we made and why.

| Choice | Why | 
|---|---|
| Arena-Hard-v2 creative-writing prompts for chat and writing, MATH-500 for maths, and LiveCodeBench for code | DeepSeek's DeepSpec measures acceptance on these sets, and speculative decoding papers such as EAGLE report the same categories, so we can compare acceptance. | 
| 30 coding-agent turns from SWE-rebench's OpenHands episodes, with a median of 7,479 input tokens on V4's tokenizer and median answers of 115 to 156 tokens | DeepSpec has no agent workload, so we use long agent contexts ending in real tool output and short answers that usually end at the next tool call. | 
| 30 prompts per workload, 120 in all | The 10th and 21st smallest of 30 values bracket the median with 95.7% confidence. Table C3 gives each interval. | 
| Up to 256 new tokens per prompt | Answers that reached 256 tokens took about 80 rounds on average on every ring, so each one's rate averages over that many. | 
| 59 prompts at each of 1,024, 2,048, 4,096 and 8,000 tokens on each model's tokenizer, cut from SWE-rebench tool output, 16 new tokens each | Artificial Analysis and InferenceX report TTFT at fixed input lengths, and the slowest of 59 exceeds the true 95th percentile with 95% confidence. | 
| 18 long outputs of up to 2,048 new tokens, 10 from AIME 2025, 4 chat and 4 code | They check whether the rate holds on long answers, and since 4 chat and 4 code prompts are too few to report alone, we pool them and report them only below Table C3. | 
| 20 HumanEval prompts | It was planned as a best case for acceptance and repeats LiveCodeBench's role, so we report it only below Table C3. | 
| 25 unreported warm-up requests, then one seeded order mixing the workloads | The warm-ups absorb the ring's start-up costs, and the mixed order spreads any slow period on the network across all workloads. | 
| Uncached prompts, one request at a time, temperature 1.0 | We measure the rate per sequence, each prompt pays its full prefill cost, and temperature 1.0 is the model card's sampling temperature. | 

## How we count rates#

A request's decoding rate is the number of tokens it receives after the first one, divided by the seconds from its first token to its last. We report TTFT separately. The first delivery held one token in every request, so the rate is the inverse of vLLM's time per output token (TPOT), and TPOT in ms is 1,000 ÷ the rate. That conversion also works for our medians, to within 0.1%, but not for a mean. With drafting, tokens arrive in bursts of about E\[`C`\], one burst per round, so the gap a streaming client sees is the round time, not the TPOT.

Others call the same quantity tokens per second per user, or output token throughput per user. Artificial Analysis and OpenRouter start the clock when the request is sent, so their output rates include TTFT and can't be compared directly with ours.

## The rings#

Table C1 gives each ring's countries, its hops' median RTTs before the benchmark, and the range of burst rates across the hops that carry activations. A hop's burst rate is the median rate at which decoding frames crossed it during placement. The 528 Mbit/s in Section 4 comes from a separate single-connection test of the hop that set `T`<sub>next</sub>.

**Every GPU had its own host, and every hop connected two networks.**Hop RTTs run in ring order from the head, and the last hop carries token IDs only.

| Model | GPUs | Countries | Hop RTTs before the benchmark (ms) | Mean hop RTT (ms) | Placement's burst rates (Mbit/s) | 
|---|---|---|---|---|---|
| V4 Pro | 11 | Czechia 4, Netherlands 2, Denmark 1, Slovakia 1, Italy 1, Switzerland 1, Germany 1 | 14.4, 5.0, 19.5, 3.6, 8.9, 15.6, 8.5, 17.5, 7.6, 19.1, 18.8 | 12.6 | 140 to 11,486 | 
| MiMo | 8 | Czechia 4, Germany 2, Switzerland 1, Poland 1 | 16.9, 11.2, 14.9, 1.8, 2.5, 2.6, 16.8, 23.1 | 11.2 | 596 to 2,584 | 
| V4 Flash | 3 | Czechia 3 | 11.3, 9.7, 1.9 | 7.6 | 1,088 and 5,376 | 

As Appendix A explains, prefill connections that sat idle between prompts went through slow start again. Table C2 shows how much longer a prompt's first prefill chunk took than its later chunks, summed over the hops that carry activations.

**Nearly every V4 Pro and MiMo prompt restarted its prefill connection cold, while more than half of V4 Flash's started warm.**Idle times cover every gap between requests, and the other columns cover prompts of three or more full chunks.

| Model | Prefill connection's median idle before a prompt (s) | Prompts that restarted cold | First chunk's extra time, median (s) | 
|---|---|---|---|
| V4 Pro | 3.36 | 355 of 357 | 0.52 | 
| MiMo | 1.65 | 346 of 360 | 0.26 | 
| V4 Flash | 0.46 | 145 of 357 | 0.03, or 0.11 on cold prompts | 

## Decoding rate by workload#

Table C3 gives each workload's measured median decoding rate, its 95% interval and its 10th percentile, beside the model's prediction. The prediction uses each prompt's measured E\[`C`\] and a round time computed from the links we measured before the benchmark, which is slightly longer for long prompts.

**The model predicted 11 of the 12 workloads 7 to 15% low.**Rates in tok/s per sequence over 30 prompts a workload.

| Model, Workload | Model's prediction | Measured median | 95% interval | p10 | 
|---|---|---|---|---|
| V4 Pro |  |  |  |  | 
| Chat | 11.5 | 13.5 | 12.2 to 14.3 | 11.6 | 
| Maths | 18.3 | 20.3 | 19.2 to 21.8 | 17.4 | 
| Code | 13.9 | 15.7 | 15.2 to 16.5 | 14.0 | 
| Coding-agent turns | 21.5 | 23.3 | 22.6 to 24.0 | 21.3 | 
| All 120 prompts | 15.8 | 17.8 | 16.2 to 19.6 | 13.0 | 
| MiMo |  |  |  |  | 
| Chat | 15.6 | 17.9 | 15.7 to 19.4 | 14.3 | 
| Maths | 24.5 | 26.8 | 25.9 to 28.5 | 22.5 | 
| Code | 23.3 | 26.3 | 23.3 to 31.7 | 19.8 | 
| Coding-agent turns | 33.5 | 36.4 | 35.2 to 40.7 | 25.9 | 
| All 120 prompts | 24.1 | 26.6 | 23.8 to 28.5 | 15.9 | 
| V4 Flash |  |  |  |  | 
| Chat | 46.7 | 54.5 | 50.6 to 56.3 | 40.7 | 
| Maths | 76.9 | 85.2 | 82.2 to 88.8 | 69.5 | 
| Code | 60.9 | 67.1 | 60.0 to 69.5 | 54.4 | 
| Coding-agent turns | 98.1 | 98.6 | 92.9 to 110.4 | 82.9 | 
| All 120 prompts | 71.6 | 76.4 | 68.8 to 83.3 | 51.5 | 

The rate mostly holds on long answers. On the 18 outputs of up to 2,048 tokens, V4 Pro decoded at a median of 18.1 tok/s per sequence, MiMo at 23.9 and V4 Flash at 68.6. That's 2% above the median over the 120 prompts on V4 Pro, and 10% below it on the other two. On the 20 HumanEval prompts, V4 Pro decoded at a median of 17.4 tok/s per sequence with 54.4% of drafts accepted, MiMo at 38.2 with 67.7%, and V4 Flash at 80.2 with 56.8%.

## Acceptance by workload#

The decoding rate depends on how many drafts are accepted, which Table C4 gives for each workload. E\[`C`\] is the median over a workload's prompts of each prompt's mean committed tokens per round. Pooled E\[`C`\] divides all committed tokens by all rounds. Both count the token the full model adds.

V4 Pro and V4 Flash draft `K` = 5 tokens per round and MiMo `K` = 7. The last two columns give `α`, the share of all drafts accepted, and the share of rounds whose first draft was accepted. Pooled E\[`C`\] comes out slightly below 1 + `Kα`, because a request's last round is often cut short when the answer ends. Sections 2, 3 and 5 take their E\[`C`\] = 3.8 from V4 Pro's median over all 120 prompts in this table.

**Of the four workloads, coding-agent turns had the highest acceptance on all three rings and chat the lowest.**

| Model, Workload | E\[ `C`\] | Pooled E\[ `C`\] | Drafts accepted | First draft accepted | 
|---|---|---|---|---|
| V4 Pro |  |  |  |  | 
| Chat | 2.77 | 2.80 | 36.3% | 73.7% | 
| Maths | 4.41 | 4.26 | 66.0% | 89.6% | 
| Code | 3.36 | 3.40 | 48.5% | 80.3% | 
| Coding-agent turns | 5.28 | 5.12 | 83.3% | 96.3% | 
| All 120 prompts | 3.81 | 3.53 | 51.2% | 81.4% | 
| MiMo |  |  |  |  | 
| Chat | 2.53 | 2.53 | 21.9% | 64.6% | 
| Maths | 3.98 | 3.93 | 42.3% | 83.9% | 
| Code | 3.78 | 3.72 | 39.3% | 82.9% | 
| Coding-agent turns | 5.57 | 4.98 | 57.4% | 89.4% | 
| All 120 prompts | 3.92 | 3.45 | 35.3% | 76.6% | 
| V4 Flash |  |  |  |  | 
| Chat | 2.54 | 2.57 | 31.6% | 68.9% | 
| Maths | 4.18 | 4.19 | 64.4% | 88.9% | 
| Code | 3.31 | 3.34 | 47.1% | 82.1% | 
| Coding-agent turns | 5.40 | 5.38 | 88.2% | 98.7% | 
| All 120 prompts | 3.89 | 3.41 | 48.6% | 79.9% | 

## TTFT by prompt length#

Table C5 gives each ring's median, 95th-percentile and mean TTFT at four prompt lengths, beside the model's prediction, which adds the ring's first-chunk cost from Table C2 to the warm estimate. The model came within 9% of V4 Flash's medians. It ran 18 to 27% above MiMo's, and V4 Pro's medians were 2.3 to 2.9 times the model's, which Section 4 explains.

**TTFT rose with prompt length on every ring.**Over 59 uncached prompts a length, each generating 16 tokens.

| Model, Prompt (tokens) | Median (s) | p95 (s) | Mean (s) | Model (s) | 
|---|---|---|---|---|
| V4 Pro |  |  |  |  | 
| 1,024 | 5.42 | 7.30 | 5.55 | 2.32 | 
| 2,048 | 9.73 | 12.44 | 9.64 | 3.72 | 
| 4,096 | 18.26 | 23.75 | 18.63 | 6.46 | 
| 8,000 | 34.57 | 42.64 | 33.80 | 11.73 | 
| MiMo |  |  |  |  | 
| 1,024 | 1.95 | 2.50 | 2.02 | 2.30 | 
| 2,048 | 3.40 | 4.80 | 3.60 | 4.06 | 
| 4,096 | 5.97 | 8.31 | 6.34 | 7.60 | 
| 8,000 | 11.27 | 15.61 | 11.61 | 14.33 | 
| V4 Flash |  |  |  |  | 
| 1,024 | 0.72 | 1.02 | 0.74 | 0.69 | 
| 2,048 | 1.39 | 2.26 | 1.47 | 1.28 | 
| 4,096 | 2.44 | 3.92 | 2.77 | 2.50 | 
| 8,000 | 4.63 | 6.12 | 4.76 | 4.84 | 

## The runs#

These are the runs behind the main measured values in this post.

| Run | Hardware | What ran | Sample | 
|---|---|---|---|
| Our first V4 Pro ring | 11 RTX PRO 6000s: 8 Server Edition, 3 Max-Q | V4 Pro on the initial kernels: DSpark drafting at `K` = 5, temperature 1.0, thinking on, up to 512 tokens; and drafting off, temperature 0, 64 tokens | 153 and 18 prompts; each stage's median on-box time | 
| An earlier V4 Pro ring | 11 RTX PRO 6000s in six countries, over TCP | The same engine after kernel fixes: DSpark drafting at `K` = 3 and at `K` = 5, temperature 1.0; and drafting off, temperature 0; thinking on in all | 153 prompts, 51 of them maths reasoning and 34 novel code; and 18 prompts | 
| V4 Pro stage run on our final kernels | One RTX PRO 6000 Server Edition | Each of the 11 stages at six rows at 31 context lengths and on 20 check prompts, and the tail's drafter at 1,024 and 4,096 positions | Median of 20 frames a point, or of 10 runs for the drafter's commit | 
| QUIC and TCP hop test | Rented machines in Czechia, the Netherlands and London | 50 frames of 345 KB, one every 222 ms, on QUIC with its stock pacer and on TCP | Medians over three passes on two pairs, both ways | 
| MiMo's placement | Of 14 RTX PRO 6000 machines we rented, the 10 that answered were in Czechia, Switzerland, Germany, Poland and Hungary | 60 TCP connects each way between every pair and a burst of frames over each usable pair, then 50 connects per hop on the chosen ring before its benchmark | 45 pairs and the ring's 8 hops | 
| MiMo's benchmark ring | 8 RTX PRO 6000s in four countries, over TCP with TLS | Our engine with its final kernels, serving the XiaomiMiMo/MiMo-V2.6-Pro-RL checkpoint: DFlash drafting at `K` = 7, temperature 1.0, sampled drafts | 419 prompts, 25 of them warm-ups, with 30 in each of the four workloads and 59 at each TTFT length from 1,024 to 8,000 tokens | 
| V4 Flash's benchmark ring | 3 RTX PRO 6000s in Czechia, over TCP with TLS | Our engine with its final kernels: DSpark drafting at `K` = 5, temperature 1.0, sampled drafts | The same 419 prompts as V4 Pro's ring | 
| V4 Pro's benchmark ring | 11 RTX PRO 6000s in seven countries, over TCP with TLS | Our engine with its final kernels: DSpark drafting at `K` = 5, temperature 1.0, sampled drafts | 419 prompts, 25 of them warm-ups, with 30 in each of the four workloads and 59 at each TTFT length from 1,024 to 8,000 tokens | 

At the end of V4 Pro's benchmark, the step that collects the results timed out on our laptop's connection, so we rebuilt them from the machines' hash-checked records.

In the compression subsection, V4 Pro's agents took about 75 turns per task across SWE-Bench-Pro Hard's 51 tasks, and ARC made their prefill payloads 13.8× smaller than 16-bit activations. The subsection's TTFTs were measured on the emulated ring it describes, 11 rented machines with one RTX PRO 6000 each.

## Where the numbers come from#

This table gives the run behind each main value in the text.

| Value | What it is | Run | Section | 
|---|---|---|---|
| **Compute with the initial kernels** |  |  |  | 
| 113 ms a round | A one-row round's compute over the 11 stages | Our first V4 Pro ring, drafting off | 1 | 
| 631 ms a round | A six-row round's compute, the tail's drafting included | Our first V4 Pro ring, drafting at `K` = 5 | 2 | 
| 103.6 ms a row | The compute each added row costs, drafting included: (631 − 113) / 5 | Our first V4 Pro ring | 2 | 
| **Compute with the final kernels** |  |  |  | 
| 80.6 ms a round | A six-row round's compute at 1,024 tokens of context, fitted to the stages' timings, with the tail's drafting included | V4 Pro stage run on our final kernels | 2 and 3 | 
| **Network and transport** |  |  |  | 
| about 40 and 0.36 ms | The time a V4 Pro frame takes to arrive, first byte to last, on QUIC's stock pacer and on TCP | QUIC and TCP hop test | B | 
| 15.2 and 6.1 ms | Median TCP connect RTT, averaged over the two directions, between two machines in Czechia on different networks and between one in Czechia and one in Germany | MiMo's placement | 3 | 
| 3.2 and 25.3 ms | The same for one pair in Czechia before and during the evening peak, and back to 3.2 ms later that night | MiMo's placement | 3 | 
| 11.11 and 11.22 ms | Mean hop RTT on MiMo's ring at placement and about three hours later, before its benchmark | MiMo's placement | 3 and C | 
| 15.6 ms | Mean hop RTT of MiMo's 8 GPUs in a random ring order, the mean of their 28 pairs' median TCP connect RTTs | MiMo's placement | 3 | 
| **Benchmarks** |  |  |  | 
| Rates, TTFTs, acceptance and first-chunk costs | Each ring's benchmark, as Tables 2 and C2 to C5 report it | MiMo's, V4 Flash's and V4 Pro's benchmark rings | 4 and C |
