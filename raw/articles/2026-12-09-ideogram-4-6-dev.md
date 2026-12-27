---
title: "Ideogram 4.6 Dev: Open Weights for ComfyUI, GGUF and LoRA | Ideogram"
type: article
publisher: Ideogram
url: https://ideogram.ai/models/4.6-dev/
published: 2026-12-09
---

### @lilylilith

lilylilith edits text in existing images with Ideogram 4.6, moving and resizing letters while preserving the surrounding composition.

The workflow uses ComfyUI with a bounding box for each letter or word and a short JSON edit prompt. The examples enlarge the Tokyo letters and move the Danielle title to the bottom.

Both comparisons show the original design, the editing boxes and the finished result.

 github.com/sillylilithhh/.../ideogram-4 
↗

- 

### @Bambushu

Bambushu explores illustrated posters, portraits and cinematic scenes with Easy Seed Hunter, a ComfyUI workflow built for Ideogram 4.6.

The workflow generates four quick previews at 1 MP, then renders the chosen image at 4 to 16 MP. These works use the prompt enhancer, with small refinements made using 4.6 edits.

A 4 MP final takes about three minutes on a rented RTX 3060 in this workflow.

 github.com/Bambushu 
↗

- 

### @Esty

Esty explores how one model handles different visual languages, from ukiyo-e forests and watercolour streets to 1980s anime cityscapes.

The collection spans 20 scenes across painting, illustration and material styles, alongside a coat-colour edit that changes green to red.

Each scene has its own prompt, supplied with the original image.

 x.com/estylon 
↗

- 

### @whatsthisaithing

whatsthisaithing tests a faded 35mm film look using a generated character as the reference image.

The same seed is run with fp8 and nf4 weights at both 2 MP and 3 MP to compare the results across settings.

These four film-look portraits use seed 0.

 github.com/whatsthisaithing 
↗

- 

### @Alessandro Russo

Alessandro creates a fragrance campaign image around an amber perfume bottle, fractured ice and a cold blue palette.

The prompt specifies cyan rim light, an ivory headline and the word NIVAL on the bottle, bringing product photography and typography into one composition.

This 1024 × 1024 image used seed 42 and 12 steps, taking 59 seconds on two RTX 3060s with 12 GB each.

- 

### @Amir Sarajy

Amir takes a juice ad from a rough 3D layout to a finished composition with Ideogram 4.6.

A screenshot of the 3D scene guides the layout in ComfyUI. Bounding boxes and individual prompts control the elements, then selected generations are combined in PhotoCraft.

The final ad’s typography was set by hand in PhotoCraft.

 x.com/amirazizy 
↗

- 

### @TBG Sahra

TBG Sahra builds a character sheet from five reference images, then uses it to place the same character into a new scene.

The workflow preserves a stand-in’s pose, outpaints the scene to 16:9 and applies a photographic style while upscaling from 8 MP to 16 MP.

A bounding box places the Ideogram 4.6 graffiti in the final scene.

 youtube.com/@TBG_AI 
↗

- 

### @realrebelai

Rebel AI’s first ComfyUI experiments span product imagery, portraits, nature and typography.

The collection includes perfume and drink concepts, everyday portraits and colourful illustrations, all made on an RTX 3070.

These ten images were shared from the creator’s early ComfyUI runs.

 x.com/realrebelai 
↗

- 

### @DiffusionBear

DiffusionBear runs Ideogram 4.6 locally on Apple Silicon using 4-bit weights with MLX.

The collection includes type posters, product images and a wardrobe composite. The M1 images were made in DiffusionBear on a physical Mac with 16 GB of memory.

The benchmark contact sheet uses 11 prompts on an M4 Pro VM, with 12 steps and Magic Prompt enabled.

 diffusionbear.com 
↗

- 

### @Basilio Noris

Basilio explores advertising layouts by remaking six ads with Ideogram 4.6.

The images combine domestic scenes, product photography and advertising copy, including interpretations of IKEA, Volkswagen and FedEx ads.

These are independent creator experiments, not commissioned brand campaigns.

- 

### @Dever

Dever explores style transfer with Ideogram 4.6, bringing different visual treatments into one comparison.

The first test uses a structured JSON prompt written by a local language model.

The composite was shared with the community after that first style-transfer test.

 huggingface.co/DeverStyle 
↗

### 
The community built these projects on Ideogram 4, the release before 4.6 Dev.

- ComfyUI Ideogram 4 for ComfyUI The model files repackaged to load straight into ComfyUI workflows. 
@Comfy-Org on Hugging Face 990K downloads 

- LoRA TurboTime LoRA Turns Ideogram 4 into a few-step model that makes good images in as few as 2 steps. 
@ostris on Hugging Face 37K downloads 

