---
title: "Pre-Obsoleted Report 1: Building Games with AI"
type: article
publisher: "Wharton Generative AI Labs"
url: https://gail.wharton.upenn.edu/research-and-insights/pre-obsoleted-report-1/
published: 2026-12-07
---

Pre-Obsoleted Report 1
December 07, 2026 •︎ Utkarsh Dwivedi, Lennart Meincke, Lilach Mollick and Ethan Mollick
Building Games with AI: Lessons from Six Months on a Moving Frontier.
What We Set Out to Test
When we began this project in early 2026, our goal was to expand what we understood about building games with AI. We went in with three suppositions:
A structured development process would help. Breaking game development into phases, with specialized instructions and evaluation loops modeled on a game studio’s workflow, would substantially expand what AI agents could build on their own.
A reusable pipeline would be useful. Solo developers, researchers, and simulation builders would benefit from an open toolset covering Unity integration, 3D modeling, UV unwrapping, texturing, and self-playtesting.
Taste would be the bottleneck. Even with strong tooling, human judgment about what makes a game fun would be the hardest part to automate.
We built that pipeline, and within months, newer models and platform updates had caught up with much of what we built. Of our three hypotheses, taste held up: knowing what to build, incorporating design intent, playtesting, and knowing how to create a fun experience remains part of the jagged frontier (although as we’ll discuss, even that boundary is moving). We are sharing our open-source tools, the games we built, and what working on shifting ground taught us.
Read the Paper
Why a Pre-Obsoleted Report?
Scaffolding built around a model’s current weaknesses can expire in months or even weeks. On this project, that happened to us more than once, and even as a small team moving fast, we struggled to keep pace with model releases. This is the first in a series of Pre-Obsoleted Reports: accounts of promising AI research projects that were partially overtaken during build, shared both for the lessons we learned and as a record of how quickly the frontier is moving.
Cite as:
Dwivedi, Utkarsh and Meincke, Lennart and Mollick, Lilach and Mollick, Ethan, Pre-Obsoleted Report 1: Lessons from Six Months of Building Games with AI (December 07, 2026). Available at https://gail.wharton.upenn.edu/wp-content/uploads/2026/12/building_games_with_ai_wharton_gail.pdf
      Turn sound on
Why Early 2026 Needed a Pipeline
At the start of 2026, frontier coding agents could write functional game scripts, and yet asking an agent to “make a game” rarely produced something coherent or fun. A playable game requires mechanics, level design, assets, lighting, pacing, and player feedback. Left on their own, models built broken 3D meshes, generated stretched or misplaced textures, forgot tools available to them, and checked off every feature on a list even as they produced games that felt frustrating to play.
To close those gaps, we built reusable skills: focused instruction files teaching an agent reliable workflows in Unity and Blender. Our process for creating each skill was straightforward: let an agent try a task, watch where it failed, guide it to a working method, and save that lesson as instructions it could reuse.
How the Pipeline Works
Our open-source make-game pipeline guides an orchestrating coding agent through six phases: vision (concept and scope), graybox feel (a rough prototype made of simple shapes to test whether the core loop is fun), content and shell (levels, menus, and progression), visuals (the art pass), juice and audio (effects and sound that make actions feel satisfying), and handoff (final checks where a human confirms the game feels right). Each phase loops through building, playtesting, revising, and sign-off.
  Six-stage game development pipeline. Stages 2 through 5 each repeat a loop of build, playtest, apply changes, and sign-off.
        1
        Vision
        concept · references · scope
        2
        Graybox feel
        make it fun, primitives only
        3
        Content + shell
        levels · menus · progression
        4
        Visuals
        building the art
        5
        Juice + audio
        particles · sound · impact
        6
        Handoff
        final checks + human gate
        humans certify feel
