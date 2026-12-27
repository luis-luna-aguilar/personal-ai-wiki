---
title: "Martel: A Persistent 3D World Generator"
type: source
publisher: "Worldlabs"
url: https://worldlabs.ai/blog/martel
published: 2026-12-21
---

Martel Team, World Labs

What if Atlas, our world model, could generate worlds directly in 3D? Martel explores this question by adapting Atlas’s generative framework to produce explicit 3D geometry and appearance at real-world scale from a single image.

Martel can lay out a single 10-meter block or an entire area at once. It then generates the world's appearance using 3D Gaussian splats or a triangle mesh with physically based rendering (PBR) materials. Every view is rendered from the same 3D scene, so objects stay in place as you explore and when you return. You can open and edit the generated world in existing 3D tools.

Martel supports a range of tasks spanning world generation and editing:

- **Building 3D Worlds**:
Martel generates entire 3D scenes from input images or top-down maps
including snowy villages, cities, desert temples, or entire furnished homes.
You can walk through these scenes interactively in your browser.
- **From Voxels to Meshes**:
Martel generates worlds as Gaussian splats or as triangle meshes with materials.
Generated worlds can be opened and edited in standard 3D tools.
- **Editing and Control**:
Martel generates PBR materials, so its worlds can be relit.
Generating from editable top-down maps gives precise control;
and generated objects can be moved and edited in 3D.

## Views vs. Voxels

Atlas uses **views** to represent worlds:
it can generate new views of a world at any camera position.
It can predict 3D point clouds or Gaussians from individual views,
and builds 3D scenes by aggregating information across views.
Covering a complex 3D scene down to the leaves on a tree
or the space under a table requires many views.

Martel takes a different route and generates the world directly in 3D.
It first builds the world's geometry on a 3D grid of small cubes called **voxels**,
then generates the world's appearance on that geometry.

The two approaches are complementary. Atlas is already a multimodal model that operates on text, images, and depth; Martel builds on the Atlas base model, finetuning it to additionally generate native 3D data. Martel thus benefits from the broad spatial intelligence of Atlas.

AI agents representing 3D scenes as code take a third route, which we discuss below.

## Building 3D Worlds

We want Martel to generate large worlds that also hold fine detail up close. We make this efficient with a multistage approach including single detailed blocks, coarse layouts, and world extension.

### A Single Block

A block is the basic unit of a Martel world.
From **one image**, Martel generates a 10-meter block of that **world in 3D**,
**in a minute**.
In the examples below, Martel generates each block as Gaussian splats,
from images of scenes such as a wooden pavilion in a meadow,
a water tower in a desert town, and a stone shelter in a mountain ruin.

We can also choose which region of the input image a block covers, so Martel can generate many different blocks from the same image. In the snowy village street below, for example, one block covers the house on the left behind the pine tree, and another covers the house to its right.

A single 10-meter block holds fine detail, but on its own it cannot cover a whole village or city street.

### From Layout to Detail

To cover a larger area, Martel composes many blocks. From a single image, it first generates a coarse voxel layout of the whole area, then fills that layout in with detailed blocks.

Below you can explore seven worlds that Martel generated, each from a single image. We added the skies, weather, and distant scenery around each world for display.

### Extending Worlds

Martel can also extend a world past the edges of its layout to build much larger worlds. In the example below, it starts from a generated city and grows it outward, filling in each new area block by block.

### Indoor Scenes

Martel also generates indoor scenes. Below are four furnished houses that Martel generated in 3D. On desktop you can walk through each house and around its furniture.

## From Voxels to Meshes

Different applications need different representations of a 3D world.
Martel generates worlds both as **Gaussian splats**,
which represent a scene as a large set of semitransparent particles,
and as **triangle meshes**,
which represent it as solid surfaces that standard 3D tools can open and edit.
Below we show three city scenes that Martel generated as meshes with PBR materials.

## Editing and Control

One of the benefits of 3D is that it allows more detailed and precise control. We showcase three mechanisms for control: relighting through materials, generating from a map, and editing objects in 3D.

### Materials and Relighting

Gaussian splats have lighting baked into their appearance. Martel also generates worlds as meshes with PBR materials, which describe how surfaces look and interact with light: their color, roughness, metalness, fine surface detail, and any light they give off. This gives users the flexibility to change lighting, edit materials, and work with generated worlds like any other 3D asset.

In the examples below, we relight four worlds that Martel generated with PBR materials: a side street between brick buildings, dome houses among pink coral, an industrial yard with neon lights at dusk, and an office block at a crossing.

### Map to World

In addition to generating a world from a single image, Martel can also generate worlds from top-down maps, which provide a convenient interface for planning a 3D world. In the examples below, the input is a city map that labels where the roads, buildings, trees, and cars go. When we edit the map, Martel updates the city to match.

### Editing Objects in 3D

