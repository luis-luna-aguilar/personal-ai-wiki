---
title: "What Happens When Power Users Build Their Own Software?"
type: newsletter
sender: forwarded email
published: 2026-12-10
---

After years of making music in Ableton, I finally got to design a digital audio workstation around the way I wanted to work                                                                                                                                                                                                                                    

 View in browser

Source Code



WHAT HAPPENS WHEN POWER USERS BUILD THEIR OWN SOFTWARE?

AFTER YEARS OF MAKING MUSIC IN ABLETON, I FINALLY GOT TO DESIGN A DIGITAL AUDIO WORKSTATION AROUND THE WAY I WANTED TO WORK

by Kieran Klaassen

Midjourney/Every illustration.

Kieran Klaassen has been writing his own music software for more than a decade. When frontier models started breezing through his engineering benchmarks, he gave them a more difficult test: build a digital audio workstation, the professional software used to produce music. Five days with Fable 5.2 turned that experiment into a professional music app designed for an audience of one: himself. The idea of building personal software has driven a lot of discussion and debate at Every. We’ve been exploring it on our Frontier feed and we’ll keep coming back to it in future pieces. Read on for how Kieran built his dream DAW with AI, and why he thinks we should think much bigger about the software we make for ourselves.—Kate Lee

Was this newsletter forwarded to you? Sign up to get it in your inbox.

----------------------------------------

I’ve been running out of ways to challenge AI models.

Earlier this year, I built a benchmark called LFGBench that we use at Every to evaluate new coding models. I give each model a series of increasingly difficult things to build—a landing page, a three-dimensional island in Three.js, an earnings dashboard, a fully functional e-commerce site—and let it work through the entire implementation on its own.

Over the past few months, frontier models have gotten good enough to breeze through most of these tasks. I can still compare the results and the number of tokens each model burns, but I wanted a task that would expose their limits. So I started testing models by giving them a single prompt:

Prompt

Build me a DAW.

A digital audio workstation, or DAW, is the software musicians use to compose, record, and produce music. I spent eight years scoring films and conducting orchestras, and still compose music in my free time, so I know firsthand how much musicians ask of their software. The DAW I use, Ableton Live, has been in development for more than 25 years Building a DAW takes fairly sophisticated audio processing (when I play a note, the software has to apply the effects and get the sound back to me fast enough that I can play in time) and a deep understanding of how musicians work.



GIVE YOUR CODING AGENTS THE CONTEXT THEY NEED

Your coding agent is only as good as the context you give it. Ask it to build PROJ-1234 without the plan, linked PRs, or design spec, and it’s guessing.

Jira’s Teamwork Graph connects work items to tools like Slack, Figma, and GitHub, so agents can pull what they need before writing any code. Your team sees what needs doing, who owns it (a person or an agent), and when it’s due. Better context, better output.

See how Jira works with your agents
Want to sponsor Every? Click here sponsorships@every.to.

In June, I started giving this prompt to new models, starting with Opus 4.8 and then to Fable 5.1 Opus 5.5 and GPT-6 Astra To my surprise, I could already get a functional DAW from most of them. As a software engineer, I was impressed. As a musician, though, I had very little interest in using what the models created. I already had a perfectly good DAW in Ableton, and the bugs were someone else’s problem. What I really wanted was a DAW that fit how I like to make music.



The DAW built by Opus 4.8 in June 2026. (All videos and screenshots courtesy of Kieran Klaassen.)

 of the working DAWs models could already build from a single prompt in June.

Then I got access to Fable 5.2 In five days, I turned the mediocre Ableton clone I’d started that summer into Ambient Town a professional music production app built specifically for composing ambient music, with more than two dozen instruments and more than 90 effects.



An overview of Ambient Town, the DAW Kieran built with Fable 5.2.

When GPT-4 came out, researcher Geoffrey Litt predicted that all computer users could soon “develop small software tools from scratch” and describe the changes they wanted made to software they already used.

At the time, it was a pretty ambitious prediction. I’ve been writing my own music software since at least 2012. For most of that time, if I wanted to change how my DAW worked, I could build a plugin for Ableton Models like GPT-4 made that much easier.

But the word in Litt’s prediction that stands out to me now is “small.” Between GPT-4 and Fable, it became feasible for me to build an entire DAW around a single idea about how I wanted to make music. We can think even bigger about personal software.

THE TROUBLE WITH A PERFECTLY GOOD DAW

Ableton is fantastic for making practically any kind of music. One problem, though, is that I can easily get sidetracked. I’ll go through my plugins looking for a particular sound, come across one that I really like, start playing with it, and pretty soon I’m working on a different track. I’ll sit down to make ambient music and end up making house music.

A lot of the ambient music I like starts with one or two notes. What interests me is what happens to those notes over the next five minutes. I can use reverb to make a piano sound like it’s in a huge room, or scatter grains (tiny fragments of a note) over time, or bring out the bass with an equalizer, or roughen up the sound with a bit crusher. How far away does a note sound? What happens when I play the next one and the first one is still there?

