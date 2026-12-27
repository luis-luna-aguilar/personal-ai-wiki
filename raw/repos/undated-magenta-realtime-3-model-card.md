---
title: "google/magenta-realtime-3 · Hugging Face"
type: repo
publisher: Google DeepMind
url: https://huggingface.co/google/magenta-realtime-3
---

# 

 google 
/

magenta-realtime-3 

 Audio-to-Audio 

 Magenta RT 3 

 LiteRT 

 text-to-audio 

 Model card Files Files and versions 
 Xet 
 Community 
3

### Run this model with HF Jobs

Run google/magenta-realtime-3 on Hugging Face's managed compute, monitor its progress, and retrieve the results when it's done.

Paste one of these prompts into your coding agent:

#### Fine-tune on my dataset

Use HF Jobs to fine-tune https://huggingface.co/google/magenta-realtime-3. Ask me which dataset to train on, then push the fine-tuned model to a new model repo. Run `hf jobs --help` first to learn the CLI.

#### Run batch inference

Use HF Jobs to run batch inference with https://huggingface.co/google/magenta-realtime-3 on the inputs in a mounted HF Bucket. Ask me which Bucket to use, then write the outputs back to it and keep each input ID. Run `hf jobs --help` first to learn the CLI.

### 

- 

- 

- 

- 

- 

- 

- 

- 

- 

- 

- 

- 

- 

- 

- 

- 

- 

- 

- 

- 

- 

- 

# 

 Model Card for Magenta RealTime 3

Authors: Google DeepMind

Resources:

- Get Started

- Blog Post

- Repository

- HuggingFace

- Audio-to-audio guide

## 

 Terms of Use

Magenta RealTime 3 is offered under a combination of licenses: the codebase is
licensed under
Apache 2.0, and
the model weights under
Creative Commons Attribution 4.0 International.
In addition, we specify the following usage terms:

Copyright 2026 Google LLC

Use these materials responsibly and do not generate content, including outputs,
that infringe or violate the rights of others, including rights in copyrighted
content.

Google claims no rights in outputs you generate using Magenta RealTime 3. You
and your users are solely responsible for outputs and their subsequent uses.

Unless required by applicable law or agreed to in writing, all software and
materials distributed here under the Apache 2.0 or CC-BY licenses are
distributed on an "AS IS" BASIS, WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND,
either express or implied. See the licenses for the specific language governing
permissions and limitations under those licenses. You are solely responsible for
determining the appropriateness of using, reproducing, modifying, performing,
displaying or distributing the software and materials, and any outputs, and
assume any and all risks associated with your use or distribution of any of the
software and materials, and any outputs, and your exercise of rights and
permissions under the licenses.

## 

 Model Details

Magenta RealTime 3 is an open music generation model from Google built for real-time, on-device music audio accompaniment. Like its predecessors Magenta RealTime 1 and Magenta RealTime 2, it is a
live music model capable of generating a stream of music audio in real-time. However, the focus of Magenta RealTime 3 is generating synchronized, responsive musical accompaniment in real-time, steered by live audio input. 

### 

 System Components

Magenta RealTime 3 is composed of three components: SpectroStream, MusicCoCa,
and an encoder-decoder LLM. The structure is similar to that of the prior Magenta RealTime 1 and 2 models,
detailed here. The primary difference is
the LLM, which is now a 2.3B-parameter streaming encoder-decoder model. The encoder receives a stream of audio input tokens from the user and the decoder outputs a stream of audio tokens to serve as a synchronized accompaniment. 

- SpectroStream (Li+ 25) encodes the
input track into tokens and decodes the generated tokens back to stereo
48 kHz audio.

- MusicCoCa embeds a text or audio style prompt into a joint embedding
space, building on Yu+ 22 and
Huang+ 22.

- An encoder–decoder Transformer (2.3B parameters) generates the
accompaniment tokens:

- Encoder (10 layers, 3072 dims): reads the conditioning stream
(input audio tokens, style, role and guidance tokens).

- Temporal decoder (10 layers, 3072 dims): attends to its own past
output and, through cross-attention, to the encoder.

- Depth decoder (6 layers, 1024 dims): generates the 12 RVQ tokens of
each output frame.

- The encoder and temporal-decoder attention layers (self- and
cross-attention) look back 50 frames (2 s).

 The maximum receptive field of the model is 40 seconds of context for past inputs and 20 seconds of history for past outputs.

### 

 Inputs and outputs

At each timestep (25 Hz codec frame), the language model receives:

- Input audio: 8 RVQ levels of SpectroStream tokens of the input track.

- Style: 12 MusicCoCa tokens from a text prompt (e.g. "flute") or an
audio example.

- Role: the target role, one of bass, drums, other,
bass+drums, bass+other, drums+other, bass+drums+other, or masked.

- Guidance tokens: style guidance in [−1, 4] (steps of 0.2), input-audio
guidance in [0, 2] (steps of 0.1) and role guidance in [−1, 4] (steps of
0.2).