Martel worlds also support direct 3D editing, including copying, moving, rotating, and scaling objects, enabled by their voxel layouts. When we click on something, we find the layout cell under the cursor and grow a connected region using predefined stopping criteria. Splats within this region are transformed together at render time.

We demonstrate this across three generated worlds and all operations except regeneration run in real time:

- **Interact and copy**:
We touch a tree in a misty meadow, and it sways and leaves fall from it.
We can also copy and plant more trees.
- **Rotate and scale**:
We copy a table and a chair, then rotate the copies and resize them.
The room is a mesh with PBR materials,
so each copy is lit by the room's lamps and casts a shadow of its own.
- **Move and regenerate**:
We move a stone tower along a hillside and fill in the hole on the ground with new cells.
Martel then generates splats for the new patch from a picture of the spot,
and the rest of the world stays as it was.

## How Martel Works

### Model Architecture

Martel is designed to generate worlds at real-world scale that stay consistent across their whole area and hold fine detail up close. To meet both goals, Martel generates the geometry of a world from layout to detail, then generates its appearance on that geometry.

We describe each step in turn:

- **Image and map**:
Martel starts from a single input image.
It can also take a top-down map, together with the image or in place of it.
- **Layout**:
Martel generates a coarse voxel layout of the whole area at once,
so streets, buildings, and hills line up before any detail is added.
Martel can also extend the layout past its edges and keep building outward.
- **Detail**:
Martel covers the layout with blocks and refines them into fine detail.
Each block is a cube at real-world scale, aligned with gravity.
All blocks are refined together, so neighboring blocks line up where they meet
and form a single continuous world.
- **Appearance**:
Martel then generates the appearance of the world,
either as Gaussian splats, which keep the light they were generated with,
or as a mesh with PBR materials that can be relit.

Martel's geometry and appearance models are 14-billion-parameter diffusion transformers, starting from Atlas weights. The technical report describes each step in detail.

### Training Data

Martel learns from both native 3D assets and 3D reconstructions, spanning indoor and outdoor, urban and natural scenes, including game worlds reconstructed from their rendered views. In particular, we’re grateful to partner with Mainframe Industries, the game studio behind Pax Dei. We use the rich visuals of the game world (with no player data involved) as one source of Martel’s training data.

## Agentic 3D

Atlas introduced **3D as frames**, where posed images are generated and assembled into 3D worlds.
When Atlas generates an image of a rocky coastline, it doesn't need a mathematical parameterization of the coastline or a set of drawing instructions for every streak of white foam on the water.
In building on top of Atlas, we wanted to give Martel that same expressive freedom in 3D.

Frontier LLMs have demonstrated the remarkable potential of **3D as code**.
Code is a wonderfully expressive medium for describing structure, composition, and repetition.
A few lines can populate an entire building with windows, and changing a single parameter can adjust the spacing of every window on its facade.
These are particularly powerful capabilities for an agent that can inspect and iteratively refine its own creations.
But much of that expressive power comes from the geometric primitives and operations available to the model through code.
A wall can be described as a rectangle, a skateboard as a capsule, and a column as a cylinder.
As shapes depart from these familiar parameterizations, describing even a single object can require elaborate construction procedures, spelled out token by token.

With Martel, we explore **3D as 3D**: our autoregressive diffusion model directly generates 3D geometry,
without relying on views or code as an intermediate representation.
Similar to 3D as code, this results in explicit 3D structures that can be manipulated and edited with traditional 3D tools.
Much like 3D as frames, content is generated directly from a model, so complex and organic structures can
be generated directly from the model without bottlenecking through a mathematical parameterization.

We envision a future where these approaches work fluidly together, combining their benefits: a 3D agent might build some parts of a scene with code and other parts with direct 3D generation; a human artist might fine-tune or edit parts of these scenes by hand; and final views might be generated by a model conditioned on the 3D scene. Assembling these tools in different combinations will lead to new creative workflows and experiences.

## Technical Report

Martel is a research exploration. Our technical report describes Martel in much more detail, including its model architecture and training recipe.

*This post was produced by the World Labs team. Please cite the technical report as:*

```
@article{martelteam2026martel,
  title   = {Martel: A Persistent 3D World Generator},
  author  = {{Martel Team} and Zixuan Huang and Shreya Sharma and Mandy Xia and
             Paul Zhang and Jerry Chen and Nikunj Gupta and Eetu Martola and
             Chongjie Ye and Li Fei-Fei and Justin Johnson},
  year    = {2026}
}
```
`@article{martelteam2026martel,  title   = {Martel: A Persistent 3D World Generator},  author  = {{Martel Team} and Zixuan Huang and Shreya Sharma and Mandy Xia and Paul Zhang and Jerry Chen and Nikunj Gupta and Eetu Martola and Chongjie Ye and Li Fei-Fei and Justin Johnson},  year    = {2026}}`
