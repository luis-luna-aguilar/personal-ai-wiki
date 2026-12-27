---
title: "gpt-live-1.2 model page"
type: source
publisher: "OpenAI"
url: https://developers.openai.com/api/docs/models/gpt-live-1.2
published: 2026-12-18
---

# GPT-Live-1.2

> For the complete documentation index, see [llms.txt](/llms.txt). Markdown versions of documentation pages are available by appending `.md` to the page URL.

> Full-duplex voice model with live video input.

Model ID: `gpt-live-1.2`

GPT-Live-1.2 can listen while it speaks and respond to what a caller shows on camera. Send microphone audio and video over the same WebRTC connection. The caller can turn the camera on and off during the conversation.

Use [speech eagerness](/api/docs/guides/live-conversations#choose-when-to-start-a-reply) to adjust when the assistant starts to reply during pauses. Delegate tasks such as looking up an order or changing a device setting to your backend.

Learn how to [share video](/api/docs/guides/voice-webrtc?api=live#share-video), [prompt GPT-Live](/api/docs/guides/live-prompting#help-a-caller-with-what-they-show-you), and [configure delegation](/api/docs/guides/live-delegation).

## Model details

- Input modalities: audio, text, video
- Output modalities: audio, text

## Pricing

An active session costs $0.05 per minute for audio or $0.07 per minute while sharing video. See [GPT-Live pricing](/api/docs/pricing#live-session-duration). Backend model and tool usage is billed separately.

### Live session duration

| Metric | Price | Unit |
| --- | ---: | --- |
| Active | $0.05 | minute |
| Active with video | $0.07 | minute |
| Standby | $0.02 | minute |

## Endpoints

| Endpoint | Route | Support |
| --- | --- | --- |
| Live | `v1/live/sessions` | Supported |

## Supported features

- streaming
- function_calling

## Model IDs

Use `gpt-live-1.2` in your API requests.

- `gpt-live-1.2`