- Low-memory GPUs Ideogram 4 in WanGP Runs Ideogram 4 in WanGP, a web interface built for GPUs with little memory. 
@DeepBeepMeep on Hugging Face 104K downloads 

- GGUF Ideogram 4 GGUF Quantized files that run with stable-diffusion.cpp, a C++ runtime for image models. 
@leejet on Hugging Face 56K downloads 

- Apple silicon Ideogram 4 for mflux An 8-bit MLX build that runs Ideogram 4 on a Mac through mflux. 
@OsaurusAI on Hugging Face 20K downloads 

- Prompt editor Ideogrammar A single-file web app for writing structured Ideogram 4 prompts. 
@rlemson7 on GitHub 68 stars 

Each project belongs to its authors and runs on Ideogram 4. Figures come from Hugging
 Face and GitHub on December 8, 2026.

## Use it with the tools you already run.

- Hugging Face The weights, the license and the model card live here. 

- ComfyUI Use the model inside node-based ComfyUI workflows. 

- Diffusers Load the bf16 weights with the Hugging Face Diffusers library. 

- vLLM Serve the magic-prompt model on a vLLM server for faster runs. 

Docs in the repository

- Prompting guide How to word edits and prompts. 

- Inference options Every flag, sampler and magic-prompt setting. 

- Model architecture The transformer, the text encoder and the VAE. 

- Pipeline How a request moves from prompt to pixels. 

- LoRA training A worked example for fine-tuning. 

- Safety Screen prompts and images with Hive. 

## Frequently asked questions 

 What is Ideogram 4.6 Dev? 
Ideogram 4.6 Dev is the open-weights release of Ideogram 4.6, built for precise image editing. It is a 9.3-billion-parameter flow-matching transformer that edits an image from a plain-language instruction and also makes images from text, at up to 4096 × 4096 pixels. You download the weights and run, fine-tune or modify the model yourself.
 When was Ideogram 4.6 Dev released? 
Ideogram 4.6 Dev was released on December 9, 2026.
 Can I use Ideogram 4.6 Dev commercially? 
Yes, if your business earns under $1 million a year. The weights are released under the Ideogram 4.6 Non-Commercial Model Agreement, which allows non-commercial use and commercial use when total annual revenue, including affiliates, is under US$1 million. If you build for an employer or a client, their revenue must be under that limit too. Offering the model as an API or a hosted service needs a separate agreement, so talk to Ideogram about that. The code is released under Apache-2.0.
 Do companies earning over $1 million a year need a separate agreement for Ideogram 4.6 Dev? 
Yes, if you use it commercially. Once your annual revenue, including affiliates, reaches US$1 million, commercial use of the model, its derivatives or the images you make with it needs a separate written agreement with Ideogram, so contact sales@ideogram.ai. A company of any size may still test, evaluate and research the model in a non-production environment. If your revenue goes over the limit, your commercial rights continue for 60 days after the end of that month, and you can keep using the images you made while you qualified.
 Which Ideogram 4.6 Dev weights should I download? 
The full-precision bf16 weights are a 38 GB download with the best image quality, and they are the only version that works with Diffusers. The 8-bit fp8 weights are 21 GB and the 4-bit nf4 weights are 14 GB. With either quantized version the whole model fits on a single 24 GB GPU, at a small cost in image quality. The nf4 weights need an NVIDIA or AMD GPU. Each download includes the text encoder, the VAE and the 2.9 GB magic-prompt model.
 How much VRAM does Ideogram 4.6 Dev need? 
With the fp8 or nf4 weights, the whole model fits on a single 24 GB GPU. In ComfyUI, the int8 files also fit a 24 GB card, and the bf16 files are meant for an 80 GB card. On a GPU with less memory, run the bf16 weights in Diffusers with pipe.enable_model_cpu_offload(), which keeps parts of the model in system memory until they are needed.
 Can I run Ideogram 4.6 Dev on an RTX 3090 or RTX 4090? 
Yes, if you use the fp8 or nf4 weights. Both cards have 24 GB of memory, and either quantized version fits the whole model on a single 24 GB GPU. In ComfyUI, the int8 files fit a 24 GB card too. To run the full-precision bf16 weights on one of these cards, use Diffusers with CPU offload.
 Does Ideogram 4.6 Dev run on AMD GPUs with ROCm? 
Yes. Install the ROCm build of PyTorch, then install Ideogram from the repository as usual. The bf16, fp8 and nf4 weights all support ROCm. If you run the magic prompt on a separate vLLM inference server, use its ROCm Docker image, vllm/vllm-openai-rocm.
 Does Ideogram 4.6 Dev run on a Mac with Apple silicon? 
