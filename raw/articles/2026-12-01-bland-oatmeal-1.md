---
title: "Oatmeal-1: toward an audio-world model"
type: source
publisher: "Bland"
url: https://www.bland.ai/oatmeal-1
published: 2026-12-01
---

## Introducing Oatmeal-1

When you test a voice agent you built, you know how to talk to it. You know what it’ll ask, when to pause, and how to phrase a request it’ll understand.

How much does that test tell you about the next call your business will get?

We built Oatmeal-1 to make the most realistic voice simulations on the market. It plays the caller in a live conversation with your agent. We built it to interrupt. We built it so that sometimes the one word your agent needs to hear is unintelligible.

Oatmeal-1 is a model you can fine-tune on your own calls. Wherever you run your agent, you can test it with callers who sound and behave like your customers, in the same kinds of environments they call from.

The easiest way to understand Oatmeal-1 is to hear it. Let’s start with a call you might’ve made yourself.

A parent calls the pediatrician from the car. “Could you remind me what time we’re supposed to come in?”

The receptionist says 2:30. Then the parent asks whether that’s when they’ll see the doctor or when they should be at the front desk. It turns out they need to be there at 2:15.

Now imagine you’re the receptionist. The parent repeats “two fifteen” back to you. With the windows down and a child crying in the back seat, suppose all you catch is “two.”

You’d probably ask, “Sorry, what time did you say?”

In a live simulation, Oatmeal-1 can answer that question. And if your agent says, “Great, we’ll check you in at 2:30,” the caller can jump in and correct it.

## Who do you want calling your agent?

By design, Oatmeal-1 requires thoughtful prompting. We want to give you precise control when testing over who calls your agent, what they’ll agree to, and when they’ll push back.

Let’s say your agent books repairs. You might want a caller who’s happy to hear out a suggestion but will cut in if the agent starts booking the wrong day. Here’s how you could prompt Oatmeal-1.

> Example caller prompt
> You’re calling to get your dishwasher fixed. You can only be home on Thursday afternoon. Ask for a visit then. If the agent offers Tuesday, let them finish and politely decline. If they start confirming a booking for Tuesday, interrupt as soon as you hear “Tuesday” and ask for Thursday afternoon again.

Now change one instruction. Have the caller wait until the agent finishes confirming the booking before correcting it.

Does the right day end up on the calendar in both cases?

## What does your agent actually hear?

Think about the last time you put someone on speakerphone, set your phone down, and walked across the room while you were still talking.

Here’s what that sounds like on the other end of the call. A woman is filing an insurance claim from her sofa. Her phone is on the coffee table.

She says, “There’s a dent by the left taillight.” As she walks away from the phone, her voice gets quieter. With the TV on and the kettle whistling, it’s easy to hear “taillight” and miss “left.”

This is why the scene matters. We use your description of where the caller is, where the phone is, and what’s happening around them to generate the audio your agent hears.

Here are two more calls. In the first, your agent has to figure out which of two voices is talking to it.

Over the loudspeaker, someone announces boarding at 2:10 and departure at 2:40. A moment later, the traveler tells the bank about a $48.60 charge.

In the second call, a dog barks just as the caller asks to pick up a refill this afternoon. It takes several turns to get back to that question. The pharmacy says it’ll be ready after four.

## What about your callers?

By now you probably have a call from your own business in mind. You know what the customer wanted. How would you describe the way they asked for it?

Take this call from one of our tests. All the caller wanted to do was cancel a renters insurance policy.

1. “Hi, I’d like to cancel my renter’s policy.”
2. “No, thank you. I’d just like to cancel.”
3. “No, thank you. Just the cancellation, please.”
4. “No, please cancel the policy.”

By the third request, the caller is still saying “please,” but the patience has gone out of their voice.

That change in tone is hard to put in a brief. Your own calls are full of details like that. You can fine-tune Oatmeal-1 on those calls so the callers you simulate sound and behave more like your customers.

Say you’ve just changed how your agent handles cancellations. You try both versions and get the same summary twice. “Policy canceled.”

Then you listen. One agent made the caller ask four times. The other took care of it the first time. Which one do you want answering your next call?

## Get started

Oatmeal-1 is open to everyone right now. Log in to your Bland account, go to the model garden, and click the button to fine-tune the model to sound exactly like your callers. It’s available in the API as well. All you need is a key.

Oatmeal-1 plays the caller. For the other side of the call, Tofu-1 is our speech-to-speech model for voice agents. It listens while it speaks and reasons while it talks. Learn more about Tofu-1.
