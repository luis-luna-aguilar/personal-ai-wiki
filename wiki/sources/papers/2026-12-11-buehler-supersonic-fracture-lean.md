---
title: 'Buehler — Supersonic fracture proved from the interatomic potential'
type: source
source_type: paper
source_file: raw/papers/2026-12-11-buehler-supersonic-fracture-lean.md
url: https://arxiv.org/abs/2612.19381
published: 2026-12-11
ingested: 2026-12-27
domains: [science]
---

# Buehler — Supersonic fracture proved from the interatomic potential

An MIT paper that proves, and machine-checks in Lean, that a crack can move faster than sound in a simple model of a material.

## In plain words

When something breaks, bonds snap one after another at the tip of a crack. The textbook theory says the crack cannot outrun the speed at which the material passes a disturbance along (its speed of sound), yet computer simulations of atoms show cracks that do. A simulation only shows one run, so it cannot settle the question.

The paper's idea: if the bonds right at the tip are stiffer than the stretched material behind it, signals travel faster at the tip, and the crack can use that faster lane. Picture a zip that runs ahead of the ripple it makes in the fabric around it. The author proves this mathematically from the force between neighbouring atoms, and a program called a proof checker verifies every step.

Useful for our own work: agents can write very long proofs that nobody needs to read line by line, provided a checker verifies them and a person checks that the statements and assumptions mean what was intended. What the paper reports is a result about its model; that real materials behave this way in general does not follow from it, and it is not an experimental test.

## Influenced pages

- [AI formal verification](../../trends/ai-formal-verification.md)

## Key claims extracted

- Lean 4 library of 4,489 theorems, no unproved steps, standard axioms only
- AI agents (Claude Fable 5.2 and Claude Opus 5.5) proposed proof strategies, wrote the Lean code, ran simulations and drafted the text under the author's direction
- Holds for a one-dimensional chain of atoms with a two-slope (bilinear) bond law at set stiffness ratios; uniqueness and stability of the supersonic crack are open
