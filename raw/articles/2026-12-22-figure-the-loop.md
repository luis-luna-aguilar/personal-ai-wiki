---
title: "Introducing The Loop: Real-World Reinforcement Learning at Fleet Scale"
type: article
publisher: Figure
url: https://www.figure.ai/news/introducing-the-loop-real-world-reinforcement-learning-at-fleet-scale
published: 2026-12-22
---

# Introducing The Loop: Real-World Reinforcement Learning at Fleet Scale

December 22, 2026

Our goal at Figure is to build a truly general-purpose humanoid robot. To get there, we believe robots will need to do what people do: go out into the physical world, interact with it, and learn from their own experience. 

Today we're introducing The Loop, the largest research facility of its kind dedicated to studying real-world reinforcement learning at fleet scale.

Video 1: Inside The Loop, 400 Figure robots work around the clock at home-style sink and dishwasher stations, learning from their own trial and error.

People learn through trial and error. Watch a child, or an adult picking up a new skill, and you see the same pattern: try, notice what worked and what didn't, adjust, repeat. We believe a big part of intelligence comes from exactly this kind of learning, grounded in real-world experience. But humanoids have an advantage people don't. Robots can pool their experience and learn directly from each other. The bigger the fleet, the more there is to share.

One of the biggest open questions in robotics is how to make this work reliably and efficiently at fleet scale. We built The Loop to study exactly this question.

Inside, 400 robots run continuously on a task you would see in any home: washing dishes and loading the dishwasher. Every five minutes, all 400 robots upload their experience, both successes and failures, to the same place. We use that data to fine-tune our largest models, then send updated policies straight back to the fleet over the air. Then we do it again, over and over. That cycle is why we call it The Loop.

Having 400 robots under one roof allows us to do something that has historically been very difficult in robotics. We can run large, controlled reinforcement learning experiments directly in the real world.

We can split the fleet into groups, test different learning algorithms in parallel, and vary how we reward specific behaviors. With hundreds of robots operating under similar physical conditions, we can isolate individual variables and run experiments with enough statistical power to distinguish real improvements from noise. This allows us to iterate quickly on the underlying science.

The thinking is simple. Getting the learning recipe right matters enormously, and controlled experiments allow us to iterate quickly. If we find the right recipe for 400 robots in one building, it may also be the right recipe for 400 robots in 400 homes. And eventually, millions.

Our long-term goal is a global fleet of humanoids that continuously learn from their own experience in the real world, with every robot getting better because of what every other robot has learned. The Loop is the first step.

If you want to help build with us, we're hiring.

# 

# What’s on your mind?

We’ll get back to you as soon as possible.
