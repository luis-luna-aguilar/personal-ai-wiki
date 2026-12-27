---
title: "QVAC VisionPsy"
type: source
publisher: "Tether"
url: https://qvac.tether.io/models/visionpsy
published: 2026-12-01
---

New · VisionPsy2

# QVAC VisionPsy

VisionPsy2 is state-of-the-art vision AI built to run on your phone. Point the camera at a label, a document or a street sign and ask about it, and the answer comes from the phone itself, with no internet connection.

Built for the phone

## Vision AI that fits in the camera app

A camera is often the quickest way to ask about something: a label, a chart, a page of instructions. But capable vision models are too large for the slice of memory a phone gives one app, so most vision AI runs on servers instead of in the camera.

VisionPsy2 is built to fit that slice: two sizes, both under 1B parameters. VisionPsy2-850M gives a full answer in under 4 seconds on a Galaxy S26+ and uses 1.2 GB of memory.

### What people use it for

- Ask about a photo Point the camera at something, ask what it is or what it says, then ask a follow-up.
- Read documents Pull the text and the meaning out of a letter, a form or a chart.
- Compare several photos Ask one question about several photos at once.
- Read text in a scene Pick out the words on a sign or a label.

At a glance

## Specs

- Size
  Two sizes: 850M and 490M parameters
- Runs on
  Phones, laptops and servers. Tested on iPhone 17, Galaxy S26+ and Pixel 11 Pro
- Download
  578 MB for the 850M and 360 MB for the 490M, in the 4-bit build with its image encoder
- Input and output
  One or more images and a question in, text out. Supports multi-turn conversations
- Speed
  The 850M gives a full answer in under 4 seconds on a Galaxy S26+, 2.5 times faster than the next most accurate model, and starts answering in 0.22 seconds on an iPhone 17
- Memory
  1.2 GB for the 850M and 0.8 GB for the 490M on a Galaxy S26+, while models of similar accuracy need 1.5 to 3.9 times more
- Runs with
  QVAC SDK, llama.cpp, Transformers and vLLM
- License
  Apache 2.0, for research and education

Results

## Benchmarks

Across 26 multimodal benchmarks, VisionPsy2-850M averages 69.30, the highest score of any vision language model under 4B parameters that we tested, and outscores models up to 5.3 times its size. VisionPsy2-490M averages 60.98 and outscores models up to 7.2 times its size.

Every benchmark and the training method, on Hugging Face
### Against larger models

- VisionPsy2-850M69.30
- Qwen3.5-2B69.25
- LFM3-VL-2B68.36
- Gemma4-E4B64.17
- VisionPsy2-490M60.98
- Perception-LM-3B59.70

Get the weights

## Download VisionPsy2

Download sizes are the 4-bit build (Q4\_K\_M) plus the image encoder it needs.

VisionPsy is released for research and education under Apache 2.0.

FAQ

## Questions

### Is VisionPsy free?

Yes. The weights are open under Apache 2.0 and free to download from Hugging Face, released for research and education.

### Does it need an internet connection?

No. It runs on the phone or the laptop itself, so it keeps working with no signal.

### Should I pick the 850M or the 490M?

Take the 850M when accuracy comes first: it averages 69.30 across 26 benchmarks. Take the 490M when speed and memory matter more: it keeps 88% of the 850M's score, and on a Galaxy S26+ it answers in 2.9 seconds instead of under 4 and uses 0.8 GB of memory instead of 1.2 GB.

### Can I use it with the QVAC SDK?

Yes. VisionPsy2 runs on device in the QVAC SDK and in llama.cpp, and on servers in Transformers and vLLM.

### What changed from VisionPsy-Nano?

VisionPsy2 is a generational leap. On the same 26 benchmarks, the 490M scores 9 points higher than VisionPsy-Nano at nearly the same size, and the 850M averages 69.30, 17.5 points above VisionPsy-Nano. Both sizes also answer one question about several images at once and support multi-turn conversations. VisionPsy-Nano stays available on Hugging Face.

### What are its limits?

It works mainly in English. It can miscount or invent details on very dense documents and long multi-step math. It is not meant for safety-critical, medical, legal or other high-stakes systems without human oversight.

Get started

## Run AI on what you own

One install, JavaScript or Python. 10+ AI tasks. Private, offline and free on the hardware you already own.
