---
title: 'MoE cache (RAM + disk) — llama.app'
type: article
publisher: llama.app
url: https://llama.app/docs/moe-cache
published: 2026-12-05
---

Connect Llama GitHub ★ 140.2K 

 esc 

↑↓ navigate ↵ open 
 Search docs ⌘K 

 Docs / MoE cache (RAM + disk) 
 Search docs ⌘K 

 Copy page 
# MoE cache (RAM + disk) 
llama.cpp can run a Mixture-of-Experts (MoE) model that does not fit in your RAM. The experts that do not fit stay on the disk and are streamed in only when the router picks them, while a small cache on the GPU keeps the most used ones close. This landed recently and is easy to miss, because there is no flag for the disk part: turn on the MoE cache, and llama.cpp switches to disk streaming by itself when the model is too big for the memory. 
## Why it works for MoE models 
For each token, the router of an MoE model picks a few experts out of many, so only a small part of the weights is used at each step. The same experts also tend to come back from one token to the next. So a small cache of the “hot” experts serves most of the requests, and the rest can live in slower memory. 
## The three tiers 
The expert weights are spread over three tiers, from the fastest to the slowest. An expert moves up only when the router picks it and it is not already in a faster tier: 

VRAM · MoE cache 
--moe-cache-mib N 
The experts used recently and often. The GPU runs the expert matmuls from here. 
hit: no transfer full: a less used expert is evicted 
 miss: upload over PCIe, full speed if the expert is pinned 

RAM · host experts 
-cmoe, -ncmoe N 
The experts kept on the host, memory-mapped from the model file, or pinned for fast uploads. 
or the CPU computes the miss: --moe-cache-cpu-share 
 miss, not in RAM: direct I/O, 8 threads into pinned buffers, uploaded as each read lands 

Disk · GGUF model file 
automatic 
The experts that do not fit in RAM. Streamed when the host experts are more than 1.2× the available memory. The non-expert weights (attention, shared layers, embeddings) are not part of this: they load as usual and stay on the GPU when they fit. 
For each MoE layer, once the router has picked the experts: 
- Hit: the expert is in the VRAM cache, the GPU uses it as is. No transfer. 
- Miss, expert in pinned RAM: it is uploaded to the cache right away, at the full speed of the PCIe link. 
- Miss, expert on the disk: it is read with direct I/O, then uploaded. A less used expert is evicted to make room. 
The cache keeps the experts that are used both recently and often, so an expert that keeps coming back is not evicted by one that was used once. 
## Turning on the MoE cache 
Add --moe-cache-fit. For example, with Qwen 4: 
llama serve -hf ggml-org/Qwen4-35B-A3B-GGUF:Q4_K_M --moe-cache-fit 
This flag needs llama.cpp b13435 or newer. On an older build, set the cache by hand. 
When the model loads, llama.cpp looks at the free memory and picks the settings for you: 
- The model fits in VRAM: nothing to do, all the experts stay on the GPU and the cache is not used. 
- It does not fit: the experts stay on the host, and the cache takes the VRAM that is left after the rest of the model, the context and a safety margin. 
It also picks the batch sizes, since larger ones make prompt processing faster, and the load mode. Any argument that you give yourself is kept. 
The log shows each choice and the reason for it, then a same as: line with the equivalent arguments. Copy them if you want to start from there and tune by hand. 
### Setting the cache by hand 
Keep the experts on the host with -cmoe (or -ncmoe N for the first N layers only), and give the cache a size in MiB: 
llama serve -hf ggml-org/Qwen4-35B-A3B-GGUF:Q4_K_M -cmoe --moe-cache-mib 3000 
FlagDefaultWhat it does
--moe-cache-fitoffPick the arguments that are not given, see above
--moe-cache-mib N0VRAM cache size in MiB (0 = disabled). With several GPUs, it is split among them like the layers
--moe-cache-cpu-share F0Share (0 to 1) of the cache misses that the CPU computes from the host experts instead of uploading them 
A bigger cache gives a higher hit rate, so give it the VRAM that you can spare. 
--moe-cache-cpu-share helps when the CPU reads the host experts faster than the GPU can upload them, for example with fast RAM, a PCIe 4 link, or experts that are not pinned. With pinned experts, the upload already runs at the full speed of the link, so the CPU share often does not help. --moe-cache-fit leaves it at 0, because the best value depends on the machine: see Tuning the CPU share. 
For benchmarks on different machines, see the MoE cache PR and its comments. 
## Running a model larger than RAM 
This is the disk tier. Nothing extra to set: start the model with the MoE cache as above. When the memory-mapped experts are more than 1.2 times the available memory (free RAM, or the container memory limit if lower), llama.cpp reads the missing experts straight from the disk with direct I/O and skips the OS page cache. 
Why not let mmap do it? Through mmap, an expert that is not in RAM is read one page fault at a time, far below the speed of the disk, and faults from several threads wait on the same page cache lock. With direct I/O, 8 threads read the experts in 2 MiB pieces into a ring of 32 pinned buffers per GPU, and each buffer is uploaded as soon as its read is done. The disk and the upload run at the same time, instead of one after the other: 