Output: 1 generated frame, 12 RVQ SpectroStream tokens (40 ms of stereo
48 kHz audio after decoding).

Recommended starting point: temperature 1.0, top-k 30, guidance 1.4 (style),
0.6 (input audio), 3.6 (role).

## 

 Uses

Music generation models, in particular ones targeted for continuous real-time
generation and control, have a wide range of applications across various
industries and domains. The following list of potential uses is not
comprehensive. The purpose of this list is to provide contextual information
about the possible use-cases that the model creators considered as part of model
training and development.

- Interactive Music Creation

- Live Performance / Improvisation: These models can be used to generate
music in a live performance setting, controlled by performers
manipulating style embeddings and/or the live audio

- Accessible Music-Making & Music Therapy: People with impediments to
using traditional instruments (skill gaps, disabilities, etc.) can
participate in communal jam sessions or solo music creation.

- Research

- Transfer learning: Researchers can leverage representations from
MusicCoCa and Magenta RealTime to recognize musical information.

- Personalization

- Musicians can finetune models with their own catalog to customize the
model to their style.

- Education

- Exploring Genres, Instruments, and History: Natural language prompting
enables users to quickly learn about and experiment with musical
concepts.

### 

 Out-of-Scope Use

See our Terms of Use above for usage we consider out of scope.

## 

 Bias, Risks, and Limitations

Magenta RealTime 3 supports real-time AI jamming and music accompaniment. The purpose and intention of this capability is to foster
the development of new real-time, interactive co-creation workflows that
seamlessly integrate with human-centered forms of musical creativity.

Every AI music generation model, including Magenta RealTime 3, carries a risk
of impacting the economic and cultural landscape of music. We aim to mitigate
these risks through the following avenues:

- Prioritizing human-AI interaction as fundamental in the design of Magenta
RealTime 3.

- Distributing the model under a terms of service that prohibit developers
from generating outputs that infringe or violate the rights of others,
including rights in copyrighted content.

- Training on primarily instrumental data. With specific prompting, this model
has been observed to generate some vocal sounds and effects, though those
vocal sounds and effects tend to be non-lexical.

### 

 Known limitations

Magenta RealTime 3 has similar limitations to Magenta RealTime (v1) in terms
of genre coverage and non lexical vocalizations,
refer here for details.

### 

 Benefits

At the time of release, Magenta RealTime 3 is one of the first open-weights
models that can accompany live audio input in real time with low latency control.
It is designed specifically to enable live, interactive musical creation,
bringing new capabilities to musical performances, art installations, and many
other applications.

## 

 How to Get Started with the Model

See our Get Started Page
and GitHub repository for usage
examples.

## 

 Training Details

### 

 Training Data

Magenta RealTime 3 was trained on the same stock music as the Magenta RealTime
2 model (~71k hours from multiple sources, mostly instrumental).

### 

 Hardware

Magenta RealTime 3 was trained using
Tensor Processing Unit (TPU)
hardware.

### 

 Software

Training was done using JAX and
Sequence Layers. JAX allows
researchers to take advantage of the latest generation of hardware, including
TPUs, for faster and more efficient training of large models.

## 

 Evaluation

Model evaluation metrics and results will be shared in our forthcoming technical
report.

## 

 Citation

A paper about Magenta RealTime 2 and 3 is forthcoming. For now, please cite
our previous technical report:

BibTeX:

@inproceedings{gdmlyria2025live,
 title={Live Music Models},
 author={Caillon, Antoine and McWilliams, Brian and Tarakajian, Cassie and Simon, Ian and Manco, Ilaria and Engel, Jesse and Constant, Noah and Li, Pen and Denk, Timo I. and Lalama, Alberto and Agostinelli, Andrea and Huang, Anna and Manilow, Ethan and Brower, George and Erdogan, Hakan and Lei, Heidi and Rolnick, Itai and Grishchenko, Ivan and Orsini, Manu and Kastelic, Matej and Zuluaga, Mauricio and Verzetti, Mauro and Dooley, Michael and Skopek, Ondrej and Ferrer, Rafael and Borsos, Zal{\'a}n and van den Oord, {\"A}aron and Eck, Douglas and Collins, Eli and Baldridge, Jason and Hume, Tom and Donahue, Chris and Han, Kehang and Roberts, Adam},
 booktitle={NeurIPS Creative AI},
 year={2025}
}

Downloads last month

73,139

## Model tree for google/magenta-realtime-3 

Finetunes

 4 models

Quantizations

 8 models

## Spaces using google/magenta-realtime-3 4

## Papers for google/magenta-realtime-3

#### SpectroStream: A Versatile Neural Codec for General Audio

 Paper • 2508.05207 • Published Aug 7, 2025 • 5 

#### Live Music Models

 Paper • 2508.04651 • Published Aug 6, 2025 • 3 

#### MuLan: A Joint Embedding of Music Audio and Natural Language

 Paper • 2208.12415 • Published Aug 26, 2022 • 2 

#### CoCa: Contrastive Captioners are Image-Text Foundation Models

 Paper • 2205.01917 • Published May 4, 2022 • 6