For years I’d wanted to try a way of composing that was a little like painting. Imagine a canvas that plays in a loop from left to right. Each brushstroke adds a sound to the loop. And with each pass, the strokes you’ve already made recede further into the distance. If you stop painting, eventually you’re left with silence.

If I were a product manager at Ableton, I’d have to think seriously about how many people wanted to make ambient music this way and whether making it that much easier to compose an ambient track was worth making it even a little harder to compose, say, a house track. If I were working on a house track and the kick drum started disappearing because I hadn’t touched it in a while, I’d file a bug report.

I wanted to see what would happen if I built an entire DAW around that “bug.”

HOW I BUILT AMBIENT TOWN

This summer, I started building a DAW that ran in the browser. My commit logs from those months describe “Ableton chrome” and “Ableton-style device panels.” I didn’t trust the models to make many decisions on their own, so I compensated by pointing them toward my DAW of choice. By September, I’d pulled the audio engine out into an open-source library called live-mix But when I sat down to make music, I still had only one 32-second loop I could paint samples onto.

The app still felt like a toy. I could probably have gotten further toward my vision if I’d been willing to spend my evenings figuring out how to implement a digital signal processing algorithm in C++ or WebAssembly.

Then, on September 30, I opened the same app and audio engine with Fable 5.2. In my Compound Engineering plugin the /lfg command takes a request through planning, implementation, and code review and opens a pull request. How much work I’ll give it at once depends on how many decisions I trust the model to make along the way. I was curious how far I could get with Fable 5.2 just by describing how I wanted to compose ambient music.

Fable was slow. I still used Opus for most of my day job. But I liked the decisions Fable made in its pull requests enough to keep giving it bigger jobs. At one point, a single pull request added 15 instruments, including a pedal steel guitar, a tanpura, and a handpan.

 I built in Ambient Town with Fable 5.2 between September 30 and October 5.

Today, in Ambient Town, the painted strokes age the way I’d always wanted. I can paint the same piano note twice and put one right in front of me and the other at the far end of the room. I can give each note a 20 percent chance of playing on any given pass through the loop. Under the hood, each stroke has its own filter and its own send to the reverb, even if both strokes are on the same track. I can drag one farther away while it’s playing. I can listen to the same 32 seconds for quite a while before I hear the same arrangement twice.



A demonstration of how Ambient Town paints sound, changing its depth and letting it age.

 Town, where each sound is a stroke painted onto a 32-second loop.

And if I really like what happens the seventh time through the loop, I can go back to that pass and hear the same combination of sounds again because the engine saves a random seed and can recreate the exact sequence. As I built in more of my ideas about how I wanted to make music, the app looked less like Ableton and more like my own.

WOULD YOU SPEND $40,000 ON A DAW?

Ableton Live 12 Suite, the most expensive edition of the software I’d spent the summer trying to match, lists for $749.

Anthropic gave me free access to Fable 5.2 so I could test the model and give feedback. If I’d paid for all the tokens I used through October 19, I estimate the bill would have been $38,000 to $47,000 at Fable 5.2 API prices depending on how long the prompt cache lasted. That includes my experiments after the first five days. I was deliberately trying to see how far I could push the model and made no attempt to conserve tokens.

The software I’m most interested in building, though, is the kind I can’t buy at any price. For me, the question was how much time I was willing to spend building it. I had the same musical training and engineering skills in June, along with access to models that could already generate a working DAW. By October, it had become feasible to build the DAW I actually wanted in my spare time.

The difference is hard to capture in benchmarks. To compare two models scientifically, I have to give them the same task in a controlled environment where the model is the only variable. But when I’m building software for myself, what I ask a model to do next depends on how well it handled my last request. Once a model can reliably complete tasks without my guidance, I’m free to ask for bigger things.

I suspect a lot of people who make their living using a particular piece of software have been redesigning it in their heads for years. We’re getting to the point where you can build the version you’ve always wanted without having to accommodate anyone else’s way of working. I didn’t even have to accommodate my own way of making music in other genres. I’ve started sharing Ambient Town with other musicians, and maybe it’ll inspire them to make their own professional tools. You can try Ambient Town yourself It’s also a featured app on Claude’s new Explore page. And if you’d like to hear the music I’ve been making with it, I built a little radio station too.

----------------------------------------

Kieran Klaassen is a member of Every’s Frontier team Follow him on X at @kieranklaassen or on LinkedIn To read more essays like this, subscribe to Every and follow us on X at @every and on LinkedIn

Thank you to Katie Parrott for editorial support.

Everyone’s a builder now. Every All Access gets you the full membership plus the Builder Pack—$8,000+ in credits for the tools we build with.

Subscribe

WHAT DID YOU THINK OF THIS POST?

Amazing Good Meh Bad


You received this email because you signed up for emails from Every Need help? Visit our help center No longer interested in receiving emails from us? Click here to unsubscribe

221 Canal St 5th floor, New York, NY 10013