Yes, with the bf16 or fp8 weights. The nf4 weights need an NVIDIA or AMD GPU. To use Diffusers, run the full-precision bf16 weights: load the pipeline and move it to "mps", the PyTorch device for Apple silicon.
 How do I run Ideogram 4.6 Dev on my own computer? 
Install PyTorch for your hardware, install the Ideogram package from the repository and accept the license on Hugging Face. Sign in with hf auth login, then run run_inference.py with a prompt, and add --reference-image to edit a photo. Your images and prompts stay on your machine.
 Does Ideogram 4.6 Dev have content filters? 
Yes. run_inference.py screens every prompt, every reference image and every finished image with Hive's moderation service, and rejects anything flagged as unsafe. You supply the Hive keys with --hive-text-key and --hive-visual-key, and without them the screening is off. Ideogram expects anyone who serves or shares the model to keep these filters, or stronger ones, in place. The safety notes explain each filter.
 Does Ideogram 4.6 Dev add a watermark to its images? 
No. The inference code in the repository saves each image as a plain file, with no visible or invisible watermark.
 How do I run Ideogram 4.6 Dev in ComfyUI? 
Update ComfyUI, open Templates, then Image, and pick Ideogram 4.6: Text to Image or Ideogram 4.6: Image Edit. Download the four files the template asks for from the Ideogram 4.6 Dev ComfyUI repository on Hugging Face and put each in the folder the ComfyUI guide names. The int8 files fit a 24 GB GPU.
 Is there a GGUF version of Ideogram 4.6 Dev, and how much VRAM does it need? 
Yes. Community GGUF files from Abiray, leejet and realrebelai run in ComfyUI or stable-diffusion.cpp. The diffusion model takes 3.6 GB in Abiray's Q2_K file and 11.7 GB in realrebelai's Q8_0 file, against 18.6 GB at bf16, and the text encoder and VAE add about 9.7 GB in int8. Lower quantization levels use less memory and cost some image quality.
 Which license covers the quantized and GGUF versions of Ideogram 4.6 Dev? 
The same Ideogram 4.6 Non-Commercial Model Agreement covers all of them. Ideogram's fp8 and nf4 weights are released under it, like the bf16 weights. Community GGUF files and other quantizations are modified versions of the model, which the agreement calls Model Derivatives, so the same terms and the same US$1 million limit apply. Your own revenue decides whether you can use them commercially, whoever made the file, and anyone who shares them must keep them on terms at least as strict as the agreement and include a copy of it and its attribution notice.
 Are there LoRAs for Ideogram 4.6 Dev? 
Yes. Hugging Face lists 15 adapters built on 4.6 Dev, including TurboTime, which runs the model in 4 steps instead of 12. You can load a LoRA in ComfyUI or Diffusers, or train your own with the example in the repository.
 Can I fine-tune Ideogram 4.6 Dev? 
Yes. The repository includes a worked example for training a LoRA on your own products, characters or style, built on the Diffusers DreamBooth trainer. You can also modify the model and build it into your products under the terms of its license.
 What are the license terms for LoRAs and fine-tunes of Ideogram 4.6 Dev? 
A LoRA or other fine-tune is a Model Derivative under the Ideogram 4.6 Non-Commercial Model Agreement, so the same terms apply. You can train one for non-commercial use, or for commercial use while your annual revenue is under US$1 million. If you train it for a client, the client's revenue must be under that limit too. You own what your fine-tune adds to the model. If you share it, keep it on terms at least as strict as the agreement and include a copy of the agreement and its attribution notice. Selling copies of it or offering it through an API needs a separate agreement with Ideogram.
 Where can I download Ideogram 4.6 Dev? 
The weights and the license are on Hugging Face, where you accept the license before the files unlock. The code is on GitHub, and you can also use the model in ComfyUI workflows with the 4.6 Dev ComfyUI files.
 What is the difference between Ideogram 4.6 Dev and Ideogram 4.6? 
Ideogram 4.6 Dev is the open-weights model that you run and fine-tune on your own hardware. Ideogram 4.6 runs in the Ideogram app and the API, so you need no GPU and pay per image. The hosted Precise Edit mode adds systems that are not part of the open release, so results from the two can differ.

## 
Run Ideogram 4.6 on your own hardware, or get started in the app and API.

### Ideogram 4.6 Dev

- You run it on your own GPU, and your files stay with you.

- You can fine-tune it with a LoRA and change the code.

- It is free for businesses that earn under $1 million a year.

 Download the weights 

### Ideogram 4.6 in the app and API

- We handle the hardware. You pay for the images you generate.

- Precise Edit mode adds systems that are not in the open release.

- Commercial use is included at every company size.

 See Ideogram 4.6 Use the API