each loop iterates:
build
playtest
apply changes
sign-off
playtests by you, or by an AI panel watching recorded gameplay
Rather than relying on a single generalist prompt, one orchestrating agent calls on narrow skills in sequence. To create a textured 3D barrel, for example, one skill models clean 3D geometry, a second cuts and flattens it into a 2D “UV map” (like unwrapping a gift box so it lies flat), and a third overlays numbered labels onto that map so an image model knows where wood planks versus lid textures belong, inspecting and regenerating the result until it fits. A single “3D artist” agent struggled with the whole job; one orchestrator combining three narrow skills handled it reliably.
  An orchestrator agent runs three skills to turn a barrel into a game-ready asset. Skill 1 builds the 3D model, skill 2 unwraps its UVs, and skill 3 textures it in three steps: an island map, image generation and inspection. Inspection sends the textures back to image generation until they match the map, and the result is a textured asset ready for the engine.
Orchestrator agent
Skill 1
Skill 2
Skill 3 · Texturing
          3D modeling
          clean topology
          UV unwrapping
          seams and islands
          Island map
          labels which part is which
          Image generation
          albedo, roughness, AO
          Inspection
          clarity, theme, island match
          Textured asset
          ready for the engine
regenerate until it matches the map
What Worked, and What Expired
Each version was built from the failures of the last:
One orchestrator, not a simulated studio. Separate designer, developer, artist, and QA agents made games that fell apart where their work met.
Unity’s CLI replaced our custom bridge. We built a tool to make Unity faster for agents, then Unity released its own CLI that solved the same problems.
Generated assets replaced asset search. Our GameScout search tool worked but was slow, so we switched to AI-generated images and procedural audio.
Humans judged fun, then AI did. Games passed every checklist and still weren’t fun, so a human playtester graded each phase with a questionnaire. The latest version has the AI play and record its own game for a video model to grade.
Human playtesting produced our first game that was fun to play: a physics-based brick-breaker that AI designed and built, and that became fun once a human told it what to change.
BrickBreaker
      Full pipeline + human playtesting
      Turn sound on
Our first game that was fun to play.
Outgrowing the Pipeline
Our pipeline helped most while models could follow good instructions and could not yet find the right process themselves. Newer models needed far less direction. Given only a prompt, Anthropic’s Fable built familiar genres like platformers and shooters and added enemies, effects, and polish on its own. GPT-6 Astra could run Blender directly, and image models made our asset tools unnecessary. Each release meant rethinking how much direction the models needed, and we concluded that we can now do much more with less intervention. Our pipeline still produced more unusual and polished games, such as a rope-based platformer. Fable’s games were increasingly not obviously worse.
Neon Breach
        Fable, prompt only
        Turn sound on
A familiar first-person shooter, executed well: visually coherent, with enemy variation and effects Fable added on its own.
QUIPU
        Full pipeline
        Turn sound on
A platformer built around elastic ropes that work almost like trampolines: a more distinctive mechanic.
Acceleration of Model and Tooling Releases
  The main model and tool releases of 2026, followed by every release on a timeline drawn to scale from April 1 to December 7. Three releases landed between April and August, then seven releases landed in the six weeks from September 1 to October 13, while Unity Spark was announced on October 7. Claude Fable 5.2 and Unity CLI 1.0 followed in November. The games in this paper were made in August. This paper was published on December 7.
APRGPT Image 222.5Image models replaced most of GameScout
JUNClaude Fable 555.15.2Coherent games from an open-ended prompt
JULUnity CLICLIplugin1.0Replaced unity-bridge; adds its own skills
SEPGPT-6 AstraAstraBuilds 3D scenes in Blender from a short prompt
SEP–OCTOpus 5.5Gemini 4 ArgonOpus 5.5Gemini 4 ArgonArrived with little time to test
OCTPlaygroundUnity SparkPlaygroundSpark (announced)Games from a prompt
      AprMayJunJulAugSepOctNovDec
Seven releases in six weeks
Games in this paper
      This paper, Dec 7
