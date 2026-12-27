---
title: "Direct every shot: video and sound from one omni model."
type: source
publisher: "Bfl"
url: https://bfl.ai/upscale
published: 2026-12-22
---

## Video edit

Describe a change and get the clip back with it. The rest stays as it was.

Try free

Make a clip sharper and larger, up to 4K. Detail is rebuilt, not stretched, and smudged faces and textures are repaired.

Drop a video to upscale

MP4 · up to 60s · up to 30fps · 50 MB

Upscale to 4KAdd a video to start

Free

Before & after

704p4K

0:00 / 0:00

1. 01 Add your clip Upload a clip or pick one you made in Studio.
2. 02 Pick a size 720p, 1080p, 2K or 4K. Precise keeps the clip as it is; Creative adds new detail.
3. 03 Get the larger clip Motion stays the same, and the sound is kept.

One setting covers the whole range: sharpen exactly what is there, or regenerate the frame and invent detail. In the API it is the creativity parameter.

- Precise `creativity: 0` Preserves the source exactly and sharpens it. Use it when identity matters: faces, products, brand assets, footage of real people.
- Creative `creativity: 1` Restores and invents fine detail more aggressively, the sharpest result on generated footage, textures, crowds and scenery. Faces and products can drift.

Make it yours

Our team can post-train FLUX Video Upscale on your own data and run it on a custom endpoint built around your workflow. Tell us what you need.

Contact sales
An AI video upscaler raises a video's resolution by regenerating each frame, reconstructing detail instead of stretching existing pixels. FLUX Video Upscale is Black Forest Labs' AI video upscaler, powered by FLUX 3. It takes sources from 480p and up to 1080p, 2K or 4K, repairs smudged faces and texture artifacts, and keeps the source audio.

FLUX Video Upscale is Black Forest Labs' video super-resolution tool. It takes a video and regenerates it at a higher resolution, up to 4K, rather than interpolating between the pixels already there. Use it here in FLUX Studio, or through the API at /v1/flux-tools/video-upscale-v2.

Sharper, cleaner detail that stays closer to the source, better text and animation, and more artifacts removed. Precise is up to 2x faster. The API takes clips up to 60 seconds instead of 20, keeps the source frame rate up to 30 fps instead of 24, and Creative scales up to 5x. The price is the same as version 1.

In Studio, add your clip and pick 4K. Through the API, set the upscale factor so the short side reaches 2160 pixels: 5x covers a 480p source in Creative, and a 2K source gets there at 1.5x in either mode.

Precise (creativity: 0 in the API) keeps the clip as it is, adding detail and removing noise without changing the content, the behavior of a precision upscaler; use it for faces, products, text, logos and brand assets. Creative (creativity: 1) regenerates the frame and invents plausible fine detail for the sharpest, richest result, the behavior of a creative upscaler, but it can alter what was there, so faces and products can drift. FLUX Video Upscale offers both in one tool, so you do not have to switch tools.

Up to 60 seconds and 50 MB, in Studio and through the API. Longer clips are rejected before processing, so they are not truncated and no charge applies.

FLUX Video Upscale is billed per megapixel-second of delivered output, calculated from the output's actual frame dimensions and duration. One megapixel is 1,048,576 pixels, the same definition as FLUX image pricing. Input resolution, upscale factor and optional prompts are not charged separately, and rejected clips are not charged. Current rates for both modes are on the pricing page.

Yes. It accepts a video at any starting resolution, so you can point it at existing footage to remaster it. It is tuned for FLUX 3 Video output, which is where it performs best. Start from the least compressed copy you have, since compression artifacts limit how much real detail can be recovered.

Yes. The output keeps the source clip’s audio track. Audio is not regenerated and is not charged separately.

It repairs the imperfections that become more visible as resolution increases, including smudged or soft faces, blurred text and the gridded artifacts that appear on textures such as water and grass. It is designed to retain FLUX 3's style diversity, natural motion and realism at higher resolutions.

Yes. Sign in to FLUX Studio and you get up to 3 free previews a day, each up to 5 s with this tool, with no code. They don't use your credits. API requests are billed separately.

In your product

Video upscale is also an API.

POSTapi.bfl.ai/v1/flux-tools/video-upscale-v2
