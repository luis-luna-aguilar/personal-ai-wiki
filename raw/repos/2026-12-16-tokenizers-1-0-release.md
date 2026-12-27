---
title: 'Release v1.0.0 · huggingface/tokenizers · GitHub'
type: repo
publisher: Hugging Face
url: https://github.com/huggingface/tokenizers/releases/tag/v1.0.0
published: 2026-12-16
---

Skip to content

## Navigation Menu

Sign in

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
- 

Search/

Sign inSign up
Appearance settings

 You signed in with another tab or window. Reload to refresh your session.
 You signed out in another tab or window. Reload to refresh your session.
 You switched accounts on another tab or window. Reload to refresh your session.

Dismiss alert

- 
- 

## Repository navigation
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

# v1.0.0

 Compare

# 
 Choose a tag to compare

## Sorry, something went wrong.

 Filter

 Loading

## Sorry, something went wrong.

### Uh oh!

There was an error while loading. Please reload this page.

## No results found

 View all tags

 SBrandeis

 released this

 24 Dec 14:40

 ·

 11 commits

 to main
 since this release

 v1.0.0

 This tag was signed with the committer’s verified signature.

 SBrandeis
 Simon Brandeis

 SSH Key Fingerprint: 6fn8FH6L8XeR5drlRlzPLKFtAKQAnTpDrghxPE/wF/c

Verified

 Learn about vigilant mode.

 e052d36 

 This commit was signed with the committer’s verified signature.

 SBrandeis
 Simon Brandeis

 SSH Key Fingerprint: 6fn8FH6L8XeR5drlRlzPLKFtAKQAnTpDrghxPE/wF/c

Verified

 Learn about vigilant mode.

# v1.0.0

Tokenizers v1.0.0 is here!

Featuring:

- Up to 50x faster encoding

- Smaller binaries and lighter Python wheels

- WebAssembly bindings

- and much more!

Read the announcement blog post: https://huggingface.co/blog/tokenizers-v1-release

# Installation

pip install -U tokenizers # Python
npm install tokenizers # Node.js, Bun, Deno
npm install tokenizers-wasm # browser
cargo add tokenizers # Rust

## Migrating from 0.23

v1 loads your existing tokenizer.json files, but your code needs a few changes.

Read the migration guide: https://huggingface.co/docs/tokenizers/v1.0.0/en/migration

Missing a feature? Check out the roadmap: https://huggingface.co/docs/tokenizers/v1.0.0/en/roadmap

# Highlights

- 

Up to 50x faster encoding.

Measured with tokbench on 1.0.0-rc.6 (the encode path is unchanged since). Raw results: tokenizers-community/tokenizers-v1-benchmarks. See how every release of every open-source tokenizer compares in the throughput race.

- 

Smaller footprint: half the code in a release binary (2.03 MiB down to 1.03 MiB for a program that loads Llama 3's tokenizer and encodes a sentence), and Python wheels about 40% smaller (3.1 MB down to 1.8 MB on macOS arm64). numpy is no longer a dependency.

- 

Same token ids as 0.23 on 99.99% of encodes: 579 million encodes of FineWeb text in 1,914 languages and 9 million encodes of chat and agent traces, with the most downloaded tokenizers on the Hub. See the results: tokenizers-community/tokenizers-v1-parity.

- 

New WebAssembly bindings! Run tokenizers in the browser with tokenizers-wasm, with SIMD acceleration and Tokenizer.fromPretrained. Try it live and use it as a starting point: tokenizers-community/tokenizers-wasm-embed.

# New in v1

- 

The 2.0 tokenizer.json format. v1 reads 1.0 files and upgrades them on load, and writes the 2.0 format. Components that did two jobs at once are split in two: for example, the Metaspace pre-tokenizer becomes a Metaspace piece normalizer plus a Split. See The tokenizer.json format.

- 

Tokenizer and CompiledTokenizer (Python). Tokenizer holds the editable config. tokenizer.compile() builds a read-only CompiledTokenizer that encodes and decodes without taking a lock or holding the GIL.

from tokenizers import Tokenizer, Truncation

tokenizer = Tokenizer.from_pretrained("Qwen/Qwen3-0.6B")
tokenizer.truncation = Truncation(max_length=512)
compiled = tokenizer.compile()
compiled.encode("Hello, world!").ids

- 

Choose a regex syntax. Regex(pattern, syntax=...) compiles a pattern with the fancy_regex syntax (the default) or the oniguruma syntax 0.23 used. Regexes in existing tokenizer.json files keep matching what 0.23 matched.

- 

A new parallelism API. set_max_threads / get_max_threads (setMaxThreads / getMaxThreads in Node.js) cap the threads one encode call uses, and replace the TOKENIZERS_PARALLELISM environment variable. A forked child process (datasets.map(num_proc=...), DataLoader workers) now encodes on one thread instead of hanging.

- 

Padding and Truncation objects replace enable_padding() and enable_truncation(). Set them on the Tokenizer as defaults, or override them in a single encode call.

- 

DLPack exports. Encoding.ids_dlpack(), type_ids_dlpack() and attention_mask_dlpack() hand the ids to PyTorch, NumPy or JAX without a numpy dependency.

- 

A modular Rust workspace. The engine is split into tk-encode, tk-serialize, tk-convert and bitcannon (SIMD pre-tokenization), and downloading from the Hub (http) is an opt-in feature.

# Contributors

Many thanks to everyone who made v1 possible, and to everyone who tested the release candidates and reported differences with 0.23!

@SBrandeis, @ArthurZucker, @McPatate, @sebpop, @paulinebm, @musicinmybrain, @cimeister, @stevhliu, @mishig25, @albertvillanova, @0z5a, @xiazhuozhao, @stephantul, @remote-controlled-man, @patrasq, @original4422, @justinchuby, @gkumbhat, @founderinaction, @eunseo9311, @dlowzzxx, @divya0795, @daaain, @apollo-2006, @YidaWeng, @ViderStar, @MohammadHijjawi97, @Iamsohungrynow, @Aurantium-47, @0xtch

Full Changelog: v0.23.3...v1.0.0

### Contributors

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

- 

- 

- 

- 

- 

- 

- 

- 

 daaain, sebpop, and 28 other contributors

 Assets
 2

 Loading

### Uh oh!

There was an error while loading. Please reload this page.

 👍
 1
 EnricLiu reacted with thumbs up emoji

 All reactions

- 

 👍
 1 reaction

1 person reacted

## 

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

 You can’t perform that action at this time.