Releases and Announcements in 2026releasedannounced
Games That Look Better than They Play
Even as models improved at game assembly, they continued to miss problems a human player would spot instantly. In EvenSong, a platformer, the model fixed a rope-climbing obstacle bug by turning off player collision while on a rope, which meant the player ghosted straight through collectibles they were supposed to grab. Across runs, controls often felt stiff, mechanics clashed with one another, and games looked far better than they played.
EvenSong
      Full pipeline + human playtesting
      Turn sound on
A local fix that broke the game elsewhere.
Autonomous runs can also drag on and one lasted roughly eleven hours without human input. Waiting half a day only to discover the core mechanic isn’t fun wastes AI’s biggest creative advantage: cheap, rapid experimentation. Rather than letting an agent build start-to-finish uninterrupted, builders can ask for quick, playable mockups early, testing the feel firsthand, and redirecting before the agent builds out the rest.
Same Prompt, Two Results: WobbleWood vs. GustHolm
To test how much a pipeline still mattered with more capable models, we gave Fable the same prompt twice: build a cozy building game with chaotic physics.
WobbleWood (skills only, no pipeline): Fable invented a charming premise—stacking blocks to shelter animals from apple storms and “sheep tsunamis”—and even wrote code to snap nearby blocks together. Yet because no human tested that snap distance, what worked in Fable’s simulated playthrough was nearly impossible with a real mouse and keyboard.
GustHolm (full pipeline with playtest review): Because each phase required reviewing human playtest footage before advancing, the pipeline caught and fixed what broke playability—slowing down block movement so mouse flicks didn’t send pieces flying, and adding a purple drop-shadow so players could judge depth before letting physics take over.
WobbleWood
        Fable + skills
        Turn sound on
A genuinely unique idea: build homes for animals and see if they survive storms, a rain of apples, or a sheep tsunami. But dropping and connecting blocks was so physics-heavy that a connected home was nearly impossible. Fable had written code to snap nearby blocks together, but no human ever tested whether a player could reach that distance with a mouse.
GustHolm
        Full pipeline
        Turn sound on
The same concept, playable. Reviewing playtest footage, the pipeline slowed blocks that flicked too fast when moved, and added a purple shadow showing where a block will land. Physics still decides whether it settles there, so players think about whether their tower will hold, not whether they’ll hit it.
Game Gallery
Every game from this project, from least to most guidance. Click a game’s name to watch its gameplay video.
          Game
          Built with
          What it shows
          Naya Yug
            Fable alone
            On theme, but unclear what the player should do
            Watch video of Naya Yug (opens in a new tab)
          Neon Breach
            Fable alone
            A familiar shooter, executed well
            Watch video of Neon Breach (opens in a new tab)
          WobbleWood
            Fable + custom skills
            Unique concept; not playable
            Watch video of WobbleWood (opens in a new tab)
          QUIPU
            Full pipeline
            An unusual elastic-rope mechanic
            Watch video of QUIPU (opens in a new tab)
          GustHolm
            Full pipeline + human playtesting
            Same concept, made playable through playtest fixes
            Watch video of GustHolm (opens in a new tab)
          BrickBreaker
            Full pipeline + human playtesting
            The first game we found fun to play
            Watch video of BrickBreaker (opens in a new tab)
          DuskDrift
            Full pipeline + human playtesting
            Very fun to play, but basic graphics
            Watch video of DuskDrift (opens in a new tab)
          EvenSong
            Full pipeline + human playtesting
            A local fix that broke the game elsewhere
            Watch video of EvenSong (opens in a new tab)
What We’re Sharing
The repository includes the make-game pipeline, playbooks for Unity, 3D modeling, texturing, gameplay iteration, and video evaluation, plus the GameScout asset search tool. These tools are useful today. We don’t know how long they’ll stay useful, since Google’s Playground and Unity’s Spark are actively working on pipelines to make game creation easier.
View the GitHub Repo
			Back To Top