Read everything, then upload 

Disk read 
read e1 
read e2 
read e3 
Upload (H2D) 
H2D e1 
H2D e2 
H2D e3 
GPU 
matmul 

Pipelined (llama.cpp) 

Disk read 
read e1 
read e2 
read e3 
Upload (H2D) 
H2D e4 
H2D e1 
H2D e2 
H2D e3 
GPU 
matmul 
saved time 
read from disk (direct I/O) upload of a disk read upload of a pinned RAM expert expert matmul The misses of one MoE layer, e1 to e3 on the disk and e4 in pinned RAM. Each upload starts as soon as its read lands, and experts already in pinned RAM are sent to the GPU before the disk reads start. VRAM cache hits do not show up here: they need no transfer at all. Simplified: in practice the 8 read threads also overlap with each other. 
For example, Qwen 4 at Q8_0 is a 49 GB file. On a machine with 32 GB of RAM, its experts do not fit in memory, so the same command streams them from the disk: 
llama serve -hf ggml-org/Qwen4-35B-A3B-GGUF:Q8_0 --moe-cache-fit 
The output is the same as with mmap. The direct I/O path covers the cache misses during generation and the experts uploaded for prompt processing. For measurements, see the direct I/O PR and its comments. 
To check that it is on, look for these lines in the log at load time (the sizes depend on your model and machine): 
... 41.00 GiB of mmap'd host experts, 26.00 GiB of memory available, direct I/O on
... reading the uploaded experts with direct I/O, 8 threads, 32 pinned slots of 2 MiB per device 
A few things to know: 
- Works on Linux, Windows and macOS. 
- Integrated GPUs need the arguments by hand. On a GPU that llama.cpp reports as integrated (DGX Spark for example, but not Apple Silicon), --moe-cache-fit changes nothing when the model is larger than RAM. Use -cmoe --moe-cache-mib N -lm mmap there. 
- Use a fast local NVMe SSD. The disk speed sets the speed of every miss. A network disk is much slower. 
- Close to the limit, mmap is faster. When the model is only a bit larger than RAM, the page cache still holds most of the experts that generation uses. That is why direct I/O only kicks in above 1.2 times the available memory. 
- Force it on or off with LLAMA_MOE_CACHE_DIRECT_IO=1 or LLAMA_MOE_CACHE_DIRECT_IO=0. 
- If a direct I/O read fails, llama.cpp logs a warning and goes back to mmap for the rest of the run. 
## Prefill and decode with the cache 
The cache serves small batches, up to 32 tokens: generation and speculative decoding. Prompt processing runs large batches, so it uploads the experts each batch needs instead of going through the cache (reading them with direct I/O when the model does not fit in RAM). See Prefill vs Decode for why the two phases behave differently. 
The cache must hold at least the experts that one batch selects in one layer. If it is too small, llama.cpp stops with the MoE cache is too small for the experts selected in layer N. Give it more MiB. 
## Pinned memory 
The GPU uploads pinned (page-locked) memory much faster than regular memory, so where the experts sit in RAM matters: 
- -lm none, -lm mlock, -lm dio: the host experts are pinned, unless --no-host is set. 
- -lm auto (default): the host experts are memory-mapped. With CUDA on Windows, the cache pins them in place without a second copy, up to half of the RAM minus 4 GiB (divided among the GPUs in use). 
- -lm mmap, --no-host or GGML_CUDA_REGISTER_HOST=0: the experts stay pageable. 
Pinned experts are uploaded straight from RAM and never go through direct I/O. Only the rest (the unpinned memory-mapped experts) counts toward the 1.2 times limit above. 
## Tuning the CPU share 
--moe-cache-fit does not measure the speed of your machine. The llama.cpp repository has a script that does, and recommends --moe-cache-cpu-share along with --moe-cache-mib. It is worth a try when the cache holds less than half of the experts (the log of --moe-cache-fit tells you). Put it in front of your usual server command: 
python3 scripts/moe-cache-tune.py -- llama-server -m model.gguf -cmoe -t 8 -c 32768 
It starts the server 6 times (two cache sizes, three CPU shares), times the generation, and prints the predicted speeds and the recommended arguments. Takes a few minutes, mostly model loading. Keep your own arguments in the command, since the speeds depend on them. 
For all the details, see the MoE cache documentation in the llama.cpp repository.
